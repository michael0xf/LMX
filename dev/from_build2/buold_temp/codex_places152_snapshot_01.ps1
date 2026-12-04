$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskStage="$taskRepo/build/codex_operand_places_152"
$taskReceipt="$taskRepo/build/codex_operands151_terminal_10.inputs.sha256"
if(Test-Path -LiteralPath $taskStage){throw 'Do not replace existing WIP'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'One closed GCC pipeline'}
if((Get-FileHash -LiteralPath $taskReceipt).Hash -cne '661296483F5EE3725C598E8DBD53335D732060DF23DBAE753EAD8463BCC3E96D'){throw 'Need exact verified151 receipt'}
$taskPins=@{}
foreach($taskLine in [IO.File]::ReadLines($taskReceipt)){
 $taskPath=[IO.Path]::GetFullPath($taskLine.Substring(66))
 if([IO.Path]::GetFileName($taskPath) -ieq 'l2_driver_launch.err'){throw 'Forbidden basename BEFORE IO'}
 $taskPins[$taskPath]=$taskLine.Substring(0,64)
}
$taskPrior=Get-Content -LiteralPath "$taskRepo/build/codex_operands151_snapshot_01.json" -Raw|ConvertFrom-Json
if($taskPrior.Files.Count -ne 281){throw 'Need selected281 inventory'}
$taskSource=[IO.Path]::GetFullPath("$taskRepo/build/codex_operand_records_151")
$taskRows=@()
foreach($taskRow in $taskPrior.Files){
 $taskPath=[IO.Path]::GetFullPath($taskRow.Target)
 if([IO.Path]::GetFileName($taskPath) -ieq 'l2_driver_launch.err' -or -not $taskPath.StartsWith($taskSource+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Selected source scope BEFORE IO'}
 if(-not $taskPins.ContainsKey($taskPath) -or (Get-FileHash -LiteralPath $taskPath).Hash -cne $taskPins[$taskPath]){throw 'Changed verified151 source/header'}
 $taskTarget=[IO.Path]::GetFullPath($taskStage+$taskPath.Substring($taskSource.Length))
 New-Item -ItemType Directory -Path ([IO.Path]::GetDirectoryName($taskTarget)) -Force|Out-Null
 Copy-Item -LiteralPath $taskPath -Destination $taskTarget
 if((Get-FileHash -LiteralPath $taskTarget).Hash -cne $taskPins[$taskPath]){throw 'Copied bytes changed'}
 compact.exe /C /EXE:LZX /I /Q $taskTarget|Out-Null
 if((Get-FileHash -LiteralPath $taskTarget).Hash -cne $taskPins[$taskPath]){throw 'Compression changed bytes'}
 $taskRows+=@{Source=$taskPath;Target=$taskTarget;SourceSha256=$taskPins[$taskPath]}
}
[IO.File]::WriteAllText("$taskRepo/build/codex_places152_snapshot_01.json",(@{BaseMain='4b9fa159bbecb37fd155e13c242e7118bb98a6d3';ParentReceipt=$taskReceipt;Files=$taskRows;NoTreeScan=$true;NoDeletion=$true}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
Write-Output "Selected281 exact verified151 source/header inputs copied;151 remains frozen;152 WIP isolated in ordinary build directory"
