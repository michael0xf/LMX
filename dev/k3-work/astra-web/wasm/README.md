# LMX Commander и Tool для WASM · WASI · Node.js

В общем ZIP Full три исполняемых модуля. `lmx.wasm` управляет панелями
в терминале и в окне. `LMX-Tool/lmx.wasm` переводит программы LMX в C
и строит граф. Через `abi/full/libraries.wasm` доступны библиотеки C.
Достаточно распаковать ZIP целиком и установить Node.js 24.
Проверяемая конфигурация — Linux x86-64, терминал с ANSI и UTF-8.
В Linux для окна нужен сеанс X11 или XWayland с обычной глубиной цвета 24 бита
и форматом BGRX. Клиент X11 и шрифт входят в сборку. Устанавливать пакеты
npm, Python и Tk для этого режима не требуется.

Из каталога с `commander.mjs` выполните одну из команд. Вместо `.` и `/tmp`
можно указать свои начальные каталоги.

```sh
node commander.mjs . /tmp
node commander.mjs --gui . /tmp
```

Без аргументов обе панели начнут с текущего каталога, с одним аргументом —
с указанного. Каждая панель считает свой начальный каталог корнем. Перехода
по символическим ссылкам нет. Хост читает настоящие каталоги и меняет файлы
в них по командам пользователя. Не используйте эти ограничения как границу
безопасности для недоверенных файловых деревьев.

| Клавиша | Действие |
| --- | --- |
| F1 | Справка |
| Tab | Сменить панель |
| Стрелки, Home, End, PgUp, PgDn | Перейти по списку |
| Enter, Backspace, F2 | Открыть, вернуться на уровень выше, перейти к корню панели |
| F3 | Посмотреть начало файла в UTF-8, до 256 КиБ |
| F4, Shift+F4 | Редактировать UTF-8 до 4 МиБ или создать файл. F2 сохраняет файл |
| F5, затем Y | Скопировать один файл в другую панель без перезаписи |
| F6, Shift+F6 | Переместить файл в другую панель или переименовать |
| F7, F8 | Создать каталог или удалить файл либо пустой каталог |
| F9, Shift+F9 | Сведения о файле и CRC32 или запрос SQLite в памяти |
| R | Обновить оба списка |
| Esc | Отменить копирование, закрыть просмотр или выйти |
| F10, Q | Выйти |

В окне работают одинарный и двойной щелчок, а также колесо мыши.
На других системах и в Linux без переменной `DISPLAY` используется адаптер
Python 3 с Tk. В Linux его можно выбрать через `LMX_WASI_WINDOW=tk`.
Переменная `PYTHON` задаёт путь к его интерпретатору. Оба адаптера получают
готовые пиксели из одного и того же модуля. Графическое окно показывает
символы из DejaVu Sans Mono, включая кириллицу. В терминале набор знаков
зависит от шрифта терминала.

## Переводчик и библиотеки в Full

В `core/src` лежит всё дерево исходников ядра и Tool, в `programs/panels`
находятся исходники и рецепт панелей. Первая команда проверяет перевод
ядра. Для второй нужен Zig 0.17.1 в PATH или в переменной `ZIG`.
Подробности и примеры приведены в `LMX-Tool/README.md` и `abi/full/README.md`.

```sh
node LMX-Tool/lmx.mjs --check
node LMX-Tool/rebuild.mjs
node abi/full/libraries.mjs --info
node abi/full/libraries.mjs --sql "SELECT 6*7 AS answer"
```

Список статических библиотек находится в `abi/full/contents.json`.
В `abi/full/reactor.json` отмечены неполные и неподключённые библиотеки.
Каждый запрос SQLite выполняется на чтение в отдельной базе в памяти.
WASI работает в один поток. Запуск дочерних процессов POSIX, нативные
приложения Commander, звук, SSH и сетевые клиенты СУБД в этот порт не входят.

## Сборка панелей и Tool из корня репозитория на Linux

Нужны GCC, Python 3, curl, dpkg-deb и Zig 0.17.1 из пакета ziglang. Для проверки окна в
Ubuntu дополнительно нужны `python3-tk xvfb xauth xdotool`.

```sh
ulimit -s 65536
build=$(mktemp -d)
port=dev/k3-work/astra-web/wasm
python3 -m pip install --target "$build/compiler" --no-deps ziglang==0.17.1
export ZIG="$build/compiler/ziglang/zig"
cp seed/linux/lmx.{c,build,lmx} "$build/"
gcc -O0 -w $(sed -n 's/^default\.switches=//p' "$build/lmx.build") "$build/lmx.c" -lm -latomic -o "$build/lmx"
sh "$port/build.sh" "$build/lmx" "$build/dist"
sh "$port/tool/build.sh" "$build/dist"
node "$port/check-system.mjs" "$build/dist"
node "$port/check-files.mjs" "$build/dist"
node "$port/check.mjs" "$build/dist"
python3 "$port/check-terminal.py" "$build/dist"
PYTHON=/missing xvfb-run -a sh "$port/check-window.sh" "$build/dist"
LMX_WASI_WINDOW=tk xvfb-run -a sh "$port/check-window.sh" "$build/dist"
python3 -B tools/embedded/check_runtime.py wasi "$build/dist"
```

Для выпуска Full сценарий `tools/platforms/release-kits.py` дополнительно
упаковывает `core/src` и подключает библиотеки через `tools/embedded/wasi/build.py`.

Сценарий сборки панелей переводит общую с NT и DOS программу Panels, MixaList и MixaShell
в C и граф `lmx.lmx`. Из C получается `lmx.wasm` для wasm32-wasi. Код LMX
внутри модуля обрабатывает перемещение курсоров, прокрутку и выбор панели.
Реализация WASI Preview 1 из cloud-opus-2 предоставляет граф. Импорты
`panels` связывают модуль с каталогами и экраном через Node.js. В терминале и в окне
общая раскладка ячеек и обработка указателя. Для запуска нужны все файлы
каталога `dist`, отдельный WASI-рантайм не требуется.

Внутри `lmx.wasm` работают `utf8.h` (Unlicense), `wcwidth` из wasi-libc
и `stb_truetype` (MIT или общественное достояние). Окно использует
общий модуль Commander `native/gui/font_stb.c`, встроенный DejaVu Sans
Mono 2.37 (Bitstream Vera и общественное достояние) и резервные знаки
Noto (SIL OFL 1.1). Тексты лицензий входят в каталог `licenses`. Клиент `x11`
2.3.0 и `os-homedir` 1.0.2 работают на стороне Node.js и поставляются в
`host/x11` вместе с лицензиями MIT.

Скрипт `assets.sh` проверяет SHA-256 трёх архивов до их распаковки.
Для повторной сборки без сети укажите каталог `LMX_WASI_CACHE` с уже
скачанными `fonts.deb`, `x11.tgz`, `home.tgz`.
