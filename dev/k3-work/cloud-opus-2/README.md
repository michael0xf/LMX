# cloud-opus-2: ядро в WebAssembly, бегун и страница

Задание: [START.md](START.md). Здесь описано, что лежит в папке и как это запускать.

## Что где

| Файл | Что это |
| --- | --- |
| [`run/runner.lm2`](run/runner.lm2) | **Бегун**: программа на L2, которая читает текст программы и исполняет её корень интерпретатором. Собирается и для Linux, и в модуль. |
| [`run/doors.sh`](run/doors.sh) | Порождает `doors.lm2`: формы вызовов C, которые бегун отдаёт программам. |
| [`run/build.sh`](run/build.sh) | Переводит бегун инструментом ядра. |
| [`run/prepare.sh`](run/prepare.sh), [`run/books.py`](run/books.py) | Раскладывают таблицу приёмки и 764 программы книги по папкам, по одной на случай. |
| [`run/compare.sh`](run/compare.sh) | Сверяет на Linux две дороги одной программы: переводчик и бегун. |
| [`wasm/build.sh`](wasm/build.sh) | C продукта в модуль `wasm32-wasi` без потоков. |
| [`wasm/system.c`](wasm/system.c), [`wasm/tag.s`](wasm/tag.s) | То, чего нет в libc: границы стека, слова при запуске второго Thread, ожидание по часам, метка `longjmp`. |
| [`wasm/wasi.mjs`](wasm/wasi.mjs) | Вызовы системы, которые импортирует модуль, над файлами в памяти. Один текст для страницы и для Node. |
| [`wasm/ready.mjs`](wasm/ready.mjs) | Бегун, доведённый до готовности один раз. Каждая программа начинает с копии его памяти. |
| [`wasm/table.mjs`](wasm/table.mjs) | Таблица приёмки интерпретатором в модуле. |
| [`wasm/node.mjs`](wasm/node.mjs), [`wasm/try.mjs`](wasm/try.mjs) | Запуск любого модуля и нескольких программ бегуном в Node. |
| [`run/linux.sh`](run/linux.sh) | Повторяет на Linux строки таблицы, не прошедшие в модуле. |
| [`kernel/`](kernel) | Правки ядра скриптами: `apply_signature.py`, `apply_wide.py` с проверкой чисел `wide_check.lm2` и `apply_exit_interpreter.py`, выход корня в интерпретаторе. Программы и ответы к нему в `kernel/exit/`: `sh kernel/exit/run.sh <бегун>`. |
| [`finds/`](finds/README.md) | Находки с программами. |
| [`results/`](results) | Ответы на ядре 222: книга двумя дорогами, таблица приёмки в модуле, её повтор на Linux и блоки кода сайта. |
| [`page/`](page) | Страница: `page.html`, `page.mjs`, `worker.mjs`, примеры из учебника на двух языках (`examples/`) и `build.mjs`, который собирает всё в один файл. `check.mjs` проверяет её в Chromium вместе с программами из `more/`, `time.mjs` меряет время до первого ответа. |
| [`page/button/`](page/button) | Образец кнопки «Выполнить» под блоками кода сайта: `button.mjs`, сборка папки и проверка на страницах сайта. |
| [`page/blocks.mjs`](page/blocks.mjs) | Какие блоки кода документов сайта исполняются как написаны. |

## Сборка

Для модуля нужен один пакет, `ziglang` 0.17.1 из PyPI: в нём clang 22 и wasi-libc. `TOOL` — переводчик ядра с `lmx.c` и `lmx.lmx` рядом.

```sh
python3 -m pip download --no-deps ziglang==0.17.1 && python3 -m zipfile -e ziglang-*.whl zig && chmod +x zig/ziglang/zig
export ZIG=$PWD/zig/ziglang/zig D=dev/k3-work/cloud-opus-2 B=/tmp/cloud-opus-2
sh $D/run/build.sh $B/run                                       # бегун: $B/run/product/lmx.c и lmx.lmx
sh $D/wasm/build.sh $B/run/product $B/runner.wasm               # для браузера и Node; третье слово new — для wasmtime
node $D/page/build.mjs $B/runner.wasm $B/run/product/lmx.lmx $B/lmx.html
node $D/page/check.mjs $B/lmx.html
node $D/page/button/build.mjs $B/runner.wasm $B/run/product/lmx.lmx . $B/run-folder       # кнопка: папка для html/run
node $D/page/button/check.mjs $B/run-folder .
```

В примерах и программах `more/` первая строка — название, а комментарий `# in English | по-русски` делится между языками страницы.

Так же собирается сам переводчик: `sh $D/wasm/build.sh seed/linux $B/lmx.wasm`.

## Бегун на Linux

`run/product/lmx.c` собирается как любой продукт. Слова запуска те же, что у инструмента, без папки продукта:

```sh
lmx <рецепт> <папка исходников> <программа>
```

Выход бегуна равен выходу программы. Хозяину модуля бегун прибавляет 256, когда остановил программу сам: иначе свой 65 не отличить от 65, с которым вышла программа. Если программа не дошла до конца, бегун говорит причину и выходит с 64 (текст не прочитан), 65 (интерпретатор отказал в форме или действии), 66 (отказ, которого никто не поймал) или 67 (память).

Вызов функции C из программы идёт через строку, которую бегун сам завёл, вызвав её в `doors.lm2`. Если нужной формы нет, интерпретатор называет её словами, например `c.strcmp: int @char @char`. Тогда её добавляют в `run/doors.sh`.

## Стек

У WebAssembly два стека: свой в памяти модуля и стек движка, размер которого программа узнать не может. Ядро следит за первым. Чтобы он кончался раньше второго, хост говорит в `LMX_STACK`, сколько байт программе можно занять. Подходит восьмая часть стека движка: при 984 КиБ в Node это 128 КиБ. Страница берёт 64 КиБ.

## Самоперевод в Node

```sh
mkdir /tmp/out && ulimit -s 65536
node --stack-size=60000 $D/wasm/node.mjs $B/lmx.wasm seed/linux/lmx.lmx /tmp/out \
    /lmx.c=seed/linux/lmx.c /src=src -- /src/tool/recipe.lm2 /src/kernel /src/tool/tool-program.lm2 /out
for f in lmx.c lmx.lmx lmx.build; do cmp /tmp/out/$f seed/linux/$f; done
```

Рядом с модулем должны лежать `lmx.lmx` и `lmx.c`, как рядом с обычным переводчиком. Путь к себе ядро берёт у системы, читая ссылку `/proc/self/exe`: её даёт `wasi.mjs`. Для wasmtime ссылка нужна относительная (`lmx`), абсолютную он не выдаёт.
