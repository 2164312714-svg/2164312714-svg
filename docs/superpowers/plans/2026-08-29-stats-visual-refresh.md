# Stats Visual Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a restrained animated gray-purple-pink wave banner and recolor all dynamic Stats cards to the profile's white, gray, dark-purple, and pink palette.

**Architecture:** A reproducibly generated local GIF provides the only animation and is embedded as a normal README image. Three summary-card endpoints receive supported color overrides; the language card is removed because its fixed blue chart colors conflict with the profile. The PowerShell asset check validates the GIF, its README reference, and all three card palettes.

**Tech Stack:** GitHub-flavored Markdown, Python/Pillow, PowerShell 7, GitHub Profile Summary Cards.

---

### Task 1: Add a failing visual contract

**Files:**
- Modify: `scripts/check-readme-assets.ps1`

- [ ] Require `assets/stats-wave.gif`, validate a `GIF87a` or `GIF89a` header, and require these parameters exactly four times each:

```powershell
$requiredCardParameters = @(
    'title_color=2A103A',
    'text_color=57606A',
    'bg_color=FFFFFF',
    'border_color=D0D7DE',
    'icon_color=FF6FB5',
    'chart_color=FF6FB5'
)
```

- [ ] Run `pwsh -NoProfile -File scripts/check-readme-assets.ps1`.

Expected: exit code `1` with `Missing visual asset: assets/stats-wave.gif` before implementation.

- [ ] Commit:

```powershell
git add -- scripts/check-readme-assets.ps1
git commit -m "test(profile): require animated stats asset"
```

### Task 2: Generate and embed the animated banner

**Files:**
- Create: `scripts/generate-stats-wave.py`
- Create: `assets/stats-wave.gif`
- Modify: `assets/icons/SOURCES.md`
- Modify: `README.md`

- [ ] Create a Pillow generator with the exact output contract:

```python
WIDTH = 800
HEIGHT = 96
FRAME_COUNT = 36
FRAME_DURATION_MS = 167
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "stats-wave.gif"
COLOR_STOPS = (
    (0.0, (86, 86, 94)),
    (0.48, (42, 16, 58)),
    (1.0, (255, 111, 181)),
)
```

For each frame, interpolate the three horizontal color stops with a sinusoidal
shift, draw a translucent back wave and front wave using these equations, and
place a white `GitHub Stats` title at `(28, 17)`:

```python
phase = 2 * pi * frame_index / FRAME_COUNT
back_y = 61 + 8 * sin(2 * pi * x / 410 - phase) + 2 * sin(2 * pi * x / 190 + phase)
front_y = 72 + 7 * sin(2 * pi * x / 500 + 1.35 * phase)
```

Save all generated frames with:

```python
frames[0].save(
    OUTPUT,
    save_all=True,
    append_images=frames[1:],
    duration=FRAME_DURATION_MS,
    loop=0,
    optimize=True,
    disposal=2,
)
```

- [ ] Generate the asset:

```powershell
python scripts/generate-stats-wave.py
```

Expected: `assets/stats-wave.gif`, 800 by 96 pixels, 36 frames, approximately six seconds per loop.

- [ ] Replace the Stats heading with:

```html
<p align="center">
<img width="800" src="assets/stats-wave.gif" alt="GitHub Stats" />
</p>
```

- [ ] Append these parameters to all three remaining summary-card URLs and remove the fixed-blue language card:

```text
&title_color=2A103A&text_color=57606A&bg_color=FFFFFF&border_color=D0D7DE&icon_color=FF6FB5&chart_color=FF6FB5
```

- [ ] Record `stats-wave.gif` in `assets/icons/SOURCES.md` as original generated artwork.

- [ ] Run `pwsh -NoProfile -File scripts/check-readme-assets.ps1`.

Expected: exit code `0`, reporting 12 local icons, one local visual asset, and healthy remote images.

- [ ] Render at `1280x900` and `390x844`. Assert every image has positive natural dimensions, no horizontal overflow exists, and two screenshots of the GIF 1.5 seconds apart differ.

- [ ] Commit:

```powershell
git add -- README.md assets/stats-wave.gif assets/icons/SOURCES.md scripts/generate-stats-wave.py
git commit -m "style(profile): align stats with profile palette"
```
