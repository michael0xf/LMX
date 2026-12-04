param([Parameter(Mandatory = $true)][string] $Label, [string] $ComponentsLabel = $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$graph = "$prefix-graph02/graph_trans-prod.exe"
$tool = "$root/build2/opus-lw/stage-$ComponentsLabel/opus-$ComponentsLabel-tool01/lmxtool-tool.exe"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$witness = "$root/steps/witnesses/expression-grouping-20261203"
$out = "$PSScriptRoot/assignment-regressions-$Label"
New-Item -ItemType Directory -Path $out | Out-Null

# These checks acquire the application slot for each program themselves.
foreach ($check in @('check_expression_sequences', 'check_call_forms', 'check_call_argument_segments')) {
    & $python -I -B "$witness/$check.py" $graph "$out/$check"
    if ($LASTEXITCODE -ne 0) { throw "$check failed" }
}

$receipt = (& $driver --root $root sandbox-build --cwd $out -- $python -I -B "$witness/check_update_and_choice.py" $graph "$out/check_update_and_choice") | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Update and choice check failed, see $($receipt.log)" }

foreach ($operation in @('parser-suite', 'parser-bounds')) {
    $receipt = (& $driver --root $root sandbox-build --cwd $out -- $tool 0 entry 0 -- $operation $root $graph "$root/tests/parser/current/expectations.json" "$out/$operation") | ConvertFrom-Json
    $baseline = "$PSScriptRoot/$operation-component-signs/report.tsv"
    if ((Get-FileHash -LiteralPath "$out/$operation/report.tsv").Hash -ne (Get-FileHash -LiteralPath $baseline).Hash) {
        throw "$operation report differs from the reference, see $($receipt.log)"
    }
    "$operation report matches the reference"
}

exit 0
