$ErrorActionPreference = 'Continue'
$root = 'C:/Nyasha_Planet/LMX'
$stage = "$root/build2/coder-grammar-20261127/stage-p0a2-fu-02"
$app = "$root/build2/helper-ports-20261129/p05/build"
$dev = "$root/build2/lmx_dev/native/lmx-dev.exe"
New-Item -ItemType Directory "$app/build" -Force | Out-Null
if (-not (Test-Path "$app/src/l2src/convert.lm2")) { Copy-Item -Recurse "$stage/src" "$app/src" }
Copy-Item "$root/dev/script_ports/helper/p05/register_operator_depth_examples.lm2" $app -Force
$partNames = @(
    'tools/text.lm2', 'tools/docs_json.lm2', 'tools/docs_text.lm2',
    'tools/sha256.lm2', 'tools/unicode_lower.lm2', 'tools/os_native_path.lm2',
    'tools/os_file_open.lm2', 'tools/os_filesystem.lm2', 'tools/os_paths.lm2',
    'tools/os_windows_paths.lm2'
)
$parts = @($partNames | ForEach-Object { "$stage/$_" })
$common = "$root/dev/script_ports/helper/part/register_examples_common.lm2"
Write-Output "=== l2trans ==="
& $dev --root $root sandbox-build --cwd "$app/src" -- "$stage/coder-p0a2f02-feh01/l2trans.exe" `
    0 entry 0 -- --library --machine main --header "$app/build/register_operator_depth_examples.h.lm1" `
    "$app/register_operator_depth_examples.lm2" @parts $common l2src/convert.lm2 l2src/primitive.lm2 `
    "$app/build/register_operator_depth_examples.lm1"
Write-Output "=== l1trans header ==="
& $dev --root $root sandbox-build --cwd "$app/build" -- "$stage/coder-p0a2f02-feh01/l1trans.exe" `
    --unit-root "$app/build" register_operator_depth_examples.h.lm1 register_operator_depth_examples.lm1.h
Write-Output "=== l1trans c ==="
& $dev --root $root sandbox-build --cwd "$app/build" -- "$stage/coder-p0a2f02-feh01/l1trans.exe" `
    --unit-root "$app/build" register_operator_depth_examples.lm1 register_operator_depth_examples.c
Write-Output "=== gcc ==="
& $dev --root $root sandbox-build --cwd "$app/build" -- C:/Qt/Tools/mingw1310_64/bin/gcc.exe `
    -std=gnu11 -O2 -Werror=implicit-function-declaration `
    -Werror=incompatible-pointer-types "$app/build/register_operator_depth_examples.c" `
    -o "$app/register_operator_depth_examples.exe" -lshell32
Write-Output "=== gcc debug ==="
& $dev --root $root sandbox-build --cwd "$app/build" -- C:/Qt/Tools/mingw1310_64/bin/gcc.exe `
    -std=gnu11 -g -O0 -fno-omit-frame-pointer `
    "$app/build/register_operator_depth_examples.c" `
    -o "$app/debug10.exe" -lshell32
Write-Output "=== done ==="
