param(
    [string]$Source = ".",
    [string]$Output = ".ai/index.json"
)

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

Push-Location $repoRoot
try {
    & python .\tools\vector_index.py --source $Source --output $Output
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
