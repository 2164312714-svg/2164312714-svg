"""Run manually with Python 3 to refresh the three public contribution charts."""

from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.request import Request, urlopen

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
URL = 'https://github.com/users/2164312714-svg/contributions'


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.tooltip = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'data-date' in attrs and 'data-level' in attrs:
            self.dates[attrs['id']] = date.fromisoformat(attrs['data-date'])
        if tag == 'tool-tip':
            self.tooltip = attrs.get('for')

    def handle_endtag(self, tag):
        if tag == 'tool-tip':
            self.tooltip = None

    def handle_data(self, value):
        if self.tooltip:
            match = re.match(r'(No|[\d,]+) contributions? on ', value.strip())
            if match:
                total = match[1].replace(',', '')
                self.counts[self.tooltip] = 0 if total == 'No' else int(total)

    def contributions(self):
        days = {day: self.counts[key] for key, day in self.dates.items()}
        if len(days) not in (365, 366) or (max(days) - min(days)).days + 1 != len(days):
            raise ValueError('Incomplete public calendar. Keeping existing charts.')
        return days


def card(title, width, body, height=196):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>{title}</title>
<style>
text{{font-family:Arial,Helvetica,sans-serif;fill:#321c43}}
.small{{font-size:13px;fill:#655c71}}.head{{font-size:17px;font-weight:bold}}.base{{fill:#f1ecf6}}
.panel{{fill:#fff;stroke:#ded8e5}}.bar{{fill:#a889bd}}.best{{fill:#e95498}}
@media (prefers-color-scheme:dark){{.panel{{fill:#191723;stroke:#483f57}}text{{fill:#faf1ff}}.small{{fill:#ccc1da}}.base{{fill:#352b41}}.bar{{fill:#b69acd}}.best{{fill:#ff82bd}}}}
</style>
<rect class="panel" x=".5" y=".5" width="{width-1}" height="{height-1}" rx="14"/>
{body}
</svg>
'''


def bars(keys, counts, width):
    result = []
    high = max(1, max(counts))
    step = (width - 42) / len(keys)
    for i, (key, count) in enumerate(zip(keys, counts)):
        x = round(21 + step * (i + .5))
        h = round(78 * count / high, 2)
        color = 'best' if count == high else 'bar'
        result.append(f'<rect class="base" x="{x-14}" y="73" width="28" height="78" rx="5"/>')
        if count:
            result.append(f'<rect class="{color}" x="{x-14}" y="{151-h}" width="28" height="{h}" rx="5"/>')
        result.append(f'<text x="{x}" y="{round(144-h)}" font-size="13" text-anchor="middle">{count}</text>')
        result.append(f'<text class="small" x="{x}" y="174" text-anchor="middle">{key}</text>')
    return '\n'.join(result)


def render(days):
    monthly, weekly = Counter(), Counter()
    for day, count in days.items():
        monthly[day.strftime('%Y-%m')] += count
        weekly[day.weekday()] += count
    start, end = min(days), max(days)
    total = sum(days.values())
    active = sum(1 for count in days.values() if count)
    overview = f'''<text class="head" x="24" y="34">Contributions</text>
<text x="23" y="98" font-weight="bold" font-size="54">{total:,}</text>
<path d="M25 114H358" stroke="#a889bd" stroke-opacity=".4"/>
<text x="24" y="143" font-size="16"><tspan font-weight="bold">{active}</tspan> active days  ·  Peak of <tspan font-weight="bold">{max(days.values())}</tspan> in one day</text>
<text class="small" x="24" y="174">{start}  –  {end}</text>'''
    weekdays = '<text class="head" x="24" y="34">Contributions by weekday</text>\n'
    weekdays += bars('Mon Tue Wed Thu Fri Sat Sun'.split(), [weekly[i] for i in range(7)], 388)
    months = sorted(monthly)
    series = f'''<text class="head" x="24" y="34">Monthly contributions</text>
<text class="small" x="756" y="34" text-anchor="end">{start}  –  {end}</text>
'''
    labels = [f'{key[2:4]}/{key[-2:]}' for key in months]
    series += bars(labels, [monthly[k] for k in months], 784)
    narrow = '<text class="head" x="24" y="34">Monthly contributions</text>\n'
    peak = max(1, max(monthly.values()))
    for i, key in enumerate(months):
        y, count = 52 + 22 * i, monthly[key]
        width = round(218 * count / peak, 2)
        color = 'best' if count == peak else 'bar'
        narrow += f'''<text x="24" y="{y+10}" class="small">{key}</text>
<rect class="base" x="94" y="{y}" width="218" height="11" rx="4"/>
<rect class="{color}" x="94" y="{y}" width="{width}" height="11" rx="4"/>
<text x="364" y="{y+10}" text-anchor="end" font-size="14">{count}</text>
'''
    return {
        'overview.svg': card(f'{total:,} contributions across {active} days', 388, overview),
        'weekdays.svg': card('Contributions by weekday', 388, weekdays),
        'months.svg': card('Contributions by month', 784, series),
        'months-mobile.svg': card('Contributions by month', 388, narrow, 66 + 22 * len(months)),
    }


if __name__ == '__main__':
    request = Request(URL, headers={'Accept-Language': 'en-US', 'User-Agent': 'Clove-Profile'})
    calendar = Calendar()
    with urlopen(request, timeout=25) as response:
        calendar.feed(response.read().decode('utf-8'))
    calendar.close()
    for name, svg in render(calendar.contributions()).items():
        (ASSETS / name).write_text(svg, encoding='utf-8', newline='\n')
