param([Parameter(Mandatory = $true)][string] $Label, [string] $Variant = '')

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$graph = "$prefix-graph02/graph_trans-prod.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$out = "$PSScriptRoot/typed-expression-observed-$Label$Variant"
$path = (New-Item -ItemType Directory "$PSScriptRoot/typed-expression-modes-$Label$Variant").FullName
$rows = @("name`tkind`tsource`tpin`tentry")
$answers = @{}
$encoding = [Text.UTF8Encoding]::new($false)

foreach ($row in (Import-Csv -LiteralPath "$out/results.tsv" -Delimiter "`t")) {
    if ($row.verdict -ne 'PASS') { throw "Unverified case $($row.case)" }
    $name = $row.case
    $answers[$name] = $row.expected_answer
    $source = "$PSScriptRoot/$($row.source).lm3"
    $log = Get-Content -LiteralPath "$out/$name.log" -Raw
    $snapshot = [regex]::Match($log, '(?ms)^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$')
    if (-not $snapshot.Success) { throw "No final graph for $name" }
    Copy-Item -LiteralPath $source -Destination "$path/$name.lm3"
    [IO.File]::WriteAllText("$path/$name.expected", $snapshot.Groups[1].Value, $encoding)
    $pin = '0 1 0'
    if ($row.expected_answer -ne 'ok') {
        $code = $row.expected_answer.Replace('run-', '')
        $pin = "1 1 $code"
    }
    $rows += "$name`tgraph`ttests/graph/$name.lm3`t$pin`t$($row.entry)"
}
[IO.File]::WriteAllText("$path/rows.tsv", ($rows -join [char]10) + [char]10, $encoding)

$suite = "$root/dev/acceptance/a4-wide/rows_set.py"
$result = & $driver --root $root sandbox-build --cwd $path -- $python -I -B $suite "$path/rows.tsv" "$path/modes" $stage "$prefix-tool01/lmxtool-tool.exe" "$prefix-feh01/l2trans.exe" "$prefix-rt02" $graph $path
$receipt = $result | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Mode runner failed, see $($receipt.log)" }
$files = @(Get-ChildItem -LiteralPath "$path/modes" -Filter '*.verdict' | Sort-Object Name)
if ($files.Count -ne ($rows.Count - 1)) { throw 'Incomplete comparison receipts' }
$report = @("case`tverdict")
foreach ($file in $files) {
    $line = (Get-Content -LiteralPath $file.FullName -Raw).Trim()
    $report += "$($file.BaseName)`t$line"
}
[IO.File]::WriteAllText("$path/modes.tsv", ($report -join [char]10) + [char]10, $encoding)
$failures = @(foreach ($line in ($report | Select-Object -Skip 1)) {
    $name = $line.Split([char]9)[0]
    $answer = 'interp:ok native:ok forced:ok'
    if ($answers[$name] -ne 'ok') {
        $code = $answers[$name].Replace('run-', '')
        $answer = "interp:ans$code native:stop forced:stop"
    }
    if ($line -notmatch "^[\w-]+\texit 0 \| interp=PASS native=PASS forced=PASS \| $answer \| interp:([0-9a-f]{16}) native:\1 forced:\1$") { $line }
})
if ($failures.Count) { throw ($failures -join [char]10) }
"$($files.Count) mode comparisons matched"
