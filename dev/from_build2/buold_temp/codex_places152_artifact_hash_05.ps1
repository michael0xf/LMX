# Verification/recovery tooling ONLY. This map locates unchanged historical
# test artifacts after lossless archival;it is not an LMX path resolver.
$script:Places152Recovery=[Collections.Generic.Dictionary[string,object]]::new([StringComparer]::OrdinalIgnoreCase)
$script:Places152ArchiveChecked=[Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
$script:Places152RecoveredHashes=0
foreach($taskGroup152 in '00-09','10-84'){
 $taskLedger152="C:/Nyasha_Planet/LMX/build/codex_places152-retained143-$taskGroup152.json"
 $taskData152=Get-Content -LiteralPath $taskLedger152 -Raw|ConvertFrom-Json
 if($taskData152.State -cne 'ExecutedFilesArchivedAndVerified'){throw 'Need terminal exact recovery ledger'}
 foreach($taskMember152 in $taskData152.Members){
  $taskPath152=[IO.Path]::GetFullPath($taskMember152.OriginalPath)
  if([IO.Path]::GetFileName($taskPath152) -ieq 'l2_driver_launch.err' -or [IO.Path]::GetDirectoryName($taskPath152) -cne 'C:\Nyasha_Planet\LMX\build\codex_dispatch143_final_values_01' -or $taskMember152.Name -cne [IO.Path]::GetFileName($taskPath152) -or $taskMember152.Name -notmatch '^unit([0-9]|[1-7][0-9]|8[0-4])\.exe$'){throw 'Exact historical executable scope before content IO'}
  $script:Places152Recovery[$taskPath152]=@{Archive=$taskData152.Archive;ArchiveSha256=$taskData152.ArchiveSha256;Member=$taskMember152.Name;Sha256=$taskMember152.Sha256}
 }
}
if($script:Places152Recovery.Count -ne 85){throw 'Need85 complete historical recovery records'}
function Get-ClosedArtifactHash152([string]$Path){
 $taskPath152=[IO.Path]::GetFullPath($Path)
 if([IO.Path]::GetFileName($taskPath152) -ieq 'l2_driver_launch.err'){throw 'Forbidden basename BEFORE any file IO'}
 if(Test-Path -LiteralPath $taskPath152){return (Get-FileHash -LiteralPath $taskPath152).Hash}
 if(-not $script:Places152Recovery.ContainsKey($taskPath152)){throw "Missing nonarchived input:$taskPath152"}
 $taskItem152=$script:Places152Recovery[$taskPath152]
 if($script:Places152ArchiveChecked.Add($taskItem152.Archive)){
  if((Get-FileHash -LiteralPath $taskItem152.Archive).Hash -cne $taskItem152.ArchiveSha256){throw 'Changed recovery container'}
 }
 $taskInfo152=[Diagnostics.ProcessStartInfo]::new();$taskInfo152.FileName='C:/Windows/System32/tar.exe';$taskInfo152.Arguments='-xOf "'+$taskItem152.Archive+'" "'+$taskItem152.Member+'"'
 $taskInfo152.UseShellExecute=$false;$taskInfo152.CreateNoWindow=$true;$taskInfo152.RedirectStandardOutput=$true;$taskInfo152.RedirectStandardError=$true
 $taskProc152=[Diagnostics.Process]::new();$taskProc152.StartInfo=$taskInfo152
 if(-not $taskProc152.Start()){throw 'Cannot verify recovered bytes'}
 $taskErr152=$taskProc152.StandardError.ReadToEndAsync();$taskDigest152=[Security.Cryptography.SHA256]::Create()
 try{$taskHash152=[BitConverter]::ToString($taskDigest152.ComputeHash($taskProc152.StandardOutput.BaseStream)).Replace('-','')}finally{$taskDigest152.Dispose()}
 if(-not $taskProc152.WaitForExit(60000) -or $taskProc152.ExitCode -ne 0 -or $taskHash152 -cne $taskItem152.Sha256){throw 'Recovered member bytes differ from executed artifact'}
 $taskErrText152=$taskErr152.Result;$taskProc152.Dispose();$script:Places152RecoveredHashes++
 return $taskHash152
}
