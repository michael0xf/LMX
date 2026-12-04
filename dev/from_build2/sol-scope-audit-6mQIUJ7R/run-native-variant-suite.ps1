param(
    [Parameter(Mandatory=$true)][string]$Label,
    [Parameter(Mandatory=$true)][string]$Receipt
)

$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path.Replace('\','/')
$job = "$root/build2/sol-scope-audit-6mQIUJ7R"
$reference = "$root/build2/opus-lw/stage-$Label"
$copy = "$job/$Receipt/stage"
$null = New-Item -Path $copy -ItemType Directory
Copy-Item -LiteralPath "$reference/src", "$reference/headers" -Destination $copy -Recurse

$base = "$root/build2/codex_fix250generationchain01/cold-candidate48/full48/g2/frontend"
$rt = "$reference/opus-$Label-rt02"
$tool = "$reference/opus-$Label-tool01/lmxtool-tool.exe"
$frontend = "$reference/opus-$Label-feh01/l2trans.exe"
$list = "$job/$Receipt/controls.tsv"
$rows = New-Object System.Collections.Generic.List[string]
$test = "$root/dev/pointer_forms/codex/p2911/native-variant-dispatch.lm2"
$rows.Add((@('machine', $test, '0', 'nf', 'native_variant_dispatch') -join [char]9))
$existing = 'native_descriptor_storage', 'execution_gc_roots', 'exact_scalar_storage', 'common_numeric_value'
foreach ($row in Get-Content -LiteralPath "$reference/tests/full-suite.tsv") {
    $fields = $row.Split([char]9)
    if ($fields[0] -eq 'machine' -and $existing -contains [IO.Path]::GetFileNameWithoutExtension($fields[1])) {
        $fields[1] = "$reference/tests/$($fields[1])"
        $rows.Add(($fields -join [char]9))
    }
}
if ($rows.Count -ne $existing.Count + 1) {
    throw "Missing machine rows in $reference/tests/full-suite.tsv"
}
Set-Content -LiteralPath $list -Value $rows -Encoding utf8NoBOM
& "$root/build2/lmx_dev/native/lmx-dev.exe" --root $root sandbox-build --cwd $copy -- $tool 0 entry 0 -- suite $list $root $copy $base $frontend "$rt/driver.o" "$job/$Receipt/run" "$rt/driver-observe.o"
exit $LASTEXITCODE
