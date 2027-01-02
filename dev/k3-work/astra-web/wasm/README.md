# LMX Commander и Tool для WASM · WASI · Node.js

Распакуйте общий ZIP и установите Node.js 24. В каталоге с `commander.mjs` выберите один из двух способов запуска.

```sh
node commander.mjs --terminal
node commander.mjs --gui
```

Обе команды запускают общий Commander через `NcDbCommand.app\run()`.
Вслед за режимом можно указать начальные каталоги для левой и правой панелей.
[Условия запуска](commander/kit.md) · [Сборка Full](commander/README.md) · [Сравнение с Linux](commander/parity/README.md).

В `programs/commander/` находятся два комплекта исходников и рецептов.
Терминал загружает `terminal/lmx.wasm`, окно загружает `window/lmx.wasm`.
У каждого есть свой граф `lmx.lmx` и каталог `lmx.sqlite`. Переводчик
`LMX-Tool/lmx.wasm` можно проверить и пересобрать из `core/src`.
Для пересборки нужен Zig 0.17.1 в PATH или в переменной `ZIG`.

```sh
node LMX-Tool/lmx.mjs --check
node LMX-Tool/rebuild.mjs
node abi/full/libraries.mjs --info
node --no-addons abi/full/check-all.mjs
```

## Сборка на Linux

Для выпуска `tools/platforms/release-kits.py wasm-wasi-node` берёт из промежуточной
сборки переводчик, клиент X11 и лицензии, добавляет источники ядра и библиотеки,
затем собирает обе версии Commander. Если хотя бы одна отсутствует или
в поставку попали тестовые панели, сборка завершается с ошибкой.

### Промежуточная сборка

Двухаргументная форма `build.sh` и задание `commander-wasi.yml` используют
маленькую программу `Panels.app` для проверки компилятора, экрана и ввода.
Этот промежуточный архив служит входом для сборки Full.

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
