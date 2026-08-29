# Stats Visual Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a restrained animated gray-purple-pink wave banner and recolor all dynamic Stats cards to the profile's white, gray, dark-purple, and pink palette.

**Architecture:** A self-contained local SVG provides the only animation and is embedded as a normal README image. Existing dynamic summary-card endpoints remain in place and receive supported color override parameters. The existing PowerShell asset check becomes the regression test for the new local asset and palette contract.

**Tech Stack:** GitHub-flavored Markdown, SVG/CSS animation, PowerShell 7, GitHub Profile Summary Cards.

---

### Task 1: Make the visual contract fail first

**Files:**
- Modify: `scripts/check-readme-assets.ps1`

- [ ] **Step 1: Require the banner and four copies of every palette parameter**

Add `'stats-wave.svg'` to `$requiredIcons`, then add this block after the local asset loop and before `$remoteImages`:

```powershell
$summaryCardCount = [regex]::Matches(
    $readme,
    'https://github-profile-summary-cards\.vercel\.app/api/cards/'
).Count
if ($summaryCardCount -ne 4) {
    $errors.Add("Expected 4 summary cards, found $summaryCardCount")
}

$requiredCardParameters = @(
    'title_color=2A103A',
    'text_color=57606A',
    'bg_color=FFFFFF',
    'border_color=D0D7DE',
    'icon_color=FF6FB5',
    'chart_color=FF6FB5'
)
foreach ($parameter in $requiredCardParameters) {
    $count = [regex]::Matches($readme, [regex]::Escape($parameter)).Count
    if ($count -ne 4) {
        $errors.Add("Expected $parameter on 4 summary cards, found $count")
    }
}
```

- [ ] **Step 2: Run the check and verify RED**

Run `pwsh -NoProfile -File scripts/check-readme-assets.ps1`.

Expected: exit code `1`, including `Missing icon: assets/icons/stats-wave.svg` and one failure for each missing card color parameter. Existing image checks continue to run.

- [ ] **Step 3: Commit the failing contract**

```powershell
git add -- scripts/check-readme-assets.ps1
git commit -m "test(profile): require cohesive stats styling"
```

### Task 2: Add the wave banner and palette

**Files:**
- Create: `assets/icons/stats-wave.svg`
- Modify: `assets/icons/SOURCES.md`
- Modify: `README.md:118-136`

- [ ] **Step 1: Create the self-contained animated SVG**

Create `assets/icons/stats-wave.svg` with:

```svg
<svg xmlns="http://www.w3.org/2000/svg" width="800" height="96" viewBox="0 0 800 96" role="img" aria-labelledby="title desc">
  <title id="title">GitHub Stats</title>
  <desc id="desc">Animated charcoal, purple, and pink wave banner</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#56565e" />
      <stop offset="0.48" stop-color="#2a103a" />
      <stop offset="1" stop-color="#ff6fb5" />
    </linearGradient>
    <style>
      .gradient { animation: gradient-shift 10s ease-in-out infinite alternate; transform-origin: center; }
      .wave-back { animation: wave-back 13s linear infinite; }
      .wave-front { animation: wave-front 8s linear infinite; }
      @keyframes gradient-shift { from { transform: scaleX(1) translateX(0); } to { transform: scaleX(1.2) translateX(-32px); } }
      @keyframes wave-back { from { transform: translateX(0); } to { transform: translateX(-800px); } }
      @keyframes wave-front { from { transform: translateX(-800px); } to { transform: translateX(0); } }
      @media (prefers-reduced-motion: reduce) { .gradient, .wave-back, .wave-front { animation: none; } }
    </style>
  </defs>
  <g class="gradient"><rect x="-80" width="960" height="96" fill="url(#background)" /></g>
  <g class="wave-back" fill="#ffffff" opacity="0.34">
    <path d="M0 61C150 29 260 84 420 59C570 35 670 79 800 58V96H0Z" />
    <path d="M800 61C950 29 1060 84 1220 59C1370 35 1470 79 1600 58V96H800Z" />
  </g>
  <g class="wave-front" fill="#ffffff" opacity="0.74">
    <path d="M0 72C180 45 290 89 470 67C620 48 710 81 800 69V96H0Z" />
    <path d="M800 72C980 45 1090 89 1270 67C1420 48 1510 81 1600 69V96H800Z" />
  </g>
  <text x="28" y="38" fill="#ffffff" font-family="Segoe UI, Arial, sans-serif" font-size="21" font-weight="600">GitHub Stats</text>
</svg>
```

- [ ] **Step 2: Record the local artwork source**

Append `| stats-wave.svg | Original artwork for this profile | Repository owner |` to `assets/icons/SOURCES.md`, formatting the filename as inline code.

- [ ] **Step 3: Replace the Markdown heading with the banner**

```html
<p align="center">
<img width="800" src="assets/icons/stats-wave.svg" alt="GitHub Stats" />
</p>
```

- [ ] **Step 4: Add the exact palette to all four summary-card URLs**

Append this exact string to each URL:

```text
&title_color=2A103A&text_color=57606A&bg_color=FFFFFF&border_color=D0D7DE&icon_color=FF6FB5&chart_color=FF6FB5
```

- [ ] **Step 5: Run the asset check and verify GREEN**

Run `pwsh -NoProfile -File scripts/check-readme-assets.ps1`.

Expected: exit code `0`, with `13 local icons` and all remote images healthy.

- [ ] **Step 6: Render desktop and mobile previews**

Render at `1280x900` and `390x844`. Assert every image has positive natural dimensions, no horizontal overflow exists, the SVG contains `prefers-reduced-motion`, and screenshots show a white/pink Stats section.

- [ ] **Step 7: Commit the implementation**

```powershell
git add -- README.md assets/icons/stats-wave.svg assets/icons/SOURCES.md
git commit -m "style(profile): align stats with profile palette"
```
