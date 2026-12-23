# win32_run.ps1 (haiku, 23 December 2026; the design is DESIGN.md beside it): runs one .exe of the win32 driver once, in its own folder as
# the current directory, with a limit of one minute, and appends one line to the results file. The exit code is read inside the job
# ($LASTEXITCODE): reading it from the Process object gave an empty value in the trial.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File win32_run.ps1 -Dir <folder of the .exe> -Name <case> -Expect <number or abort> -Out <results file>
param([string]$Dir, [string]$Name, [string]$Expect, [string]$Out)

$exe = Join-Path $Dir ($Name + '.exe')
if (-not (Test-Path -LiteralPath $exe)) {
    Add-Content -LiteralPath $Out -Value ($Name + ' MISSING-EXE')
    return
}
if (-not (Test-Path -LiteralPath (Join-Path $Dir ($Name + '.lmx')))) {
    Add-Content -LiteralPath $Out -Value ($Name + ' MISSING-TEXT')
    return
}
$job = Start-Job -ScriptBlock {
    param($e, $d, $n)
    Set-Location -LiteralPath $d
    $env:LMX_KERNEL_TEST_ROOT = $d
    & $e > (Join-Path $d ($n + '.out')) 2> (Join-Path $d ($n + '.err'))
    $LASTEXITCODE
} -ArgumentList $exe, $Dir, $Name
$t0 = Get-Date
$fin = Wait-Job -Job $job -Timeout 60
$secs = [math]::Round(((Get-Date) - $t0).TotalSeconds, 2)
if ($fin) {
    $code = Receive-Job -Job $job
    if ($Expect -eq 'abort') { $status = 'ABORT-CODE-' + $code } elseif ([string]$code -eq $Expect) { $status = 'PASS' } else { $status = 'FAIL' }
    $line = "$Name $status exit $code expected $Expect ${secs}s"
} else {
    Stop-Job -Job $job
    $line = "$Name TIMEOUT 60s"
}
Remove-Job -Job $job -Force
Add-Content -LiteralPath $Out -Value $line
