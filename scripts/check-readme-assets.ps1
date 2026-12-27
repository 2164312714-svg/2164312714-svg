$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$readme = Get-Content -LiteralPath (Join-Path $root 'README.md') -Raw -Encoding UTF8
$assets = Join-Path $root 'assets'
$known = @(Get-ChildItem -LiteralPath $assets -Recurse -File | Where-Object {
    $_.Extension -in '.svg', '.gif'
} | ForEach-Object { $_.FullName.Substring($root.Length + 1).Replace('\', '/') })
$used = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$problems = [System.Collections.Generic.List[string]]::new()

# Include alternate <picture> sources as well as ordinary images.
$html = [regex]::Replace($readme, '!\[([^\]]*)\]\(([^)]+)\)', '<img alt="$1" src="$2">')
foreach ($tag in [regex]::Matches($html, '(?is)<(?:img|source)\b[^>]+>')) {
    if ($tag.Value -match '(?i)^<img\b' -and $tag.Value -notmatch '\balt="[^"\s][^"]*"') {
        $problems.Add("Missing image description in $tag")
    }
    if ($tag.Value -notmatch '\bsrc(?:set)?="([^"]+)"') {
        $problems.Add("Missing source in $tag")
        continue
    }
    $path = $Matches[1]
    if ($path -cnotin $known) {
        $problems.Add("Image must be a local asset with matching case: $path")
        continue
    }
    if (-not $used.Add($path)) { continue }
    $file = Join-Path $root $path
    if ($path.EndsWith('.gif')) {
        $signature = [Text.Encoding]::ASCII.GetString([IO.File]::ReadAllBytes($file), 0, 6)
        if ($signature -notin 'GIF87a','GIF89a') { $problems.Add("Invalid GIF: $path") }
        continue
    }
    try {
        $raw = Get-Content -Raw -LiteralPath $file -Encoding UTF8
        [xml]$doc = $raw
        if ($doc.DocumentElement.LocalName -ne 'svg' -or !$doc.DocumentElement.GetAttribute('viewBox')) {
            $problems.Add("Invalid SVG root or viewBox: $path")
        }
        if ($raw -match '<script\b|<foreignObject\b|@import|\bhref\s*=\s*["''](?!#)|url\(\s*(?!#)') {
            $problems.Add("SVG must be self-contained: $path")
        }
    } catch { $problems.Add("Invalid SVG $path ($($_.Exception.Message))") }
}
foreach ($item in $known) {
    # Old direct logo URLs remain available alongside their labeled versions.
    if ($item -like 'assets/icons/*.svg' -and $used.Contains($item.Replace('.svg', '-tile.svg'))) { continue }
    if (!$used.Contains($item)) { $problems.Add("Unreferenced asset: $item") }
}
foreach ($nav in [regex]::Matches($readme, '\]\(#([^)]+)\)')) {
    $target = $nav.Groups[1].Value
    # GitHub namespaces custom IDs on the profile page.
    if ($target -notmatch '^user-content-(.+)$' -or !$readme.Contains('id="' + $Matches[1] + '"')) {
        $problems.Add("Unknown profile anchor: $target")
    }
}
if ($used.Count -eq 0) { $problems.Add('No profile images were found.') }
if ($problems.Count) { throw ($problems -join [Environment]::NewLine) }
Write-Host "README asset check passed: $($used.Count) distinct local images."
