param([Parameter(Mandatory=$true)][string]$Label,
      [Parameter(Mandatory=$true)][string]$Receipt)
$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path.Replace('\','/')
$job = "$root/build2/sol-scope-audit-6mQIUJ7R"
$stage = "$root/build2/opus-lw/stage-$Label"
$graph = "$stage/opus-$Label-graph02/graph_trans-prod.exe"
$driver = "$stage/opus-$Label-rt02/driver.o"
$producerLog = "$root/build2/opus-lw/$Label/build-graph02.log.guard"
if (!(Test-Path -LiteralPath $graph) -or !(Test-Path -LiteralPath $driver) -or
    !(Test-Path -LiteralPath $producerLog) -or !((Get-Content -LiteralPath $producerLog -Tail 1) -match '^exit 0 ')) {
    throw "Unverified Graph closure $Label"
}
Get-FileHash -LiteralPath $graph, $driver -Algorithm SHA256 | Format-Table -HideTableHeaders
$python = (Get-Command python.exe).Source
& "$root/build2/lmx_dev/native/lmx-dev.exe" --root $root sandbox-build --cwd $root -- $python -I -B "$root/dev/pointer_forms/codex/p2911/check_compiled_return_contract.py" $stage $Label "$job/$Receipt"
exit $LASTEXITCODE
