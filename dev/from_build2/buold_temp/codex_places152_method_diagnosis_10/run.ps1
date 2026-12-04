$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskBase="$taskRepo/buold_temp";$taskOut="$taskBase/codex_places152_method_diagnosis_10";$taskStage="$taskBase/codex_operand_places_152"
if(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue){throw 'One GCC pipeline'}
. "$taskRepo/tools/ps51_proc.ps1"
$taskFlags=@('-pipe','-std=c99','-O0','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskStage/headers",'-I',"$taskBase/codex_header98_source_control_06/includes",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskStage/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskGcc='C:/Qt/Tools/mingw1310_64/bin/gcc.exe'
$taskR=Invoke-ProcBounded -Exe $taskGcc -Argv ($taskFlags+@('-c',"$taskOut/driver-diagnostic.c",'-o',"$taskOut/driver-diagnostic.o")) -TimeoutSec 180 -Log "$taskOut/driver.COMPILE.log"
if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Diagnostic runtime compile failed'}
$taskRows=@()
foreach($taskMode in @('native','forced')){
 $taskExe="$taskOut/method-$taskMode.exe"
 $taskR=Invoke-ProcBounded -Exe $taskGcc -Argv @("$taskBase/codex_places152_method_values_09/method-$taskMode.o","$taskOut/driver-diagnostic.o","$taskBase/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o",'-o',$taskExe) -TimeoutSec 180 -Log "$taskOut/$taskMode.LINK.log"
 if(-not $taskR.Started -or $taskR.TimedOut -or $taskR.Code -ne 0){throw 'Diagnostic link failed'}
 foreach($taskRoot in @(0,1)){
  $taskArgs=@('0','entry','7');if($taskRoot){$taskArgs+=@('walkroot','1')}
  $taskR=Invoke-ProcBounded -Exe $taskExe -Argv $taskArgs -TimeoutSec 60 -Log "$taskOut/$taskMode.ROOT$taskRoot.log"
  if(-not $taskR.Started -or $taskR.TimedOut){throw 'Diagnostic execution failed'}
  $taskRows+=@{Mode=$taskMode;Root=$taskRoot;Exit=$taskR.Code;Diagnostic=$taskR.Text;DiagnosticOnly=$true;RuntimeSourceSha256=(Get-FileHash -LiteralPath "$taskOut/driver-diagnostic.c").Hash;UnitObjectSha256=(Get-FileHash -LiteralPath "$taskBase/codex_places152_method_values_09/method-$taskMode.o").Hash;ExeSha256=(Get-FileHash -LiteralPath $taskExe).Hash}
  $taskR.Text
 }
}
$taskRows | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath "$taskOut/results.json" -Encoding UTF8
Write-Output 'Diagnostic-only executions complete; no production fix or gate claimed'
