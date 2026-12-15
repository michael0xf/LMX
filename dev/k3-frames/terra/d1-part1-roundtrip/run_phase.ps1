param([Parameter(Mandatory=$true)][ValidateSet('static','translate','native')][string]$Phase)
$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
$taskGate = $PSScriptRoot
$taskConfig = 'C:\Nyasha_Planet\LMX\build\lmx_dev\windows-source-check.config.json'
$taskManifest = Join-Path $taskGate 'bootstrap-check.json'
$freeMiB = [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024, 1)
if ($freeMiB -lt 5325) { throw "Insufficient free memory: $freeMiB MiB" }
if ($Phase -eq 'native') {
  $taskArgs = @('-B', (Join-Path $taskGate 'native_gate.py'))
} else {
  $taskEntry = Join-Path $taskGate 'shape_l1_roundtrip.lm2'
  $taskArgs = @('-B', (Join-Path $taskRoot 'tools\lmx_dev\entry.py'), '--root', $taskRoot, '--config', $taskConfig, 'check', $taskEntry, '--closure', 'python-bootstrap', '--phase', $Phase)
}
$taskOut = Join-Path $taskGate ($Phase + '.stdout.json')
$taskErr = Join-Path $taskGate ($Phase + '.stderr.txt')
$taskProcess = Start-Process -FilePath 'python' -ArgumentList $taskArgs -WorkingDirectory $taskRoot -PassThru -WindowStyle Hidden -RedirectStandardOutput $taskOut -RedirectStandardError $taskErr
$taskHandle = $taskProcess.Handle
$peakBytes = 0
do {
  $rows = @(Get-CimInstance Win32_Process)
  $ids = @([int]$taskProcess.Id)
  do {
    $prior = $ids.Count
    $ids = @($ids + @($rows | Where-Object { $_.ParentProcessId -in $ids } | ForEach-Object { [int]$_.ProcessId }) | Sort-Object -Unique)
  } while ($ids.Count -gt $prior)
  $used = ($rows | Where-Object { $_.ProcessId -in $ids } | Measure-Object -Property WorkingSetSize -Sum).Sum
  if ($used -gt $peakBytes) { $peakBytes = $used }
  Start-Sleep -Seconds 2
  $taskProcess.Refresh()
} while (-not $taskProcess.HasExited)
$taskProcess.WaitForExit()
$measurement = @{phase=$Phase; startFreeMiB=$freeMiB; peakTreeWorkingSetBytes=$peakBytes; exit=$taskProcess.ExitCode}
$measurement | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $taskGate ($Phase + '.measurement.json'))
$measurement | ConvertTo-Json -Compress
exit $taskProcess.ExitCode
