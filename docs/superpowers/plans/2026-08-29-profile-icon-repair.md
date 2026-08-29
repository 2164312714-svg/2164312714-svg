# Profile Icon Repair Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace text-only technology badges with recognizable local SVG icons and replace every currently failing profile-card endpoint with a healthy render.

**Architecture:** `README.md` remains the only presentation file. Brand assets are vendored under `assets/icons/`, their provenance is recorded in `assets/icons/SOURCES.md`, and a PowerShell verification script checks required files, SVG validity, and remote image responses. Healthy `github-profile-summary-cards` endpoints replace the suspended and intermittently timing-out stats services; project cards become healthy dynamic Shields.io links.

**Tech Stack:** GitHub-flavored Markdown, HTML `<img>` elements, SVG assets, PowerShell 7, GitHub/Devicon/Simple Icons assets, Vercel-hosted profile cards.

---

## File Map

- Create `scripts/check-readme-assets.ps1`: repeatable README asset and remote-image validation.
- Create `assets/icons/*.svg`: twelve missing technology marks.
- Create `assets/icons/SOURCES.md`: source URL and upstream license record for every vendored icon.
- Modify `README.md`: replace text badges, replace failed stats images, and replace failed featured-project cards.

### Task 1: Add a failing README asset check

**Files:**
- Create: `scripts/check-readme-assets.ps1`

- [ ] **Step 1: Write the check with the desired final requirements**

```powershell
$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
$readmePath = Join-Path $repoRoot 'README.md'
$readme = Get-Content -Raw -LiteralPath $readmePath
$errors = [System.Collections.Generic.List[string]]::new()

$requiredIcons = @(
    'mysql.svg',
    'graphql.svg',
    'axum.svg',
    'leptos.svg',
    'sass.svg',
    'github-copilot.svg',
    'cursor.svg',
    'astrbot.svg',
    'github-actions.svg',
    'postman.svg',
    'prometheus.svg',
    'grafana.svg'
)

foreach ($icon in $requiredIcons) {
    $relativePath = "assets/icons/$icon"
    $assetPath = Join-Path $repoRoot $relativePath
    if (-not (Test-Path -LiteralPath $assetPath -PathType Leaf)) {
        $errors.Add("Missing icon: $relativePath")
        continue
    }
    try {
        [xml]$svg = Get-Content -Raw -LiteralPath $assetPath
        if ($svg.DocumentElement.LocalName -ne 'svg') {
            $errors.Add("Not an SVG root element: $relativePath")
        }
    } catch {
        $errors.Add("Invalid SVG: $relativePath ($($_.Exception.Message))")
    }
    if ($readme -notmatch [regex]::Escape($relativePath)) {
        $errors.Add("Icon is not referenced by README.md: $relativePath")
    }
}

$remoteImages = [regex]::Matches($readme, 'src="(https://[^"]+)"') |
    ForEach-Object { $_.Groups[1].Value } |
    Sort-Object -Unique

foreach ($url in $remoteImages) {
    try {
        $response = Invoke-WebRequest -Uri $url -Method Get -TimeoutSec 25 -MaximumRedirection 5
        $contentType = ($response.Headers['Content-Type'] -join ';')
        if ($response.StatusCode -notin 200..299 -or $contentType -notmatch '^image/') {
            $errors.Add("Remote image is unhealthy: $url ($($response.StatusCode), $contentType)")
        }
    } catch {
        $errors.Add("Remote image request failed: $url ($($_.Exception.Message))")
    }
}

if ($errors.Count -gt 0) {
    $errors | ForEach-Object { Write-Error $_ -ErrorAction Continue }
    exit 1
}

Write-Host "README asset check passed: $($requiredIcons.Count) local icons and $($remoteImages.Count) remote images."
```

- [ ] **Step 2: Run the check and verify RED**

Run:

```powershell
pwsh -NoProfile -File scripts/check-readme-assets.ps1
```

Expected: exit code `1`, with `Missing icon: assets/icons/mysql.svg` and failures for the current `github-readme-stats.vercel.app`/activity graph URLs. This proves the check detects the reported screenshot state.

- [ ] **Step 3: Commit the failing check**

```powershell
git add -- scripts/check-readme-assets.ps1
git commit -m "test(profile): check README image assets"
```

### Task 2: Vendor the missing technology icons

**Files:**
- Create: `assets/icons/mysql.svg`
- Create: `assets/icons/graphql.svg`
- Create: `assets/icons/axum.svg`
- Create: `assets/icons/leptos.svg`
- Create: `assets/icons/sass.svg`
- Create: `assets/icons/github-copilot.svg`
- Create: `assets/icons/cursor.svg`
- Create: `assets/icons/astrbot.svg`
- Create: `assets/icons/github-actions.svg`
- Create: `assets/icons/postman.svg`
- Create: `assets/icons/prometheus.svg`
- Create: `assets/icons/grafana.svg`
- Create: `assets/icons/SOURCES.md`

- [ ] **Step 1: Create the icon directory and download exact SVG sources**

Run from the repository root:

```powershell
New-Item -ItemType Directory -Force -Path assets/icons | Out-Null
$sources = [ordered]@{
    'mysql.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/mysql/mysql-original.svg'
    'graphql.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/graphql/graphql-plain.svg'
    'axum.svg' = 'https://cdn.simpleicons.org/rust/DEA584'
    'leptos.svg' = 'https://raw.githubusercontent.com/leptos-rs/leptos/main/docs/logos/Leptos_logo_abbreviation__square_RGB.svg'
    'sass.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/sass/sass-original.svg'
    'github-copilot.svg' = 'https://cdn.simpleicons.org/githubcopilot/8957E5'
    'cursor.svg' = 'https://cdn.simpleicons.org/cursor/FF6FB5'
    'astrbot.svg' = 'https://raw.githubusercontent.com/AstrBotDevs/AstrBot/master/dashboard/public/favicon.svg'
    'github-actions.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/githubactions/githubactions-original.svg'
    'postman.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/postman/postman-original.svg'
    'prometheus.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/prometheus/prometheus-original.svg'
    'grafana.svg' = 'https://raw.githubusercontent.com/devicons/devicon/master/icons/grafana/grafana-original.svg'
}
foreach ($item in $sources.GetEnumerator()) {
    Invoke-WebRequest -Uri $item.Value -OutFile (Join-Path 'assets/icons' $item.Key)
}
```

Expected: twelve non-empty SVG files under `assets/icons/`. Axum uses the Rust mark because the Axum repository publishes no separate logo; the README title will identify it as Axum.

- [ ] **Step 2: Add provenance and license notes**

Create `assets/icons/SOURCES.md` with:

```markdown
# Icon Sources

| File | Source | Upstream license |
|---|---|---|
| `mysql.svg` | [Devicon MySQL](https://github.com/devicons/devicon/blob/master/icons/mysql/mysql-original.svg) | MIT |
| `graphql.svg` | [Devicon GraphQL](https://github.com/devicons/devicon/blob/master/icons/graphql/graphql-plain.svg) | MIT |
| `axum.svg` | [Simple Icons Rust](https://simpleicons.org/?q=rust) | CC0-1.0; used for the Rust-based Axum framework |
| `leptos.svg` | [Leptos official logo](https://github.com/leptos-rs/leptos/blob/main/docs/logos/Leptos_logo_abbreviation__square_RGB.svg) | MIT |
| `sass.svg` | [Devicon Sass](https://github.com/devicons/devicon/blob/master/icons/sass/sass-original.svg) | MIT |
| `github-copilot.svg` | [Simple Icons GitHub Copilot](https://simpleicons.org/?q=githubcopilot) | CC0-1.0 |
| `cursor.svg` | [Simple Icons Cursor](https://simpleicons.org/?q=cursor) | CC0-1.0 |
| `astrbot.svg` | [AstrBot official favicon](https://github.com/AstrBotDevs/AstrBot/blob/master/dashboard/public/favicon.svg) | AGPL-3.0 |
| `github-actions.svg` | [Devicon GitHub Actions](https://github.com/devicons/devicon/blob/master/icons/githubactions/githubactions-original.svg) | MIT |
| `postman.svg` | [Devicon Postman](https://github.com/devicons/devicon/blob/master/icons/postman/postman-original.svg) | MIT |
| `prometheus.svg` | [Devicon Prometheus](https://github.com/devicons/devicon/blob/master/icons/prometheus/prometheus-original.svg) | MIT |
| `grafana.svg` | [Devicon Grafana](https://github.com/devicons/devicon/blob/master/icons/grafana/grafana-original.svg) | MIT |

All trademarks remain the property of their respective owners.
```

- [ ] **Step 3: Validate the downloaded XML before changing README**

Run:

```powershell
Get-ChildItem assets/icons/*.svg | ForEach-Object {
    [xml]$svg = Get-Content -Raw -LiteralPath $_.FullName
    if ($svg.DocumentElement.LocalName -ne 'svg') { throw "Invalid SVG: $($_.Name)" }
}
```

Expected: exit code `0` with no output.

- [ ] **Step 4: Commit the vendored assets**

```powershell
git add -- assets/icons
git commit -m "assets(profile): add missing technology icons"
```

### Task 3: Replace text badges with local icons

**Files:**
- Modify: `README.md:71-114`

- [ ] **Step 1: Replace each text-only badge with a 48 by 48 local image**

Keep the existing `go-skill-icons` images and replace only the individual Shields.io badge lines so the five category blocks contain these local additions:

```html
<!-- Programming languages -->
<img src="assets/icons/mysql.svg" width="48" height="48" alt="SQL / MySQL" title="SQL / MySQL" />

<!-- Backend and databases -->
<img src="assets/icons/graphql.svg" width="48" height="48" alt="GraphQL" title="GraphQL" />
<img src="assets/icons/axum.svg" width="48" height="48" alt="Axum" title="Axum" />
<img src="assets/icons/leptos.svg" width="48" height="48" alt="Leptos" title="Leptos" />

<!-- Frontend and desktop -->
<img src="assets/icons/sass.svg" width="48" height="48" alt="Sass" title="Sass" />

<!-- AI and agents -->
<img src="assets/icons/github-copilot.svg" width="48" height="48" alt="GitHub Copilot" title="GitHub Copilot" />
<img src="assets/icons/cursor.svg" width="48" height="48" alt="Cursor" title="Cursor" />
<img src="assets/icons/astrbot.svg" width="48" height="48" alt="AstrBot" title="AstrBot" />
<img src="assets/icons/axum.svg" width="48" height="48" alt="Rust full stack" title="Rust full stack" />

<!-- DevOps -->
<img src="assets/icons/github-actions.svg" width="48" height="48" alt="GitHub Actions" title="GitHub Actions" />
<img src="assets/icons/postman.svg" width="48" height="48" alt="Postman" title="Postman" />
<img src="assets/icons/prometheus.svg" width="48" height="48" alt="Prometheus" title="Prometheus" />
<img src="assets/icons/grafana.svg" width="48" height="48" alt="Grafana" title="Grafana" />
```

Expected: none of the prior `img.shields.io/badge/SQL`, `GraphQL`, `Axum`, `Leptos`, `Sass`, `GitHub_Copilot`, `Cursor`, `AstrBot`, `Rust-Full_stack`, `GitHub_Actions`, `Postman`, `Prometheus`, or `Grafana` image URLs remain.

- [ ] **Step 2: Run the asset check and confirm the remaining RED is remote cards only**

Run:

```powershell
pwsh -NoProfile -File scripts/check-readme-assets.ps1
```

Expected: exit code `1`; no missing or unreferenced local-icon errors, with only failed statistics/project-card remote URLs left.

- [ ] **Step 3: Commit the README icon replacement**

```powershell
git add -- README.md
git commit -m "fix(profile): show icons for every technology"
```

### Task 4: Replace failed statistics and project-card services

**Files:**
- Modify: `README.md:122-158`

- [ ] **Step 1: Replace the GitHub Stats block**

Use one currently healthy summary-card service for the full block, including a
productive-time card configured for UTC+8:

```html
<p align="center">
<img width="390" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=2164312714-svg&theme=tokyonight" alt="GitHub stats" />
<img width="390" src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=2164312714-svg&theme=tokyonight&utcOffset=8" alt="Productive time" />
</p>

<p align="center">
<img width="800" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=2164312714-svg&theme=tokyonight" alt="GitHub profile details" />
</p>

<p align="center">
<img width="350" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=2164312714-svg&theme=tokyonight" alt="Top languages by repository" />
</p>
```

- [ ] **Step 2: Replace the two failed featured-project cards**

Keep the existing project targets and replace only their broken generated images
with linked badges whose endpoints were verified as `200 image/svg+xml`:

```html
<p align="center">
<a href="https://github.com/2164312714-svg/astrbot_plugin_scdnimg_bed">
  <img src="https://img.shields.io/badge/AstrBot-SCDN%20Image%20Bed-FF6FB5?style=for-the-badge&logo=python&logoColor=white" alt="AstrBot SCDN Image Bed" />
</a>
<a href="https://github.com/2164312714-svg/astrbot_plugin_newapi_report">
  <img src="https://img.shields.io/badge/AstrBot-New--API%20Report-FF6FB5?style=for-the-badge&logo=python&logoColor=white" alt="AstrBot New-API Report" />
</a>
</p>

<p align="center">
<img src="https://img.shields.io/github/stars/2164312714-svg/astrbot_plugin_scdnimg_bed?style=for-the-badge&color=FF6FB5" alt="SCDN Image Bed stars" />
<img src="https://img.shields.io/github/stars/2164312714-svg/astrbot_plugin_newapi_report?style=for-the-badge&color=FF6FB5" alt="New-API Report stars" />
</p>
```

- [ ] **Step 3: Run the complete check and verify GREEN**

Run:

```powershell
pwsh -NoProfile -File scripts/check-readme-assets.ps1
```

Expected: exit code `0` and `README asset check passed: 12 local icons and ... remote images.`

- [ ] **Step 4: Commit the healthy profile cards**

```powershell
git add -- README.md
git commit -m "fix(profile): replace unavailable stats cards"
```

### Task 5: Render and inspect the final README

**Files:**
- Verify: `README.md`
- Verify: `assets/icons/*.svg`

- [ ] **Step 1: Render the Markdown in a GitHub-compatible browser preview**

Open the repository README through a GitHub-compatible Markdown preview at desktop width `1280` and mobile width `390`. Wait for all remote images to finish loading.

Expected: all five technology rows show 48-pixel icons; rows wrap without horizontal clipping; no broken-image placeholders appear in Tech Stack, GitHub Stats, or Featured Projects.

- [ ] **Step 2: Inspect browser network and image state**

Evaluate every rendered `img` element and assert `naturalWidth > 0` and `naturalHeight > 0`.

Expected: zero failed assertions and zero image requests with HTTP status `400` or greater.

- [ ] **Step 3: Run repository integrity checks**

Run:

```powershell
pwsh -NoProfile -File scripts/check-readme-assets.ps1
git diff --check HEAD~4..HEAD
git status --short
```

Expected: asset check passes, `git diff --check` has no output, and the working tree is clean.

- [ ] **Step 4: Record final verification**

No additional code change is required when all checks pass. Report the HTTP failures observed before the fix (`503` from `github-readme-stats` and `402` from the activity graph), the replacement services, the local icon count, and the preview result.
