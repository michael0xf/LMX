# cloud-opus-2: ядро в WebAssembly

Задание: [START.md](START.md). Здесь описано, что лежит в папке и как это запускать.

| Файл | Что это |
| --- | --- |
| [`wasm/build.sh`](wasm/build.sh) | C продукта (самого переводчика или программы) в модуль `wasm32-wasi` без потоков. |
| [`wasm/tag.s`](wasm/tag.s) | Метка исключения, которой передаётся `longjmp`. В `wasi-sdk` она есть, в libc от zig нет. |
| [`wasm/wasi.mjs`](wasm/wasi.mjs) | Вызовы системы, которые импортирует модуль, над файлами в памяти. Один текст для страницы и для проверок в Node. |
| [`wasm/node.mjs`](wasm/node.mjs) | Запуск модуля в Node. |

## Сборка

Нужен один пакет, `ziglang` 0.17.1 из PyPI: в нём clang 22 и wasi-libc.

```sh
python3 -m pip download --no-deps ziglang==0.17.1 && python3 -m zipfile -e ziglang-*.whl zig && chmod +x zig/ziglang/zig
export ZIG=$PWD/zig/ziglang/zig
sh dev/k3-work/cloud-opus-2/wasm/build.sh seed/linux /tmp/lmx.wasm          # для браузера и Node
sh dev/k3-work/cloud-opus-2/wasm/build.sh seed/linux /tmp/lmx-new.wasm new  # для wasmtime
```

## Самоперевод в Node

```sh
mkdir /tmp/out && ulimit -s 65536
node --stack-size=60000 dev/k3-work/cloud-opus-2/wasm/node.mjs /tmp/lmx.wasm seed/linux/lmx.lmx /tmp/out \
    /lmx.c=seed/linux/lmx.c /src=src -- /src/tool/recipe.lm2 /src/kernel /src/tool/tool-program.lm2 /out
for f in lmx.c lmx.lmx lmx.build; do cmp /tmp/out/$f seed/linux/$f; done
```

Рядом с модулем должны лежать `lmx.lmx` и `lmx.c`, как рядом с обычным переводчиком. Путь к себе ядро берёт у системы, читая ссылку `/proc/self/exe`: её даёт `wasi.mjs`. Для wasmtime ссылка нужна относительная (`lmx`), абсолютную он не выдаёт.
