param(
    [switch]$LaunchCodex
)

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

$directories = @(
    (Join-Path $repoRoot ".ai"),
    (Join-Path $repoRoot ".codex"),
    (Join-Path $repoRoot ".codex\tasks"),
    (Join-Path $repoRoot "memory")
)

foreach ($directory in $directories) {
    if (-not (Test-Path -LiteralPath $directory)) {
        New-Item -ItemType Directory -Path $directory | Out-Null
    }
}

$checks = @(
    @{ Name = "python"; Required = $true; Hint = "Install Python 3.10+" },
    @{ Name = "git"; Required = $true; Hint = "Install Git and run git init" },
    @{ Name = "npm"; Required = $true; Hint = "Used to install Codex CLI" },
    @{ Name = "uvx"; Required = $true; Hint = "Used to start Serena MCP" },
    @{ Name = "codex"; Required = $true; Hint = "npm install -g @openai/codex" },
    @{ Name = "rg"; Required = $true; Hint = "Install ripgrep" }
)

$statusRows = foreach ($item in $checks) {
    $command = Get-Command $item.Name -ErrorAction SilentlyContinue
    [PSCustomObject]@{
        Tool = $item.Name
        Required = if ($item.Required) { "yes" } else { "no" }
        Status = if ($command) { "OK" } else { "missing" }
        Hint = if ($command) { $command.Source } else { $item.Hint }
    }
}

Write-Host "Project root: $repoRoot"
$statusRows | Format-Table -AutoSize

$repoState = (& git rev-parse --is-inside-work-tree 2>$null)
if ($repoState -ne "true") {
    Write-Warning "Current directory is not a git repository yet. Run git init before codex exec / commit / pr workflows."
}

$configPath = Join-Path $repoRoot ".codex\config.toml"
$exampleConfigPath = Join-Path $repoRoot ".codex\config.toml.example"
if (-not (Test-Path -LiteralPath $configPath) -and (Test-Path -LiteralPath $exampleConfigPath)) {
    Write-Warning "Missing .codex/config.toml. Copy .codex/config.toml.example first."
}

if ($LaunchCodex) {
    $codex = Get-Command codex -ErrorAction SilentlyContinue
    if (-not $codex) {
        Write-Error "codex command not found. Install Codex CLI first."
        exit 1
    }

    Push-Location $repoRoot
    try {
        & codex
    }
    finally {
        Pop-Location
    }
}
