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
