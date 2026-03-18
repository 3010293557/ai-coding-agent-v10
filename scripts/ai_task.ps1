Write-Host "Step 1: Analyze"
codex exec "Analyze the task and plan changes"

Write-Host "Step 2: Implement"
codex exec "Implement minimal code changes"

Write-Host "Step 3: Run tests"
powershell -File scripts/run_tests.ps1

if ($LASTEXITCODE -ne 0) {
    Write-Host "Step 4: Fix errors"
    codex exec "Fix test errors"
}