# З4. Ядро 221 под QEMU

Tool, собранный для каждого из трёх вариантов Linux, перевёл
[`root_write`](../../../../lmx-dev/kernel-3/programs/root_write.lm2) под QEMU.
В каждом случае `cmp` подтвердил побайтное совпадение обоих файлов,
`lmx.c` и `lmx.lmx`, с переводом на x86-64.

Отдельно для каждой архитектуры скомпилирован и запущен один и тот же C
четырёх программ, полученный на x86-64. В таблице указаны коды завершения.

| Linux под QEMU user 10.0.13 | [callback_plain](../../../../tools/lmx_dev/acceptance_cases.tsv#L918) | [throws_value_two](../../../../tools/lmx_dev/acceptance_cases.tsv#L282) | [interpreter_index](../../../../tools/lmx_dev/acceptance_cases.tsv#L643) | [root_write](../../../../tools/lmx_dev/acceptance_cases.tsv#L426) |
| --- | ---: | ---: | ---: | ---: |
| По таблице приёмки | 7 | 0 | 0 | 0 |
| i386, 64-битный `time_t`, GCC 14.2.0 | 7 | 0 | 0 | 0 |
| AArch64, Clang 19.1.7 | 7 | 0 | 0 | 0 |
| RISC-V 64, Clang 19.1.7 | 7 | 0 | 0 | 0 |

Код 7 — ожидаемый результат вызова метода по адресу. Остальные три пробы
проверяют перенос `int` и `size_t` при исключении, вычисление индекса
и `sys.alignof` в интерпретаторе, запись в объявление корня.
Все три цели используют порядок байтов little-endian. На i386 у указателя,
`long` и `size_t` по 4 байта, на AArch64 и RISC-V 64 по 8. Для этих сборок
`char` имеет знак на i386 и не имеет знака на AArch64 и RISC-V 64.

При попытках полного самоперевода на AArch64 процесс получал SIGKILL (код 137).
Это произошло и при уменьшении кэша QEMU до 48 и 16 МиБ. Причина не установлена.
Для RISC-V 64 здесь проверен перевод `root_write` без полного самоперевода.
Все исполнения проходили под эмулятором на Linux x86-64.

## Повтор

В корне репозитория на `18faae8e54` ещё лежит затравка 220. Два перевода
исходников из `lmx-dev/kernel-3` дают третье поколение 221, которое использовано
в этих пробах. SHA-256 его `lmx.c` равен
`f5de04529efbed4845718ff656364451f3e60d76a981ff5b141291b15474c100`.

Команды рассчитаны на Debian 13 с `gcc-multilib`, `libc6-dev-i386`,
`lib32atomic1`, `clang-19`, `lld-19`, `qemu-user`, а также с
`libc6-dev-ARCH-cross`, `linux-libc-dev-ARCH-cross` и `libgcc-14-dev-ARCH-cross`
для `arm64` и `riscv64`. При локальной распаковке пакетов нужно указать Clang
путь к их корню через `--sysroot` и путь к каталогу `usr` внутри него через
`--gcc-toolchain`. Статическая сборка использует `libatomic` целевой архитектуры.

```sh
set -eu
K="$PWD/lmx-dev/kernel-3"
W=$(mktemp -d)
. tools/lmx_dev/target_row.sh
mkdir "$W/1" "$W/2" "$W/3"
cp seed/linux/lmx.c seed/linux/lmx.lmx seed/linux/lmx.build "$W/1/"
for n in 1 2 3; do
    d="$W/$n"
    lmx_target "$d/lmx.build" ""
    gcc $CFLAGS "$d/lmx.c" -o "$d/lmx" $LIBS
    if [ "$n" -lt 3 ]; then
        "$d/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/$((n+1))"
    fi
done
echo "f5de04529efbed4845718ff656364451f3e60d76a981ff5b141291b15474c100  $W/3/lmx.c" | sha256sum -c -
table=tools/lmx_dev/acceptance_cases.tsv
cases='callback_plain throws_value_two interpreter_index root_write'
for name in $cases; do
    file=$(awk -F '\t' -v n="$name" '$1 == n {print $2}' "$table")
    entry=$(awk -F '\t' -v n="$name" '$1 == n {print $3}' "$table")
    s="$W/$name/sources"
    mkdir -p "$W/$name/host"
    LMX_CASE_WAY=short sh tools/lmx_dev/prepare_case.sh "$K" "$s" "$K/tests/$file" "$entry"
    "$W/3/lmx" "$s/recipe.lm2" "$s" "$s/program.lm2" "$W/$name/host"
done
for t in i386 aarch64 riscv64; do
    case "$t" in
        i386) set -- gcc -m32 -D_TIME_BITS=64 -D_FILE_OFFSET_BITS=64 ;;
        *) set -- clang-19 --target="$t-linux-gnu" --gcc-toolchain=/usr -fuse-ld=lld-19 ;;
    esac
    d="$W/$t"
    mkdir -p "$d/out"
    cp "$W/3/lmx.c" "$W/3/lmx.lmx" "$W/3/lmx.build" "$d/"
    "$@" -static $CFLAGS "$d/lmx.c" -o "$d/lmx" $LIBS
    s="$W/root_write/sources"
    "qemu-$t" "$d/lmx" "$s/recipe.lm2" "$s" "$s/program.lm2" "$d/out"
    for f in lmx.c lmx.lmx; do
        cmp "$d/out/$f" "$W/root_write/host/$f"
    done
    for name in $cases; do
        p="$d/$name"
        mkdir "$p"
        cp "$W/$name/host/lmx.lmx" "$p/"
        "$@" -static $CFLAGS "$W/$name/host/lmx.c" -o "$p/lmx" $LIBS
        rc=0
        (cd "$p" && "qemu-$t" "$p/lmx") || rc=$?
        printf '%s %s %s\n' "$t" "$name" "$rc"
        test "$rc" = "$(awk -F '\t' -v n="$name" '$1 == n {print $4}' "$table")"
    done
done
```

## WASM и Android

Для `wasm32-wasi` Clang 19.1.7 и Debian `wasi-libc` по умолчанию остановились
на `setjmp.h` из [interpreter.lm2](../../../../lmx-dev/kernel-3/kernel/interpreter.lm2#L2)
и [thread.lm2](../../../../lmx-dev/kernel-3/kernel/thread.lm2#L1).
С `-mexception-handling -mllvm -wasm-enable-sjlj` получен объект `lmx.o`.
При линковке с `-lsetjmp -latomic -lm` отсутствует `libatomic`.
Повтор с `-pthread` и без `-latomic` показал ещё три препятствия.

| Сообщение линкера | Где используется |
| --- | --- |
| Нет `__atomic_load_4`, `__atomic_load_8`, `__atomic_store_4`, `__atomic_store_8`, `__atomic_exchange_4` | [atomic_doors.lm2, 9–25](../../../../lmx-dev/kernel-3/kernel/atomic_doors.lm2#L9), [memory.lm2, 675–710](../../../../lmx-dev/kernel-3/kernel/memory.lm2#L675) |
| Нет `pthread_getattr_np`, `pthread_create`, `pthread_detach` | [platform.lm2, 612](../../../../lmx-dev/kernel-3/kernel/platform.lm2#L612) и [690–695](../../../../lmx-dev/kernel-3/kernel/platform.lm2#L690) |
| Для разделяемой памяти в `dlmalloc.o` не хватает `atomics` или `bulk-memory`. Программа ожидает свой `errno` для каждого потока, библиотека размещает его в общей секции `.bss` | [l1_platform.lm2, 94](../../../../lmx-dev/kernel-3/kernel/l1_platform.lm2#L94), [platform.lm2, 650](../../../../lmx-dev/kernel-3/kernel/platform.lm2#L650) |

Этот комплект WASI не дал исполняемого модуля.
Для Android проверены только предопределённые макросы Clang
(`-dM -E -x c /dev/null`). На `armv7a-linux-androideabi24` и
`aarch64-linux-android24` задан `__CHAR_UNSIGNED__=1`. Указатель,
`long` и `size_t` занимают по 4 и по 8 байт соответственно. Сборки с
Android NDK и исполнения на Android не было.
