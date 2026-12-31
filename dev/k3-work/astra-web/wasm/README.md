# Панели Commander для WASM · WASI · Node.js

Один и тот же модуль работает в терминале и в графическом окне. Это компактная
версия панелей Commander. В ней нет встроенных приложений, сети, редактора,
перемещения и удаления файлов из полной версии.

## Запуск готовой сборки

В GitHub Actions откройте успешный запуск **Commander · WASI · Node.js**,
скачайте артефакт **LMX-Commander-WASI-Node** и распакуйте его целиком.
Проверяемая конфигурация — Linux x86-64, Node.js 24, терминал с ANSI и UTF-8.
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
по символическим ссылкам нет. Хост читает настоящие каталоги и по вашему
подтверждению копирует файлы. Не используйте эти ограничения как границу
безопасности для недоверенных файловых деревьев.

| Клавиша | Действие |
| --- | --- |
| Tab | Сменить панель |
| Стрелки, Home, End, PgUp, PgDn | Перейти по списку |
| Enter, Backspace, F2 | Открыть, вернуться на уровень выше, перейти к корню панели |
| F3 | Посмотреть начало файла в UTF-8, до 256 КиБ |
| F5, затем Y | Скопировать один файл в другую панель без перезаписи |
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

## Сборка из корня репозитория на Linux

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
node "$port/check.mjs" "$build/dist"
python3 "$port/check-terminal.py" "$build/dist"
PYTHON=/missing xvfb-run -a sh "$port/check-window.sh" "$build/dist"
LMX_WASI_WINDOW=tk xvfb-run -a sh "$port/check-window.sh" "$build/dist"
python3 -B tools/embedded/check_runtime.py wasi "$build/dist"
```

Сценарий переводит общую с NT и DOS программу Panels, MixaList и MixaShell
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
