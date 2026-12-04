$root='C:/Nyasha_Planet/LMX'
$tag='sol-expression-operators-20261203-211259'
$stage="$root/build2/opus-lw/stage-$tag"
$prefix="$stage/opus-$tag"
$graph="$PSScriptRoot/stage-signed-scalar-v2/signed-scalar-graph/graph_trans-prod.exe"
$out="$PSScriptRoot/signed-scalar-verification"
$fixtures="$out/fixtures"
New-Item -ItemType Directory -Path $fixtures -ErrorAction Stop | Out-Null
foreach ($name in 'expr_p15','sc_typed_place_range_size_t') {
    Copy-Item -LiteralPath "$stage/tests/graph/$name.lm3","$stage/tests/graph/$name.expected" -Destination $fixtures
}
foreach ($name in 'expr_n01','expr_n02') {
    Copy-Item -LiteralPath "$PSScriptRoot/signed-graph-fixture-review/fixtures/$name.lm3","$PSScriptRoot/signed-graph-fixture-review/fixtures/$name.expected" -Destination $fixtures
}
$head=Get-Content "$root/dev/acceptance/a4-wide/graph-full-1.tsv" -TotalCount 1
$rows=rg --no-heading --no-line-number --no-filename -F -g 'graph-full-*.tsv' -e 'expr_p15' -e 'sc_typed_place_range_size_t' -e 'expr_n01' -e 'expr_n02' "$root/dev/acceptance/a4-wide"
[IO.File]::WriteAllText("$out/rows.tsv",((@($head)+@($rows)) -join [char]10)+[char]10,[Text.UTF8Encoding]::new($false))
$python=(Get-Command python -CommandType Application | Select-Object -First 1).Source
$driver="$root/build2/lmx_dev/native/lmx-dev.exe"
& $driver --root $root sandbox-build --cwd $out -- $python -I -B "$root/steps/handoff/coder-20261129/coder-tools-20261129/rows_set.py" "$out/rows.tsv" "$out/results" $stage "$prefix-tool01/lmxtool-tool.exe" "$prefix-feh01/l2trans.exe" "$prefix-rt02" $graph $fixtures
if ($LASTEXITCODE -ne 0) {exit $LASTEXITCODE}
$matched=0
foreach ($entry in (Get-ChildItem "$out/results" -Filter '*.verdict')) {
    $raw=Get-Content -LiteralPath $entry.FullName
    "$($entry.BaseName) $raw"
    if ($raw -match '^exit 0 \| interp=PASS native=PASS forced=PASS') { $matched++ }
}
"Matched $matched of 4 wide regression checks"
if ($matched -ne 4) { exit 1 }
& $python -I -B "$root/steps/witnesses/expression-grouping-20261203/check_expression_sequences.py" $graph "$out/expression"
exit $LASTEXITCODE

