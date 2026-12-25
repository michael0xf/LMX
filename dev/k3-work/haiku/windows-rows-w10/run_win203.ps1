# run_win203.ps1 (haiku, 24 December 2026): runs the win32 products of the Windows rows of kernel 203 on this machine, one at a time.
# Usage (PowerShell, from the checkout root, under the machine lock):
#   powershell -NoProfile -ExecutionPolicy Bypass -File dev\k3-work\haiku\windows-rows-w10\run_win203.ps1 -List LIST.tsv -ExeDir EXEDIR -CaseDir CASEDIR -Out RESULT.tsv
# LIST.tsv: one line per case: name<TAB>expected exit (a plain number). The environment is the one the acceptance script gives a
# run (tools/lmx_dev/acceptance_by_tool_wsl.sh): the working folder is the checkout, LMX_KERNEL_TEST_ROOT is the checkout, LMX_KERNEL_TEST_MODULES
# the kernel and the tests of the checkout (relative, joined by semicolons), LMX_KERNEL_TEST_CASE the case, LMX_KERNEL_TEST_OUT a folder of the
# case, and the run is stopped after 120 s (the acceptance's own limit). A verdict is PASS (exit = expected), FAIL exit N, expected M, or TIMEOUT.
param(
    [Parameter(Mandatory = $true)][string]$List,
    [Parameter(Mandatory = $true)][string]$ExeDir,
    [Parameter(Mandatory = $true)][string]$CaseDir,
    [Parameter(Mandatory = $true)][string]$Out
)
$ErrorActionPreference = 'Stop'
$checkout = (Get-Location).Path
$kernelFiles = Get-ChildItem -Path (Join-Path $checkout 'lmx-dev\kernel-3\kernel') -Filter '*.lm2' | Sort-Object Name
$testFiles = Get-ChildItem -Path (Join-Path $checkout 'lmx-dev\kernel-3\tests') -Filter '*.lm2' | Sort-Object Name
$modules = @()
foreach ($f in $kernelFiles) { $modules += ('lmx-dev/kernel-3/kernel/' + $f.Name) }
foreach ($f in $testFiles) { $modules += ('lmx-dev/kernel-3/tests/' + $f.Name) }
$modulesText = ($modules -join ';')
# Windows limits an environment variable's value to 32767 characters; the list of all 827 modules is 36022. Only the two tests that read
# the list (kernel_lines_check.lm2 and pair.lm2) use it; none of the rows of this run is one of them, so the variable is left unset for
# the others, and the results say so. A row of those two files would stop here (NO-MODULES), never run with a shorter list.
$modulesSet = ($modulesText.Length -le 32000)
if (-not $modulesSet) { Write-Output ("modules list " + $modulesText.Length + " characters: not set on Windows (limit 32767)") }
Remove-Item Env:LMX_KERNEL_TEST_MODULES -ErrorAction SilentlyContinue
$results = New-Object System.Collections.Generic.List[string]
$results.Add("name`tverdict`texit`texpected`tseconds")
$lines = Get-Content -LiteralPath $List -Encoding UTF8
foreach ($line in $lines) {
    if ([string]::IsNullOrWhiteSpace($line)) { continue }
    $parts = $line.Split("`t")
    $name = $parts[0].Trim()
    $expected = $parts[1].Trim()
    $exe = Join-Path $ExeDir ($name + '.exe')
    $folder = Join-Path $CaseDir $name
    $built = Join-Path $folder 'built'
    New-Item -ItemType Directory -Force -Path $built | Out-Null
    if (-not (Test-Path -LiteralPath $exe)) {
        $results.Add("$name`tNO-EXE`t`t$expected`t0")
        continue
    }
    if (($name -eq 'kernel_lines_check') -or ($name -eq 'pair')) {
        if (-not $modulesSet) {
            $results.Add("$name`tNO-MODULES`t`t$expected`t0")
            continue
        }
    }
    $env:LMX_KERNEL_TEST_ROOT = $checkout
    if ($modulesSet) { $env:LMX_KERNEL_TEST_MODULES = $modulesText }
    $env:LMX_KERNEL_TEST_CASE = $name
    $env:LMX_KERNEL_TEST_OUT = $built
    $started = Get-Date
    # System.Diagnostics.Process: Start-Process gave no exit code here (blank), so the process is started directly
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $exe
    $psi.WorkingDirectory = $checkout
    $psi.UseShellExecute = $false
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $proc = [System.Diagnostics.Process]::Start($psi)
    $outTask = $proc.StandardOutput.ReadToEndAsync()
    $errTask = $proc.StandardError.ReadToEndAsync()
    $stopped = $proc.WaitForExit(120000)
    if (-not $stopped) {
        # only the process this script started
        $proc.Kill()
        $proc.WaitForExit()
        $verdict = 'TIMEOUT'
        $code = ''
    } else {
        $proc.WaitForExit()
        $code = [string]$proc.ExitCode
        if ($code -eq $expected) { $verdict = 'PASS' } else { $verdict = "FAIL exit $code, expected $expected" }
    }
    [System.IO.File]::WriteAllText((Join-Path $folder 'run.out'), $outTask.Result)
    [System.IO.File]::WriteAllText((Join-Path $folder 'run.err'), $errTask.Result)
    $seconds = [int]((Get-Date) - $started).TotalSeconds
    $results.Add("$name`t$verdict`t$code`t$expected`t$seconds")
    Write-Output "$name $verdict ($seconds s)"
}
Remove-Item Env:LMX_KERNEL_TEST_ROOT, Env:LMX_KERNEL_TEST_MODULES, Env:LMX_KERNEL_TEST_CASE, Env:LMX_KERNEL_TEST_OUT -ErrorAction SilentlyContinue
[System.IO.File]::WriteAllLines($Out, $results, (New-Object System.Text.UTF8Encoding($false)))
Write-Output ('written ' + $Out + ' (' + ($results.Count - 1) + ' rows)')
