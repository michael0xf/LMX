param(
    [Parameter(Mandatory = $true)][string]$Main,
    [Parameter(Mandatory = $true)][string]$Core,
    [Parameter(Mandatory = $true)][string]$Name
)
# Builds one program of item 10 from its main source and the shared core as a separate input (the same stage, pins
# and sandbox steps as build_p10.ps1). Output: <app>/<Name>.exe, intermediate files <app>/build/<Name>.*.
$ErrorActionPreference = 'Stop'
$root = 'C:/Nyasha_Planet/LMX'
$app = "$root/build2/haiku-ports-20261129/p10/app"
$dev = "$root/build2/lmx_dev/native/lmx-dev.exe"
$pin = Get-Content "$root/dev/application_sandboxes/check_coverage/toolchain.json" -Raw | ConvertFrom-Json
$stage = "$root/$($pin.stage)"

function Get-Pin([string]$path) { (Get-FileHash -Algorithm SHA256 $path).Hash.ToLower() }

$bad = @($pin.sha256.PSObject.Properties | Where-Object { (Get-Pin "$stage/$($_.Name)") -ne $_.Value } | ForEach-Object Name)
if ((Get-Pin "$root/$($pin.stageManifest)") -ne $pin.stageManifestSha256) { $bad += $pin.stageManifest }
$listed = @(Get-Content "$root/$($pin.stageManifest)")
foreach ($line in $listed) {
    $sum, $name = $line -split '  ', 2
    if ((Get-Pin "$stage/$name") -ne $sum) { $bad += $name }
}
if (@(Get-ChildItem -Recurse -File "$stage/src").Count -ne $listed.Count) { $bad += 'src' }
if ($bad.Count) { throw "stage differs from the pin: $($bad -join ', ')" }
"stage ok: $($listed.Count) listed files"

if (Test-Path "$app/src") { Remove-Item -Recurse -Force "$app/src" }
Copy-Item -Recurse "$stage/src" "$app/src"
New-Item -ItemType Directory -Force "$app/build" | Out-Null
# the frontend writes the intermediate outputs of the library parts into build/src/l2src; the folder must exist
New-Item -ItemType Directory -Force "$app/build/src/l2src" | Out-Null

$parts = @($pin.parts | ForEach-Object { "$stage/$_" }) + "$stage/tools/docs_unicode.lm2"

# the inputs are copied into the build folder (as the accepted check coverage build copies its main source)
New-Item -ItemType Directory -Force "$app/inputs" | Out-Null
Copy-Item -Force $Main "$app/inputs/$(Split-Path -Leaf $Main)"
Copy-Item -Force $Core "$app/inputs/$(Split-Path -Leaf $Core)"
$MainIn = "$app/inputs/$(Split-Path -Leaf $Main)"
$CoreIn = "$app/inputs/$(Split-Path -Leaf $Core)"

function Invoke-LmxSandbox([string]$cwd, [string[]]$tail) {
    $out = & $dev --root $root sandbox-build --cwd $cwd -- @tail | Out-String
    $log = ([regex]::Match($out, 'sandbox-build log: (\S+)')).Groups[1].Value
    if ($out -notmatch '"result":"passed"') { throw "sandbox step failed in $cwd; log $log" }
    "step ok: $log"
}

Invoke-LmxSandbox "$app/src" (@("$stage/$($pin.frontend)", '0', 'entry', '0', '--', '--library', '--machine', 'main',
    '--header', "$app/build/$Name.h.lm1", $MainIn, $CoreIn) + $parts +
    @('l2src/convert.lm2', 'l2src/primitive.lm2', "$app/build/$Name.lm1"))

Invoke-LmxSandbox "$app/build" @("$stage/$($pin.backend)", '--unit-root', "$app/build", "$Name.h.lm1", "$Name.lm1.h")
Invoke-LmxSandbox "$app/build" @("$stage/$($pin.backend)", '--unit-root', "$app/build", "$Name.lm1", "$Name.c")
Invoke-LmxSandbox "$app/build" @('C:/Qt/Tools/mingw1310_64/bin/gcc.exe', '-std=gnu11', '-O2',
    '-Werror=implicit-function-declaration', '-Werror=incompatible-pointer-types',
    "$app/build/$Name.c", '-o', "$app/$Name.exe", '-lshell32')

"built: " + (Get-Pin "$app/$Name.exe") + " " + "$app/$Name.exe"
