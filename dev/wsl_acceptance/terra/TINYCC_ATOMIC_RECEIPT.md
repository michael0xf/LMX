# TinyCC и атомарные операции в WSL

Проверка 11 декабря 2026 года выполнялась под общей блокировкой на Linux x86-64 с Ubuntu Jammy. Сборку и компоновку выполнял только TinyCC `0.9.27`, установленный из пакета `0.9.27+git20200814.62c30a4a-1` в пользовательский каталог. Его бинарный файл `/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc` имеет SHA-256 `fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89`. Для предварительного поиска расположения заголовка и библиотеки отдельно вызывался `gcc -print-file-name`, но GCC не участвовал в компиляции и линковке проб.

TinyCC при `-std=c11` отказал на `_Atomic(int)` с `';' expected (got "value")`. Собственного `stdatomic.h` в его заголовках нет. Без дополнительного пути он не находится, а заголовок `/usr/lib/gcc/x86_64-linux-gnu/11/include/stdatomic.h` с явным `-I` отказал на `__ATOMIC_RELAXED undeclared`. Исходники отрицательных проб находятся рядом в `tinycc_atomic_syntax.c` и `tinycc_stdatomic_probe.c`.

Системная библиотека `/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0` имеет SHA-256 `d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36`. `nm -D --defined-only` показывает экспорт общего ABI `__atomic_load`, `__atomic_store`, `__atomic_exchange` и их размерных вариантов с суффиксами `_1`, `_2`, `_4`, `_8`, `_16`. Экспорты имеют версию `LIBATOMIC_1.0`. Обычный `-latomic` без дополнительного пути TinyCC не находит. Ссылка `/usr/lib/gcc/x86_64-linux-gnu/11/libatomic.so` ведёт к установленной `libatomic.so.1`.

Команда итоговой проверки выполнена без другого компилятора.

```sh
/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc \
  -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc \
  -std=c99 -L/usr/lib/gcc/x86_64-linux-gnu/11 \
  /mnt/c/Nyasha_Planet/LMX/dev/wsl_acceptance/terra/tinycc_libatomic_probe.c \
  -o /opt/apps/LMX/build/wsl-queue/tinycc-atomic-safe-20261211/generic \
  -pthread -latomic
/opt/apps/LMX/build/wsl-queue/tinycc-atomic-safe-20261211/generic
```

Исходник `tinycc_libatomic_probe.c` имеет SHA-256 `b90b7c81952776582712f7893c4cd24614c02592443d0b45209616bcdbf603b6`, ELF имеет SHA-256 `02cf624d0915a8a3e9d2f855a41477bbdbd410f95970f2245d34ac44ba1e9636`. `ldd` подтвердил зависимость от `libatomic.so.1`. Три запуска вернули 0 и одинаковую строку.

```text
libatomic generic PASS int32=41/42 size_t=7/9 pointer=old/new exchange_old_unique=4000 final_completes=4001 publication=1234
```

Проверяются прежнее и новое значения `exchange` для `int32_t`, `size_t` и указателя, а также публикация указателя между потоками через release и acquire. В конкурентном контроле два потока записывают по 2 000 различных значений. Барьеры перед работой и в её середине удерживают оба потока в работе. Проверка требует, чтобы все 4 000 прежних значений были различны, а вместе с последним значением составляли множество от 0 до 4 000. Три запуска показывают наблюдавшийся результат на этой платформе и не доказывают корректность всех возможных чередований.
