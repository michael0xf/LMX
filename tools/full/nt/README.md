# LMX Full · Windows NT x86

В `abi/full` находятся 198 статических библиотек и общая `lmx_full.dll`.
Файл `liblmx_full.dll.a` — библиотека импорта DLL. Список внешних имён
находится в `check/exports.txt`, результаты сверки по библиотекам в
`report.json`. Загрузчик Compact по-прежнему называется `lmx.dll`.

Для сборки своего клиента замените `check/test.c` в примере своим файлом.
Запускайте команды из `abi/full` с установленным MinGW-w64 для i686.

```sh
i686-w64-mingw32-gcc-posix check/test.c @static.rsp -o static.exe
i686-w64-mingw32-gcc-posix -DTEST_DLL check/test.c @dynamic.rsp -o dynamic.exe
```

Для проверки готовых программ выполните в командной строке Windows из
`abi\full` следующие команды. Тесту PnetCDF нужен доступ на запись.

```bat
set PATH=%CD%;%PATH%
check\nt-static.exe
check\nt-dynamic.exe
check\test-pair.exe
check\nt-pair-dll.exe
cd check\l2
nt-l2-static.exe
nt-l2.exe
```

Два последних файла собраны из одной программы LMX с адаптерами SQLite,
LZ4, Zstd, miniz и cglm. Рядом находятся её исходники и графы.
Клиенты проверяют TLS с временным сертификатом в памяти. Для внешних соединений укажите файл корневых сертификатов. Два локальных процесса
PnetCDF обмениваются через каналы Windows без установки Open MPI.
На NT 4.0 с Winsock 2 используется резервный путь для IPv4. Возможности
ввода и обнаружения устройств зависят от версии Windows.

## Windows NT x86 developer notes

The 198 static archives and the combined PE32 DLL share a source inventory.
The separate import library is for DLL clients. Build from this directory
with the two MinGW-w64 commands above. Substitute your own translation unit
for the example and keep the DLL on the search path for dynamic clients.
The first pair of tests exercises C calls. The dynamic test resolves all
named exports. The second pair runs PnetCDF with two local processes on a
writable filesystem. The last pair runs the same translated L2 program
with static and dynamic linkage. Keep the matching .lmx files next to the
executables. TLS uses explicit CA files. Older Winsock uses IPv4 fallback.
HID, raw input, device discovery and DNS SRV depend on the host system.
