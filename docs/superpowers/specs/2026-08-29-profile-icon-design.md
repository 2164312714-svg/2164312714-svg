# Profile Icon Repair Design

## Goal

Repair the GitHub profile README so every named technology has a recognizable
icon and the statistics section no longer renders broken images.

## Scope

- Keep the existing five technology categories and their ordering.
- Replace the small text-only Shields.io entries with locally stored SVG icons.
- Add concise labels through image `alt` and `title` attributes rather than
  placing separate badges beside the icons.
- Repair or remove statistics cards whose public image endpoints do not return
  a renderable image.
- Leave the header, biography, project sections, colors, and contact section
  unchanged.

## Asset Sources

- Prefer official project artwork when a project publishes a suitable SVG.
- Otherwise use the corresponding Simple Icons SVG.
- Use the Rust mark for Rust libraries without a distinct official mark only
  when the label makes the library identity explicit.
- Store fetched files under `assets/icons/` so GitHub rendering does not depend
  on a badge service for these icons.
- Record source URLs and licenses in `assets/icons/SOURCES.md`.

## Presentation

- Render all technology marks at a stable 48 by 48 pixel size, matching the
  existing `go-skill-icons` tiles.
- Use one inline icon row per category and allow GitHub to wrap long rows.
- Keep a readable `alt` value and add a hover title for each locally stored
  icon.
- Do not embed explanatory prose or duplicate text badges next to the icons.

## Statistics

- Check every statistics image endpoint over HTTPS.
- Keep only endpoints that return a successful response with an image content
  type from a public, unauthenticated request.
- Replace an unhealthy endpoint with a maintained compatible service when one
  is available; otherwise remove that card so the profile never shows a broken
  image placeholder.

## Verification

- A repository check must confirm that every local icon referenced by
  `README.md` exists and is a valid SVG.
- A link check must confirm that every remaining remote image responds with an
  image content type.
- Render the README in a browser-sized preview and confirm that all five icon
  rows are aligned, wrap cleanly, and contain no broken images.
- Confirm `git diff --check` passes and no unrelated README content changed.
