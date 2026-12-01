# fable: one build step under a commit watchdog.
# The machine's commit limit is small (pagefile 1 GB), and a build that exhausts it takes other programs down with
# it. This script starts ONE tool command, samples the free commit twice a second, and stops the whole process tree
# of the build as soon as the free commit falls under the floor, before anything else on the machine can fail.
# Usage:
#   powershell -File guarded_build.ps1 -Tool <lmxtool-tool.exe> -Dir <working dir> -Log <log file> -Out <report>
#              -FloorMB <n> -ToolArgs <the arguments after the executable, one string>
# Report (Out): start, the lowest free commit seen and when, the exit code or the word STOPPED-BY-WATCHDOG.
param(
    [string]$Tool, [string]$Dir, [string]$Log, [string]$Out, [int]$FloorMB = 500, [string]$ToolArgs
)
$committed = New-Object System.Diagnostics.PerformanceCounter('Memory', 'Committed Bytes')
$limit = New-Object System.Diagnostics.PerformanceCounter('Memory', 'Commit Limit')
function Get-FreeCommitMB { [int](($limit.NextValue() - $committed.NextValue()) / 1MB) }
$startFree = Get-FreeCommitMB
$started = Get-Date
"start $($started.ToString('HH:mm:ss')); free commit $startFree MB; floor $FloorMB MB" | Out-File -Encoding utf8 $Out
if ($startFree -lt ($FloorMB + 300)) {
    "NOT-STARTED: free commit is already near the floor" | Out-File -Encoding utf8 -Append $Out
    exit 3
}
$p = Start-Process -FilePath $Tool -ArgumentList $ToolArgs -WorkingDirectory $Dir -NoNewWindow -PassThru `
    -RedirectStandardOutput $Log -RedirectStandardError ($Log + '.err')
$null = $p.Handle   # keeps the exit code readable after the process ends
$low = $startFree
$lowAt = $started
$stopped = $false
while (-not $p.HasExited) {
    Start-Sleep -Milliseconds 500
    $free = Get-FreeCommitMB
    if ($free -lt $low) { $low = $free; $lowAt = Get-Date }
    if ($free -lt $FloorMB) {
        $stopped = $true
        & taskkill.exe /PID $p.Id /T /F | Out-Null
        break
    }
}
$p.WaitForExit()
$ended = Get-Date
"lowest free commit $low MB at $($lowAt.ToString('HH:mm:ss')); used by the build at its peak about $($startFree - $low) MB" |
    Out-File -Encoding utf8 -Append $Out
if ($stopped) {
    "STOPPED-BY-WATCHDOG at $($ended.ToString('HH:mm:ss')): free commit fell under $FloorMB MB" |
        Out-File -Encoding utf8 -Append $Out
    exit 2
}
"exit $($p.ExitCode) at $($ended.ToString('HH:mm:ss')); minutes $([math]::Round(($ended - $started).TotalMinutes, 1))" |
    Out-File -Encoding utf8 -Append $Out
exit $p.ExitCode
