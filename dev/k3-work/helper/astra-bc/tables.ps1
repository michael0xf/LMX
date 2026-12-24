# helper astra-bc (24 December 2026): builds the claim B and claim C tables from the replay output (application.json)
# of the review's default run. Reads the file over the WSL share; starts no WSL process. ASCII output only.
param(
  [string]$Json = '//wsl.localhost/Ubuntu/tmp/k3-helper-astra-bc/tree/application.json',
  [string]$Program23 = '90d763656f87b843c3f85c9ff5a7602dc7ed84bbb9b9ad8a7149170cae60665a',
  [string]$Program24 = '0113b140ec2f9ba07906c4c9c7b86f608180256cfaea771e51a6d19f42491906'
)
$d = Get-Content -Raw -Encoding UTF8 -LiteralPath $Json | ConvertFrom-Json
function Disk-Value([string]$h) {
  if ($h -eq $Program23) { return '23' }
  if ($h -eq $Program24) { return '24' }
  return 'unknown'
}
"== top-level keys: " + (($d.PSObject.Properties.Name) -join ', ')
"== claim B"
foreach ($step in @('original', 'editAfter', 'editBefore')) {
  $s = $d.$step
  if ($null -eq $s) { "$step : missing"; continue }
  if ($s.PSObject.Properties.Name -contains 'refused') { "$step : REFUSED: $($s.refused)"; continue }
  $edge = $s.edge
  $files = @($s.database_hash.items | ForEach-Object { $_.path + '=' + $_.sha256.Substring(0, 12) })
  $nodes = @($s.value.items | ForEach-Object { $_.value })
  "step=$step | disk(program.lm2)=$(Disk-Value $s.source_hash) | source_sha=$($s.source_hash.Substring(0,12))"
  "   node literal values=[$($nodes -join ', ')] | value.staleFiles=$($s.value.staleFiles) | value.result=$($s.value.result)"
  "   DB file rows: $($files -join ' ; ') | database_hash.staleFiles=$($s.database_hash.staleFiles)"
  "   edge.stale=$($edge.stale) | edge.result=$($edge.result) | edge has staleFiles key: $($edge.PSObject.Properties.Name -contains 'staleFiles') | edge keys: $($edge.PSObject.Properties.Name -join ',')"
  "   edge.items: $($edge.items | ConvertTo-Json -Depth 5 -Compress)"
  "   edge.producerSha256=$($edge.producerSha256) | value.producerSha256=$($s.value.producerSha256)"
}
"== claim C (version_check)"
foreach ($v in $d.version_check) {
  "start=$($v.start) before=$($v.before) error=[$($v.error)] after=$($v.after) finish=$($v.finish)"
}
