$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskPrior="$taskRepo/build/codex_places152_values_02";$taskOut="$taskRepo/build/codex_places152_root_replay_06"
if(Test-Path -LiteralPath $taskOut){throw 'Preserve actual root replay'}
New-Item -ItemType Directory -Path $taskOut|Out-Null
. "$taskRepo/tools/ps51_proc.ps1"
$taskRows=@();$taskOld=Get-Content -LiteralPath "$taskPrior/results.json" -Raw|ConvertFrom-Json
foreach($taskCase in 'mixed','mapped','hidden'){
 $taskLedger=Get-Content -LiteralPath "$taskPrior/$taskCase-executables.json" -Raw|ConvertFrom-Json
 if($taskLedger.State -cne 'ExecutedFilesArchivedAndVerified' -or (Get-FileHash -LiteralPath $taskLedger.Archive).Hash -cne $taskLedger.ArchiveSha256){throw 'Changed executed archive'}
 foreach($taskMember in $taskLedger.Members){
  if($taskMember.Name -notmatch '^(mixed|mapped|hidden)-(native|forced)-(production|observed)\.exe$'){throw 'Unexpected archive target before IO'}
  $taskPath=[IO.Path]::GetFullPath("$taskOut/$($taskMember.Name)")
  if([IO.Path]::GetDirectoryName($taskPath) -cne [IO.Path]::GetFullPath($taskOut)){throw 'Outside exact recovery directory'}
  & tar.exe -xJf $taskLedger.Archive -C $taskOut $taskMember.Name
  if($LASTEXITCODE -ne 0 -or (Get-FileHash -LiteralPath $taskPath).Hash -cne $taskMember.Sha256){throw 'Recovery not byte exact'}
  $taskEntry=@($taskOld|Where-Object {$_.Exe -ceq $taskMember.Name})
  if($taskEntry.Count -ne 1 -or $taskEntry[0].ActualExit -ne 0 -or $taskEntry[0].ExeSha256 -cne $taskMember.Sha256){throw 'Missing exact actual root0 observation'}
  $taskExpected=0;if($taskEntry[0].Runtime -eq 'observed'){$taskExpected=1+$taskEntry[0].ActualBodyEntries}
  $taskResult=Invoke-ProcBounded -Exe $taskPath -Argv @('0','entry','7','walkroot','1') -TimeoutSec 60 -Log "$taskOut/$($taskMember.Name).RUN1.log"
  $taskLoads=[regex]::Matches($taskResult.Text,'array144 WALK_BODY').Count
  $taskGood=$taskResult.Started -and -not $taskResult.TimedOut -and $taskResult.Code -eq 0 -and $taskLoads -eq $taskExpected
  $taskRows+=@{Case=$taskCase;Mode=$taskEntry[0].Mode;Runtime=$taskEntry[0].Runtime;RootMode=1;ActualExit=$taskResult.Code;ActualBodyEntries=$taskLoads;ExpectedBodyEntries=$taskExpected;Success=$taskGood;Diagnostic=$taskResult.Text;ExeSha256=$taskMember.Sha256;RecoveryArchive=$taskLedger.Archive;FreshCompile=$false;ExactPriorExecutable=$true}
  [IO.File]::WriteAllText("$taskOut/results.json",($taskRows|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
  if(-not $taskGood){throw 'Actual walked root replay failed'}
  if([IO.Path]::GetDirectoryName($taskPath) -cne [IO.Path]::GetFullPath($taskOut) -or (Get-FileHash -LiteralPath $taskPath).Hash -cne $taskMember.Sha256){throw 'Recovery cleanup scope changed'}
  Remove-Item -LiteralPath $taskPath
 }
}
Write-Output "Exact archived152 build02 EXE replay root1: $($taskRows.Count) actual RUN0; fresh C/link false; actual walked bodies checked; recovery archive unchanged."
