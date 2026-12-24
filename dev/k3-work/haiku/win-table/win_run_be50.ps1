# win_run_be50.ps1 (haiku, 23 December 2026, for opus's whole table of be50a6b6c on Windows): each row of the list runs its built lmx.exe (in its own
# folder, with its lmx.lmx beside it), one at a time, within 120 s, the exit read through a cmd wrapper that writes the output to files. The
# expected exit of a row: a number N is N; abort is 3 (msvcrt); a cc:refused row passes when it did not build. A row that did not build and
# expects a number is NOT BUILT. Starts only while at least 1536 MiB is free on Windows. Output: <Out>\results.tsv (case, expected, build, exit,
# status, last line). Status: PASS, FAIL, NOT BUILT, CC PASS, CC FAIL, TIMEOUT, NO EXE.
param(
    [Parameter(Mandatory = $true)][string]$ListFile,
    [Parameter(Mandatory = $true)][string]$BuildDir,
    [Parameter(Mandatory = $true)][string]$Out,
    [string]$Root = ''
)
$ErrorActionPreference = 'Continue'
if ($Root -ne '') { $env:LMX_KERNEL_TEST_ROOT = $Root }
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$results = Join-Path $Out 'results.tsv'
"case`texpected`tbuild`texit`tstatus`tlast" | Set-Content -LiteralPath $results -Encoding utf8
$buildStatus = @{}
$buildFile = Join-Path $BuildDir 'build.tsv'
if (Test-Path -LiteralPath $buildFile) {
    foreach ($line in (Get-Content -LiteralPath $buildFile -Encoding utf8 | Select-Object -Skip 1)) {
        $f = $line -split "`t"
        if ($f.Count -ge 3) { $buildStatus[$f[0]] = $f[2] }
    }
}
function Get-FreeMiB { [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
function Invoke-Case([string]$exe, [string]$dir) {
    $ob = Join-Path $dir 'run.out'; $eb = Join-Path $dir 'run.err'
    Remove-Item -LiteralPath $ob, $eb -ErrorAction SilentlyContinue
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = 'cmd.exe'
    $psi.Arguments = '/c ""' + $exe + '" > "' + $ob + '" 2> "' + $eb + '""'
    $psi.WorkingDirectory = $dir
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $p = [System.Diagnostics.Process]::Start($psi)
    if (-not $p.WaitForExit(120000)) {
        Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
        try { $p.Kill() } catch {}
        return @{ code = $null; timeout = $true }
    }
    return @{ code = $p.ExitCode; timeout = $false }
}
$rows = Get-Content -LiteralPath $ListFile -Encoding utf8
foreach ($row in $rows) {
    if (-not $row.Trim()) { continue }
    $f = $row -split "`t"
    $case = $f[0]; $expected = $f[1]
    $build = if ($buildStatus.ContainsKey($case)) { $buildStatus[$case] } else { 'missing' }
    $dir = Join-Path $BuildDir $case
    $exe = Join-Path $dir 'lmx.exe'
    while ((Get-FreeMiB) -lt 1536) { Start-Sleep -Seconds 10 }
    if ($expected -eq 'cc:refused') {
        if ($build -eq 'ok') { $status = 'CC FAIL'; $code = '-'; $last = 'built, but the table expects a refusal' }
        else { $status = 'CC PASS'; $code = '-'; $last = "not built: $build" }
    }
    elseif ($build -ne 'ok') {
        $status = 'NOT BUILT'; $code = '-'; $last = "build: $build"
    }
    elseif (-not (Test-Path -LiteralPath $exe)) {
        $status = 'NO EXE'; $code = '-'; $last = ''
    }
    else {
        $r = Invoke-Case $exe $dir
        if ($r.timeout) { $status = 'TIMEOUT'; $code = 'timeout'; $last = '' }
        else {
            $code = if ($null -eq $r.code) { 'none' } else { [string]$r.code }
            # abort: Linux's SIGABRT (134) and the table's word abort are the msvcrt abort code 3 on Windows, as the acceptance driver maps them
            $want = if ($expected -eq 'abort' -or $expected -eq '134') { 3 } else { [int]$expected }
            $status = if ($r.code -eq $want) { 'PASS' } else { 'FAIL' }
            $outf = Join-Path $dir 'run.out'
            $last = if (Test-Path -LiteralPath $outf) { ((Get-Content -LiteralPath $outf -Tail 1 -ErrorAction SilentlyContinue) -join ' ') } else { '' }
            if ($last -eq '') { $errf = Join-Path $dir 'run.err'; if (Test-Path -LiteralPath $errf) { $last = ((Get-Content -LiteralPath $errf -Tail 1 -ErrorAction SilentlyContinue) -join ' ') } }
        }
    }
    $line = "$case`t$expected`t$build`t$code`t$status`t" + ($last -replace "[`t`r`n]", ' ')
    Add-Content -LiteralPath $results -Value $line -Encoding utf8
}
$tot = @{}
foreach ($l in (Get-Content -LiteralPath $results -Encoding utf8 | Select-Object -Skip 1)) { $s = ($l -split "`t")[4]; $tot[$s] = 1 + [int]$tot[$s] }
"RESULTS: " + (($tot.GetEnumerator() | Sort-Object Name | ForEach-Object { "$($_.Name) $($_.Value)" }) -join '; ')
