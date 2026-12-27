# Щ1. Что требуется ядру сверх C99

[Пакеты](PACKAGES.md) · [Текст C](../../../../seed/linux/lmx.c) · [Параметры сборки](../../../../seed/linux/lmx.build) · [Исходные тексты](../../../../src/)

27 декабря 2026 года. Проверен принятый отпечаток 225 (`1fcb5aa30`) на Debian 13 x86-64 с glibc 2.41. В опытах с ARM64 компилятор и редактор связей работали на том же компьютере. Исполнение на ARM64 не проверялось.

## Нужна ли libatomic

**Решает связка компилятора с его библиотекой поддержки.** На одной и той же машине один TinyCC требует `libatomic.so.1`, другой обходится без неё. В C99 нет операций для синхронизации потоков. Исключив динамическую библиотеку, всё равно надо сохранить операции и их порядок.

| Цель и инструмент | Что осталось в объектном файле | Где разрешены имена | Результат |
|---|---|---|---|
| Linux x86-64, GCC 14.2.0 | Нет ссылок на `__atomic_*` | Встроенные операции GCC | Связался без `-latomic`. Сам перевёл `src` и повторил три файла отпечатка байт в байт |
| Linux x86-64, TinyCC 0.9.27, [62c30a4a](https://github.com/TinyCC/tinycc/commit/62c30a4a) | Пять ссылок | В старой `libtcc1.a` их нет. Все пять даёт `libatomic.so.1` | Без неё пять отказов редактора связей. С ней исполняемый файл собран |
| Linux x86-64, TinyCC 0.9.28rc, [99bb05f](https://github.com/TinyCC/tinycc/commit/99bb05f00fa6494edb695c2e4df8140ef85e9c0a) | Пять ссылок | Собственная `libtcc1.a`, модули [atomic.S](https://github.com/TinyCC/tinycc/blob/99bb05f00fa6494edb695c2e4df8140ef85e9c0a/lib/atomic.S) и [stdatomic.c](https://github.com/TinyCC/tinycc/blob/99bb05f00fa6494edb695c2e4df8140ef85e9c0a/lib/stdatomic.c) | Связался без `-latomic`. Повторил три файла отпечатка байт в байт |
| Linux ARM64, `arm64-tcc` из того же `99bb05f` | Пять ссылок | `arm64-libtcc1.a` | Собран ELF AArch64. Единственная запись `DT_NEEDED` — `libc.musl-aarch64.so.1`. Все обязательные импорты найдены в ней. Проверка до запуска |

В [тексте ядра](../../../../seed/linux/lmx.c) 19 строк с `__atomic_`. Из них пять объявлений, пять строковых констант для печати программы и девять вызовов. Нужны ровно `__atomic_load_4`, `__atomic_load_8`, `__atomic_store_4`, `__atomic_store_8`, `__atomic_exchange_4`. Ветка Windows x64 в [memory.lm2](../../../../src/kernel/arena/memory.lm2) использует `InterlockedExchange` и обычные обращения к выровненным ячейкам с расчётом на TinyCC и порядок операций x86-64. Переносить эту ветку на ARM или на оптимизирующий компилятор без гарантий порядка нельзя.

**Выбор при сборке.** Сначала связать программу с теми же операциями и параметрами без `-latomic`. Если именно эти символы не разрешились, повторить с библиотекой. После линковки проверить импорты конечных файлов. Выбор нельзя делать по одному имени процессора или по факту установки библиотеки. У других пакетов могут быть собственные атомарные операции. В [target_row.sh](../../../../tools/lmx_dev/target_row.sh) пустое значение пути при наличии слова `atomic` по-прежнему означает `-latomic`.

### Как повторить на Linux x86-64

Из корня репозитория. В `CC` указывается одно имя компилятора. Здесь проверяется непосредственно C ядра без добавления библиотек из строки `default.libraries`.

```sh
d=$(mktemp -d)
mkdir "$d/out"
cp seed/linux/lmx.c seed/linux/lmx.lmx seed/linux/lmx.build "$d/"
flags=$(sed -n 's/^default.switches=//p' "$d/lmx.build")
"${CC:-gcc}" -std=c99 $flags -c "$d/lmx.c" -o "$d/lmx.o"
nm -u "$d/lmx.o" | grep __atomic_
"${CC:-gcc}" "$d/lmx.o" -pthread -lm -o "$d/lmx"
readelf -d "$d/lmx" | grep NEEDED
objdump -T "$d/lmx" | grep -E 'GLIBC_|LIBATOMIC_'
"$d/lmx" "$PWD/src/tool/recipe.lm2" "$PWD/src/kernel" "$PWD/src/tool/tool-program.lm2" "$d/out"
cmp "$d/lmx.c" "$d/out/lmx.c"
cmp "$d/lmx.lmx" "$d/out/lmx.lmx"
cmp "$d/lmx.build" "$d/out/lmx.build"
```

У GCC пустой ответ `grep __atomic_` ожидаем. Для воспроизведения результата старого TinyCC после отказа нужно добавить в команду линковки путь к `libatomic.so.1`. В опыте использовались сборки TinyCC из исходных текстов указанных ревизий, без замены системного компилятора.

### Что проверено для ARM64

У TinyCC с `--enable-cross` собраны цели `arm64-tcc` и `arm64-libtcc1.a`. В `MUSL` лежат заголовки целевой системы из [musl 7813e91](https://github.com/ifduyue/musl/commit/7813e91) после `make install-headers` для `aarch64-linux-musl`. Их каталог включён **первым**. В противном случае версии `stddef.h` у компилятора и musl расходятся по типу `wchar_t`.

```sh
flags=$(sed -n 's/^default.switches=//p' seed/linux/lmx.build)
"$TCC/arm64-tcc" -B"$TCC" -nostdinc -I"$MUSL/include" -I"$TCC/include" \
    -std=c99 $flags -c seed/linux/lmx.c -o "$d/arm.o"
"$TCC/arm64-tcc" -nostdlib -r -o "$d/joined.o" "$d/arm.o" "$TCC/arm64-libtcc1.a"
nm -u "$d/arm.o" | grep __atomic_
nm "$d/joined.o" | grep -E '__atomic_(load|store|exchange)_[48]'
```

У пяти имён после частичной линковки стоит `T` вместо `U`. Эту проверку можно выполнить без целевой системы.

Для контрольной линковки взят загрузчик с libc из [Alpine 3.23.8 aarch64](https://github.com/alpinelinux/docker-alpine/tree/25ff554/aarch64). Встроенный ассемблер TinyCC отказался собирать `adrp` из стартового кода musl. Инструкции `musl/arch/aarch64/crt_arch.h` для `_start` собрал LLVM 19, оставшуюся часть `musl/crt/crt1.c` для `_start_c` — TinyCC. Два объекта вместе с `arm.o`, `arm64-libtcc1.a` и `ld-musl-aarch64.so.1` связаны с `-nostdlib -Wl,-dynamic-linker=/lib/ld-musl-aarch64.so.1`. Для обычной сборки лучше взять готовые стартовые файлы целевой libc. Работоспособность такого Tool на машине ARM64 ещё требует запуска.

## Где проходит граница C99

При `gcc -std=c99 -pedantic -pthread -D_GNU_SOURCE -fsyntax-only -fno-diagnostics-show-caret seed/linux/lmx.c` все 3409 предупреждений относятся к хранению и передаче адресов функций как указателей на объект. Самая многочисленная группа — 3033 инициализации. Параметр `-Werror` из сборочной строки для подсчёта предупреждений отключён.

С `-std=c99 -pthread -Werror=implicit-function-declaration` и без дополнительных макросов GCC отверг вызовы `readlink`, `pthread_condattr_setclock`, `pthread_getattr_np` и `pthread_attr_getstack`. С `-D_POSIX_C_SOURCE=200809L` остаётся только `pthread_getattr_np`. С `-D_GNU_SOURCE` эти четыре вызова компилируются. Сам Tool при этом не потребовал символов `__isoc23_*`.

| Участок | Что требуется | Решение |
|---|---|---|
| [Запись метода](../../../../seed/linux/lmx.c), `lm_native_row.entry` и переходники вызовов | Преобразования между `void *` и указателями на функции, которые ISO C99 не гарантирует | Хранить адрес как указатель на функцию и восстанавливать точный тип перед вызовом. Отдельно проверить все поля и аргументы, через которые проходит адрес |
| [Атомарные операции](../../../../src/kernel/cdoor/atomic_doors.lm2) | Расширения компилятора или поддержка в библиотеке. Выравнивание, операции над словами 4 и 8 байт, соблюдение relaxed, acquire и release | Изолировать в пяти функциях порта. Выбирать реализацию при линковке |
| [Платформа](../../../../src/kernel/cdoor/platform.lm2), Unix | `pthread.h`, `sched.h`, локальные данные потока, управление стеком, mutex, condvar, `clock_gettime`, `nanosleep`, `sched_yield`. Linux запрашивает границу стека через `pthread_getattr_np` | Вынести запрос границ стека в отдельную ветку порта. Оставить POSIX-профиль для остальных функций. Не подключать расширения GNU ко всем библиотекам ради одного запроса |
| Файлы на Unix | `unistd.h`, `dirent.h`, `sys/stat.h`, `fcntl.h`. Перебор каталогов и `getcwd`. Поиск своего файла через `readlink("/proc/self/exe", …)` требует procfs | В порту определить способ получения имени программы. Разрешить передавать явный путь там, где procfs нет |
| Ветка Apple | `mach-o/dyld.h`, `_NSGetExecutablePath`, `pthread_get_stackaddr_np`, `pthread_get_stacksize_np`, `pthread_cond_timedwait_relative_np` | Оставить в порту Darwin. Измерять минимальную версию в Mach-O конкретной сборки |
| Ветка Windows x64 | `windows.h`, `direct.h`, `io.h`, `fcntl.h`. Потоки, события, TLS, счётчик времени, `VirtualQuery`, каталог и имена через Win32, преобразование UTF-8 и UTF-16, двоичный режим стандартных потоков | Оставить в порту Win32. Условие `_WIN32 && __x86_64__` не охватывает Windows ARM64 |
| [Tool, режим списка](../../../../src/kernel/tool/tool.lm2) | `sys/wait.h`, `fork`, `open`, `dup2`, `close`, `alarm`, `waitpid`. В `open(words_path 577 420)` зашита сумма флагов Linux | Заменить 577 на `O_WRONLY`, `O_CREAT` и `O_TRUNC` целевого порта, 420 на именованные биты режима 0644. Изолировать запуск и ограничение времени в порту процессов |
| Представление данных | Текст требует целочисленные типы точной ширины и явно проверяет знак `time_t` и равенство его размера размеру `long long` | Задать представление времени на границе порта и преобразовывать системные значения. Наличие компилятора C99 само по себе эти размеры не гарантирует |
| Динамические импорты Linux x86-64 | У обоих Tool верхняя граница `GLIBC_2.34`, в том числе `pthread_create`, `pthread_detach`, ключи TLS и стек. `pthread_getattr_np` имеет версию 2.32. GCC оставил только `libc.so.6`, TinyCC 0.9.28rc с `-lm` добавил `libm.so.6`, `libmvec.so.1` и загрузчик | Проверять готовый ELF. Версия интерфейса конкретной libc зависит от машины, на которой файл связывали. Для другой libc повторять сборку и проверку |
| Оборудование | В файле Tool нет импортов окна, графического ускорителя, аудиоустройства или шрифтов | Оставить выбор этих возможностей приложениям |

Короткая проба для двух мест, которые стоит проверить в новом порту. Первый фрагмент воспроизводит тип предупреждения в таблице методов. Второй показывает фактический набор флагов для создания и перезаписи файла на целевой системе.

```c
static void f(void) {}
static void *entry = f;
```

```c
#include <fcntl.h>
#include <stdio.h>
int main(void) { printf("%d\n", O_WRONLY | O_CREAT | O_TRUNC); }
```
