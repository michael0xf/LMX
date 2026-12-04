$root='C:/Nyasha_Planet/LMX'
$base="$root/build2/codex_fix250generationchain01"
$lock="$base/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d"
$stage="$PSScriptRoot/stage-signed-scalar-v2"
$prior='sol-expression-operators-20261203-211259'
$bundle="$root/build2/opus-lw/stage-$prior/opus-$prior"
$label='signed-scalar-graph'
$log="$PSScriptRoot/stage-signed-scalar-v2-graph.log"
$guard="$root/dev/acceptance/guarded_build.ps1"
if (Test-Path -LiteralPath "$stage/$label") { throw "Component output already exists" }
$held=$false
try {
    New-Item -Path $lock -ItemType Directory -ErrorAction Stop | Out-Null
    $held=$true
    $argv="0 entry 0 -- build-graph $root $stage $base/cold-candidate48/full48/g2/frontend $bundle-feh01/l2trans.exe $bundle-rt02 $label"
    $shell=(Get-Command powershell.exe -CommandType Application | Select-Object -First 1).Source
    & $shell -NoProfile -ExecutionPolicy Bypass -File $guard -Tool "$bundle-tool01/lmxtool-tool.exe" -Dir $stage -Log $log -Out "$log.guard" -FloorMB 600 -ToolArgs $argv
    $rc=$LASTEXITCODE
    Get-Content "$log.guard" | Select-Object -Last 3
    if ($rc -ne 0) {
        Get-Content $log -Tail 10
        if (Test-Path -LiteralPath "$log.err") { Get-Content "$log.err" -Tail 12 }
        exit $rc
    }
    Get-FileHash "$stage/$label/graph_trans-prod.exe" | ForEach-Object { $_.Hash.ToLower() }
}
finally {
    if ($held) { [IO.Directory]::Delete($lock) }
}

