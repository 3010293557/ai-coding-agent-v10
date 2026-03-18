param(
    [Parameter(Mandatory = $true)]
    [string]$MemoryName,
    [Parameter(Mandatory = $true)]
    [string]$Keyword
)

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

Push-Location $repoRoot
try {
    & python .\tools\memory_store.py search $MemoryName $Keyword
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
