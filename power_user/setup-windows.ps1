param(
  [string]$PackRoot = (Get-Location).Path
)

$ErrorActionPreference = "Stop"

Write-Host "PackRoot: $PackRoot"

$cursorDir = Join-Path $PackRoot ".cursor"
$workflowDir = Join-Path $PackRoot "workflow"

if (!(Test-Path $cursorDir)) { New-Item -ItemType Directory -Path $cursorDir | Out-Null }
if (!(Test-Path $workflowDir)) { throw "Missing workflow/ under pack root." }

function New-Junction($LinkPath, $TargetPath) {
  if (Test-Path $LinkPath) {
    throw "Path already exists: $LinkPath`nRemove it manually if you want to rewire."
  }
  cmd /c "mklink /J `"$LinkPath`" `"$TargetPath`"" | Out-Null
  Write-Host "JUNCTION: $LinkPath -> $TargetPath"
}

New-Junction (Join-Path $cursorDir "rules") (Join-Path $workflowDir "rules")
New-Junction (Join-Path $cursorDir "skills") (Join-Path $workflowDir "skills")
New-Junction (Join-Path $cursorDir "commands") (Join-Path $workflowDir "commands")

Write-Host "Done. Restart Cursor for indexing."

