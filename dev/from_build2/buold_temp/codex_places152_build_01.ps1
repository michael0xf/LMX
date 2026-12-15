$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskStage="$taskRepo/build/codex_operand_places_152";$taskShared=$taskStage;$taskOut="$taskRepo/build/codex_places152_build_01"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve next build attempt'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'One GCC pipeline'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
Copy-Item -LiteralPath "$taskStage/src/l2src/l2trans.lm1" -Destination "$taskOut/frontend-input.lm1"
Copy-Item -LiteralPath "$taskStage/src/l2src/l2_application.h.lm1" -Destination "$taskOut/application-input.h.lm1"
Copy-Item -LiteralPath "$taskStage/headers/l2src/l2_application.lm1.h" -Destination "$taskOut/application-before.lm1.h"
$taskSaved=[Environment]::CurrentDirectory;Push-Location "$taskShared/src"
try{
 [Environment]::CurrentDirectory=(Get-Location).Path
 $taskR=Invoke-ProcBounded -Exe "$taskRepo/bin/l1trans.exe" -Argv @("$taskStage/src/l2src/l2_application.h.lm1","$taskOut/l2_application.lm1.h") -TimeoutSec 180 -Log "$taskOut/application.TRANSLATE.log"
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Header L1 failed'}
 Copy-Item -LiteralPath "$taskOut/l2_application.lm1.h" -Destination "$taskStage/headers/l2src/l2_application.lm1.h"
 $taskR=Invoke-ProcBounded -Exe "$taskRepo/bin/l1trans.exe" -Argv @("$taskStage/src/l2src/l2trans.lm1","$taskOut/frontend.c") -TimeoutSec 180 -Log "$taskOut/frontend.TRANSLATE.log"
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Frontend L1 failed'}
}finally{[Environment]::CurrentDirectory=$taskSaved;Pop-Location}
Copy-Item -LiteralPath "$taskStage/src/l2src/l2trans.lm1" -Destination "$taskOut/frontend-input.lm1"
foreach($taskPath in @("$taskStage/src/l2src/l2trans.lm1","$taskOut/frontend-input.lm1","$taskOut/frontend.c")){
 $taskHash=(Get-FileHash -LiteralPath $taskPath).Hash
 & compact.exe /C /EXE:LZX /I /Q $taskPath|Out-Null
 if((Get-FileHash -LiteralPath $taskPath).Hash -cne $taskHash){throw 'Compression changed bytes'}
}
$taskFlags=@('-pipe','-std=c99','-g','-O0','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskShared/headers",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskShared/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskR=Invoke-ProcBounded -Exe 'C:/Qt/Tools/mingw1310_64/bin/gcc.exe' -Argv ($taskFlags+@("$taskOut/frontend.c","$taskRepo/build/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o",'-o',"$taskOut/l2trans.exe")) -TimeoutSec 180 -Log "$taskOut/frontend.COMPILE.log"
if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Frontend strict C failed'}
Get-FileHash -LiteralPath "$taskStage/src/l2src/l2trans.lm1","$taskOut/frontend.c","$taskOut/l2trans.exe" | ForEach-Object {Write-Output ($_.Hash+'  '+$_.Path)}
Write-Output 'Compiler only; selected281 snapshot with cleaned current149 application header;no runtime evidence.'
