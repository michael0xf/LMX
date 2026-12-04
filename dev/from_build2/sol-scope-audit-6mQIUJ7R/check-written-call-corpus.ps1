param([ValidateSet('baseline','candidate','release')][string] $Version, [string] $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$id = 'sol-expression-updates-20261203-220505'
$baseline = "$root/build2/opus-lw/stage-$id"
$prefix = "$baseline/opus-$id"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$out = "$PSScriptRoot/written-call-corpus"
$manifest = "$out/rows.tsv"

if ($Version -eq 'baseline') {
    New-Item -ItemType Directory -Path $out | Out-Null
    $listed = @(rg --files-with-matches -g '*.lm3' '(^|[ \t])call\(' "$baseline/tests/graph")
    $names = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    foreach ($file in $listed) { [void]$names.Add([IO.Path]::GetFileName($file)) }
    $source = "$root/dev/acceptance/a4-wide"
    $parts = @(Get-ChildItem -LiteralPath $source -Filter 'graph-full-*.tsv' | Sort-Object Name)
    $rows = @((Get-Content -LiteralPath $parts[0].FullName -TotalCount 1))
    $rows += @(foreach ($part in $parts) {
        foreach ($line in (Get-Content -LiteralPath $part.FullName | Select-Object -Skip 1)) {
            $cells = $line -split "`t"
            if ($cells.Count -gt 2 -and $names.Contains([IO.Path]::GetFileName($cells[2]))) { $line }
        }
    })
    if ($rows.Count -lt 2) { throw 'No written-call rows found' }
    [IO.File]::WriteAllText($manifest, ($rows -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
    "Selected $($rows.Count - 1) Graph rows"
    $stage = $baseline
    $tool = "$prefix-tool01/lmxtool-tool.exe"
    $runtime = "$prefix-rt02"
    $graph = "$prefix-graph02/graph_trans-prod.exe"
    $frontend = "$prefix-feh01/l2trans.exe"
} elseif ($Version -eq 'candidate') {
    $stage = "$PSScriptRoot/stage-joined-actual-writes-components"
    $tool = "$PSScriptRoot/stage-required-actual-writes-components/required-actual-writes-tool01/lmxtool-tool.exe"
    $runtime = "$stage/joined-actual-writes-rt01"
    $graph = "$stage/joined-actual-writes-graph01/graph_trans-prod.exe"
    $frontend = "$prefix-feh01/l2trans.exe"
} else {
    if ($Label -notmatch '^[A-Za-z0-9][A-Za-z0-9_-]*$') { throw 'Supply the release build label' }
    $stage = "$root/build2/opus-lw/stage-$Label"
    $release = "$stage/opus-$Label"
    $tool = "$release-tool01/lmxtool-tool.exe"
    $runtime = "$release-rt02"
    $graph = "$release-graph02/graph_trans-prod.exe"
    $frontend = "$release-feh01/l2trans.exe"
}
$runner = "$root/dev/acceptance/a4-wide/rows_set.py"
$result = & $driver --root $root sandbox-build --cwd $out -- $python -I -B $runner $manifest "$out/$Version" $stage $tool $frontend $runtime $graph "$baseline/tests/graph"
$receipt = $result | ConvertFrom-Json
$result
if ($receipt.exitCode -ne 0) { throw "Corpus runner failed, see $($receipt.log)" }
if ($Version -ne 'baseline') {
    $changes = @(foreach ($row in (Get-ChildItem -LiteralPath "$out/baseline" -Filter '*.verdict' | Sort-Object Name)) {
        $before = (Get-Content -LiteralPath $row.FullName -Raw).Trim()
        $after = (Get-Content -LiteralPath "$out/$Version/$($row.Name)" -Raw).Trim()
        if ($before -ne $after) { "$($row.BaseName)`t$before`t$after" }
    })
    $report = if ($Version -eq 'release') { "$out/$Version-changes.tsv" } else { "$out/changes.tsv" }
    [IO.File]::WriteAllText($report, ($changes -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
    "$($changes.Count) differing verdicts"
    $changes
}
