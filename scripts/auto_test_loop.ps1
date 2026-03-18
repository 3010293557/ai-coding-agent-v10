for ($i=0; $i -lt 3; $i++) {

    Write-Host "Running tests..."
    powershell -File scripts/run_tests.ps1

    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Tests passed"
        exit 0
    }

    Write-Host "❌ Fixing..."
    codex exec "Fix test failures"
}

Write-Host "❌ Failed after 3 attempts"
exit 1