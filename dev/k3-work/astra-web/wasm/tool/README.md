# LMX Tool · wasm32-wasi

Команды выполняются из корня распакованного комплекта с Node.js 24.
Переводчик `LMX-Tool/lmx.wasm` работает отдельно от графа панелей Commander.
Ему нужны лежащие рядом файлы `lmx.lmx`, `lmx.header` и `lmx.build`.

## Проверка и самосборка

```sh
node LMX-Tool/lmx.mjs --check
node LMX-Tool/rebuild.mjs
```

Первая команда переводит ядро из `core/src/kernel/` по рецепту из
`core/src/tool/` и сравнивает граф и параметры сборки с поставкой. Для неё
достаточно Node.js. Вторая команда требует Zig 0.17.1 в PATH или переменную
`ZIG` с путём к исполняемому файлу. Она создаёт `rebuilt/`, собирает новый
`lmx.wasm`, повторяет перевод уже им, сверяет C, граф и параметры, затем
компилирует и запускает пример `40 + 2`. Ожидаемый код выхода примера равен
42. Для повторной проверки выберите новую папку, например
`node LMX-Tool/rebuild.mjs core/src rebuilt2`.

## Своя программа

```sh
mkdir demo
printf 'recipe:\n    start: compact\n    product: "lmx.c"\n    checks:\n' >demo/recipe.lm2
printf '40 + 2\n' >demo/program.lm2
node LMX-Tool/lmx.mjs demo/recipe.lm2 demo demo/program.lm2 output
node LMX-Tool/compile.mjs output
node LMX-Tool/lmx.mjs --run output
echo "$?"
```

Переводчик читает указанные файлы и папку исходников без символических
ссылок. Папка результата должна быть новой или пустой. В архив входит
только заголовок сгенерированного C. Сообщение `every method is walked`
означает, что переводчик заново обходит методы. После самосборки можно ускорить
перевод с помощью уже созданного C. Для этого после `lmx.mjs` и перед именем
рецепта добавьте `--tool rebuilt`. Линковка примера использует
один поток WASI. Для программ со своими библиотеками и системными вызовами
понадобятся соответствующие зависимости. Пакетный режим POSIX с
дочерними процессами недоступен.

## English

Run the commands above from the extracted kit root. Node.js 24 alone can
translate a recipe, source folder and program into a new or empty output
folder. The `--check` command reads the kernel in `core/src/` and compares
the resulting graph and build settings with the distributed Tool.
The translator walks all methods when only the C header stamp is present.
After a rebuild, pass `--tool rebuilt` before the recipe filename to use the
new translator and reuse its generated C.

For the second command and the example, put Zig 0.17.1 on PATH or set
`ZIG` to its executable path. Rebuilding creates `rebuilt/`, compiles a new
translator, checks that it reproduces its C, graph and settings, then builds
and runs a program that exits with 42. The WASI guest uses one thread and
has no POSIX child processes. Additional native libraries and system calls
require their own WASI bindings.
