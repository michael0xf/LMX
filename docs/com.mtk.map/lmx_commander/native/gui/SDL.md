# SDL3 для оконного Commander

[Сборщик](build_sdl.sh) берёт [исходники SDL3](../../../../../third_party/lmx_c99_compact/vendor/sdl3/CMakeLists.txt)
из проекта, создаёт временный каталог CMake и копирует библиотеку
с лицензией в каталог графической программы. Один комплект подходит всем
повторным сборкам Commander той же архитектуры и с той же версией SDL3.
Терминальному комплекту эта библиотека не нужна.

Команды ниже выполняются из корня проекта в оболочке sh.

```sh
G=docs/com.mtk.map/lmx_commander/native/gui
OUT="$HOME/lmx-window"
sh "$G/build_sdl.sh" "$OUT"
```

CMake собирает SDL3 системным компилятором. Переменная `CC` остаётся
за TinyCC при сборке Commander. Задать другой компилятор C для SDL3
можно через `SDL_CC`, число параллельных заданий через `JOBS` (по умолчанию 2).

| Система | Что нужно для сборки | Файл рядом с программой |
| --- | --- | --- |
| Windows x64 | Оболочка MSYS2 UCRT64, MinGW-w64, CMake и Ninja из UCRT64 | `SDL3.dll` |
| Linux | CMake, GCC или Clang, make, pkg-config и заголовки оконных систем | `libSDL3.so.0` |
| macOS | Xcode Command Line Tools, Apple Clang, CMake и make | `libSDL3.0.dylib` |

В UCRT64 достаточно пакетов `mingw-w64-ucrt-x86_64-gcc`,
`mingw-w64-ucrt-x86_64-cmake` и `mingw-w64-ucrt-x86_64-ninja`.
На macOS выбирайте архитектуру той же машины, для которой собран Commander.
В Linux и macOS сборщик также создаёт ссылку без номера версии для компоновщика.

## Linux

Для Debian и Ubuntu набор пакетов зависит от оконной системы.
[Список проекта SDL](../../../../../third_party/lmx_c99_compact/vendor/sdl3/docs/README-linux.md)
включает также драйверы, которые Commander не использует.

| Назначение | Пакеты |
| --- | --- |
| Сборка и шрифт | `build-essential cmake pkg-config libfontconfig1-dev libfreetype-dev libharfbuzz-dev fonts-dejavu-core` |
| X11 | `libx11-dev libxext-dev libxrandr-dev libxcursor-dev libxfixes-dev libxi-dev libxrender-dev libxss-dev libxtst-dev` |
| Wayland | `libwayland-dev libwayland-bin libxkbcommon-dev libegl-dev libgles-dev libdecor-0-dev` |
| Методы ввода и дополнительные знаки | `libdbus-1-dev libibus-1.0-dev fonts-noto-cjk fonts-noto-color-emoji` |

Проверяйте строку `Video drivers` в выводе CMake. Для одного X11 задайте
`NC_SDL_WAYLAND=OFF`, для одного Wayland — `NC_SDL_X11=OFF`. Если нужны обе
системы, убедитесь в наличии обоих драйверов и проверьте запуск с
`SDL_VIDEO_DRIVER=x11` и `SDL_VIDEO_DRIVER=wayland` в соответствующих сеансах.

Системные шрифты подключает [отдельная библиотека](font_linux.c).
Fontconfig подбирает семейство, FreeType измеряет и рисует знаки, HarfBuzz
располагает их внутри ячейки. Указанные в документе семейства проверяются
по образцу `AiW.0`. При отсутствии знака библиотека подбирает шрифт
для всей группы символов, включая знаки ударения.

```sh
sh "$G/build_font_linux.sh" "$OUT"
cc "$G/font_check.c" -L"$OUT" -lncfont -Wl,-rpath,"$OUT" -o "$OUT/font-check"
"$OUT/font-check"
```

## Состав и проверка без дисплея

Включены видео, обработка событий, буфер обмена и вывод кадра.
При создании поверхности окна [SDL3](../../../../../third_party/lmx_c99_compact/vendor/sdl3/src/video/SDL_video.c)
может использовать текстуру. Для Wayland оставлен OpenGL ES, для Cocoa —
Metal. У Win32 и X11 есть собственные средства вывода поверхности.
Отключены звук, камера, игровые устройства, тактильная отдача, датчики,
управление питанием, системный лоток, отдельные диалоги и API SDL_GPU.
В отчёте SDL могут по-прежнему встречаться заглушки `dummy` отключённых
драйверов.

Для проверки на Linux без дисплея соберите отдельный комплект.

```sh
NC_SDL_HEADLESS=1 sh "$G/build_sdl.sh" "$HOME/lmx-headless"
```

В таком комплекте есть только видеодрайверы `dummy` и `offscreen`.
Выберите один через `SDL_VIDEO_DRIVER` при запуске. На нём можно проверить
отрисовку в память и события SDL. Для проверки системного буфера, методов
ввода и переноса окна между мониторами нужен сеанс с дисплеем.
