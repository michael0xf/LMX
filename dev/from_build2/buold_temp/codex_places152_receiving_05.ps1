$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskOut="$taskRepo/build/codex_places152_receiving_05";$taskStage="$taskRepo/build/codex_operand_places_152"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve receiving control'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'One GCC pipeline'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
$taskDefine='-DL2_FRONTEND_SOURCE="'+$taskRepo+'/build/codex_places152_build_02/frontend.c"'
$taskFlags=@('-pipe','-std=c99','-g','-O0','-finstrument-functions','-DRECEIVE147_COMMON=1','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskStage/headers",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskStage/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskFlags=@($taskFlags|Where-Object {$_ -cne '-g'})
$taskSource="$taskRepo/steps/witnesses/used-scope-20261020/path-consumers149-receiving-test.c"
$taskR=Invoke-ProcBounded -Exe 'C:/Qt/Tools/mingw1310_64/bin/gcc.exe' -Argv ($taskFlags+@($taskDefine,$taskSource,"$taskRepo/build/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o",'-o',"$taskOut/receiving.exe")) -TimeoutSec 180 -Log "$taskOut/COMPILE.log"
if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Receiving control compile failed'}
$taskR=Invoke-ProcBounded -Exe "$taskOut/receiving.exe" -Argv @() -TimeoutSec 60 -Log "$taskOut/RUN.log"
if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0 -or $taskR.Text -notmatch '114 checks, 0 failures'){throw 'Receiving control failed'}
$taskHash=(Get-FileHash -LiteralPath "$taskOut/receiving.exe").Hash
& compact.exe /C /EXE:LZX /I /Q "$taskOut/receiving.exe"|Out-Null
if((Get-FileHash -LiteralPath "$taskOut/receiving.exe").Hash -cne $taskHash){throw 'Compression changed bytes'}
Write-Output $taskR.Text
