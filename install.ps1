$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Get-Command python -ErrorAction SilentlyContinue)) { throw "Install Python 3 from a trusted source first." }
python scripts/studio.py validate
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python scripts/studio.py doctor
exit $LASTEXITCODE
