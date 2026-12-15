param([Parameter(Mandatory=$true)][string] $Label)

$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/opus-lw/stage-$Label"
$prefix = "$stage/opus-$Label"
$graph = "$prefix-graph02/graph_trans-prod.exe"
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$out = "$PSScriptRoot/static-admission-release-$Label"
$kit = "$root/dev/pointer_forms/codex/p2911"
& $python -I -B "$kit/check_system_check.py" $graph $out
if ($LASTEXITCODE -ne 0) { throw "System check failed, see $out/results.tsv" }

$fixtures = "$out/modes"
$modeOut = "$out/modes-run"
$suite = "$root/dev/acceptance/a4-wide/rows_set.py"
$result = & $driver --root $root sandbox-build --cwd $fixtures -- $python -I -B $suite "$fixtures/rows.tsv" $modeOut $stage "$prefix-tool01/lmxtool-tool.exe" "$prefix-feh01/l2trans.exe" "$prefix-rt02" $graph $fixtures
$receipt = $result | ConvertFrom-Json
if ($receipt.exitCode -ne 0) { throw "Mode runner failed, see $($receipt.log)" }
$files = @(Get-ChildItem -LiteralPath $modeOut -Filter '*.verdict' | Sort-Object Name)
if ($files.Count -ne ((Get-Content "$fixtures/rows.tsv").Count - 1)) { throw 'Incomplete execution receipts' }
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
"$($files.Count - $failures.Count)/$($files.Count) matched in interp, native, forced"
if ($failures.Count) { throw ($failures -join ', ') }

& $python -I -B "$kit/check_explicit_call_preflight.py" $graph "$out/explicit-call-preflight"
if ($LASTEXITCODE -ne 0) { throw 'Explicit call preflight regressed' }
& "$PSScriptRoot/verify-scope.ps1" -Label $Label
if ($LASTEXITCODE -ne 0) { throw 'Existing declaration and call regression checks failed' }
