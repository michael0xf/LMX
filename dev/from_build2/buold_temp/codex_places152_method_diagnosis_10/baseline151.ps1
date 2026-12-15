$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskBase="$taskRepo/buold_temp";$taskOut="$taskBase/codex_places152_method_diagnosis_10";$taskStage="$taskBase/codex_operand_records_151"
if(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue){throw 'One GCC pipeline'}
. "$taskRepo/tools/ps51_proc.ps1"
function Run151([string]$Tool,[string[]]$Argv,[string]$Log,[string]$Cwd){
 $saved=[Environment]::CurrentDirectory;Push-Location $Cwd
 try{[Environment]::CurrentDirectory=$Cwd;return Invoke-ProcBounded -Exe $Tool -Argv $Argv -TimeoutSec 180 -Log $Log}
 finally{[Environment]::CurrentDirectory=$saved;Pop-Location}
}
$taskGcc='C:/Qt/Tools/mingw1310_64/bin/gcc.exe'
$taskFlags=@('-pipe','-std=c99','-O2','-fstrict-aliasing','-Wall','-Wextra','-Werror=implicit-function-declaration','-Werror=implicit-int','-Werror=incompatible-pointer-types','-Werror=discarded-qualifiers','-I',"$taskStage/headers",'-I',"$taskBase/codex_header98_source_control_06/includes",'-I',$taskRepo,'-I',"$taskRepo/lm1/build",'-I',"$taskStage/src",'--param','ggc-min-heapsize=16384','--param','ggc-min-expand=20')
$taskHooks=@('-Dmain=l2_generated_main','-Dlmx_root_launch=l2_driver_root_launch','-Dlmx_merge_owned=l2_driver_merge_owned','-Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned','-Dlmx_merge_used_owned=l2_driver_merge_used_owned','-Dlmx_service_post=l2_driver_service_post')
$taskRows=@()
foreach($mode in @('native','forced')){
 $stem="$taskOut/baseline151-$mode";$args151=@();if($mode -eq 'forced'){$args151+=@('--walk-methods')}
 $args151+=@("$taskBase/codex_places152_method_address_09.lm2",'convert.lm2','primitive.lm2',"$stem.lm1")
 foreach($phase in @(
  @{Name='L2';Tool="$taskBase/codex_operands151_build_06/l2trans.exe";Args=$args151;Cwd="$taskBase/l2_harness/codex_consumer49_full_01/src"},
  @{Name='L1';Tool="$taskRepo/bin/l1trans.exe";Args=@("$stem.lm1","$stem.c");Cwd="$taskStage/src"},
  @{Name='COMPILE';Tool=$taskGcc;Args=($taskFlags+$taskHooks+@('-c',"$stem.c",'-o',"$stem.o"));Cwd="$taskStage/src"},
  @{Name='LINK';Tool=$taskGcc;Args=@("$stem.o","$taskBase/codex_array144_walk_observe_02/observed-driver.o","$taskBase/l2_harness/codex_impl56_public_focus_01/gen/l2_libc.o",'-Wl,--strip-debug','-o',"$stem.exe");Cwd="$taskStage/src"}
 )){
  $r=Run151 $phase.Tool $phase.Args "$stem.$($phase.Name).log" $phase.Cwd
  if(-not $r.Started -or $r.TimedOut -or $r.Code -ne 0){throw "Baseline151 $mode $($phase.Name) failed"}
 }
 foreach($root in @(0,1)){
  $argv151=@('0','entry','7');if($root){$argv151+=@('walkroot','1')}
  $r=Run151 "$stem.exe" $argv151 "$stem.ROOT$root.log" "$taskStage/src"
  if(-not $r.Started -or $r.TimedOut){throw 'Baseline151 execution not terminal'}
  $taskRows+=@{Mode=$mode;Root=$root;ActualExit=$r.Code;Diagnostic=$r.Text;SourceSha256=(Get-FileHash -LiteralPath "$taskBase/codex_places152_method_address_09.lm2").Hash;CompilerSha256=(Get-FileHash -LiteralPath "$taskBase/codex_operands151_build_06/l2trans.exe").Hash;GeneratedL1Sha256=(Get-FileHash -LiteralPath "$stem.lm1").Hash;GeneratedCSha256=(Get-FileHash -LiteralPath "$stem.c").Hash;ExeSha256=(Get-FileHash -LiteralPath "$stem.exe").Hash;HistoricalBaseline=$true;GreenClaim=$false}
  $r.Text
 }
}
$taskRows | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath "$taskOut/baseline151-results.json" -Encoding UTF8
