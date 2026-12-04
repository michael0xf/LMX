param([Parameter(Mandatory = $true)][string] $Label, [switch] $Reference)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$componentsLabel = Get-Content -LiteralPath "$PSScriptRoot/typed-operands-v4-label.txt"
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$components = "$root/build2/opus-lw/stage-$componentsLabel/opus-$componentsLabel"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$path = "$PSScriptRoot/dense-array-mode-fixtures"
$out = "$path/$Label"
$suite = "$root/dev/acceptance/a4-wide/rows_set.py"
$result = & $driver --root $root sandbox-build --cwd $path -- $python -I -B $suite "$path/rows.tsv" $out $stage "$components-tool01/lmxtool-tool.exe" "$components-feh01/l2trans.exe" "$components-rt02" "$prefix-graph02/graph_trans-prod.exe" $path
$receipt = $result | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Mode runner failed, see $($receipt.log)" }
$files = @(Get-ChildItem -LiteralPath $out -Filter '*.verdict' | Sort-Object Name)
$rows = @(Import-Csv -LiteralPath "$path/rows.tsv" -Delimiter ([char]9))
if ($files.Count -ne $rows.Count) { throw 'Incomplete comparison receipts' }
$report = @("case" + [char]9 + "verdict")
$failed = @()
foreach ($file in $files) {
    $name = $file.BaseName
    $line = (Get-Content -LiteralPath $file.FullName -Raw).Trim()
    $report += $name + [char]9 + $line
    $answer = 'interp:ok native:ok forced:ok'
    if ($name -eq 'control_no_values') { $answer = 'interp:ans7 native:stop forced:stop' }
    if ($line -notmatch "^exit 0 \| interp=PASS native=PASS forced=PASS \| $answer \| interp:([0-9a-f]{16}) native:\1 forced:\1$") {
        $failed += $name
    }
}
[IO.File]::WriteAllText("$out/modes.tsv", ($report -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
"$($files.Count - $failed.Count)/$($files.Count) matched"
if ($failed.Count) {
    "Different outcomes: $($failed -join ', ')"
    if (-not $Reference) { exit 1 }
}
