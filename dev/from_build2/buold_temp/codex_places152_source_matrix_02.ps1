$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskOut="$taskRepo/build/codex_places152_source_matrix_02"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve source matrix observations'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
$taskReceipt="$taskRepo/build/codex_paths149_terminal_14.inputs.sha256"
if((Get-FileHash -LiteralPath $taskReceipt).Hash -cne '7FE4A6F3D7A55EBA94D672D4B6C552DA71E4FA06D09ED5B387578ED44BD321AB'){throw 'Wrong frozen144 receipt'}
$taskPins=[Collections.Generic.Dictionary[string,string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach($taskLine in [IO.File]::ReadLines($taskReceipt)){
 $taskPath=[IO.Path]::GetFullPath($taskLine.Substring(66))
 if([IO.Path]::GetFileName($taskPath) -ieq 'l2_driver_launch.err'){throw 'Forbidden basename before IO'}
 $taskPins[$taskPath]=$taskLine.Substring(0,64)
}
$taskVerified=[Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
function Assert-Matrix144Pin([string]$Path){
 $taskPath=[IO.Path]::GetFullPath($Path)
 if([IO.Path]::GetFileName($taskPath) -ieq 'l2_driver_launch.err'){throw 'Forbidden basename before IO'}
 if(-not $taskPins.ContainsKey($taskPath)){throw 'Missing actual input pin'}
 if($taskVerified.Add($taskPath) -and (Get-FileHash -LiteralPath $taskPath).Hash -cne $taskPins[$taskPath]){throw 'Actual frozen input changed'}
}
$taskInventoryPath="$taskRepo/build/codex_native122_values_03/inventory.json";$taskPriorPath="$taskRepo/build/codex_dispatch143_final_values_01/results.json"
Assert-Matrix144Pin $taskInventoryPath;Assert-Matrix144Pin $taskPriorPath
$taskInventory=Get-Content -LiteralPath $taskInventoryPath -Raw|ConvertFrom-Json
$taskPrior=Get-Content -LiteralPath $taskPriorPath -Raw|ConvertFrom-Json
if($taskInventory.Count -ne 85 -or $taskPrior.Count -ne 170){throw 'Need complete exact85/170 prior inventory'}
$taskRows=@();$taskUnit=0
foreach($taskCase in $taskInventory){
 foreach($taskArg in $taskCase.L2Args[0..($taskCase.L2Args.Count-2)]){
  if($taskArg.StartsWith('--')){continue};$taskPath=$taskArg
  if(-not [IO.Path]::IsPathRooted($taskPath)){$taskPath=Join-Path $taskCase.L2Cwd $taskPath}
  Assert-Matrix144Pin $taskPath
 }
 $taskOld=@($taskPrior|Where-Object {$_.Unit -eq $taskUnit})
 if($taskOld.Count -ne 2 -or $taskOld[0].GraphSha256 -cne $taskOld[1].GraphSha256){throw 'Incomplete actual paired143 result'}
 $taskOldGraph="$taskRepo/build/codex_dispatch143_final_values_01/unit$taskUnit.lm1";Assert-Matrix144Pin $taskOldGraph
 $taskGraph="$taskOut/unit$taskUnit.lm1";$taskArgs=@($taskCase.L2Args);$taskArgs[-1]=$taskGraph
 $taskSaved=[Environment]::CurrentDirectory;Push-Location $taskCase.L2Cwd
 try{
  [Environment]::CurrentDirectory=(Get-Location).Path
  $taskR=Invoke-ProcBounded -Exe "$taskRepo/build/codex_places152_build_02/l2trans.exe" -Argv $taskArgs -TimeoutSec 180 -Log "$taskOut/unit$taskUnit.log"
 }finally{[Environment]::CurrentDirectory=$taskSaved;Pop-Location}
 if(-not $taskR.Started -or $taskR.TimedOut){throw 'Need terminal actual translation'}
 if($taskR.Code -ne 0){$taskRows+=@{Unit=$taskUnit;ActualExit=$taskR.Code;Source=$taskCase.L2Args[0];Diagnostic=$taskR.Text;NoNewRuntimeEvidence=$true};[IO.File]::WriteAllText("$taskOut/results.json",($taskRows|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false));$taskUnit++;continue}
 $taskHash=(Get-FileHash -LiteralPath $taskGraph).Hash
 $taskSame=$taskHash -ceq $taskOld[0].GraphSha256
 $taskRows+=@{Unit=$taskUnit;ActualExit=$taskR.Code;Source=$taskCase.L2Args[0];GraphSha256=$taskHash;IdenticalToPublished143=$taskSame;NoNewRuntimeEvidence=$true;Args=$taskArgs;Cwd=$taskCase.L2Cwd}
 [IO.File]::WriteAllText("$taskOut/results.json",($taskRows|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
 & compact.exe /C /EXE:LZX /I /Q $taskGraph | Out-Null
 if((Get-FileHash -LiteralPath $taskGraph).Hash -cne $taskHash){throw 'Compression changed bytes'}
 $taskUnit++;if($taskUnit%10 -eq 0){Write-Output "Actual L2-only unchanged units=$taskUnit;not new C/runtime runs"}
}
$taskSummary=@{Units=$taskRows.Count;NewL2Runs=$taskRows.Count;AllGeneratedL1IdenticalToPublished143=(@($taskRows|Where-Object {-not $_.IdenticalToPublished143}).Count -eq 0);TranslationFailures=@($taskRows|Where-Object {$_.ActualExit -ne 0}).Count;ChangedL1Units=@($taskRows|Where-Object {$_.ActualExit -eq 0 -and -not $_.IdenticalToPublished143}).Count;InputPinsVerified=$taskVerified.Count;FreshRuntimeRuns=$false;Inherited143Runtime='162 GREEN + SAME8copyRED, not rerun here'}
[IO.File]::WriteAllText("$taskOut/summary.json",($taskSummary|ConvertTo-Json),[Text.UTF8Encoding]::new($false))
$taskSummary|ConvertTo-Json
exit 0
