param(
    [string]$Scope = "agent",
    [switch]$Execute
)

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

Push-Location $repoRoot
try {
    $isGitRepo = (& git rev-parse --is-inside-work-tree 2>$null) -eq "true"
    if (-not $isGitRepo) {
        Write-Error "Current directory is not a git repository. Run git init first."
        exit 1
    }

    $status = & git status --porcelain
    if (-not $status) {
        Write-Host "No changes to commit."
        exit 0
    }

    $message = (& python (Join-Path $repoRoot "tools\git_analyzer.py") suggest --scope $Scope).Trim()
    Write-Host "Suggested commit message: $message"

    if (-not $Execute) {
        Write-Host "Run .\scripts\auto_commit.ps1 -Execute to create the commit."
        exit 0
    }

    & git add -A
    & git commit -m $message
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
