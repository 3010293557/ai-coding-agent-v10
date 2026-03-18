param(
    [string]$TestCommand = "python -m unittest discover -s tests -p test_*.py -v"
)

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

Push-Location $repoRoot
try {
    Write-Host "Running tests: $TestCommand"
    & powershell.exe -NoProfile -ExecutionPolicy Bypass -Command $TestCommand
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
