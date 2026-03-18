param(
    [switch]$Coverage,
    [switch]$Verbose,
    [switch]$Integration,
    [switch]$Performance,
    [string]$Pattern = "test_*.py",
    [int]$MinCoverage = 80
)

$ErrorActionPreference = "Stop"
$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptRoot

# 设置 UTF-8 编码
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"

# 创建测试报告目录
$reportDir = Join-Path $repoRoot "test-reports"
if (-not (Test-Path $reportDir)) {
    New-Item -ItemType Directory -Path $reportDir -Force | Out-Null
}

$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$coverageFile = Join-Path $reportDir "coverage_$timestamp.xml"
$coverageHtml = Join-Path $reportDir "coverage_$timestamp"
$reportFile = Join-Path $reportDir "test_report_$timestamp.html"

# 颜色输出函数
function Write-ColorOutput($ForegroundColor) {
    $fc = $host.ui.RawUI.ForegroundColor
    $host.ui.RawUI.ForegroundColor = $ForegroundColor
    if ($args) {
        Write-Output $args
    }
    $host.ui.RawUI.ForegroundColor = $fc
}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Enhanced Test Runner" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Repository: $repoRoot" -ForegroundColor Gray
Write-Host "Timestamp: $timestamp" -ForegroundColor Gray
Write-Host ""

# 构建测试命令
$testArgs = @(
    "discover"
    "-s", (Join-Path $repoRoot "tests")
    "-p", $Pattern
    "-v"
)

# 添加覆盖率参数
if ($Coverage) {
    Write-Host "Coverage analysis enabled" -ForegroundColor Yellow
    $testArgs += "--cov=tools"
    $testArgs += "--cov-report=xml:$coverageFile"
    $testArgs += "--cov-report=html:$coverageHtml"
    $testArgs += "--cov-report=term-missing"
}

# 集成测试
if ($Integration) {
    Write-Host "Integration tests enabled" -ForegroundColor Yellow
    $integrationDir = Join-Path $repoRoot "tests/integration"
    if (Test-Path $integrationDir) {
        $testArgs[2] = $integrationDir
    } else {
        Write-Warning "Integration tests directory not found: $integrationDir"
    }
}

# 性能测试
if ($Performance) {
    Write-Host "Performance tests enabled" -ForegroundColor Yellow
    $performanceDir = Join-Path $repoRoot "tests/performance"
    if (Test-Path $performanceDir) {
        $testArgs[2] = $performanceDir
    } else {
        Write-Warning "Performance tests directory not found: $performanceDir"
    }
}

# 设置详细输出
if ($Verbose) {
    $testArgs += "--log-cli-level=DEBUG"
}

Write-Host ""
Write-Host "Running tests..." -ForegroundColor Green
Write-Host "Command: python -m unittest $($testArgs -join ' ')" -ForegroundColor Gray
Write-Host ""

$stopwatch = [Diagnostics.Stopwatch]::StartNew()
$exitCode = 0

try {
    # 执行测试
    python -m unittest $testArgs 2>&1 | Tee-Object -Variable testOutput
    $exitCode = $LASTEXITCODE
} catch {
    Write-ColorOutput Red "Error running tests: $_"
    $exitCode = 1
}

$stopwatch.Stop()
$duration = $stopwatch.Elapsed.TotalSeconds

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Test Results Summary" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Duration: $duration seconds" -ForegroundColor Gray

# 分析测试结果
$testOutputString = $testOutput -join "`n"
$testCount = [regex]::Matches($testOutputString, "Ran \d+ test").Value -replace "[^\d]", ""
$failures = [regex]::Matches($testOutputString, "FAILED|ERROR").Count
$successes = 0
if ($testCount) {
    $successes = [int]$testCount - $failures
}

if ($exitCode -eq 0) {
    Write-Host "Status: SUCCESS" -ForegroundColor Green
    Write-Host "Tests Passed: $successes/$testCount" -ForegroundColor Green
} else {
    Write-Host "Status: FAILED" -ForegroundColor Red
    Write-Host "Tests Failed: $failures/$testCount" -ForegroundColor Red
}

# 覆盖率分析
if ($Coverage -and $exitCode -eq 0) {
    Write-Host ""
    Write-Host "Coverage Analysis:" -ForegroundColor Yellow
    
    if (Test-Path $coverageFile) {
        # 解析覆盖率 XML
        [xml]$coverageXml = Get-Content $coverageFile
        $lineRate = [double]$coverageXml.coverage.'@line-rate'
        $coveragePercent = [math]::Round($lineRate * 100, 2)
        
        Write-Host "Code Coverage: $coveragePercent%" -ForegroundColor $(if ($coveragePercent -ge $MinCoverage) { "Green" } else { "Yellow" })
        
        if ($coveragePercent -lt $MinCoverage) {
            Write-Warning "Coverage below threshold ($MinCoverage%)"
        }
        
        Write-Host "HTML Report: $coverageHtml" -ForegroundColor Gray
        Write-Host "XML Report: $coverageFile" -ForegroundColor Gray
    } else {
        Write-Warning "Coverage file not found"
    }
}

# 生成 HTML 报告
$htmlReport = @"
<!DOCTYPE html>
<html>
<head>
    <title>Test Report - $timestamp</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .header { background: #f0f0f0; padding: 20px; border-radius: 5px; }
        .summary { margin: 20px 0; padding: 15px; background: #f9f9f9; border-left: 4px solid #333; }
        .success { border-left-color: #4CAF50; }
        .failed { border-left-color: #f44336; }
        .output { background: #1e1e1e; color: #d4d4d4; padding: 15px; border-radius: 5px; overflow-x: auto; }
        .output pre { margin: 0; white-space: pre-wrap; word-wrap: break-word; }
    </style>
</head>
<body>
    <div class="header">
        <h1>🧪 Test Report</h1>
        <p><strong>Timestamp:</strong> $timestamp</p>
        <p><strong>Duration:</strong> $duration seconds</p>
    </div>
    
    <div class="summary $($if ($exitCode -eq 0) { 'success' } else { 'failed' })">
        <h2>Status: $($if ($exitCode -eq 0) { '✅ SUCCESS' } else { '❌ FAILED' })</h2>
        <p><strong>Tests Run:</strong> $testCount</p>
        <p><strong>Passed:</strong> $successes</p>
        <p><strong>Failed:</strong> $failures</p>
    </div>
    
    <h2>Test Output</h2>
    <div class="output">
        <pre>$($testOutputString -replace '<', '&lt;' -replace '>', '&gt;')</pre>
    </div>
</body>
</html>
"@

$htmlReport | Out-File -FilePath $reportFile -Encoding UTF8
Write-Host "HTML Report: $reportFile" -ForegroundColor Gray

# 退出码
if ($exitCode -eq 0) {
    Write-Host ""
    Write-Host "✅ All tests passed!" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "❌ Some tests failed!" -ForegroundColor Red
}

Write-Host ""
exit $exitCode
