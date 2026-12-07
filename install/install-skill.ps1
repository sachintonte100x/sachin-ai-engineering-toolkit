# Copy one or more st- skills (or all) into your personal Claude Code skills folder (Windows PowerShell).
#   .\install\install-skill.ps1 st-technical-seo-audit st-aeo-geo
#   .\install\install-skill.ps1 -All
#   .\install\install-skill.ps1 -Project st-wordpress-engineering   # into .\.claude\skills of the current folder
param(
    [switch]$All,
    [switch]$Project,
    [Parameter(ValueFromRemainingArguments = $true)][string[]]$Skills
)
$ErrorActionPreference = 'Stop'
$RepoDir = Split-Path -Parent $PSScriptRoot
$Src = Join-Path $RepoDir 'plugins\st-ai-toolkit\skills'
$Dest = if ($Project) { Join-Path (Get-Location) '.claude\skills' } else { Join-Path $HOME '.claude\skills' }

if ($All) { $Skills = Get-ChildItem -Directory $Src | ForEach-Object { $_.Name } }
if (-not $Skills -or $Skills.Count -eq 0) {
    Write-Host "Usage: install-skill.ps1 [-Project] <skill-name>... | -All"
    Write-Host "Available skills:"
    Get-ChildItem -Directory $Src | ForEach-Object { Write-Host "  $($_.Name)" }
    exit 1
}

New-Item -ItemType Directory -Force -Path $Dest | Out-Null
foreach ($name in $Skills) {
    $from = Join-Path $Src $name
    if (-not (Test-Path (Join-Path $from 'SKILL.md'))) { throw "Skill not found: $name" }
    $to = Join-Path $Dest $name
    if (Test-Path $to) {
        $bak = "$to.bak"
        if (Test-Path $bak) { Remove-Item -Recurse -Force $bak }
        Move-Item $to $bak
        Write-Host "Updating $to (previous copy saved as $name.bak)"
    }
    Copy-Item -Recurse $from $to
    Write-Host "Installed $name -> $to"
}
Write-Host "Done. Restart Claude Code (or run /skills) to see the skills."
