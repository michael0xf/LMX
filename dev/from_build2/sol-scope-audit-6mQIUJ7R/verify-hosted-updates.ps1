param([Parameter(Mandatory=$true)][string] $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$tool = "$prefix-tool01/lmxtool-tool.exe"
$fe = "$prefix-feh01/l2trans.exe"
$rt = "$prefix-rt02"
$graph = "$prefix-graph02/graph_trans-prod.exe"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$witness = "$root/steps/witnesses/expression-grouping-20261203"
$out = "$PSScriptRoot/hosted-updates-$Label"
$component = "$PSScriptRoot/next-forms-witness-native-method-v2/three-modes"
New-Item -ItemType Directory -Path $out | Out-Null

$command = & $driver --root $root sandbox-build --cwd $out -- $python -I -B "$witness/check_update_and_choice.py" $graph "$out/observed"
$receipt = $command | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Independent value checks failed, see $($receipt.log)" }

$fixtures = "$out/fixtures"
& $python -I -B "$PSScriptRoot/prepare-next-forms-three-modes.py" "$out/observed" $fixtures
if ($LASTEXITCODE -ne 0) { throw 'Failed to prepare full-graph comparisons' }
$caseInputs = @('expr_u03','expr_p15','expr_n01','expr_n02','sc_typed_place_range_size_t')
foreach ($name in $caseInputs) {
    $paths = @("$stage/tests/graph/$name.lm3", "$stage/tests/graph/$name.expected")
    if ($name -eq 'expr_u03') {
        $paths[1] = "$root/dev/pointer_forms/sonnet/s5/tests/graph/expr_u03.expected"
    }
    Copy-Item -LiteralPath $paths -Destination $fixtures
}
foreach ($name in $caseInputs) {
    $line = rg --no-heading --no-line-number --no-filename -g 'graph-full-*.tsv' -e "^$name`t" "$root/dev/acceptance/a4-wide"
    if (@($line).Count -ne 1) { throw "Cannot find the acceptance row $name" }
    [IO.File]::AppendAllText("$fixtures/rows.tsv",$line+[char]10,[Text.UTF8Encoding]::new($false))
}
$runner = "$root/dev/acceptance/a4-wide/rows_set.py"
$command = & $driver --root $root sandbox-build --cwd $out -- $python -I -B $runner "$fixtures/rows.tsv" "$out/modes" $stage $tool $fe $rt $graph $fixtures
$receipt = $command | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Graph comparison runner failed, see $($receipt.log)" }
$rows = @(Get-ChildItem "$out/modes" -Filter '*.verdict')
if ($rows.Count -ne 27) { throw "Expected 27 completed rows, got $($rows.Count)" }
$report = @(foreach ($row in $rows | Sort-Object Name) {
    $line = (Get-Content -LiteralPath $row.FullName -Raw).Trim()
    if ($line -notmatch '^exit 0 \| interp=PASS native=PASS forced=PASS') { throw "$($row.BaseName) failed: $line" }
    if ($row.BaseName -notin $caseInputs) {
        $prior = (Get-Content -LiteralPath "$component/$($row.Name)" -Raw).Trim()
        if ($line -ne $prior) { throw "$($row.BaseName) changed from the component receipt" }
    }
    $row.BaseName + [char]9 + $line
})
[IO.File]::WriteAllText("$out/modes.tsv",(($report -join [char]10) + [char]10),[Text.UTF8Encoding]::new($false))
'Updated and retained graph checks passed: 27 of 27'
& $python -I -B "$witness/check_expression_sequences.py" $graph "$out/previous-expression"
if ($LASTEXITCODE -ne 0) { throw 'Prior Expression marker checks failed' }
foreach ($operation in @('parser-suite','parser-bounds')) {
    $command = & $driver --root $root sandbox-build --cwd $out -- $tool 0 entry 0 -- $operation $root $graph "$root/tests/parser/current/expectations.json" "$out/$operation"
    $receipt = $command | ConvertFrom-Json
    $baseline = "$PSScriptRoot/$operation-component-signs/report.tsv"
    if ((Get-FileHash "$out/$operation/report.tsv").Hash -ne (Get-FileHash $baseline).Hash) {
        throw "The $operation report differs from the reference"
    }
    "$operation report matches the reference"
}
