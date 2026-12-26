# З2. Лишний аргумент у вложенного метода на i386

[Пример Wide](wide/extra/wide.lm2) объявляет `n0`…`n32` во внешнем
`Outer`. Вложенный `Inner\take` читает только `n32`. На i386 в объявление,
определение и вызов метода попадает также адрес `n0`. Это расхождение можно
пропустить, если сравнивать лишь код завершения программы. Само значение
остаётся равным 32. Программа, собранная для i386 как GCC, так и TinyCC,
завершилась с ожидаемым кодом 0.

| Имен | Что читает `take` | Параметры в C на x86-64 | Параметры в C на i386 | Проверка сдвигов на i386 |
| ---: | --- | --- | --- | --- |
| 32 | `n31` | `int *lm_n31` | `int *lm_n31` | Нет сообщений |
| 33 | `n32` | `int *lm_n32` | `int *lm_n0, int *lm_n32` | Два сообщения UBSan |

Для каждой строки оба переводчика выдали одинаковый текст `lmx.lmx`.
В первой строке совпал и весь `lmx.c`. Во второй разница начинается уже
в сигнатуре. Для 33 имён статическая сборка i386 и динамическая с
`-fsanitize=shift` дали побайтно одинаковые C и LMX между собой.

## Почему это происходит

В [NeedTable](../../../../lmx-dev/kernel-3/kernel/layout.lm2#L1128-L1132)
единица хранения масок `masks` и `closure` имеет тип `size_t`.
[Число слов](../../../../lmx-dev/kernel-3/kernel/walk.lm2#L10260)
считается как `count / 64U + 1U`, а [выделение памяти](../../../../lmx-dev/kernel-3/kernel/walk.lm2#L10273-L10279)
отводит на слово `sizeof(size_t)` байт. На i386 при номере места 32
выбрано слово 0 и запрошен сдвиг на 32 при ширине слова 32 бита.
Обе операции в C имеют неопределённое поведение. Диагностика UBSan
одинакова в двух местах — `shift exponent 32 is too large for 32-bit type 'unsigned int'`.

| C поколения 3 | Место в исходнике | Действие |
| --- | --- | --- |
| 80157:152 | [walk.lm2, 10349](../../../../lmx-dev/kernel-3/kernel/walk.lm2#L10349) | Записать бит в `masks`, сдвиг влево |
| 76253:86 | [walk.lm2, 10189](../../../../lmx-dev/kernel-3/kernel/walk.lm2#L10189) | Прочитать бит из `closure`, сдвиг вправо |

[Запись через `every`](../../../../lmx-dev/kernel-3/kernel/walk.lm2#L10413)
использует ту же константу 64. На этой строке сообщения в данной пробе не было.
Для исправления число битов одного слова должно одинаково участвовать в
расчёте размера таблицы, выборе слова и позиции бита во всех трёх операциях.
Проверка границы должна сравнивать также переданные адреса.

## Сборка и размеры

GCC 14.2.0 под Linux x86-64, статическая сборка `-m32`, glibc Debian 13,
исполнение через QEMU user 10.0.13. Указатель, `size_t` и `long` на i386
занимают по 4 байта. У `time_t` с обычными флагами glibc i386 тоже четыре.
[Внешний тип](../../../../lmx-dev/kernel-3/kernel/layout.lm2#L12-L20)
задан как `longlong`, поэтому [проверка](../../../../lmx-dev/kernel-3/kernel/l1_receivers.lm2#L189)
прерывает сборку на строке 3152 C. Размер `lm_check_time_t_size` получается
отрицательным. Пара `-D_TIME_BITS=64 -D_FILE_OFFSET_BITS=64` снимает
это расхождение. GCC и TinyCC на i386 в этой конфигурации дали 8 байт
для `time_t`, 16 для `struct timespec`, смещение `tv_nsec` равно 8.

В [types.lm2](../../../../lmx-dev/kernel-3/kernel/types.lm2#L850)
память под элементы-адреса `part_length` и в
[walk.lm2](../../../../lmx-dev/kernel-3/kernel/walk.lm2#L10241)
под элементы `places` отводится по `sizeof(size_t)`. На проверенных целях
это равно ширине адреса. Для [size_t](../../../../lmx-dev/kernel-3/kernel/types.lm2#L32)
и [long](../../../../lmx-dev/kernel-3/kernel/types.lm2#L391) ядро запрашивает
размер и выравнивание каждого типа отдельно.

Оба самоперевода i386 дали побайтное совпадение с соответствующей исходной
тройкой `lmx.c`, `lmx.lmx`, `lmx.build`. Сверены опубликованный seed 221
с `src/` и поколение 3 из плоского дерева с `lmx-dev/kernel-3/`.
[Контрольные суммы C](README.md#самоперевод) относятся к разным порядкам
компонентов одной версии ядра.

## Предупреждения GCC

С обоими макросами для времени вывод `-fsyntax-only` побайтно совпал
на x86-64 и i386. Предупреждений о преобразовании указателей нет.

| Строка C | Предупреждение | Источник |
| ---: | --- | --- |
| 14506 | `int` → `char`, разделитель пути | [tool.lm2, 561](../../../../lmx-dev/kernel-3/kernel/tool.lm2#L561) |
| 14579 | `int` → `char`, разделитель пути | [tool.lm2, 622](../../../../lmx-dev/kernel-3/kernel/tool.lm2#L622) |
| 15549 | `int` → `char`, разделитель пути | [platform.lm2, 204](../../../../lmx-dev/kernel-3/kernel/platform.lm2#L204) |
| 17068 | Округление `1.0e308L` из `long double` в `double` | [memory.lm2, 209](../../../../lmx-dev/kernel-3/kernel/memory.lm2#L209) |

## Повтор

Задайте `G3` как абсолютный путь к поколению 3 с `lmx`, `lmx.c`,
`lmx.lmx` и `lmx.build`. Для проверки сдвигов нужна также `lib32ubsan1`.
Команды выполняются в корне репозитория. Эмулятор использует установленные
в системе библиотеки i386. Для отдельного каталога библиотек задайте
`QEMU_LD_PREFIX`.

```sh
set -eu
. tools/lmx_dev/target_row.sh
lmx_target "$G3/lmx.build" ""
W=$(mktemp -d)
S="$PWD/dev/k3-work/astra-1/machines/wide"
flags="-D_TIME_BITS=64 -D_FILE_OFFSET_BITS=64"
for arch in 64 32; do
    gcc -m"$arch" $CFLAGS $flags -fsyntax-only -Wno-error \
        -Wpointer-to-int-cast -Wint-to-pointer-cast -Wsizeof-pointer-memaccess \
        -Wconversion -Wsign-conversion -Wformat=2 "$G3/lmx.c" 2>"$W/$arch.log"
done
cmp "$W/64.log" "$W/32.log"
cp "$G3/lmx.c" "$G3/lmx.lmx" "$G3/lmx.build" "$W/"
gcc -m32 $CFLAGS $flags -fsanitize=shift "$W/lmx.c" -o "$W/lmx" $LIBS
for n in 32 33; do
    s="$W/src$n"
    cp -R "$S" "$s"
    if [ "$n" = 32 ]; then
        sed -i '/n32 :int/d; s/n32/n31/g; s/!= 32/!= 31/g' "$s/extra/wide.lm2"
    fi
    mkdir "$W/host$n" "$W/guest$n"
    "$G3/lmx" "$s/recipe.lm2" "$s" "$s/program.lm2" "$W/host$n"
    qemu-i386 "$W/lmx" "$s/recipe.lm2" "$s" "$s/program.lm2" "$W/guest$n"
    cmp "$W/host$n/lmx.lmx" "$W/guest$n/lmx.lmx"
    grep 'static int .*Wide_Outer_Inner_take.*;' "$W/host$n/lmx.c" "$W/guest$n/lmx.c"
done
cmp "$W/host32/lmx.c" "$W/guest32/lmx.c"
```
