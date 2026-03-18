param(
    [switch]$SkipCore,
    [switch]$SkipVector,
    [switch]$SkipTesting,
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

function Write-ColorOutput {
    param(
        [string]$Message,
        [string]$Color = "White"
    )
    Write-Host $Message -ForegroundColor $Color
}

Write-ColorOutput "========================================" "Cyan"
Write-ColorOutput "  Enhanced Dependencies Installer" "Cyan"
Write-ColorOutput "========================================" "Cyan"
Write-Host ""

# Check Python
Write-ColorOutput "Checking Python installation..." "Yellow"
try {
    $pythonVersion = python --version 2>&1
    Write-ColorOutput "✓ Python found: $pythonVersion" "Green"
} catch {
    Write-ColorOutput "✗ Python not found. Please install Python 3.10+" "Red"
    exit 1
}

# Check pip
Write-ColorOutput "Checking pip..." "Yellow"
try {
    $pipVersion = pip --version 2>&1
    Write-ColorOutput "✓ pip found: $pipVersion" "Green"
} catch {
    Write-ColorOutput "✗ pip not found" "Red"
    exit 1
}

Write-Host ""

# Install core dependencies
if (-not $SkipCore) {
    Write-ColorOutput "Installing core dependencies..." "Yellow"
    $coreRequirements = Join-Path $repoRoot "requirements.txt"
    
    if (Test-Path $coreRequirements) {
        pip install -r $coreRequirements
        Write-ColorOutput "✓ Core dependencies installed" "Green"
    } else {
        Write-ColorOutput "⚠ Core requirements file not found: $coreRequirements" "Yellow"
    }
    Write-Host ""
}

# Install vector database
if (-not $SkipVector) {
    Write-ColorOutput "Installing vector database (ChromaDB)..." "Yellow"
    try {
        pip install chromadb>=0.4.0
        Write-ColorOutput "✓ ChromaDB installed" "Green"
    } catch {
        Write-ColorOutput "✗ Failed to install ChromaDB" "Red"
        Write-ColorOutput "  Try: pip install chromadb --no-cache-dir" "Yellow"
    }
    Write-Host ""
    
    Write-ColorOutput "Installing embedding models (sentence-transformers)..." "Yellow"
    try {
        pip install sentence-transformers>=2.2.0
        Write-ColorOutput "✓ sentence-transformers installed" "Green"
    } catch {
        Write-ColorOutput "✗ Failed to install sentence-transformers" "Red"
        Write-ColorOutput "  Try: pip install sentence-transformers --no-cache-dir" "Yellow"
    }
    Write-Host ""
}

# Install testing framework
if (-not $SkipTesting) {
    Write-ColorOutput "Installing testing framework..." "Yellow"
    try {
        pip install pytest>=7.4.0
        pip install pytest-cov>=4.1.0
        pip install pytest-html>=3.2.0
        pip install pytest-xdist>=3.3.0
        pip install pytest-benchmark>=4.0.0
        Write-ColorOutput "✓ Testing framework installed" "Green"
    } catch {
        Write-ColorOutput "✗ Failed to install testing framework" "Red"
    }
    Write-Host ""
}

# Install code quality tools
Write-ColorOutput "Installing code quality tools..." "Yellow"
try {
    pip install black>=23.0.0
    pip install flake8>=6.0.0
    pip install mypy>=1.4.0
    Write-ColorOutput "✓ Code quality tools installed" "Green"
} catch {
    Write-ColorOutput "⚠ Failed to install some code quality tools" "Yellow"
}
Write-Host ""

# Install performance tools
Write-ColorOutput "Installing performance tools..." "Yellow"
try {
    pip install psutil>=5.9.0
    pip install memory-profiler>=0.61.0
    Write-ColorOutput "✓ Performance tools installed" "Green"
} catch {
    Write-ColorOutput "⚠ Failed to install some performance tools" "Yellow"
}
Write-Host ""

# Install utilities
Write-ColorOutput "Installing utilities..." "Yellow"
try {
    pip install tqdm>=4.65.0
    pip install rich>=13.0.0
    pip install tabulate>=0.9.0
    pip install python-dotenv>=1.0.0
    Write-ColorOutput "✓ Utilities installed" "Green"
} catch {
    Write-ColorOutput "⚠ Failed to install some utilities" "Yellow"
}
Write-Host ""

# Create necessary directories
Write-ColorOutput "Creating directories..." "Yellow"
$directories = @(
    ".memory",
    ".memory/vector_db",
    ".memory/backups",
    "test-reports"
)

foreach ($dir in $directories) {
    $fullPath = Join-Path $repoRoot $dir
    if (-not (Test-Path $fullPath)) {
        New-Item -ItemType Directory -Path $fullPath -Force | Out-Null
        Write-ColorOutput "✓ Created: $dir" "Green"
    }
}
Write-Host ""

# Verify installations
Write-ColorOutput "Verifying installations..." "Yellow"
$packages = @(
    "chromadb",
    "sentence_transformers",
    "pytest",
    "black",
    "flake8",
    "mypy",
    "psutil",
    "tqdm",
    "rich"
)

$installed = 0
$missing = 0

foreach ($package in $packages) {
    try {
        pip show $package | Out-Null
        $installed++
        Write-ColorOutput "✓ $package" "Green"
    } catch {
        $missing++
        Write-ColorOutput "✗ $package (not found)" "Red"
    }
}

Write-Host ""
Write-ColorOutput "========================================" "Cyan"
Write-ColorOutput "  Installation Summary" "Cyan"
Write-ColorOutput "========================================" "Cyan"
Write-ColorOutput "Installed: $installed packages" "Green"
Write-ColorOutput "Missing: $missing packages" "Red"
Write-Host ""

if ($missing -eq 0) {
    Write-ColorOutput "✅ All dependencies installed successfully!" "Green"
    Write-Host ""
    Write-ColorOutput "Next steps:" "Yellow"
    Write-ColorOutput "1. Configure MCP servers: .codex/config.toml.enhanced" "White"
    Write-ColorOutput "2. Run tests: .\scripts\run_tests_enhanced.ps1 -Coverage" "White"
    Write-ColorOutput "3. Start using enhanced memory: tools/enhanced_memory_store.py" "White"
} else {
    Write-ColorOutput "⚠ Some dependencies are missing" "Yellow"
    Write-ColorOutput "Try installing manually with pip install <package>" "White"
    exit 1
}

Write-Host ""
