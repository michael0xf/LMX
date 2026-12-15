$ErrorActionPreference='Stop'
$gcc='C:/Qt/Tools/mingw1310_64/bin/gcc.exe'
& $gcc -Wall -Wextra -Werror native-host.c '-Wl,--out-implib,host-imports.a' -o native-host.exe
if($LASTEXITCODE -ne 0){exit $LASTEXITCODE}
& $gcc -Wall -Wextra -Werror -shared native-module.c host-imports.a -o lmx-native-probe.dll
if($LASTEXITCODE -ne 0){exit $LASTEXITCODE}
& ./native-host.exe
exit $LASTEXITCODE
