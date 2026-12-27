# Оконный Commander для комплекта Mix

Если в комплекте уже есть папка `window`, переходите к проверке и запуску.
В остальных случаях [window.sh](window.sh) добавит её к готовому терминальному
комплекту на той же машине. Сценарий оставляет терминал, профили и права как
есть. При наличии `window` он остановится.

Команды выполняются из корня исходников LMX в оболочке sh. В Linux
[проверка на L2](check_window.lm2) использует Tool и компилятор C.
В macOS, в Windows и при установке готовых библиотек без Tool нужен
Python 3 той же архитектуры, что и Commander. В Windows откройте
MSYS2 UCRT64 и используйте Python для Windows. Укажите свои пути.

```sh
K=docs/com.mtk.map/http/network/kit
KIT="$HOME/mix-kit"
export TOOL="$HOME/lmx-tool/lmx"
```

## Подготовка системы

Для окна с одним доверенным моноширинным шрифтом задайте перед сборкой
`export NC_FONT_TTF=/path/to/mono.ttf`. Тогда [растеризатор C99](../../../lmx_commander/native/gui/FONTS.md)
включит шрифт в `ncfont`. В Linux пакеты `libfontconfig1-dev`, `libfreetype-dev`,
`libharfbuzz-dev` и `fonts-dejavu-core` для этого порта не требуются.
Для сложного формирования глифов и подстановки шрифтов оставьте системный порт.

**Linux.** Для Debian или Ubuntu установите пакеты для сборки SDL3, шрифтов
и X11. Сеанс Wayland может запускать эту сборку через XWayland.

```sh
sudo apt-get install build-essential cmake pkg-config python3 libfontconfig1-dev \
  libfreetype-dev libharfbuzz-dev fonts-dejavu-core libx11-dev libxext-dev \
  libxrandr-dev libxcursor-dev libxfixes-dev libxi-dev libxrender-dev \
  libxss-dev libxtst-dev
export NC_SDL_WAYLAND=OFF
```

Для собственной поддержки Wayland дополнительно установите `libwayland-dev`,
`libwayland-bin`, `libxkbcommon-dev`, `libegl-dev`, `libgles-dev` и
`libdecor-0-dev`, затем выполните `unset NC_SDL_WAYLAND`.
В [описании SDL3](../../../lmx_commander/native/gui/SDL.md) есть настройки
сборки для каждой оконной системы.

**Windows x64.** В MSYS2 UCRT64 установите GCC с C++, CMake, Ninja и Python.

```sh
pacman -S --needed mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-cmake \
  mingw-w64-ucrt-x86_64-ninja mingw-w64-ucrt-x86_64-python
export PYTHON=/ucrt64/bin/python.exe
TOOL="$HOME/lmx-tool/lmx.exe"
```

По умолчанию сценарий соберёт SDL3 из исходников LMX. Вместо этой сборки
можно распаковать [официальный архив SDL3 3.4.20 для Windows x64](https://libsdl.org/release/SDL3-3.4.20-win32-x64.zip)
и задать `SDL3_NATIVE` полным путём к распакованной `SDL3.dll`. Другой
вариант даёт [пакет MSYS2](https://packages.msys2.org/packages/mingw-w64-ucrt-x86_64-sdl3).

```sh
pacman -S --needed mingw-w64-ucrt-x86_64-sdl3
export SDL3_NATIVE=/ucrt64/bin/SDL3.dll
```

Две библиотеки Commander сценарий соберёт сам. Для `ncfont.dll` нужен
DirectWrite из MinGW-w64, для `nc_image.dll` нужен GCC. В прежней сборке
декодера TinyCC были ошибки цвета JPEG.

**macOS.** Установите Xcode Command Line Tools, CMake и Python 3.
Используйте `export CC=clang`. Сценарий соберёт SDL3, шрифты Core Text
и декодер под архитектуру компьютера.

## Добавление окна

Выберите один способ. С готовой оконной парой укажите папку, где рядом лежат
графический `lmx_commander` (в Windows `lmx_commander.exe`) и
`lmx_commander.lmx` от той же сборки. Пара из папки `terminal` не подойдёт.

```sh
sh "$K/window.sh" "$KIT" "$HOME/commander-gui"
```

Для сборки самого Commander из исходников нужен Tool со своими
`lmx.build` и `lmx.lmx` в одном каталоге. Для Linux и Windows
используется TinyCC из PATH или из `CC`.

```sh
sh "$K/window.sh" "$KIT" --build "$TOOL"
```

Обе команды сначала собирают библиотеки, проверяют их загрузку и наличие
драйвера рабочего стола. Если уже подготовлена папка со всеми тремя
библиотеками, задайте `SDL_RUNTIME` путём к ней. Используйте только один
из параметров `SDL_RUNTIME` и `SDL3_NATIVE`.

Чтобы собрать библиотеки один раз и сразу выпустить новый комплект
с терминалом и окном, выберите две ещё не существующие папки.

```sh
sh "$K/window.sh" --runtime "$HOME/mix-libs"
sh "$K/build.sh" "$TOOL" "$HOME/mix-new" "$HOME/mix-libs"
KIT="$HOME/mix-new"
```

## Проверка и запуск

В графическом сеансе выполните команду ниже. Она на полсекунды откроет
окно, получит его поверхность и обновит её. Без `--open` проверяются
загрузка библиотек и список драйверов, доступ к экрану не требуется.
Наличие одних `dummy` и `offscreen` проверку не проходит.

```sh
sh "$K/check_window.sh" "$TOOL" "$KIT/window" --open
```

Для отдельного каталога библиотек используйте
`sh "$K/check_window.sh" "$TOOL" "$SDL_RUNTIME" --runtime`.
В macOS, Windows и Linux без Tool выполните

```sh
"${PYTHON:-python3}" -B "$K/check_window.py" "$KIT/window" --open
```

После [знакомства машин и запуска владельца](START.md) укажите его адрес.

```sh
"$KIT/mix" window 192.168.1.10
```

В PowerShell из папки комплекта выполните `.\mix.exe window 192.168.1.10`.
Команда `mix panel` по-прежнему открывает терминальный Commander.
