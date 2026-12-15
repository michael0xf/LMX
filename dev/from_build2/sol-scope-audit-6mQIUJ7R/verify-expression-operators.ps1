param(
    [Parameter(Mandatory=$true)][string] $Label
)
$root = 'C:/Nyasha_Planet/LMX'
$kit = "$root/steps/witnesses/expression-grouping-20261203"
$stage = "$root/build2/opus-lw/stage-$Label"
$tag = "opus-$Label"
$graph = "$stage/$tag-graph02/graph_trans-prod.exe"
$tool = "$stage/$tag-tool01/lmxtool-tool.exe"
$fe = "$stage/$tag-feh01/l2trans.exe"
$runtime = "$stage/$tag-rt02"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$sandbox = "$root/build2/lmx_dev/native/lmx-dev.exe"
$out = "$PSScriptRoot/expression-verification-$Label"
foreach ($file in @($graph, $tool, $fe)) {
    if (!(Test-Path -LiteralPath $file -PathType Leaf)) { throw "Missing $file" }
}
New-Item -ItemType Directory -Path $out -ErrorAction Stop | Out-Null

# Compare exact program markers before preparing the graph snapshots.
& $python -I -B "$kit/check_expression_sequences.py" $graph "$out/interpreter"
$observed = $LASTEXITCODE
if (!(Test-Path -LiteralPath "$out/interpreter/results.tsv")) {exit 1}
& $python -I -B "$PSScriptRoot/prepare-expression-three-modes.py" "$out/interpreter" "$out/fixtures"
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& $sandbox --root $root sandbox-build --cwd $out -- $python -I -B "$root/dev/acceptance/a4-wide/rows_set.py" "$out/fixtures/rows.tsv" "$out/three-modes" $stage $tool $fe $runtime $graph "$out/fixtures"
if ($LASTEXITCODE -ne 0) { throw 'The three-mode runner failed' }
$verdicts = @(Get-ChildItem "$out/three-modes" -Filter '*.verdict')
$expected = (Get-Content "$out/fixtures/rows.tsv").Count - 1
$passed = 0
foreach ($verdict in $verdicts) {
    $line = Get-Content -LiteralPath $verdict.FullName
    "$($verdict.BaseName)" + [char]9 + $line | Add-Content -LiteralPath "$out/three-modes.tsv" -Encoding utf8NoBOM
    if ($line -match '^exit 0 \| interp=PASS native=PASS forced=PASS') { $passed++ }
}
Write-Output "Positive full-graph comparisons: $passed of $expected"
if ($observed -ne 0 -or $verdicts.Count -ne $expected -or $passed -ne $expected) { exit 1 }

