param([string] $Stage, [string] $Label, [string] $Output)

$root = 'C:/Nyasha_Planet/LMX'
$driver = "$root/build2/lmx_dev/native/lmx-dev.exe"
$python = (Get-Command python -CommandType Application | Select-Object -First 1).Source
$graph = "$PSScriptRoot/$Stage/$Label/graph_trans-prod.exe"
$out = "$PSScriptRoot/$Output"
if (!(Test-Path -LiteralPath $graph -PathType Leaf)) { throw "Missing $graph" }
New-Item -ItemType Directory -Path $out -ErrorAction Stop | Out-Null

$fixture = "$PSScriptRoot/verify-next-expression-forms.py"
$oldFixture = "$root/steps/witnesses/expression-grouping-20261203/check_expression_sequences.py"
$json = & $driver --root $root sandbox-build --cwd $out -- $python -I -B $fixture $graph "$out/new"
$receipt = $json | ConvertFrom-Json
$receipt | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath "$out/sandbox-new.json"
Get-Content -LiteralPath "$out/new/results.tsv"
& $python -I -B $oldFixture $graph "$out/previous"
$previousStatus = $LASTEXITCODE
$rows = Import-Csv -Delimiter "`t" -LiteralPath "$out/previous/results.tsv"
$rows | Group-Object verdict | Select-Object Name,Count
$rows | Where-Object verdict -ne 'PASS' | Format-Table
if ($receipt.exitCode -ne 0 -or $previousStatus -ne 0) { exit 1 }
