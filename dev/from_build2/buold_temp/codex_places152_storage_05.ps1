param([ValidateSet('00-09','10-84')][string]$Group='00-09')
$ErrorActionPreference='Stop'
$taskRepo='C:/Nyasha_Planet/LMX';$taskDir=[IO.Path]::GetFullPath("$taskRepo/build/codex_dispatch143_final_values_01")
$taskArchive="$taskRepo/build/codex_places152-retained143-$Group.tar.xz";$taskLedger="$taskRepo/build/codex_places152-retained143-$Group.json"
if(Test-Path -LiteralPath $taskArchive){throw 'Preserve existing recovery archive'}
if(@(Get-Process -Name gcc,cc1 -ErrorAction SilentlyContinue).Count){throw 'Require terminal pipelines'}
$taskFirst=0;$taskLast=9;if($Group -eq '10-84'){$taskFirst=10;$taskLast=84}
$taskRows=Get-Content -LiteralPath "$taskDir/results.json" -Raw|ConvertFrom-Json
if($taskRows.Count -ne 170){throw 'Need original170 actual executions'}
$taskMembers=@();$taskNames=@();$taskBefore=(Get-PSDrive C).Free
for($taskUnit=$taskFirst;$taskUnit -le $taskLast;$taskUnit++){
 $taskName="unit$taskUnit.exe";$taskPath=[IO.Path]::GetFullPath("$taskDir/$taskName")
 if([IO.Path]::GetDirectoryName($taskPath) -cne $taskDir -or [IO.Path]::GetFileName($taskPath) -cne $taskName){throw 'Exact closed EXE scope BEFORE IO'}
 $taskActual=@($taskRows|Where-Object {$_.Unit -eq $taskUnit})
 if($taskActual.Count -ne 2 -or $taskActual[0].ExeSha256 -cne $taskActual[1].ExeSha256){throw 'Need paired actual execution digest'}
 $taskHash=(Get-FileHash -LiteralPath $taskPath).Hash
 if($taskHash -cne $taskActual[0].ExeSha256){throw 'Changed original executed EXE'}
 $taskNames+=$taskName;$taskMembers+=@{Name=$taskName;OriginalPath=$taskPath;Sha256=$taskHash;OriginalUnit=$taskUnit;OriginalResults="$taskDir/results.json"}
}
[IO.File]::WriteAllText($taskLedger,(@{State='OriginalsRecorded';Archive=$taskArchive;Members=$taskMembers}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
& tar.exe -cJf $taskArchive -C $taskDir @taskNames
if($LASTEXITCODE -ne 0){throw 'Archive failed;ALL original EXEs retained'}
foreach($taskMember in $taskMembers){
 $taskInfo=[Diagnostics.ProcessStartInfo]::new();$taskInfo.FileName='C:/Windows/System32/tar.exe';$taskInfo.Arguments='-xOf "'+$taskArchive+'" "'+$taskMember.Name+'"'
 $taskInfo.UseShellExecute=$false;$taskInfo.CreateNoWindow=$true;$taskInfo.RedirectStandardOutput=$true;$taskInfo.RedirectStandardError=$true
 $taskProc=[Diagnostics.Process]::new();$taskProc.StartInfo=$taskInfo
 if(-not $taskProc.Start()){throw 'Cannot verify recovery stream'}
 $taskErr=$taskProc.StandardError.ReadToEndAsync();$taskDigest=[Security.Cryptography.SHA256]::Create()
 try{$taskHash=[BitConverter]::ToString($taskDigest.ComputeHash($taskProc.StandardOutput.BaseStream)).Replace('-','')}finally{$taskDigest.Dispose()}
 if(-not $taskProc.WaitForExit(60000) -or $taskProc.ExitCode -ne 0 -or $taskHash -cne $taskMember.Sha256){throw 'Recovery stream mismatch;ALL original EXEs retained'}
 $taskErrText=$taskErr.Result;$taskProc.Dispose()
}
$taskArchiveHash=(Get-FileHash -LiteralPath $taskArchive).Hash
[IO.File]::WriteAllText($taskLedger,(@{State='AllMembersStreamVerifiedOriginalsStillPresent';Archive=$taskArchive;ArchiveSha256=$taskArchiveHash;Members=$taskMembers;Recovery='tar.exe -xJf Archive -C C:/Nyasha_Planet/LMX/build/codex_dispatch143_final_values_01 Name';NoSourceOrLogOrObjectRemoved=$true}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
foreach($taskMember in $taskMembers){
 $taskPath=[IO.Path]::GetFullPath($taskMember.OriginalPath)
 if([IO.Path]::GetDirectoryName($taskPath) -cne $taskDir -or [IO.Path]::GetFileName($taskPath) -notin $taskNames){throw 'Exact verified duplicate before unlink'}
 if((Get-FileHash -LiteralPath $taskPath).Hash -cne $taskMember.Sha256){throw 'Original changed before unlink'}
 Remove-Item -LiteralPath $taskPath
}
[IO.File]::WriteAllText($taskLedger,(@{State='ExecutedFilesArchivedAndVerified';Archive=$taskArchive;ArchiveSha256=$taskArchiveHash;Members=$taskMembers;Recovery='tar.exe -xJf Archive -C C:/Nyasha_Planet/LMX/build/codex_dispatch143_final_values_01 Name';NoSourceOrLogOrObjectRemoved=$true;OldInputManifestPathsRequireThisExactRecoveryOrMemberStreamHash=$true;BeforeFree=$taskBefore;AfterFree=(Get-PSDrive C).Free}|ConvertTo-Json -Depth 4),[Text.UTF8Encoding]::new($false))
Write-Output "$($taskNames.Count) historical executed143 EXE duplicates packed and re-streamed;all bytes recoverable at original paths;no sources/logs/objects removed;free $taskBefore -> $((Get-PSDrive C).Free)"
