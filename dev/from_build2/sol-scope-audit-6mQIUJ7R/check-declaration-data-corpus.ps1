param([Parameter(Mandatory = $true)][string] $Label, [string] $ComponentsLabel = $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$base = 's5-expression-writes-20261203-231536'
$reference = "$root/build2/opus-lw/stage-$base"
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$components = "$root/build2/opus-lw/stage-$ComponentsLabel/opus-$ComponentsLabel"
$suite = "$root/dev/acceptance/a4-wide"
$out = "$PSScriptRoot/declaration-data-corpus"
$manifest = "$out/rows.tsv"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source

if (-not (Test-Path -LiteralPath $manifest)) {
    New-Item -ItemType Directory -Path $out | Out-Null
    $parts = @(Get-ChildItem -LiteralPath $suite -Filter 'graph-full-*.tsv' | Sort-Object Name)
    $rows = @(Get-Content -LiteralPath $parts[0].FullName -TotalCount 1)
    $rows += @(foreach ($part in $parts) {
        Get-Content -LiteralPath $part.FullName | Select-Object -Skip 1 | Where-Object { $_ -cmatch '^(declarg_|declsel_|actual_|arg_|fn_call_|named_actual_)' }
    })
    [IO.File]::WriteAllText($manifest, ($rows -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
}

$result = & $driver --root $root sandbox-build --cwd $out -- $python -I -B "$suite/rows_set.py" $manifest "$out/$Label" $stage "$components-tool01/lmxtool-tool.exe" "$components-feh01/l2trans.exe" "$components-rt02" "$prefix-graph02/graph_trans-prod.exe" "$reference/tests/graph"
$receipt = $result | ConvertFrom-Json
$result
if ($receipt.exitCode -ne 0) { throw "Corpus runner failed, see $($receipt.log)" }

$count = @(Get-ChildItem -LiteralPath "$out/$Label" -Filter '*.verdict').Count
if ($count -ne ((Get-Content -LiteralPath $manifest).Count - 1)) { throw "Incomplete corpus, $count verdicts" }
"$count verdicts"
if ($Label -ne $base) {
    $changes = @(foreach ($file in (Get-ChildItem -LiteralPath "$out/$base" -Filter '*.verdict' | Sort-Object Name)) {
        $old = (Get-Content -LiteralPath $file.FullName -Raw).Trim()
        $new = (Get-Content -LiteralPath "$out/$Label/$($file.Name)" -Raw).Trim()
        if ($old -cne $new) { "$($file.BaseName)`t$old`t$new" }
    })
    [IO.File]::WriteAllText("$out/$Label-changes.tsv", ($changes -join [char]10) + [char]10, [Text.UTF8Encoding]::new($false))
    "$($changes.Count) differing verdicts"
    $changes
}
