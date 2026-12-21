param([Parameter(Mandatory=$true)][string]$SkillsDirectory)
$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot 'nexorix-agent-skill'
$target = Join-Path $SkillsDirectory 'nexorix-agent-skill'
if (Test-Path -LiteralPath $target) { throw "Skill already exists; back it up before updating." }
New-Item -ItemType Directory -Force -Path $SkillsDirectory | Out-Null
Copy-Item -LiteralPath $source -Destination $target -Recurse
if (!(Test-Path -LiteralPath (Join-Path $target 'SKILL.md'))) { throw 'Installation verification failed' }
Write-Host "Skill installed at $target. Restart the agent and verify discovery."
