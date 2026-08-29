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
- Preserve the current two-card, full-width detail, and centered language-card
  layout.

## Implementation

- Store the animated banner as `assets/stats-wave.svg` and reference it through
  a regular README `<img>` element.
- Use CSS animation inside the SVG, including a `prefers-reduced-motion` rule.
- Add no script, external font, or external image dependency to the SVG.
- Pass supported color-override query parameters to all four existing dynamic
  summary-card URLs.
- Keep every other README section unchanged.

## Verification

- Extend `scripts/check-readme-assets.ps1` so the new SVG is required and must
  be referenced by `README.md`.
- Confirm the test fails before the asset is added and passes afterward.
- Confirm all remote images still return a successful image content type.
- Render desktop and mobile previews and verify no broken images or horizontal
  overflow.
- Confirm the animation has visible frame changes and its reduced-motion rule
  is present.
