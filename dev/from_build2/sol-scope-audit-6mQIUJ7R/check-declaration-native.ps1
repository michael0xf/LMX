param([Parameter(Mandatory = $true)][string] $Label, [string] $ComponentsLabel = $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$components = "$root/build2/opus-lw/stage-$ComponentsLabel/opus-$ComponentsLabel"
$graph = "$prefix-graph02/graph_trans-prod.exe"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$suite = "$root/dev/acceptance/a4-wide/rows_set.py"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$fixtures = New-Item -ItemType Directory -Path "$PSScriptRoot/verified-native-$Label"
$path = $fixtures.FullName
$programs = "$root/build2/sol-declaration-controls-haiku/inputs"
$declared = 'C1_computed_under_arithmetic', 'K1_known_number_expression', 'L1_literal_unparenthesized', 'L2_literal_parenthesized'
$rows = @("name`tkind`tsource`tpin`tentry")
$expected = @{
    'C1_computed_under_arithmetic' = @(5, 4, 1)
    'K1_known_number_expression' = @(5, 5, 0)
    'L1_literal_unparenthesized' = @(6, 5, 0)
    'L2_literal_parenthesized' = @(6, 5, 0)
    'declaration-native-type-check' = @(17, 18, 0)
    'declaration-native-values' = @(56, 45, 1)
    'declaration-native-duplicate' = @(0, 0, 0)
}
foreach ($name in $declared) {
    Copy-Item -LiteralPath "$programs/$name.lm3" -Destination "$path/$name.lm3"
}
Copy-Item -LiteralPath "$PSScriptRoot/declaration-native-type-check.lm3", "$PSScriptRoot/declaration-native-values.lm3", "$PSScriptRoot/declaration-native-duplicate.lm3" -Destination $path

Push-Location $path
try {
    foreach ($name in ($expected.Keys | Sort-Object)) {
        $log = (& $graph 0 entry 0 -- run "$path/$name.lm3" 1 2>&1) -join [char]10
        $status = $LASTEXITCODE
        [IO.File]::WriteAllText("$path/$name.run.log", $log, [Text.UTF8Encoding]::new($false))
        $m = [regex]::Match($log, '(?ms)^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$')
        if (-not $m.Success) { throw "No snapshot for $name" }
        $snapshot = $m.Groups[1].Value
        $fields = [regex]::Match($snapshot, '(?m)^ *Observed:\n((?: +int: \w+ -?\d+\n)+)')
        $actual = @([regex]::Matches($fields.Groups[1].Value, 'int: \w+ (-?\d+)') | ForEach-Object { [int]$_.Groups[1].Value })
        if (($actual -join ',') -cne ($expected[$name] -join ',')) { throw "Unexpected fields in $name" }
        if ($name -eq 'declaration-native-duplicate') {
            if ($status -eq 0 -or $log -notmatch "a second declaration of the variable 'item' on one level" -or $log -notmatch 'graph: run answered 2') {
                throw 'Unexpected duplicate declaration answer'
            }
            foreach ($mode in @('native', 'forced')) {
                $target = "$path/duplicate-$mode.lm1"
                $emit = (& $graph 0 entry 0 -- emit "$path/$name.lm3" $target $mode 1 2>&1) -join [char]10
                $emitStatus = $LASTEXITCODE
                [IO.File]::WriteAllText("$path/duplicate-$mode.emit.log", $emit, [Text.UTF8Encoding]::new($false))
                if ($emitStatus -eq 0 -or (Test-Path -LiteralPath $target) -or $emit -notmatch "a second declaration of the variable 'item' on one level" -or $emit -notmatch 'graph: emit answered 2') {
                    throw "Unexpected duplicate declaration result in $mode"
                }
            }
            "${name}: rejected before any effect and before emitting code"
            continue
        }
        if ($status -ne 0) { throw "$name failed" }
        [IO.File]::WriteAllText("$path/$name.expected", $snapshot, [Text.UTF8Encoding]::new($false))
        $rows += "$name`tgraph`ttests/graph/$name.lm3`t0 1 0`t"
    }
} finally {
    Pop-Location
}

[IO.File]::WriteAllText("$path/rows.tsv", ($rows -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
$result = & $driver --root $root sandbox-build --cwd $path -- $python -I -B $suite "$path/rows.tsv" "$path/modes" $stage "$components-tool01/lmxtool-tool.exe" "$components-feh01/l2trans.exe" "$components-rt02" $graph $path
$receipt = $result | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Mode comparison failed, see $($receipt.log)" }
$files = @(Get-ChildItem -LiteralPath "$path/modes" -Filter '*.verdict' | Sort-Object Name)
if ($files.Count -ne ($rows.Count - 1)) { throw 'Incomplete comparison receipts' }
$report = @("case`tverdict")
foreach ($file in $files) {
    $line = (Get-Content -LiteralPath $file.FullName -Raw).Trim()
    if ($line -notmatch '^exit 0 \| interp=PASS native=PASS forced=PASS \| interp:ok native:ok forced:ok \| interp:([0-9a-f]{16}) native:\1 forced:\1$') {
        throw "$($file.BaseName) mode check failed: $line"
    }
    $report += "$($file.BaseName)`t$line"
}
[IO.File]::WriteAllText("$path/modes.tsv", ($report -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
"$($files.Count) native-method comparisons matched"
