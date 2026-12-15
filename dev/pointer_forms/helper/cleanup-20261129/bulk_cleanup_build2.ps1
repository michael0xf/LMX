$ErrorActionPreference = 'Continue'
$build2 = 'C:\Nyasha_Planet\LMX\build2'
$log = 'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\bulk_cleanup_report.txt'
"FREE-BEFORE " + (Get-PSDrive C).Free | Out-File $log -Encoding utf8

# Keep set: whole top-level directories of build2.
$keepTop = @(
    'lmx_dev',
    'sonnet-ports-20261129',
    'haiku-ports-20261129',
    'helper-ports-20261129',
    'sonnet-p12',
    'static-check-build',
    'check-lmx-build',
    'p0-oracle-build',
    'check-coverage-build',
    'opus-lead-20261129',
    'fable-review-20261129',
    'astra-doc-review-20261126',
    'astra-tensor-20261127',
    'opus-docreview-20261126',
    'sol-grammar-base-taj2874w',
    'application-script-sandbox',
    'codex_fix250generationchain01',
    'coder-grammar-20261127',
    'sol-address-array-type-20261127'
)
# Registered stage directories (keep) inside coder-grammar-20261127.
$keepCG = @(
    'stage-assign-01', 'stage-assign-02b', 'stage-depth-02', 'stage-depthline-01',
    'stage-g1a-03', 'stage-g1b-01', 'stage-g1c-01', 'stage-gen-05',
    'stage-p0a1-02', 'stage-p0a2-05', 'stage-p0a2-fu-02', 'stage-p0a3-03', 'stage-p1-08',
    'p0mix-a2', 'p0mix-a4', 'closure-p0a2f02', 'coder-tools-20261129'
)
# Keep directories inside codex_fix250generationchain01.
$keepCF = @(
    'wt', 'runs', 'cold-candidate48', 'sol-lmx-dev-static01'
)
# Keep directories inside sol-address-array-type-20261127.
$keepSA = @('stage')

function Test-InsideBuild2([string]$p) {
    $full = [System.IO.Path]::GetFullPath($p)
    return ($full.StartsWith('C:\Nyasha_Planet\LMX\build2\', [StringComparison]::OrdinalIgnoreCase))
}

function Remove-Tree([string]$p) {
    $rp = Resolve-Path -LiteralPath $p -ErrorAction SilentlyContinue
    if (-not $rp) { Write-Output ("SKIP-missing " + $p); return }
    $full = $rp.Path
    if (-not (Test-InsideBuild2 $full)) { Write-Output ("SKIP-outside " + $full); return }
    try {
        [System.IO.Directory]::Delete($full, $true)
        Write-Output ("DELETED " + $full)
    } catch {
        Write-Output ("ERROR " + $full + " : " + $_.Exception.Message)
    }
}

# Live consumers: any process whose command line mentions build2 paths other
# than the porters' own working dirs.
$live = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -like '*build2*' } |
    Select-Object -ExpandProperty ProcessId
Write-Output ("LIVE-PROCS-WITH-BUILD2 " + ($live -join ','))

$top = Get-ChildItem -LiteralPath $build2 -Force
foreach ($t in $top) {
    $name = $t.Name
    $full = $t.FullName
    if ($keepTop -contains $name) {
        # Descend only where the keep set requires selective removal.
        if ($name -eq 'codex_fix250generationchain01') {
            foreach ($c in (Get-ChildItem -LiteralPath $full -Force)) {
                if ($keepCF -contains $c.Name) { continue }
                Remove-Tree $c.FullName
            }
        } elseif ($name -eq 'coder-grammar-20261127') {
            foreach ($c in (Get-ChildItem -LiteralPath $full -Force)) {
                if ($keepCG -contains $c.Name) { continue }
                Remove-Tree $c.FullName
            }
        } elseif ($name -eq 'sol-address-array-type-20261127') {
            foreach ($c in (Get-ChildItem -LiteralPath $full -Force)) {
                if ($keepSA -contains $c.Name) { continue }
                Remove-Tree $c.FullName
            }
        }
        # everything else in keepTop: whole keep
        continue
    }
    Remove-Tree $full
}

"FREE-AFTER " + (Get-PSDrive C).Free | Out-File $log -Append -Encoding utf8
Write-Output ("FREE-AFTER " + (Get-PSDrive C).Free)
Write-Output ("REPORT " + $log)
