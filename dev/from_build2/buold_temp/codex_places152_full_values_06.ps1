$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskStage="$taskRepo/build/codex_operand_places_152";$taskBuild="$taskRepo/build/codex_places152_build_02";$taskOut="$taskRepo/build/codex_places152_full_values_06"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve complete runtime attempt'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'One GCC pipeline'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
function Invoke-Full151([string]$Exe,[string[]]$Argv,[string]$Log,[string]$Cwd){
 $taskSaved=[Environment]::CurrentDirectory;Push-Location $Cwd
 try{[Environment]::CurrentDirectory=(Get-Location).Path;return Invoke-ProcBounded -Exe $Exe -Argv $Argv -TimeoutSec 180 -Log $Log}
 finally{[Environment]::CurrentDirectory=$taskSaved;Pop-Location}
}
function Archive-Full151([int]$Unit){
 $taskDir=[IO.Path]::GetFullPath($taskOut);$taskArchive="$taskOut/unit$Unit-artifacts.tar.xz";$taskLedger="$taskOut/unit$Unit-artifacts.json"
 $taskNames=@("unit$Unit.c","unit$Unit.o","unit$Unit.exe");$taskMembers=@()
 foreach($taskName in $taskNames){
  $taskPath=[IO.Path]::GetFullPath("$taskOut/$taskName")
  if([IO.Path]::GetDirectoryName($taskPath) -cne $taskDir -or $taskName -notmatch '^unit[0-9]+\.(c|o|exe)$'){throw 'Exact generated artifact scope BEFORE IO'}
  $taskMembers+=@{Name=$taskName;Path=$taskPath;Sha256=(Get-FileHash -LiteralPath $taskPath).Hash}
 }
 [IO.File]::WriteAllText($taskLedger,(@{State='OriginalsRecorded';Archive=$taskArchive;Members=$taskMembers}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
 & tar.exe -cJf $taskArchive -C $taskOut @taskNames
 if($LASTEXITCODE -ne 0){throw 'Archive failed;all original files retained'}
 foreach($taskMember in $taskMembers){
  $taskInfo=[Diagnostics.ProcessStartInfo]::new();$taskInfo.FileName='C:/Windows/System32/tar.exe';$taskInfo.Arguments='-xOf "'+$taskArchive+'" "'+$taskMember.Name+'"'
  $taskInfo.UseShellExecute=$false;$taskInfo.CreateNoWindow=$true;$taskInfo.RedirectStandardOutput=$true;$taskInfo.RedirectStandardError=$true
  $taskProc=[Diagnostics.Process]::new();$taskProc.StartInfo=$taskInfo
  if(-not $taskProc.Start()){throw 'Cannot verify archived byte stream'}
  $taskErr=$taskProc.StandardError.ReadToEndAsync();$taskDigest=[Security.Cryptography.SHA256]::Create()
  try{$taskHash=[BitConverter]::ToString($taskDigest.ComputeHash($taskProc.StandardOutput.BaseStream)).Replace('-','')}finally{$taskDigest.Dispose()}
  if(-not $taskProc.WaitForExit(60000) -or $taskProc.ExitCode -ne 0 -or $taskHash -cne $taskMember.Sha256){throw 'Archive mismatch;originals retained'}
  $taskErrText=$taskErr.Result;$taskProc.Dispose()
 }
 foreach($taskMember in $taskMembers){
  if([IO.Path]::GetDirectoryName($taskMember.Path) -cne $taskDir -or $taskMember.Name -notin $taskNames){throw 'Validated exact unlink target'}
  if((Get-FileHash -LiteralPath $taskMember.Path).Hash -cne $taskMember.Sha256){throw 'Changed original before unlink'}
  Remove-Item -LiteralPath $taskMember.Path
 }
 [IO.File]::WriteAllText($taskLedger,(@{State='ExecutedFilesArchivedAndVerified';Archive=$taskArchive;ArchiveSha256=(Get-FileHash -LiteralPath $taskArchive).Hash;Members=$taskMembers;Recovery='tar.exe -xJf archive -C desired-directory';OnlyExactGeneratedDuplicatesRemoved=$true}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
}
if((Get-FileHash -LiteralPath "$taskBuild/frontend.c").Hash -cne 'FD287136C92BA88CB77888C4129C88404D2519E4BF3458A36404E83C71298E0C'){throw 'Wrong frontend bytes'}
if((Get-FileHash -LiteralPath "$taskBuild/l2trans.exe").Hash -cne '713B908B6FEDA9F023297CB45BA1EED3E56E70E575F07BFA716F96030E91FFAF'){throw 'Wrong actual frontend'}
$taskMatrix=Get-Content -LiteralPath "$taskRepo/build/codex_places152_source_matrix_02/results.json" -Raw|ConvertFrom-Json
$taskInventory=Get-Content -LiteralPath "$taskRepo/build/codex_native122_values_03/inventory.json" -Raw|ConvertFrom-Json
$taskPrior=Get-Content -LiteralPath "$taskRepo/build/codex_dispatch143_final_values_01/results.json" -Raw|ConvertFrom-Json
if($taskMatrix.Count -ne 85 -or @($taskMatrix|Where-Object {$_.ActualExit -ne 0}).Count -or $taskInventory.Count -ne 85 -or $taskPrior.Count -ne 170){throw 'Exact current85 and prior170 required'}
$taskGcc='C:/Qt/Tools/mingw1310_64/bin/gcc.exe'
# Omit only debug symbols to fit the preserved artifact set on this disk.
# C99,O2,strict aliasing and all warning/error flags are unchanged.
$taskFlags=@('-pipe','-std=c99','-O2','-fstrict-aliasing','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskStage/headers",'-I',"$taskRepo/build/codex_header98_source_control_06/includes",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskStage/src",'-I',"$taskRepo/build/l2_harness/codex_consumer49_full_01/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskRuntimeC="$taskRepo/build/codex_dispatch143_build_05/driver.c";$taskRuntime="$taskOut/driver.o";$taskLib="$taskRepo/build/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o"
if((Get-FileHash -LiteralPath $taskRuntimeC).Hash -cne '471F364A15F60AE25B56E31D06EFB24D1560DAF198CA401B8C617B30B09375D9'){throw 'Runtime source changed'}
if((Get-FileHash -LiteralPath $taskLib).Hash -cne '1EDAE70A026B25652420E7ECD2FF8361D848D476B78CDC448A5DE0FEC55576D7'){throw 'libc object changed'}
$taskR=Invoke-Full151 $taskGcc ($taskFlags+@('-c',$taskRuntimeC,'-o',$taskRuntime)) "$taskOut/runtime.COMPILE.log" "$taskStage/src"
if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Fresh runtime C compile failed'}
$taskRuntimeHash=(Get-FileHash -LiteralPath $taskRuntime).Hash
compact.exe /C /EXE:LZX /I /Q $taskRuntime|Out-Null
if((Get-FileHash -LiteralPath $taskRuntime).Hash -cne $taskRuntimeHash){throw 'Compression changed bytes'}
$taskResults=@();$taskUnit=0
foreach($taskCase in $taskInventory){
 $taskGraph="$taskOut/unit$taskUnit.lm1";$taskC="$taskOut/unit$taskUnit.c";$taskObject="$taskOut/unit$taskUnit.o";$taskExe="$taskOut/unit$taskUnit.exe"
 $taskSourceGraph="$taskRepo/build/codex_places152_source_matrix_02/unit$taskUnit.lm1"
 if((Get-FileHash -LiteralPath $taskSourceGraph).Hash -cne $taskMatrix[$taskUnit].GraphSha256){throw 'Current translated L1 changed'}
 Copy-Item -LiteralPath $taskSourceGraph -Destination $taskGraph
 if((Get-FileHash -LiteralPath $taskGraph).Hash -cne $taskMatrix[$taskUnit].GraphSha256){throw 'Literal current L1 copy changed'}
 compact.exe /C /EXE:LZX /I /Q $taskGraph|Out-Null
 foreach($taskPhase in @(
  @{Name='L1';Exe="$taskRepo/bin/l1trans.exe";Args=@($taskGraph,$taskC)},
  @{Name='COMPILE';Exe=$taskGcc;Args=($taskFlags+@($taskCase.Hooks)+@('-c',$taskC,'-o',$taskObject))},
  @{Name='LINK';Exe=$taskGcc;Args=@($taskObject,$taskRuntime,$taskLib,'-o',$taskExe)}
 )){
  $taskR=Invoke-Full151 $taskPhase.Exe $taskPhase.Args "$taskOut/unit$taskUnit.$($taskPhase.Name).log" "$taskStage/src"
  if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw "Fresh actual $($taskPhase.Name) failure unit$taskUnit"}
 }
 $taskGraphHash=(Get-FileHash -LiteralPath $taskGraph).Hash;$taskCHash=(Get-FileHash -LiteralPath $taskC).Hash;$taskObjectHash=(Get-FileHash -LiteralPath $taskObject).Hash;$taskExeHash=(Get-FileHash -LiteralPath $taskExe).Hash
 $taskBindings=@(Select-String -LiteralPath $taskGraph -Pattern 'l2_entry_leaf\\native:.*l2_m[0-9]+_tr').Count
 foreach($taskOld in @($taskPrior|Where-Object {$_.Unit -eq $taskUnit})){
  if($taskBindings -ne $taskOld.MachineBindings){throw "Native eligibility changed at unit$taskUnit;inspect rather than weaken coverage oracle"}
  $taskR=Invoke-Full151 $taskExe @($taskOld.Args) "$taskOut/run$($taskResults.Count).log" $taskOld.Cwd
  if(-not $taskR.Started -or $taskR.TimedOut){throw 'Terminal actual RUN required'}
  $taskSuccess=$taskR.Code -eq 0
  if($taskOld.Success){$taskSuccess=$taskSuccess -and $taskR.Text -match ("l2_eternal_driver: "+$taskOld.Checks+" checks, 0 roots")}
  $taskResults+=@{Case=$taskOld.Case;Unit=$taskUnit;ActualExit=$taskR.Code;OldExit=$taskOld.ActualExit;Success=$taskSuccess;OldSuccess=$taskOld.Success;Checks=$taskOld.Checks;Args=@($taskOld.Args);Cwd=$taskOld.Cwd;GraphSha256=$taskGraphHash;CSha256=$taskCHash;ObjectSha256=$taskObjectHash;ExeSha256=$taskExeHash;RuntimeSha256=$taskRuntimeHash;MachineBindings=$taskBindings;FreshL1CCompile=$true;LiteralSourceMatrix02L1=$true}
  [IO.File]::WriteAllText("$taskOut/results.json",($taskResults|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
  if($taskOld.Success -and -not $taskSuccess){throw "Actual value regression:$($taskOld.Case)"}
  if($taskR.Code -ne $taskOld.ActualExit){throw "Changed value result:$($taskOld.Case);inspect,do not change oracle"}
 }
 Archive-Full151 $taskUnit
 $taskUnit++;if($taskUnit%10 -eq 0){Write-Output "Fresh152 units=$taskUnit;actual RUN=$($taskResults.Count);same prior oracles;archive streams verified"}
}
$taskSummary=@{Units=$taskUnit;ActualRuns=$taskResults.Count;Green=@($taskResults|Where-Object Success).Count;Red=@($taskResults|Where-Object {-not $_.Success}).Count;FreshStrictO2Units=$taskUnit;FreshRuntimeCCompile=$true;LiteralCurrentSourceMatrix02=$true;AllPriorExitCodesAndNativeBindingsUnchanged=$true;VerifiedGeneratedArtifactsArchives=$taskUnit;FullKernelGate=$false;AllPathClosure=$false}
[IO.File]::WriteAllText("$taskOut/summary.json",($taskSummary|ConvertTo-Json),[Text.UTF8Encoding]::new($false))
$taskSummary|ConvertTo-Json
exit 0
