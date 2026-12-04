param([Parameter(Mandatory = $true)][string] $Label, [string] $ComponentsLabel = $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$components = "$root/build2/opus-lw/stage-$ComponentsLabel/opus-$ComponentsLabel"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$fixtures = "$PSScriptRoot/explicit-preflight-release-modes"
$out = "$fixtures/$Label"
$suite = "$root/dev/acceptance/a4-wide/rows_set.py"
$result = & $driver --root $root sandbox-build --cwd $fixtures -- $python -I -B $suite "$fixtures/rows.tsv" $out $stage "$components-tool01/lmxtool-tool.exe" "$components-feh01/l2trans.exe" "$components-rt02" "$prefix-graph02/graph_trans-prod.exe" $fixtures
$receipt = $result | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Mode runner failed, see $($receipt.log)" }
$files = @(Get-ChildItem -LiteralPath $out -Filter '*.verdict' | Sort-Object Name)
if ($files.Count -ne 6) { throw 'Incomplete comparison receipts' }
$report = @("case" + [char]9 + "verdict")
$failures = @()
foreach ($file in $files) {
    $line = (Get-Content -LiteralPath $file.FullName -Raw).Trim()
    $report += $file.BaseName + [char]9 + $line
    if ($line -notmatch '^exit 0 \| interp=PASS native=PASS forced=PASS \| interp:ok native:ok forced:ok \| interp:([0-9a-f]{16}) native:\1 forced:\1$') {
        $failures += $file.BaseName
    }
}
[IO.File]::WriteAllText("$out/modes.tsv", ($report -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
"$($files.Count - $failures.Count)/$($files.Count) matched"
if ($failures.Count) { throw ($failures -join ', ') }
