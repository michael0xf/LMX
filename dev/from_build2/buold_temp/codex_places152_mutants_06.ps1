$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskShared="$taskRepo/build/codex_operand_places_152";$taskOut="$taskRepo/build/codex_places152_mutants_06"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve actual value observations'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'One GCC pipeline'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
function Invoke-Value145([string]$Exe,[string[]]$Argv,[string]$Log,[string]$Cwd){
 $taskSaved=[Environment]::CurrentDirectory;Push-Location $Cwd
 try{[Environment]::CurrentDirectory=(Get-Location).Path;return Invoke-ProcBounded -Exe $Exe -Argv $Argv -TimeoutSec 180 -Log $Log}
 finally{[Environment]::CurrentDirectory=$taskSaved;Pop-Location}
}
function Archive-Value145([string]$Case,[string[]]$Names){
 if($Case -notmatch '^[a-z_]+$' -or $Names.Count -ne 4){throw 'Invalid exact executable group'}
 $taskDirectory=[IO.Path]::GetFullPath($taskOut);$taskArchive="$taskOut/$Case-executables.tar.xz";$taskLedger="$taskOut/$Case-executables.json"
 if(Test-Path -LiteralPath $taskArchive){throw 'Preserve archives'}
 $taskMembers=@()
 foreach($taskName in $Names){
  $taskPath=[IO.Path]::GetFullPath([IO.Path]::Combine($taskDirectory,$taskName))
  if([IO.Path]::GetDirectoryName($taskPath) -cne $taskDirectory -or $taskName -notmatch '^[a-z_]+-(native|forced)-(production|observed)\.exe$'){throw 'Outside exact executable group BEFORE IO'}
  $taskMembers+=@{Name=$taskName;Path=$taskPath;Sha256=(Get-FileHash -LiteralPath $taskPath).Hash}
 }
 [IO.File]::WriteAllText($taskLedger,(@{State='OriginalsRecorded';Archive=$taskArchive;Members=$taskMembers}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
 & tar.exe -cJf $taskArchive -C $taskDirectory @Names
 if($LASTEXITCODE -ne 0){throw 'Archive failed; originals remain'}
 foreach($taskMember in $taskMembers){
  $taskInfo=[Diagnostics.ProcessStartInfo]::new();$taskInfo.FileName='C:/Windows/System32/tar.exe';$taskInfo.Arguments='-xOf "'+$taskArchive+'" "'+$taskMember.Name+'"'
  $taskInfo.UseShellExecute=$false;$taskInfo.CreateNoWindow=$true;$taskInfo.RedirectStandardOutput=$true;$taskInfo.RedirectStandardError=$true
  $taskProc=[Diagnostics.Process]::new();$taskProc.StartInfo=$taskInfo
  if(-not $taskProc.Start()){throw 'Cannot verify archive'}
  $taskErr=$taskProc.StandardError.ReadToEndAsync();$taskDigest=[Security.Cryptography.SHA256]::Create()
  try{$taskHash=[BitConverter]::ToString($taskDigest.ComputeHash($taskProc.StandardOutput.BaseStream)).Replace('-','')}
  finally{$taskDigest.Dispose()}
  if(-not $taskProc.WaitForExit(60000) -or $taskProc.ExitCode -ne 0 -or $taskHash -cne $taskMember.Sha256){throw 'Archive member mismatch; originals remain'}
  $taskErrText=$taskErr.Result;$taskProc.Dispose()
 }
 foreach($taskMember in $taskMembers){
  if([IO.Path]::GetDirectoryName([IO.Path]::GetFullPath($taskMember.Path)) -cne $taskDirectory -or $taskMember.Name -notin $Names){throw 'Exact target scope changed'}
  if((Get-FileHash -LiteralPath $taskMember.Path).Hash -cne $taskMember.Sha256){throw 'Executable changed after verification'}
  Remove-Item -LiteralPath $taskMember.Path
 }
 [IO.File]::WriteAllText($taskLedger,(@{State='ExecutedFilesArchivedAndVerified';Archive=$taskArchive;ArchiveSha256=(Get-FileHash -LiteralPath $taskArchive).Hash;Members=$taskMembers;Recovery='tar.exe -xJf archive -C desired-directory';NoSourceOrLogRemoved=$true}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
}
$taskProduction="$taskRepo/build/codex_dispatch143_final_values_01/driver.o";$taskObserved="$taskRepo/build/codex_array144_walk_observe_02/observed-driver.o";$taskLib="$taskRepo/build/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o"
if((Get-FileHash -LiteralPath $taskProduction).Hash -cne 'C72CD47891E940F8A472A72A8AD17BE26976136430B51730704AFFBAD254DBE1'){throw 'Wrong production runtime'}
if((Get-FileHash -LiteralPath $taskObserved).Hash -cne 'FB4F2E5984A175C0C26C814069D409BFA58FB5072B0D90D78479EA1E96E4B99C'){throw 'Wrong diagnostic runtime'}
if((Get-FileHash -LiteralPath $taskLib).Hash -cne '1EDAE70A026B25652420E7ECD2FF8361D848D476B78CDC448A5DE0FEC55576D7'){throw 'Wrong libc object'}
$taskFlags=@('-pipe','-std=c99','-g','-O2','-fstrict-aliasing','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskShared/headers",'-I',"$taskRepo/build/codex_header98_source_control_06/includes",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskShared/src",'-I',"$taskRepo/build/l2_harness/codex_consumer49_full_01/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
# Preserve strict O2 code/type checks;omit/strip debug-only data for disk space.
$taskFlags=@($taskFlags|Where-Object {$_ -cne '-g'})
$taskHooks=@('-Dmain=l2_generated_main','-Dlmx_root_launch=l2_driver_root_launch','-Dlmx_merge_owned=l2_driver_merge_owned','-Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned','-Dlmx_merge_used_owned=l2_driver_merge_used_owned','-Dlmx_service_post=l2_driver_service_post')
$taskRows=@();$taskBuildRows=@();$taskReused=0;$taskFresh=0
$taskCases=@(@{Name='mixed';Source='codex_address148_mixed_drop_01.lm2';Prior=$false;ForcedBodies=10},@{Name='mapped';Source='codex_address148_mapped_drop_01.lm2';Prior=$false;ForcedBodies=1},@{Name='offsets';Source='codex_paths149_offsets_drop_01.lm2';Prior=$false;ForcedBodies=0})
foreach($taskCase in $taskCases){
 $taskGroup=@()
 foreach($taskMode in 'native','forced'){
  $taskName="$($taskCase.Name)-$taskMode";$taskExtra=@();if($taskMode -eq 'forced'){$taskExtra=@('--walk-methods')}
  $taskSource="$taskRepo/build/$($taskCase.Source)"
  foreach($taskPhase in @(@{Name='L2';Exe="$taskRepo/build/codex_places152_build_02/l2trans.exe";Args=($taskExtra+@($taskSource,'convert.lm2','primitive.lm2',"$taskOut/$taskName.lm1"));Cwd="$taskRepo/build/l2_harness/codex_consumer49_full_01/src"},@{Name='L1';Exe="$taskRepo/bin/l1trans.exe";Args=@("$taskOut/$taskName.lm1","$taskOut/$taskName.c");Cwd="$taskShared/src"})){
   $taskR=Invoke-Value145 $taskPhase.Exe $taskPhase.Args "$taskOut/$taskName.$($taskPhase.Name).log" $taskPhase.Cwd
   if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw "Actual $taskName $($taskPhase.Name) failed"}
  }
  $taskObject="$taskOut/$taskName.o";$taskReuse=$false
  if($taskCase.Prior){
   $taskOld="$taskRepo/build/codex_origin145_runtime_02/$taskName"
   $taskReuse=((Get-FileHash -LiteralPath "$taskOut/$taskName.lm1").Hash -ceq (Get-FileHash -LiteralPath "$taskOld.lm1").Hash -and (Get-FileHash -LiteralPath "$taskOut/$taskName.c").Hash -ceq (Get-FileHash -LiteralPath "$taskOld.c").Hash)
   if(-not $taskReuse){throw 'Inspect changed generated source before replacing prior unit evidence'}
   $taskObject="$taskOld.o";$taskReused++
  }else{
   $taskR=Invoke-Value145 'C:/Qt/Tools/mingw1310_64/bin/gcc.exe' ($taskFlags+$taskHooks+@('-c',"$taskOut/$taskName.c",'-o',$taskObject)) "$taskOut/$taskName.COMPILE.log" "$taskShared/src"
   if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Fresh strict O2 unit compile failed'}
   $taskFresh++
  }
  $taskBuildRows+=@{Case=$taskCase.Name;Mode=$taskMode;GeneratedL1Sha256=(Get-FileHash -LiteralPath "$taskOut/$taskName.lm1").Hash;GeneratedCSha256=(Get-FileHash -LiteralPath "$taskOut/$taskName.c").Hash;ReusedUnitObject=$taskReuse;Object=$taskObject;ObjectSha256=(Get-FileHash -LiteralPath $taskObject).Hash;BothL1AndCIdenticalToPrior=$taskReuse;Source=$taskSource;SourceSha256=(Get-FileHash -LiteralPath $taskSource).Hash}
  [IO.File]::WriteAllText("$taskOut/builds.json",($taskBuildRows|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
  foreach($taskRuntime in 'production','observed'){
   $taskRuntimeObject=$taskProduction;if($taskRuntime -eq 'observed'){$taskRuntimeObject=$taskObserved}
   $taskExe="$taskName-$taskRuntime.exe";$taskGroup+=$taskExe
   $taskR=Invoke-Value145 'C:/Qt/Tools/mingw1310_64/bin/gcc.exe' @($taskObject,$taskRuntimeObject,$taskLib,'-Wl,--strip-debug','-o',"$taskOut/$taskExe") "$taskOut/$taskName-$taskRuntime.LINK.log" "$taskShared/src"
   if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Actual runtime link failed'}
   foreach($taskRoot in 0){
    $taskArgs=@('0','entry','7');if($taskRoot){$taskArgs+=@('walkroot','1')}
    $taskR=Invoke-Value145 "$taskOut/$taskExe" $taskArgs "$taskOut/$taskName-$taskRuntime.RUN$taskRoot.log" "$taskShared/src"
    if(-not $taskR.Started -or $taskR.TimedOut){throw 'Need a terminal actual value observation'}
    $taskLoads=[regex]::Matches($taskR.Text,'array144 WALK_BODY').Count;$taskExpected=0
    if($taskRuntime -eq 'observed'){$taskExpected=$taskRoot;if($taskMode -eq 'forced'){$taskExpected+=$taskCase.ForcedBodies}}
    $taskOkay=($taskR.Code -eq 1 -and $taskLoads -eq $taskExpected)
    $taskRows+=@{Case=$taskCase.Name;Mode=$taskMode;Runtime=$taskRuntime;RootMode=$taskRoot;ActualExit=$taskR.Code;ActualBodyEntries=$taskLoads;ExpectedBodyEntries=$taskExpected;Success=$taskOkay;Exe=$taskExe;ExeSha256=(Get-FileHash -LiteralPath "$taskOut/$taskExe").Hash;ObjectSha256=(Get-FileHash -LiteralPath $taskObject).Hash;RuntimeSha256=(Get-FileHash -LiteralPath $taskRuntimeObject).Hash;Diagnostic=$taskR.Text;ReusedUnitObject=$taskReuse;FreshUnitCCompile=(-not $taskReuse)}
    [IO.File]::WriteAllText("$taskOut/results.json",($taskRows|ConvertTo-Json -Depth 5),[Text.UTF8Encoding]::new($false))
    if(-not $taskOkay){throw 'A counterfactual or actual walker entry count failed'}
   }
   $taskHash=(Get-FileHash -LiteralPath "$taskOut/$taskExe").Hash
   & compact.exe /C /EXE:LZX /I /Q "$taskOut/$taskExe"|Out-Null
   if((Get-FileHash -LiteralPath "$taskOut/$taskExe").Hash -cne $taskHash){throw 'Compression changed bytes'}
  }
 }
 Archive-Value145 $taskCase.Name $taskGroup
 Write-Output "$($taskCase.Name): production/observed native/forced root0 actual4 RUN1 counterfactual;actual method-body entry counts checked;four exact EXEs archived/recoverable"
}
$taskSummary=@{Programs=3;ActualRuns=$taskRows.Count;ExpectedFailures=@($taskRows|Where-Object Success).Count;ReusedUnitObjects=$taskReused;FreshStrictO2Units=$taskFresh;ActualNewL2L1Units=$taskBuildRows.Count;FreshProductionRuntime=$false;ObservedRuntimeOnlyAddsBodyEntryPrint=$true;ExeArchivesVerified=$true;AllPathClosure=$false;FullGate=$false}
[IO.File]::WriteAllText("$taskOut/summary.json",($taskSummary|ConvertTo-Json),[Text.UTF8Encoding]::new($false))
$taskSummary|ConvertTo-Json
exit 0
