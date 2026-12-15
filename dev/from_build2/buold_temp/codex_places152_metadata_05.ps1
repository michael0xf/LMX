$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX'
$taskStage="$taskRepo/build/codex_operand_places_152"
$taskOut="$taskRepo/build/codex_places152_metadata_05"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve each110 compiler/test invocation'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'Only one GCC pipeline'}
if((Get-FileHash -LiteralPath "$taskStage/src/l2src/l2trans.lm1").Hash -cne 'CE83F29FE86CB3C252811FF979B2E261C21BCCDFB90BA06649C6005C2AD05F9E'){throw 'Unexpected152 build02 source bytes'}
# One profile is compiled/run at a time and its closed EXE compressed with
# SHA preserved before the next. Actual previous complete profiles use
# about11MB compressed plus one transient GCC output. -pipe avoids a second
# temporary assembly file;16MB is a bounded resource preflight, not an oracle.
# No assertion, expected result or source byte is changed.
if([IO.DriveInfo]::new('C:\').AvailableFreeSpace -lt 16MB){throw 'Insufficient space for a bounded frontend/profile build'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
$taskFlags=@('-pipe','-std=c99','-g','-O0','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskStage/headers",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskStage/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskGcc='C:/Qt/Tools/mingw1310_64/bin/gcc.exe'
$taskLib="$taskRepo/build/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o"
$taskFlags=@($taskFlags|Where-Object {$_ -cne '-g'})
$taskDefine='-DL2_FRONTEND_SOURCE="'+$taskRepo+'/build/codex_places152_build_02/frontend.c"'
$taskCases=@(
 @{Name='cursor';Source="$taskRepo/tools/l2_use_roots_cursor_test.c";Oracle='bound source roots/cursors: 32 checks, 0 failures'},
 @{Name='roles';Source="$taskRepo/tools/l2_use_roles_test.c";Oracle='source-use roles: 24 checks, 0 failures'},
 @{Name='ports';Source="$taskRepo/tools/l2_use_receiver_ports_test.c";Oracle='bound receiver ports: 31 checks, 0 failures'},
 @{Name='pair';Source="$taskRepo/build/codex_pair74_test_01.c";Oracle='typed pair plan: 65 checks, 0 failures'},
 @{Name='scope';Source="$taskRepo/build/codex_consumer66_scope_test_02.c";Oracle='Consumer equations: 42 checks, 0 failures'},
 @{Name='projection';Source="$taskRepo/build/codex_source96_projection_test_01.c";Oracle='resolved source projection: 13 checks, 0 failures'},
 @{Name='retained';Source="$taskRepo/build/codex_source99_retained_path_test_01.c";Oracle='retained typed source path: 17 checks, 0 failures'},
 @{Name='verdict';Source="$taskRepo/build/codex_source100_verdict_test_01.c";Oracle='bound source verdict: 16 checks, 0 failures'},
 @{Name='query';Source="$taskRepo/build/codex_source103_query_test_02.c";Oracle='prepared query source: 16 checks, 0 failures'},
 @{Name='root_model';Source="$taskRepo/build/codex_root110_model_test_02.c";Oracle='bound whole Model anchor: 32 checks, 0 failures'},
 @{Name='status';Source="$taskRepo/build/codex_source101_status_test_01.c";Oracle='source query status: 10 checks, 0 failures'},
 @{Name='physical_origin';Source="$taskRepo/build/codex_copy109_token_test_02.c";Oracle='current physical token: 18 checks, 0 failures'},
 @{Name='effects';Source="$taskRepo/build/codex_effect104_scan_test_02.c";Oracle='single effects path: '}
)
foreach($taskCase in $taskCases){
 $taskName=$taskCase.Name
 Copy-Item -LiteralPath $taskCase.Source -Destination "$taskOut/$taskName.c"
 $taskR=Invoke-ProcBounded -Exe $taskGcc -Argv ($taskFlags+@($taskDefine,"$taskOut/$taskName.c",$taskLib,'-o',"$taskOut/$taskName.exe")) -TimeoutSec 180 -Log "$taskOut/$taskName.compile.log"
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw "Source-linked118 $taskName build failed"}
 [string[]]$taskArgs=@()
 if($taskName -eq 'pair'){$taskArgs=@("$taskOut/catalog-fill.lm1")}
 $taskR=Invoke-ProcBounded -Exe "$taskOut/$taskName.exe" -Argv $taskArgs -TimeoutSec 60 -Log "$taskOut/$taskName.run.log"
 Get-Content -LiteralPath "$taskOut/$taskName.run.log" -Tail 2
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0 -or $taskR.Text -notmatch [regex]::Escape($taskCase.Oracle)){throw "Actual118 $taskName execution/oracle failed"}
 $taskHash=(Get-FileHash -LiteralPath "$taskOut/$taskName.exe").Hash
 & compact.exe /C /EXE:LZX /I /Q "$taskOut/$taskName.exe" | Out-Null
 if((Get-FileHash -LiteralPath "$taskOut/$taskName.exe").Hash -cne $taskHash){throw 'Compression changed bytes'}
}
Write-Output 'Private152 build02 compiler source-linked profiles:336 actual unchanged assertions GREEN;not full language/kernel gate.'
exit 0
