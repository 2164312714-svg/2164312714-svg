from math import pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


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


def interpolate_color(position: float) -> tuple[int, int, int]:
    position = min(1.0, max(0.0, position))
    for index in range(len(COLOR_STOPS) - 1):
        left_position, left_color = COLOR_STOPS[index]
        right_position, right_color = COLOR_STOPS[index + 1]
        if position <= right_position:
            ratio = (position - left_position) / (right_position - left_position)
            return tuple(
                round(left + (right - left) * ratio)
                for left, right in zip(left_color, right_color)
            )
    return COLOR_STOPS[-1][1]


def load_font() -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        Path("C:/Windows/Fonts/seguisb.ttf"),
        Path("C:/Windows/Fonts/arialbd.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    )
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(candidate, 21)
    return ImageFont.load_default()


def create_frame(frame_index: int, font: ImageFont.ImageFont) -> Image.Image:
    phase = 2 * pi * frame_index / FRAME_COUNT
    gradient_shift = 0.04 * sin(phase)
    frame = Image.new("RGBA", (WIDTH, HEIGHT))
    pixels = frame.load()

    for x in range(WIDTH):
        color = interpolate_color(x / (WIDTH - 1) + gradient_shift)
        for y in range(HEIGHT):
            pixels[x, y] = (*color, 255)

    waves = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(waves)

    back_points = []
    front_points = []
    for x in range(WIDTH):
        back_y = 61 + 8 * sin(2 * pi * x / 410 - phase) + 2 * sin(2 * pi * x / 190 + phase)
        front_y = 72 + 7 * sin(2 * pi * x / 500 + 1.35 * phase)
        back_points.append((x, round(back_y)))
        front_points.append((x, round(front_y)))

    draw.polygon(back_points + [(WIDTH - 1, HEIGHT), (0, HEIGHT)], fill=(255, 255, 255, 86))
    draw.polygon(front_points + [(WIDTH - 1, HEIGHT), (0, HEIGHT)], fill=(255, 255, 255, 190))
    frame = Image.alpha_composite(frame, waves)

    text_layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    ImageDraw.Draw(text_layer).text((28, 17), "GitHub Stats", font=font, fill=(255, 255, 255, 255))
    return Image.alpha_composite(frame, text_layer).convert("RGB")


def main() -> None:
    font = load_font()
    rgb_frames = [create_frame(index, font) for index in range(FRAME_COUNT)]
    palette = rgb_frames[0].quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    frames = [
        frame.quantize(palette=palette, dither=Image.Dither.FLOYDSTEINBERG)
        for frame in rgb_frames
    ]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_DURATION_MS,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"Generated {OUTPUT} ({FRAME_COUNT} frames, {OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
