# Stats Visual Refresh Design

## Goal

Make the GitHub Stats section feel native to the profile's white GitHub page and
gray-purple-pink banner rather than presenting a separate blue-purple theme.

## Visual Direction

- Add one 96-pixel section banner with a charcoal-to-purple-to-pink gradient.
- Animate two translucent white wave layers at slow, different speeds.
- Keep motion isolated to the banner; the data cards remain still.
- Use `#FFFFFF` card backgrounds, `#D0D7DE` borders, `#2A103A` titles,
  `#57606A` body text, and `#FF6FB5` icons and charts.
- Preserve the two-card overview and full-width contribution detail layout.
- Remove the language card because its service-enforced blue language colors
  cannot follow the profile palette.

## Implementation

- Generate `assets/stats-wave.gif` with `scripts/generate-stats-wave.py` and
  reference it through a regular README `<img>` element.
- Use a slow six-second loop with low-amplitude wave movement so the animation
  remains secondary to the profile data.
- Add no external font or image dependency to the generated banner.
- Pass supported color-override query parameters to all three remaining dynamic
  summary-card URLs.
- Keep every other README section unchanged.

## Verification

- Extend `scripts/check-readme-assets.ps1` so the new SVG is required and must
  be referenced by `README.md`.
- Confirm the test fails before the asset is added and passes afterward.
- Confirm all remote images still return a successful image content type.
- Render desktop and mobile previews and verify no broken images or horizontal
  overflow.
- Confirm the animation has multiple frames and visible frame changes.
