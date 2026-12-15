$ErrorActionPreference = 'Continue'
$runs = 'C:\Nyasha_Planet\LMX\build2\codex_fix250generationchain01\runs'
$log = 'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\bulk_runs_report.txt'
"FREE-BEFORE " + (Get-PSDrive C).Free | Out-File $log -Encoding utf8

$keepFile = 'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\current-runs-keep.txt'
$keepPaths = @(Get-Content -LiteralPath $keepFile -ErrorAction SilentlyContinue | Where-Object { $_.Trim() -ne '' } | ForEach-Object { $_.Trim().TrimEnd('\') })

function Test-KeepPath([string]$full) {
    $fn = $full.TrimEnd('\')
    foreach ($k in $keepPaths) {
        if ($fn -eq $k) { return $true }
        if ($fn.StartsWith($k + '\', [StringComparison]::OrdinalIgnoreCase)) { return $true }
        if ($k.StartsWith($fn + '\', [StringComparison]::OrdinalIgnoreCase)) { return $true }
    }
    return $false
}

function Test-AncestorOrEqual([string]$full) {
    $fn = $full.TrimEnd('\')
    foreach ($k in $keepPaths) {
        if ($fn -eq $k) { return $true }
        if ($k.StartsWith($fn + '\', [StringComparison]::OrdinalIgnoreCase)) { return $true }
    }
    return $false
}

function Delete-Item([string]$p) {
    if (Test-KeepPath $p) { Write-Output ("SKIP-keep " + $p); return }
    if (-not $p.StartsWith('C:\Nyasha_Planet\LMX\build2\', [StringComparison]::OrdinalIgnoreCase)) { Write-Output ("SKIP-outside " + $p); return }
    try {
        if (Test-Path -LiteralPath $p -PathType Container) {
            [System.IO.Directory]::Delete($p, $true)
        } else {
            [System.IO.File]::Delete($p)
        }
        Write-Output ("DELETED " + $p)
    } catch {
        Write-Output ("ERROR " + $p + " : " + $_.Exception.Message)
    }
}

function Walk([string]$dir) {
    $children = Get-ChildItem -LiteralPath $dir -Force -ErrorAction SilentlyContinue
    foreach ($c in $children) {
        if (Test-AncestorOrEqual $c.FullName) {
            if ($c.PSIsContainer) { Walk $c.FullName }
        } else {
            Delete-Item $c.FullName
        }
    }
}

$live = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -like '*build2*' } |
    Select-Object -ExpandProperty ProcessId
Write-Output ("LIVE-PROCS-WITH-BUILD2 " + ($live -join ','))
Write-Output ("WALK " + $runs)
Walk $runs

"FREE-AFTER " + (Get-PSDrive C).Free | Out-File $log -Append -Encoding utf8
Write-Output ("FREE-AFTER " + (Get-PSDrive C).Free)
Write-Output ("REPORT " + $log)
