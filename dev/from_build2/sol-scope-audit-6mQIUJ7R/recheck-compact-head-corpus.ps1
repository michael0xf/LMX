param([string] $Label)

$root = 'C:/Nyasha_Planet/LMX'
$job = $PSScriptRoot
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$runner = "$root/dev/acceptance/a4-wide/rows_set.py"
$baseline = 'sol-expression-operators-20261203-211259'
$basis = "$root/build2/opus-lw/stage-$baseline"
$basisPrefix = "$basis/opus-$baseline"
$oldGraph = "$basisPrefix-graph02/graph_trans-prod.exe"

if ($Label -eq 'component') {
    $stage = "$job/stage-next-forms-graph-retry-runtime-headers"
    $products = "$job/stage-next-expression-forms-components"
    $tool = "$products/next-forms-tool01/lmxtool-tool.exe"
    $fe = "$basisPrefix-feh01/l2trans.exe"
    $rt = "$products/next-forms-rt01"
    $graph = "$stage/next-forms-graph02/graph_trans-prod.exe"
} else {
    $stage = "$root/build2/opus-lw/stage-$Label"
    $prefix = "$stage/opus-$Label"
    $tool = "$prefix-tool01/lmxtool-tool.exe"
    $fe = "$prefix-feh01/l2trans.exe"
    $rt = "$prefix-rt02"
    $graph = "$prefix-graph02/graph_trans-prod.exe"
}

$out = "$job/compact-head-corpus-$Label"
$fixtures = "$out/fixtures"
New-Item -ItemType Directory -Path $fixtures -ErrorAction Stop | Out-Null
$cases = @('anonymous_code_value', 'discarded_values', 'expr_u03', 'nested_expressions')
$head = Get-Content "$root/dev/acceptance/a4-wide/graph-full-1.tsv" -TotalCount 1
$rowList = foreach ($name in $cases) {
    $pat = '^' + $name + "`t"
    rg --no-heading --no-line-number --no-filename -g 'graph-full-*.tsv' -e $pat "$root/dev/acceptance/a4-wide"
    Copy-Item -LiteralPath "$basis/tests/graph/$name.lm3","$basis/tests/graph/$name.expected" -Destination $fixtures
}
[IO.File]::WriteAllText("$out/rows.tsv", ((@($head) + @($rowList)) -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))

$receipt = & $driver --root $root sandbox-build --cwd $out -- $python -I -B $runner "$out/rows.tsv" "$out/before" $basis "$basisPrefix-tool01/lmxtool-tool.exe" "$basisPrefix-feh01/l2trans.exe" "$basisPrefix-rt02" $oldGraph $fixtures
$before = $receipt | ConvertFrom-Json
if ($before.exitCode -ne 0) { throw "Failed baseline runner $($before.log)" }
$receipt = & $driver --root $root sandbox-build --cwd $out -- $python -I -B $runner "$out/rows.tsv" "$out/after" $stage $tool $fe $rt $graph $fixtures
$after = $receipt | ConvertFrom-Json
if ($after.exitCode -ne 0) { throw "Failed candidate runner $($after.log)" }
foreach ($name in $cases) {
    "$name before $(Get-Content -LiteralPath "$out/before/$name.verdict")"
    "$name after  $(Get-Content -LiteralPath "$out/after/$name.verdict")"
}
