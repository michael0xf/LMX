# Системные шрифты Commander

[Рабочая область](../../layout.lmx) задаёт высоту строки и порядок семейств.
[Окно](port_sdl.c) учитывает масштаб дисплея. Из доступных семейств оно
выбирает первое, в котором знаки `AiW.0` имеют одинаковую ширину. Для
`monospace` выбор делает порт системы. Системные шрифты в комплект не входят.

Шрифтовую библиотеку достаточно собрать один раз для выбранной системы и
архитектуры. Положите её рядом с графическим Commander и [SDL3](SDL.md).
Для терминальной программы эти библиотеки не нужны.

| Порт | Что обеспечивает | Файл |
| --- | --- | --- |
| [Windows](font_win.cpp) | DirectWrite разбивает текст на фрагменты по шрифтам, включая замены для отсутствующих знаков. Порт переводит покрытие трёх цветовых каналов в серую маску и накладывает цвет текста | `ncfont.dll` |
| [Linux](font_linux.c) | Fontconfig подбирает семейство, HarfBuzz располагает знаки, FreeType рисует их | `libncfont.so` |
| [macOS](font_mac.c) | Core Text подбирает шрифты и формирует строку из группы знаков. Core Graphics рисует её в памяти | `libncfont.dylib` |

## Сборка и проверка

Выполните команды своей системы из корня проекта. В оболочке sh задайте
путь к исходникам и каталог программы.

```sh
G=docs/com.mtk.map/lmx_commander/native/gui
OUT="$HOME/lmx-window"
```

### Windows x64

В оболочке MSYS2 UCRT64 с пакетом `mingw-w64-ucrt-x86_64-gcc` выполните

```sh
sh "$G/font_win.sh" "$OUT"
gcc -std=c99 "$G/font_check.c" "$OUT/ncfont.dll" -o "$OUT/font-check.exe"
"$OUT/font-check.exe"
```

При кросс-сборке [скрипт](font_win.sh) выбирает `x86_64-w64-mingw32-g++`.
Другой компилятор MinGW-w64 можно указать через `CXX`. Запускайте проверку
на Windows с DLL в каталоге проверки.

При наличии Visual Studio Build Tools и Windows SDK можно собрать тот же
порт в консоли **x64 Native Tools Command Prompt**.

```bat
set "G=docs\com.mtk.map\lmx_commander\native\gui"
set "OUT=%USERPROFILE%\lmx-window"
call "%G%\font_win.cmd" "%OUT%"
cl /nologo /std:c11 /O2 /MT "%G%\font_check.c" "%OUT%\ncfont.lib" /Fo"%OUT%\font_check.obj" /Fe"%OUT%\font-check.exe"
"%OUT%\font-check.exe"
```

Файлы `.obj`, `.exp` и `.lib` нужны только при сборке. Для работы порта
Windows достаточно DLL и системной DirectWrite.

### Linux

Нужны C99, pkg-config и [заголовки трёх библиотек](SDL.md#linux).

```sh
sh "$G/build_font_linux.sh" "$OUT"
cc -std=c99 "$G/font_check.c" -L"$OUT" -lncfont -Wl,-rpath,"$OUT" -o "$OUT/font-check"
"$OUT/font-check"
```

### macOS

Нужны Xcode Command Line Tools. [Сборщик](font_mac.sh) использует Apple
Clang и системные Core Foundation, Core Graphics и Core Text.

```sh
sh "$G/font_mac.sh" "$OUT"
clang -std=c99 "$G/font_check.c" -L"$OUT" -lncfont -Wl,-rpath,@loader_path -o "$OUT/font-check"
"$OUT/font-check"
```

## Проверка знакоместа

[Клиент на C](font_check.c) обращается к тем же [трём функциям](font.h),
что и Commander. Он задаёт высоту 20 пикселей, печатает размер полученной
ячейки и при успехе выводит `PASS ncfont`. Ширина зависит от установленного
шрифта. В проверке используются `W`, `Ж`, буква с отдельным знаком ударения
и двойное знакоместо для `漢`. Пустое изображение, закраска соседних ячеек,
приём неверной последовательности UTF-8 или выбор вымышленного семейства
считаются ошибками.

Тесту не нужен дисплей. Он не отличает знак замены от правильного
иероглифа. В настоящем окне проверьте форму и ориентацию букв, положение
ударения, иероглиф рядом с правой границей панели и перенос окна между
дисплеями с разной плотностью. Для проверки конкретного письма в системе
должен быть хотя бы один шрифт с нужными знаками.
