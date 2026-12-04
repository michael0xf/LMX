$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskStage="$taskRepo/build/codex_operand_places_152";$taskOut="$taskRepo/build/codex_places152_controls_05"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve actual controls'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'One GCC pipeline'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
$taskFlags=@('-pipe','-std=c99','-g','-O0','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskStage/headers",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskStage/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskFlags=@($taskFlags|Where-Object {$_ -cne '-g'})
$taskDefine='-DL2_FRONTEND_SOURCE="'+$taskRepo+'/build/codex_places152_build_02/frontend.c"'
$taskRows=@()
foreach($taskCase in @(@{Name='common420';Source='codex_path142_common_test_01.c';Flags=@('-DPATH142_COMMON=1');Oracle='common machine INDEX: 420 checks, 0 failures'},@{Name='dispatch200';Source='codex_dispatch143_count_test_04.c';Flags=@('-DDISPATCH143_CURRENT=1','-finstrument-functions');Oracle='one INDEX dispatch: 200 checks, 0 failures'})){
 $taskName=$taskCase.Name
 $taskR=Invoke-ProcBounded -Exe 'C:/Qt/Tools/mingw1310_64/bin/gcc.exe' -Argv ($taskFlags+$taskCase.Flags+@($taskDefine,"$taskRepo/build/$($taskCase.Source)","$taskRepo/build/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o",'-o',"$taskOut/$taskName.exe")) -TimeoutSec 180 -Log "$taskOut/$taskName.COMPILE.log"
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Control strict compile failed'}
 $taskR=Invoke-ProcBounded -Exe "$taskOut/$taskName.exe" -Argv @() -TimeoutSec 60 -Log "$taskOut/$taskName.RUN.log"
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0 -or $taskR.Text -notmatch [regex]::Escape($taskCase.Oracle)){throw 'Actual unchanged control failed'}
 $taskRows+=@{Name=$taskName;ActualExit=$taskR.Code;Oracle=$taskCase.Oracle;Diagnostic=$taskR.Text}
 Write-Output $taskCase.Oracle
 $taskHash=(Get-FileHash -LiteralPath "$taskOut/$taskName.exe").Hash
 & compact.exe /C /EXE:LZX /I /Q "$taskOut/$taskName.exe" | Out-Null
 if((Get-FileHash -LiteralPath "$taskOut/$taskName.exe").Hash -cne $taskHash){throw 'Compression changed bytes'}
}
$taskSaved=[Environment]::CurrentDirectory;Push-Location "$taskRepo/build/l2_harness/codex_consumer49_full_01/src"
try{
 [Environment]::CurrentDirectory=(Get-Location).Path
 foreach($taskName in 'levels','value'){
  $taskSource="$taskRepo/dev/l2src_sandbox/tests/unit_array_binding_$($taskName)_refused.lm2"
  $taskR=Invoke-ProcBounded -Exe "$taskRepo/build/codex_places152_build_02/l2trans.exe" -Argv @($taskSource,'convert.lm2','primitive.lm2',"$taskOut/$taskName.lm1") -TimeoutSec 60 -Log "$taskOut/$taskName.log"
  $taskOracle="a binding's levels are not the value's";if($taskName -eq 'value'){$taskOracle='an Array binding needs an Array value'}
  if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 1 -or $taskR.Text -notmatch [regex]::Escape($taskOracle)){throw 'Legitimate mismatch must still refuse'}
  $taskRows+=@{Name=$taskName;ActualExit=$taskR.Code;Oracle=$taskOracle;Diagnostic=$taskR.Text}
  Write-Output "Legitimate $taskName mismatch remains a located CHECK refusal"
 }
}finally{[Environment]::CurrentDirectory=$taskSaved;Pop-Location}
[IO.File]::WriteAllText("$taskOut/results.json",($taskRows|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
exit 0
