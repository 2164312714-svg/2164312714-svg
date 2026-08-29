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
    'grafana.svg',
    'stats-wave.svg'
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
