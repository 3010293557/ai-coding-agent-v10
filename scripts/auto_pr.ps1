param(
    [string]$Base = "main",
    [string]$Title = "AI Update",
    [string]$Body = "Automated PR created by ai-coding-agent.",
    [string]$BranchPrefix = "ai"
)

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

Push-Location $repoRoot
try {
    $isGitRepo = (& git rev-parse --is-inside-work-tree 2>$null) -eq "true"
    if (-not $isGitRepo) {
        Write-Error "Current directory is not a git repository."
        exit 1
    }

    $gh = Get-Command gh -ErrorAction SilentlyContinue
    if (-not $gh) {
        Write-Error "GitHub CLI not found. Install gh first."
        exit 1
    }

    $branch = "$BranchPrefix/$(Get-Date -Format 'yyyyMMdd-HHmmss')"
    & git checkout -b $branch
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }

    & git push -u origin $branch
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }

    & gh pr create --base $Base --title $Title --body $Body
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
