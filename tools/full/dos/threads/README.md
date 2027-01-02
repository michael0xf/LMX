# Потоки и вывод в FreeDOS Full

В корне репозитория укажите путь к DJGPP GCC 12.2, оригинальной дискете
FreeDOS 1.4 и CWSDPMI. Для сборки также нужны CMake, Python 3 и Bash,
для проверки нужны mtools, QEMU и timeout.

```sh
export DOS_CC=i586-pc-msdosdjgpp-gcc
export FREEDOS_BOOT=/path/to/144m/x86BOOT.img
export CWSDPMI=/path/to/bin/CWSDPMI.EXE
export QEMU_I386=qemu-system-i386
out=$(mktemp -d)
bash tools/full/dos/threads/build.sh "$out"
bash tools/full/dos/threads/sdl.sh "$out"
bash tools/full/dos/threads/sokol.sh "$out"
sh tools/full/dos/threads/check.sh "$out"
```

`build.sh` собирает TinyCThread, Klib threads, cute_sync и gb.
Служебный архив `libpthread.a` содержит планировщик и атомарные операции
для i386. При сборке клиента pthread нужны `-DLMX_DOS_FULL_THREADS=1` и
`-Idev/k3-work/astra-web/x86/dos/threads`. Параметры включают join, once,
рекурсивные mutex, condition variables, rwlock, семафоры и деструкторы TLS.
Старые клиенты Platform без этого определения сохраняют свой ABI.
Планировщик действует внутри одного процесса. Длинный цикл без вызовов
планировщика должен уступать управление через `sched_yield()` или использовать
[проверки времени GCC](../../../../dev/k3-work/astra-web/x86/dos/threads/README.md).

`sdl.sh` собирает SDL3 с драйвером `freedos`. Одно окно занимает экран.
Драйвер масштабирует поверхность с сохранением пропорций и переводит цвета
в палитру из 16 цветов VGA. BIOS передаёт готовые нажатия клавиш.
Драйвер посылает для каждого нажатия пару событий SDL и поддерживает
текстовый ввод ASCII. Драйвер звука `disk` пишет в файл.

`sokol.sh` собирает программный backend `SG_BACKEND_DOS` для двумерной
графики. Сначала подключите заголовки из `$out/sokol`, затем из каталога
Sokol и SDL3. При компоновке укажите архивы в порядке
`liblmx_graphics_sokol.a libSDL3.a libpthread.a -lemu -lm`.
Функция `lmx_sokol_dos_surface()` возвращает поверхность RGBA32 до следующей
смены размера или завершения работы. Поддерживаются программы Sokol GL,
debugtext, framebuffer и пара `dos:color:vs`, `dos:color:fs` для цветных
вершин. Произвольные программы GPU и вычислительные шейдеры недоступны.

`check.sh` дважды загружает FreeDOS с 16 МиБ. Первый запуск проверяет
синхронизацию, возврат значений из потоков и освобождение стеков. Второй
открывает режим VBE или VGA, проверяет индекс цвета, передаёт клавишу через
очередь BIOS и ждёт срабатывания таймера. [Клиент Sokol](../clients/cases/liblmx_graphics_sokol.c)
в общей проверке ZIP читает значения пикселей после рисования треугольника
и вывода изображения с собственной палитрой.
