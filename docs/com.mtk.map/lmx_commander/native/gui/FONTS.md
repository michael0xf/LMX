# Шрифты Commander

[Рабочая область](../../layout.lmx) задаёт высоту строки и порядок семейств.
[Окно](port_sdl.c) учитывает масштаб дисплея. Из доступных семейств оно
выбирает первое, в котором знаки `AiW.0` имеют одинаковую ширину. В штатном
документе задано только `monospace`: гарнитуру выбирает системный порт.
[Подбор в окне](device.lm2) проверяет размеры от 8 до 48 с учётом масштаба.
[Алгоритм выбора](../../font.lm2) оставляет ближайшую к заданной высоту
строки и округляет размеры ячейки вверх до чётных пикселей. Ctrl с плюсом,
минусом или колесом мыши повторяет подбор, Ctrl+0 возвращает высоту документа. Системные шрифты в комплект не входят.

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

### Один встроенный шрифт на C99

Чтобы собрать [ncfont](font_stb.c) без Fontconfig, FreeType, HarfBuzz,
DirectWrite и Core Text, передайте сборщику путь к **доверенному** файлу
моноширинного шрифта TrueType с латиницей и кириллицей. Подходит один
`.ttf` с контурами TrueType, например DejaVu Sans Mono. Шрифт выбирает
сборщик. Проверка заголовка не защищает от повреждённых или вредоносных
файлов. [stb_truetype.h](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_truetype.h)
доверяет смещениям внутри файла.

Для Linux с установленным DejaVu Sans Mono выполните

```sh
TTF=/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf
NC_FONT_TTF="$TTF" FONT_CFLAGS="-pedantic-errors -Werror" sh "$G/build_font_linux.sh" "$OUT"
cc -std=c99 -pedantic-errors "$G/font_check.c" -L"$OUT" -lncfont -Wl,-rpath,"$OUT" -o "$OUT/font-check"
"$OUT/font-check"
readelf -d "$OUT/libncfont.so" | grep NEEDED
```

На macOS задайте `TTF` для своей машины и выполните
`NC_FONT_TTF="$TTF" sh "$G/font_mac.sh" "$OUT"`.
В MSYS2 UCRT64 используйте `NC_FONT_TTF="$TTF" sh "$G/font_win.sh" "$OUT"`.
Дальше выполните команды для `font_check.c` из раздела своей системы.
[Сборщику](font_stb.sh) нужны компилятор C99 (`FONT_CC`), `sh`, `od` и `awk`.
Без переменной `NC_FONT_TTF` эти три сценария собирают системный порт.
Пустое значение считается ошибкой.

Тот же выбор действует при сборке [оконного комплекта](../../../http/network/kit/window.sh)
из исходников. Эта команда создаёт новый каталог со всеми тремя библиотеками.

```sh
NC_FONT_TTF="$TTF" sh docs/com.mtk.map/http/network/kit/window.sh --runtime "$HOME/lmx-runtime"
```

Если задан `SDL_RUNTIME`, комплект возьмёт уже готовый ncfont. При сборке
из исходников байты шрифта входят в библиотеку. При запуске отдельный
файл не нужен. Для распространения проверьте условия лицензии выбранного
шрифта и добавьте требуемые уведомления. При отдельной сборке ncfont сценарий копирует
[лицензию stb](../../../../../third_party/lmx_c99_compact/vendor/stb/LICENSE)
в `stb-LICENSE.txt` (вариант A, MIT).

Порт принимает только `monospace`. Окно пробует это имя последним.
При открытии проверяется одинаковая ширина `AiW.0`. Порт выводит первый
знак группы и может наложить по центру один знак U+0300–U+036F. Для
отсутствующей буквы используется U+FFFD или `?`. Подбора другого шрифта,
контекстного формирования глифов, точной расстановки диакритики и цветных
эмодзи здесь нет. Для сложных письменностей используйте системный порт.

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
