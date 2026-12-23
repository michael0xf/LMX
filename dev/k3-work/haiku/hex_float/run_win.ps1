# run_win.ps1 (haiku's helper for the hexadecimal reader, 23 December 2026): one lmx.exe built by run_case.sh, run once in its own
# folder, with its exit code read through System.Diagnostics.Process (the cmd wrapper writes the output to run.out and run.err).
# Waits for at most the limit (default 120 s); a run past it is stopped with its own children only. Starts only while at least
# 1536 MiB is free. Output: one line, EXIT <code>, TIMEOUT, or LOW-MEMORY, then the last line of run.out.
#   powershell -File run_win.ps1 -Dir <the folder with lmx.exe and lmx.lmx>
param(
    [Parameter(Mandatory = $true)][string]$Dir,
    [string]$Exe = 'lmx.exe',
    [int]$LimitSeconds = 120,
    [int]$MinFreeMiB = 1536
)
$ErrorActionPreference = 'Stop'
$freeMiB = [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
if ($freeMiB -lt $MinFreeMiB) { "LOW-MEMORY free $freeMiB MiB"; exit 0 }
$built = Join-Path $Dir 'built'
New-Item -ItemType Directory -Force -Path $built | Out-Null
$psi = New-Object System.Diagnostics.ProcessStartInfo 'cmd.exe'
$psi.UseShellExecute = $false
$psi.CreateNoWindow = $true
$psi.WorkingDirectory = $Dir
$psi.EnvironmentVariables['LMX_KERNEL_TEST_ROOT'] = $Dir
$psi.EnvironmentVariables['LMX_KERNEL_TEST_MODULES'] = ''
$psi.EnvironmentVariables['LMX_KERNEL_TEST_CASE'] = 'hex_float'
$psi.EnvironmentVariables['LMX_KERNEL_TEST_OUT'] = $built
# cmd finds no program in its working folder here (the current folder is not searched), so the program is named by its full path
$exePath = Join-Path $Dir $Exe
$outFile = Join-Path $Dir 'run.out'
$errFile = Join-Path $Dir 'run.err'
$psi.Arguments = '/c "' + $exePath + ' > "' + $outFile + '" 2> "' + $errFile + '""'
$p = [System.Diagnostics.Process]::Start($psi)
if (-not $p.WaitForExit($LimitSeconds * 1000)) {
    Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
    "TIMEOUT"
    exit 0
}
$p.WaitForExit()
$code = $p.ExitCode
$last = ''
$outFile = Join-Path $Dir 'run.out'
if (Test-Path -LiteralPath $outFile) {
    $lines = @(Get-Content -LiteralPath $outFile -ErrorAction SilentlyContinue | Where-Object { $_.Trim() -ne '' })
    if ($lines.Count -gt 0) { $last = ([string]$lines[$lines.Count - 1]).Trim() }
}
"EXIT $code  last: $last"
