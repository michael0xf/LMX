$root = 'C:/Nyasha_Planet/LMX'
$label = 'sol-call-scope-20261203-193021'
$stage = "$root/build2/opus-lw/stage-$label"
$tag = "opus-$label"
$graph = "$stage/$tag-graph02/graph_trans-prod.exe"
$dir = $PSScriptRoot
$code = Get-Content -LiteralPath "$dir/plain.lm3" -Raw
$inputs = [ordered]@{
    'plain' = $code
    'with-group' = $code.Replace('probe(@Holder\Item)', 'probe((@Holder\Item))')
    'grouped-path' = $code.Replace('probe(@Holder\Item)', '(@Holder)\Item\value')
}
$rows = @("name`tkind`tsource`tpin`tentry")
foreach ($sample in $inputs.Keys) {
    $source = "$dir/$sample.lm3"
    Set-Content -LiteralPath $source -Value $inputs[$sample] -NoNewline -Encoding utf8NoBOM
    $state = & "$root/build2/lmx_dev/native/lmx-dev.exe" --root $root sandbox-build --cwd $dir -- $graph 0 entry 0 -- check $source 2>&1
    $log = ($state | Where-Object { $_ -match '^sandbox-build log:' }) -replace '^sandbox-build log:\s*',''
    if (!$log) { throw $state }
    $output=Get-Content -LiteralPath $log -Raw
    $match=[regex]::Match($output,'(?ms)^GRAPH-AFTER-BEGIN\r?\n(.*?)^GRAPH-AFTER-END')
    if (!$match.Success) { throw "$sample $log" }
    $snapshot=$match.Groups[1].Value.Replace("`r`n","`n")
    if (!$snapshot.Contains('(int seen 0)')) { throw "$sample missing field seen" }
    Set-Content -LiteralPath "$dir/$sample.expected" -Value $snapshot.Replace('(int seen 0)','(int seen 7)') -NoNewline -Encoding utf8NoBOM
    $rows += "$sample`tgraph`ttests/graph/$sample.lm3`t0 1 0`t"
}
Set-Content -LiteralPath "$dir/rows.tsv" -Value $rows -Encoding utf8NoBOM
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
& "$root/build2/lmx_dev/native/lmx-dev.exe" --root $root sandbox-build --cwd $dir -- $python -I -B "$root/dev/acceptance/a4-wide/rows_set.py" "$dir/rows.tsv" "$dir/baseline" $stage "$stage/$tag-tool01/lmxtool-tool.exe" "$stage/$tag-feh01/l2trans.exe" "$stage/$tag-rt02" $graph $dir
Get-ChildItem "$dir/baseline" -Filter '*.verdict' | ForEach-Object { "$( $_.BaseName ) $(Get-Content -LiteralPath $_.FullName)" }
