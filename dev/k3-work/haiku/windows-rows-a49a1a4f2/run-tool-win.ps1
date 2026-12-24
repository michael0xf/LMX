# run-tool-win.ps1 (haiku, 24 December 2026): runs the win32 translator on the prepared sources of acceptance cases on this machine, the way the
# acceptance driver runs the shared translator: `<tool> <recipe> <sources> <program> <product>` in the case folder. The output and the error text
# are kept beside it as tool.out.win and tool.err.win, the exit code is written in the results file. Each run is stopped after 120 s if it is not over.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File run-tool-win.ps1 -Work <folder with one folder per case> -Cases <names separated by commas> -Results <tsv>
param(
  [Parameter(Mandatory = $true)][string]$Work,
  [Parameter(Mandatory = $true)][string]$Cases,
  [Parameter(Mandatory = $true)][string]$Results
)
$ErrorActionPreference = 'Stop'
$caseList = @($Cases -split ',' | Where-Object { $_ -ne '' })
$tool = Join-Path $Work 'lmx-tool.exe'
$rows = New-Object System.Collections.Generic.List[string]
$rows.Add("case`texit`tresult")
foreach ($case in $caseList) {
  $dir = Join-Path $Work $case
  $product = Join-Path $dir 'product'
  New-Item -ItemType Directory -Force -Path $product | Out-Null
  $psi = New-Object System.Diagnostics.ProcessStartInfo
  $psi.FileName = $tool
  $psi.Arguments = '"sources\recipe.lm2" "sources" "sources\program.lm2" "product"'
  $psi.WorkingDirectory = $dir
  $psi.UseShellExecute = $false
  $psi.RedirectStandardOutput = $true
  $psi.RedirectStandardError = $true
  $p = [System.Diagnostics.Process]::Start($psi)
  $outTask = $p.StandardOutput.ReadToEndAsync()
  $errTask = $p.StandardError.ReadToEndAsync()
  if ($p.WaitForExit(120000)) {
    $code = $p.ExitCode
    $result = 'DONE'
  } else {
    try { $p.Kill() } catch { }
    $code = 'timeout'
    $result = 'TIMEOUT'
  }
  [System.Threading.Tasks.Task]::WaitAll(@($outTask, $errTask), 10000) | Out-Null
  [System.IO.File]::WriteAllText((Join-Path $dir 'tool.out.win'), $(if ($outTask.IsCompleted) { $outTask.Result } else { '' }))
  [System.IO.File]::WriteAllText((Join-Path $dir 'tool.err.win'), $(if ($errTask.IsCompleted) { $errTask.Result } else { '' }))
  $rows.Add("$case`t$code`t$result")
}
Set-Content -LiteralPath $Results -Value $rows -Encoding UTF8
Write-Output ($rows -join "`n")
