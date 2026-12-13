<#
.SYNOPSIS
    One-command Windows installer for Reel Producer Kit.
    Installs skills into Antigravity, Claude Code, or current project directory,
    installs Pillow if missing, and runs preflight_check.py.
#>
param(
    [ValidateSet("antigravity-plugin", "antigravity-skills", "claude-global", "project")]
    [string]$Target = "antigravity-plugin",
    [switch]$SkipPip
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

switch ($Target) {
    "antigravity-plugin" {
        $Dest = Join-Path $env:USERPROFILE ".gemini\config\plugins\reel-producer-kit"
        New-Item -ItemType Directory -Force -Path $Dest | Out-Null
        robocopy "$RepoRoot" "$Dest" /E /XD ".git" "dist" "__pycache__" /XF "*.pyc" | Out-Null
        Write-Host "[+] Installed Antigravity Plugin -> $Dest"
    }
    "antigravity-skills" {
        $Dest = Join-Path $env:USERPROFILE ".gemini\config\skills"
        New-Item -ItemType Directory -Force -Path $Dest | Out-Null
        Copy-Item -Recurse -Force "$RepoRoot\skills\reel-producer" "$Dest\reel-producer"
        Copy-Item -Recurse -Force "$RepoRoot\skills\ig-bilingual-seo" "$Dest\ig-bilingual-seo"
        Copy-Item -Recurse -Force "$RepoRoot\skills\ig-carousel-producer" "$Dest\ig-carousel-producer"
        Write-Host "[+] Installed loose skills -> $Dest"
    }
    "claude-global" {
        $Dest = Join-Path $env:USERPROFILE ".claude\skills"
        New-Item -ItemType Directory -Force -Path $Dest | Out-Null
        Copy-Item -Recurse -Force "$RepoRoot\skills\reel-producer" "$Dest\reel-producer"
        Copy-Item -Recurse -Force "$RepoRoot\skills\ig-bilingual-seo" "$Dest\ig-bilingual-seo"
        Copy-Item -Recurse -Force "$RepoRoot\skills\ig-carousel-producer" "$Dest\ig-carousel-producer"
        Write-Host "[+] Installed Claude Code global skills -> $Dest"
    }
    "project" {
        $Dest = Join-Path (Get-Location) ".claude\skills"
        New-Item -ItemType Directory -Force -Path $Dest | Out-Null
        Copy-Item -Recurse -Force "$RepoRoot\skills\reel-producer" "$Dest\reel-producer"
        Copy-Item -Recurse -Force "$RepoRoot\skills\ig-bilingual-seo" "$Dest\ig-bilingual-seo"
        Copy-Item -Recurse -Force "$RepoRoot\skills\ig-carousel-producer" "$Dest\ig-carousel-producer"
        Write-Host "[+] Installed project-local skills -> $Dest"
    }
}

if (-not $SkipPip) {
    Write-Host "[*] Checking Python requirements..."
    python -m pip install -q -r "$RepoRoot\requirements.txt"
}

Write-Host "`n[*] Running environment preflight check..."
python "$RepoRoot\skills\reel-producer\scripts\preflight_check.py"
