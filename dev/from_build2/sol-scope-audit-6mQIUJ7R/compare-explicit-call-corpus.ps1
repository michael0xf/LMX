param([Parameter(Mandatory = $true)][string] $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$runner = "$root/dev/acceptance/a4-wide/rows_set.py"
$job = "$PSScriptRoot/written-call-corpus"
$manifest = "$job/rows.tsv"
$before = Get-Content -LiteralPath "$PSScriptRoot/dense-array-v2-label.txt"
$referenceComponents = Get-Content -LiteralPath "$PSScriptRoot/typed-operands-v4-label.txt"
$tests = "$root/build2/opus-lw/stage-$before/tests/graph"
$expected = @(Import-Csv -LiteralPath $manifest -Delimiter ([char]9)).Count

foreach ($variant in @($before, $Label)) {
    $existing = @(Get-ChildItem "$job/$variant" -Filter '*.verdict' -ErrorAction SilentlyContinue).Count
    if ($existing -eq $expected) { continue }
    $component = $variant
    if ($variant -eq $before) { $component = $referenceComponents }
    $prefix = "$root/build2/opus-lw/stage-$component/opus-$component"
    $stage = "$root/build2/opus-lw/stage-$variant"
    $graph = "$stage/opus-$variant-graph02/graph_trans-prod.exe"
    $result = & $driver --root $root sandbox-build --cwd $job -- $python -I -B $runner $manifest "$job/$variant" $stage "$prefix-tool01/lmxtool-tool.exe" "$prefix-feh01/l2trans.exe" "$prefix-rt02" $graph $tests
    $receipt = $result | ConvertFrom-Json
    if ($receipt.exitCode -ne 0) { throw "Corpus wait failed for $variant, see $($receipt.log)" }
    $actual = @(Get-ChildItem "$job/$variant" -Filter '*.verdict').Count
    if ($actual -ne $expected) { throw "$actual of $expected receipts for $variant" }
}

$changes = @(foreach ($row in (Get-ChildItem "$job/$before" -Filter '*.verdict' | Sort-Object Name)) {
    $old = (Get-Content -LiteralPath $row.FullName -Raw).Trim()
    $new = (Get-Content -LiteralPath "$job/$Label/$($row.Name)" -Raw).Trim()
    if ($new -cne $old) { $row.BaseName + [char]9 + $old + [char]9 + $new }
})
$changes | Set-Content -LiteralPath "$job/$Label-changes.tsv" -Encoding utf8
"$($expected - $changes.Count)/$expected identical verdicts"
$changes
