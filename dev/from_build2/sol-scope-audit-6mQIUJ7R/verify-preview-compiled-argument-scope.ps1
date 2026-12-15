param(
    [Parameter(Mandatory=$true)][string] $Label,
    [switch] $BoundaryRows
)
$root = 'C:/Nyasha_Planet/LMX'
$kit = "$root/dev/pointer_forms/codex/p2911"
$grouping = "$root/steps/witnesses/expression-grouping-20261203"
$stage = "$PSScriptRoot/compiled-args-v4-rt01-preview-v2/closure"
$tag = "opus-$Label"
$graph = "$stage/$tag-graph02/graph_trans-prod.exe"
if (!(Test-Path -LiteralPath $graph -PathType Leaf)) { throw "Missing $graph" }
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$out = "$PSScriptRoot/preview-controls-$Label"
New-Item -ItemType Directory -Path $out -ErrorAction Stop | Out-Null
$checks = @(
    @{ Name='declaration-scope'; Script="$kit/check_scope.py"; Extra=@() },
    @{ Name='call-sources'; Script="$kit/check_call_sources.py"; Extra=@() },
    @{ Name='call-chain'; Script="$kit/check_call_sources.py"; Extra=@('--chain') },
    @{ Name='selected-admission'; Script="$kit/check_selected_admission.py"; Extra=@() },
    @{ Name='emitted-methods'; Script="$kit/check_emitted_methods.py"; Extra=@() },
    @{ Name='transitive-emission'; Script="$PSScriptRoot/transitive-emission/check.py"; Extra=@() },
    @{ Name='call-arguments'; Script="$grouping/check_call_argument_segments.py"; Extra=@() },
    @{ Name='operator-boundaries'; Script="$grouping/check_operator_boundaries.py"; Extra=@() }
)
[int]$failures = 0
foreach ($check in $checks) {
    $extra = $check.Extra
    & $python -I -B $check.Script @extra $graph "$out/$($check.Name)" 2>&1 | Tee-Object -FilePath "$out/$($check.Name).log"
    $status = $LASTEXITCODE
    if ($status -ne 0) { $failures++ }
    "{0}`t{1}" -f $check.Name,$status | Add-Content -LiteralPath "$out/case-status.tsv" -Encoding utf8NoBOM
}
if ($BoundaryRows) {
    foreach ($suite in @('address-native-controls','address-additional','selected-native-controls')) {
        $fixtures = "$PSScriptRoot/$suite"
        & "$root/build2/lmx_dev/native/lmx-dev.exe" --root $root sandbox-build --cwd $out -- $python -I -B "$root/dev/acceptance/a4-wide/rows_set.py" "$fixtures/rows.tsv" "$out/$suite" $stage "$stage/$tag-tool01/lmxtool-tool.exe" "$stage/$tag-feh01/l2trans.exe" "$stage/$tag-rt02" $graph $fixtures
        if ($LASTEXITCODE -ne 0) { $failures++ }
        $verdicts = Get-ChildItem "$out/$suite" -Filter '*.verdict' -ErrorAction SilentlyContinue
        if ($verdicts.Count -ne ((Get-Content "$fixtures/rows.tsv").Count - 1)) { $failures++ }
        foreach ($verdict in $verdicts) {
            $value = Get-Content -LiteralPath $verdict.FullName
            "{0}`t{1}" -f $verdict.BaseName,$value | Tee-Object -FilePath "$out/$suite.tsv" -Append
            if ($value -notmatch '^exit 0 \| interp=PASS native=PASS forced=PASS') { $failures++ }
        }
    }
}
Get-Content -LiteralPath "$out/case-status.tsv"
exit [int]($failures -ne 0)

