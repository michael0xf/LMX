param([Parameter(Mandatory = $true)][string] $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$job = $PSScriptRoot
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$tool = "$prefix-tool01/lmxtool-tool.exe"
$frontend = "$prefix-feh01/l2trans.exe"
$runtime = "$prefix-rt02"
$graph = "$prefix-graph02/graph_trans-prod.exe"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$witness = "$job/assignment-release-witness"
$out = "$job/hosted-assignments-$Label"
$observed = "$out/observed"
$fixtures = "$out/fixtures"
New-Item -ItemType Directory -Path $out | Out-Null

function Invoke-Check([string[]] $Arguments) {
    $result = & $driver --root $root sandbox-build --cwd $out -- @Arguments
    $receipt = $result | ConvertFrom-Json
    if ($receipt.exitCode -ne 0) { throw "Command failed, see $($receipt.log)" }
}

Invoke-Check @($python, '-I', '-B', "$witness/check_assignment_values.py", $graph, $observed)
& $python -I -B "$job/prepare-assignment-release-modes.py" $observed $witness $fixtures
if ($LASTEXITCODE -ne 0) { throw 'Failed to prepare comparison fixtures' }
Invoke-Check @($python, '-I', '-B', "$root/dev/acceptance/a4-wide/rows_set.py", "$fixtures/rows.tsv", "$out/modes", $stage, $tool, $frontend, $runtime, $graph, $fixtures)

$results = @(Import-Csv -LiteralPath "$observed/results.tsv" -Delimiter "`t")
$receipts = @(Get-ChildItem -LiteralPath "$out/modes" -Filter '*.verdict')
if ($results.Count -ne $receipts.Count) { throw 'An execution mode did not issue a receipt' }
$report = @("case`tgraph-check receipt")
foreach ($row in $results) {
    $line = (Get-Content -LiteralPath "$out/modes/$($row.case).verdict" -Raw).Trim()
    $pattern = if ($row.answer -eq 'ok') {
        '^exit 0 \| interp=PASS native=PASS forced=PASS \| interp:ok native:ok forced:ok'
    } else {
        '^exit 1 \| interp=FAIL native=FAIL forced=FAIL \| interp:ans5 native:stop forced:stop'
    }
    if ($line -notmatch ($pattern + ' \| interp:([0-9a-f]{16}) native:\1 forced:\1$')) {
        throw "$($row.case) failed mode/snapshot agreement: $line"
    }
    $report += "$($row.case)`t$line"
}
[IO.File]::WriteAllText("$out/modes.tsv", ($report -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
"$($results.Count) independent observations and matching final graphs in all modes"
