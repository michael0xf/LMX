# win_table_run.ps1 (haiku, 23 December 2026, for opus): the executables that win_table_build.sh built for the acceptance table run on Windows,
# four at a time, only while the machine has at least 1536 MiB free, each within 120 s (only its own processes are stopped at the limit).
# The environment of a run is the Linux acceptance's: LMX_KERNEL_TEST_ROOT (the root folder of the sources), LMX_KERNEL_TEST_MODULES (the module
# list), LMX_KERNEL_TEST_CASE (the case) and LMX_KERNEL_TEST_OUT (the case's built folder). The working folder is the root, except for path:N
# cases, which are started by name through PATH from another folder. The exit comes back through a cmd wrapper that writes the output to files:
# Start-Process and the Process object gave an empty ExitCode in the trial.
# Expected exits: a number N is N; abort is the Windows abort code 3 (msvcrt); path:N is N. A case with two:... is not run here (see the notes).
# A cc:refused case passes when its C did not build (the build list decides); a refusal row (refused:N) is not run and is counted apart.
# Output: one line per case in RESULTS: case, status, expected, exit, the last line of the output and the stream it came from.
param(
    [Parameter(Mandatory = $true)][string]$BuildDir,
    [Parameter(Mandatory = $true)][string]$RootDir,
    [Parameter(Mandatory = $true)][string]$ModulesFile,
    [Parameter(Mandatory = $true)][string]$Results,
    [int]$Slots = 4,
    [int]$LimitSeconds = 120,
    [int]$MinFreeMiB = 1536
)

$ErrorActionPreference = 'Stop'
$modules = (Get-Content -LiteralPath $ModulesFile -Raw).Trim()
$utf8 = New-Object System.Text.UTF8Encoding($false)
if (Test-Path -LiteralPath $Results) { Remove-Item -LiteralPath $Results -Force }

function Get-FreeMiB { [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }

function Get-LastLine([string]$path) {
    if (-not (Test-Path -LiteralPath $path)) { return '' }
    $lines = @(Get-Content -LiteralPath $path -ErrorAction SilentlyContinue | Where-Object { $_.Trim() -ne '' })
    if ($lines.Count -eq 0) { return '' }
    return ([string]$lines[$lines.Count - 1]).Trim()
}

function Test-Expect([string]$expected, [int]$code) {
    if ($expected -match '^path:(-?\d+)$') { return ($code -eq [int]$matches[1]) }
    # 134 is the Linux code of an abort (SIGABRT); the Windows abort ends with 3 (msvcrt), so a row that names 134 is an abort here
    if ($expected -eq '134') { return ($code -eq 3) }
    if ($expected -match '^-?\d+$') { return ($code -eq [int]$expected) }
    if ($expected -eq 'abort') { return ($code -eq 3) }
    return $false
}

function Add-Result($r) {
    $line = '{0}{1}{2}{1}{3}{1}{4}{1}{5}' -f $r.Name, "`t", $r.Status, $r.Expected, $r.Exit, $r.Last
    [System.IO.File]::AppendAllText($Results, $line + "`n", $utf8)
}

# the build list: name, status (BUILT, BUILD-FAILED, NO-PRODUCT, NO-TEXT), expected, the compiler's first line
$rows = New-Object System.Collections.ArrayList
foreach ($line in (Get-Content -LiteralPath (Join-Path $BuildDir 'build.tsv'))) {
    $f = $line -split "`t", 4
    if ($f.Count -lt 3) { continue }
    $note = ''
    if ($f.Count -ge 4) { $note = $f[3] }
    [void]$rows.Add([pscustomobject]@{ Name = $f[0]; Status = $f[1]; Expected = $f[2]; Note = $note })
}

$queue = New-Object System.Collections.ArrayList
foreach ($r in $rows) {
    if ($r.Expected -like 'two:*') {
        Add-Result ([pscustomobject]@{ Name = $r.Name; Status = 'TWO-BUILD-SEPARATE'; Expected = $r.Expected; Exit = ''; Last = 'not run by this runner' })
        continue
    }
    if ($r.Status -ne 'BUILT') {
        if ($r.Expected -eq 'cc:refused' -and $r.Status -eq 'BUILD-FAILED') {
            Add-Result ([pscustomobject]@{ Name = $r.Name; Status = 'PASS-CC-REFUSED'; Expected = $r.Expected; Exit = ''; Last = $r.Note })
        } else {
            Add-Result ([pscustomobject]@{ Name = $r.Name; Status = 'NOT-BUILT'; Expected = $r.Expected; Exit = ''; Last = ($r.Status + ': ' + $r.Note) })
        }
        continue
    }
    if ($r.Expected -eq 'cc:refused') {
        Add-Result ([pscustomobject]@{ Name = $r.Name; Status = 'CC-COMPILED'; Expected = $r.Expected; Exit = ''; Last = 'the C built for win32; the table expects the C not to compile' })
        continue
    }
    [void]$queue.Add($r)
}
"queue to run: $($queue.Count)"

function Start-Case($r) {
    $dir = Join-Path $BuildDir $r.Name
    $exe = Join-Path $dir 'lmx.exe'
    $outF = Join-Path $dir 'run.out'
    $errF = Join-Path $dir 'run.err'
    $built = Join-Path $dir 'built'
    New-Item -ItemType Directory -Force -Path $built | Out-Null
    $psi = New-Object System.Diagnostics.ProcessStartInfo 'cmd.exe'
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $psi.EnvironmentVariables['LMX_KERNEL_TEST_ROOT'] = $RootDir
    $psi.EnvironmentVariables['LMX_KERNEL_TEST_MODULES'] = $modules
    $psi.EnvironmentVariables['LMX_KERNEL_TEST_CASE'] = $r.Name
    $psi.EnvironmentVariables['LMX_KERNEL_TEST_OUT'] = $built
    if ($r.Expected -like 'path:*') {
        $elsewhere = Join-Path $dir 'elsewhere'
        New-Item -ItemType Directory -Force -Path $elsewhere | Out-Null
        $psi.WorkingDirectory = $elsewhere
        $psi.EnvironmentVariables['PATH'] = $dir + ';' + $env:PATH
        $prog = 'lmx.exe'
    } else {
        $psi.WorkingDirectory = $RootDir
        $prog = $exe
    }
    # cmd strips the outer pair of quotes: the whole command is wrapped in one pair, the paths have no spaces
    $psi.Arguments = '/c "' + $prog + ' > "' + $outF + '" 2> "' + $errF + '""'
    $p = [System.Diagnostics.Process]::Start($psi)
    return [pscustomobject]@{ Row = $r; Proc = $p; Start = (Get-Date); Out = $outF; Err = $errF }
}

$running = New-Object System.Collections.ArrayList
$next = 0
$done = 0
while ($next -lt $queue.Count -or $running.Count -gt 0) {
    for ($i = $running.Count - 1; $i -ge 0; $i--) {
        $j = $running[$i]
        $timedOut = $false
        $ended = $j.Proc.HasExited
        if (-not $ended -and ((Get-Date) - $j.Start).TotalSeconds -gt $LimitSeconds) {
            $timedOut = $true
            Get-CimInstance Win32_Process -Filter "ParentProcessId=$($j.Proc.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
            Stop-Process -Id $j.Proc.Id -Force -ErrorAction SilentlyContinue
            $ended = $true
        }
        if ($ended) {
            $j.Proc.WaitForExit()
            $code = $j.Proc.ExitCode
            $last = Get-LastLine $j.Out
            $where = 'stdout'
            if ($last -eq '') { $last = Get-LastLine $j.Err; $where = 'stderr' }
            if ($last -eq '') { $last = '(no output)'; $where = 'none' }
            if ($timedOut) { $status = 'TIMEOUT' }
            elseif (Test-Expect $j.Row.Expected ([int]$code)) { $status = 'PASS' }
            else { $status = 'FAIL' }
            Add-Result ([pscustomobject]@{ Name = $j.Row.Name; Status = $status; Expected = $j.Row.Expected; Exit = $code; Last = ($last + ' [' + $where + ']') })
            $running.RemoveAt($i)
            $done++
            if (($done % 20) -eq 0) { "done $done of $($queue.Count) at $(Get-Date -Format HH:mm:ss), free $(Get-FreeMiB) MiB" }
        }
    }
    while ($running.Count -lt $Slots -and $next -lt $queue.Count -and (Get-FreeMiB) -ge $MinFreeMiB) {
        [void]$running.Add((Start-Case $queue[$next]))
        $next++
    }
    Start-Sleep -Milliseconds 300
}
"RUN-DONE $(Get-Date -Format HH:mm:ss)"
