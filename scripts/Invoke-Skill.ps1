<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-agency-consulting-profitability.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-agency-consulting-profitability'
)

$ErrorActionPreference = 'Stop'
$SkillId = '388'
$SkillSlug = 'str-agency-consulting-profitability'
$RepoUrl = 'https://github.com/vbc-official/str-agency-consulting-profitability.git'

$RequiredInputs = @(
    @{ Field = 'Staff Cost & Capacity'; Detail = 'Loaded hourly/monthly cost of delivery staff (salary + benefits) and available work hours.' },
    @{ Field = 'Time Logs by Client'; Detail = 'Weekly hours logged per client/project, separated into billable delivery vs internal admin.' },
    @{ Field = 'Client Revenue & Pass-Throughs'; Detail = 'Monthly retainer or project fees excluding pass-through ad spend or third-party media.' },
    @{ Field = 'Contractor & Tool Costs'; Detail = 'Direct freelance labor and client-specific software licenses.' }
)
$Checklist = @(
    'Role-level loaded hourly cost and utilization dashboard',
    'Client-by-client Gross Margin % and Effective Hourly Rate (EHR) ranking',
    'Scope-creep root cause and repricing action plan',
    'Capacity-based hiring trigger model'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Agency Utilization, Retainer Margin, and Project Profitability Tracking'
            Category = 'Startup, SaaS & Business Finance'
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
