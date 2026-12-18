<#
.SYNOPSIS
PowerShell runner for standalone skill repository web-core-web-vitals-optimizer.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/web-core-web-vitals-optimizer'
)

$ErrorActionPreference = 'Stop'
$SkillId = '006'
$SkillSlug = 'web-core-web-vitals-optimizer'
$RepoUrl = 'https://github.com/vbc-official/web-core-web-vitals-optimizer.git'

$RequiredInputs = @(
    @{ Field = 'Target URLs & Device Profile'; Detail = 'Key page templates (home, PDP, dashboard) and mobile vs. desktop field metrics.' },
    @{ Field = 'Current Vitals Baseline'; Detail = 'Existing LCP, INP, CLS, and TTFB values from CrUX, PageSpeed Insights, or RUM.' },
    @{ Field = 'Framework & Asset Pipeline'; Detail = 'Image component/CDN capabilities (AVIF/WebP, `srcset`), font setup, and third-party scripts.' },
    @{ Field = 'Interactive Hotspots'; Detail = 'Specific user interactions (filters, menus, inputs) exhibiting noticeable input delay or frame drops.' }
)
$Checklist = @(
    'Before/after breakdown of LCP sub-parts, INP long tasks, and CLS shift sources.',
    'Optimized LCP image markup (`fetchpriority=''high''`, responsive `srcset`, eager loading).',
    'Dimension-locked media/skeleton containers and font metric overrides.',
    'Yielded/deferred heavy event handlers and verified Lighthouse/DevTools trace improvements.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Core Web Vitals Optimization for LCP, INP, and CLS'
            Category = 'Frontend & Web Engineering'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
