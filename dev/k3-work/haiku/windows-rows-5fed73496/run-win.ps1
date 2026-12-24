# run-win.ps1 (haiku, 24 December 2026): runs the win32 products of acceptance cases on this machine, one by one, each in its own folder.
# Each case folder holds <case>.exe and <case>.lmx (the program text the product reads beside it). The environment is the one the acceptance
# driver gives a product (LMX_KERNEL_TEST_ROOT, LMX_KERNEL_TEST_MODULES, LMX_KERNEL_TEST_CASE, LMX_KERNEL_TEST_OUT), the working directory is the
# tree root. A run that is not over in 120 s is stopped (only this process). Writes one row a case: case, expected, exit, result.
# Usage: powershell -NoProfile -ExecutionPolicy Bypass -File run-win.ps1 -Root <tree root> -Work <folder of the case folders> -Results <tsv> -Cases <names>
param(
  [Parameter(Mandatory = $true)][string]$Root,
  [Parameter(Mandatory = $true)][string]$Work,
  [Parameter(Mandatory = $true)][string]$Results,
  [Parameter(Mandatory = $true)][string]$Cases
)
$ErrorActionPreference = 'Stop'
$caseList = @($Cases -split ',' | Where-Object { $_ -ne '' })
$k3 = Join-Path $Root 'lmx-dev\kernel-3'
# the kernel modules only: the list of kernel and test modules is longer than the 32 KB limit of an environment value on Windows, and the
# eleven cases read their own program text beside the exe (their kernel is the one in the product)
$modules = @()
$modules += Get-ChildItem -LiteralPath (Join-Path $k3 'kernel') -Filter *.lm2 | ForEach-Object { $_.FullName }
$modulesText = ($modules -join ';')
if ($modulesText.Length -gt 30000) { throw "module list too long: $($modulesText.Length)" }
$rows = New-Object System.Collections.Generic.List[string]
$rows.Add("case`texpected`texit`tresult")
foreach ($case in $caseList) {
  $dir = Join-Path $Work $case
  $exe = Join-Path $dir ($case + '.exe')
  if (-not (Test-Path -LiteralPath $exe)) { $rows.Add("$case`t0`t-`tNO-EXE"); continue }
  $built = Join-Path $dir 'built'
  New-Item -ItemType Directory -Force -Path $built | Out-Null
  $env:LMX_KERNEL_TEST_ROOT = $Root
  $env:LMX_KERNEL_TEST_MODULES = $modulesText
  $env:LMX_KERNEL_TEST_CASE = $case
  $env:LMX_KERNEL_TEST_OUT = $built
  # System.Diagnostics.Process with a time limit: Start-Process with redirected output, or with a time limit, did not give the exit code here
  $psi = New-Object System.Diagnostics.ProcessStartInfo
  $psi.FileName = $exe
  $psi.WorkingDirectory = $Root
  $psi.UseShellExecute = $false
  $p = [System.Diagnostics.Process]::Start($psi)
  if ($p.WaitForExit(120000)) {
    $code = $p.ExitCode
    $result = if ($code -eq 0) { 'PASS' } else { 'EXIT ' + $code }
  } else {
    try { $p.Kill() } catch { }
    $code = 'timeout'
    $result = 'TIMEOUT'
  }
  $rows.Add("$case`t0`t$code`t$result")
}
Set-Content -LiteralPath $Results -Value $rows -Encoding UTF8
Write-Output ($rows -join "`n")
