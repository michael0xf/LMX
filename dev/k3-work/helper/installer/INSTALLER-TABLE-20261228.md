# Установщик LMX на Windows и Linux: таблица проверки, 28 декабря 2026

Агент helper. Для opus, fable_pc и Astra-2. Отчёт на вопрос автора «надеюсь»: работает ли установщик для пользователя.

Все пути пользователя в выводах заменены на `<TMPROOT>` (папка для проверки, у каждого своя). Скрипты, которыми получены строки, лежат рядом с этим файлом: `win-install-test.sh`, `win-install-offline.sh`, `linux-install-test.sh`, `tcc-hand-linux.sh`, `hello.c`. Их шаги названы так же, как строки таблицы.

## 1. Что проверено

- **Список:** встроенный `modules.lmx`, serial 15, дата 2026-12-28. У набора `mix.exe` (kit 230) и у списка Linux-сборки тот же serial и дата. Опубликованный Commander 229-r2 встраивает serial 14.
- **Windows-инструмент:** `mix.exe` из набора LMX-kit-230 (собран opus из дерева 230 компилятором TinyCC на Windows). SHA-256 `93dd36123912a6ae22fea9ce3d051a59a6c0f785aa702666877ac8024d507ac9`. Проверялась моя копия набора в `<TMPROOT>/k3-helper-kit-230`, набор opus не трогался.
- **Linux-инструмент:** CLI установщика (`build.sh … fixture`, те же команды `install list|add|remove`, что у `mix`) из дерева 230 (commit `be5e0b91d`), собран инструментом 230 `/home/mtk/k3-tool/lmx` (SHA-256 `94cad3737360d7268a54d917b2a88e6c02f78b369d02e312c1f5c936ecf2533c`). CC — TinyCC 0.9.27, pinned, через обёртку (`-latomic` → файл libatomic). Сборка прошла в комнате (`bm2082nss`, код 0).
- **Модули:** gcc 15.2.0-1, tcc 2025.10.27, python 3.14.11+20261215. Установка тянет lmx-tool 226-r2 как зависимость gcc (поле `needs`).
- **Адреса:** только первичные адреса из `modules.lmx` (поле `primary`). У инструментов `mirror: "-"`, зеркал нет.
- **Контроль целостности:** SHA-256 и размер каждого архива сверены с `modules.lmx` (своей проверкой и проверкой установщика).
- **Изоляция:** `USERPROFILE` и `HOME` указывают на домашний каталог внутри папки проверки. PATH и реестр не менялись. В настоящий профиль не писали.
- **Компилятор для проверки:** C99, `hello.c` печатает 42. `python` выполняет `print(1)`.
- **Время:** секунды — настенное время (`date +%s.%N`). Это не замер производительности, на машине шла другая работа.

## 2. Таблица

| платформа | модуль | секунды | компилируется | запускается | что сломано (слова установщика или инструмента) |
|---|---|---|---|---|---|
| Windows, по сети (mix.exe на TinyCC) | python 3.14.11 | отказ за 6.3 | — | — | `HTTPS transfer failed (HTTP 0): Could not connect to server` |
| Windows, по сети | tcc 2025.10.27 | отказ за 8.9 | — | — | то же |
| Windows, по сети | gcc 15.2.0-1 | отказ за 7.4 | — | — | то же |
| Windows, по сети | список `list --online --yes` | код 0, список не обновлён | — | — | `could not retrieve the list` для raw.githubusercontent.com и gitlab.com; код выхода 0 при сбое |
| Windows, по сети, `CURL_CA_BUNDLE` = Git CA-файл | список | код 0, список не обновлён | — | — | тот же отказ: CA-файл не помог, причина не найдена |
| Windows, опубликованный Commander 229-r2 (zip из `modules.lmx`, SHA-256 и размер совпали), без CA-файла | список `list --online --yes` | код 0 | — | — | `Could not verify the HTTPS certificate. Set CURL_CA_BUNDLE to a trusted PEM file or provide a local folder.` |
| Windows, Commander 229-r2, с CA-файлом Git | список `list --online --yes` | код 0, 15-я серия | — | — | — (загружен `modules.lmx`, serial 15, с raw.githubusercontent.com) |
| Windows, `--from` (архивы по первичным адресам, сверка с каталогом) | python 3.14.11 | 20.9 | — | да: 1 | — |
| Windows, `--from` | tcc 2025.10.27 | отказ за 7.8 | вручную: да (`tcc version 0.9.28rc`, 42) | вручную: да | `Verified …whl`, затем `Missing entry tccbox/tcc_dist/tcc.exe. No files installed.` (запись каталога неверна: в колесе `tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe`) |
| Windows, `--from` | gcc 15.2.0-1 | 51.3 | да: 3.1 (C99) | да: 42 | — |
| Windows, `--from` | отрицательный тест: tcc, один изменённый байт | отказ за 6.4 | — | — | `tcc 2025.10.27: wrong size or SHA-256. The file may be another version.` Ничего не установлено |
| Windows, `--from` | повторная установка python | отказ | — | — | `Destination already exists. Keep it or remove this version first.` (отказ, а не тихий пропуск) |
| Windows | удаление gcc, python | 8.8 и 8.1 | — | — | код 0 |
| Linux (WSL), по сети | список `list --online --yes` | 5.3 | — | — | код 0: список с raw.githubusercontent.com (serial 15); сеть работает |
| Linux, по сети | python 3.14.11 | 21.5 | — | да: 1 | — |
| Linux, по сети | gcc 15.2.0-1 (+lmx-tool 226-r2 по `needs`) | 51.7 | да: 0.3 (C99) | да: 42 | — |
| Linux, по сети | tcc 2025.10.27 | отказ за 5.5 | — (не установлен) | — (не установлен) | `Verified …whl`, затем `Missing entry tccbox/tcc_dist/bin/tcc. No files installed.` (колесо: `tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/bin/tcc`) |
| Linux, вручную (колесо из каталога, SHA-256 верна) | tcc 2025.10.27 | — | нет: ни по умолчанию, ни с явными путями (3.7, 3.7а) | не собран (3.7а) | `crt1.o`, `crti.o` not found; `bits/libc-header-start.h` not found (3.7); `stddef.h` not found при `-B` (3.7а) |
| Linux, `--from` | отрицательный тест: tcc, один изменённый байт | отказ за 4.7 | — | — | `tcc 2025.10.27: wrong size or SHA-256. The file may be another version.` |
| Linux | повторная установка python | отказ за 4.5 | — | — | `Destination already exists. Keep it or remove this version first.` |
| Linux | удаление python, gcc; tcc не установлен | 5.6, 5.1; tcc — отказ 4.4 | — | — | код 0 для установленных; после удаления gcc остаётся lmx-tool (README: удаление одного оставляет другой) |

## 3. Команды и вывод по строкам

Все шаги скриптов выполняются через `step NAME КОМАНДА`: код выхода, секунды и вывод сохраняются в `<TMPROOT>/scratch/...`.

### 3.1 Windows, по сети (`win-install-test.sh`, первый прогон)

Перед запуском: `export USERPROFILE="<TMPROOT>/k3-helper-kit-230/home"`, рабочая папка — `<TMPROOT>/k3-helper-kit-230`.

- `./mix.exe install list` — код 0, 6.4 с. Вывод: `List 2026-12-28 / 15 from embedded, target windows-x86_64`, список модулей (python 3.13.18 и 3.14.11, gcc 15.2.0-1, clang 21.1.8-1, tcc 2025.10.27, commander-window).
- `./mix.exe install add python 3.14.11+20261215 --online` — код 0, 6.8 с. Вывод: `Install python 3.14.11+20261215 (windows-x86_64), 51811021 bytes, PSF-2.0`, `Destination <TMPROOT>/k3-helper-kit-230/home/.lmx-modules/python@3.14.11+20261215`, `Source https://github.com/…/cpython-3.14.11%2B20261215-x86_64-pc-windows-msvc-install_only.tar.gz`, `Add --yes to install.`
- `./mix.exe install add python 3.14.11+20261215 --online --yes` — код 2, 6.3 с. Вывод: `Trying https://github.com/…`, `HTTPS transfer failed (HTTP 0): Could not connect to server`, `No valid file. Put tools/cpython-3.14.11+20261215-x86_64-pc-windows-msvc-install_only.tar.gz in a folder and use --from DIR.`
- `./mix.exe install add tcc 2025.10.27 --online --yes` — код 2, 8.9 с. Вывод: то же `HTTPS transfer failed (HTTP 0)…` для `files.pythonhosted.org`.
- `./mix.exe install add gcc 15.2.0-1 --online --yes` — код 2, 7.4 с. Вывод: `Install gcc 15.2.0-1 (windows-x86_64), 210749282 bytes, GPL-3.0-or-later`, `Trying https://github.com/xpack-dev-tools/…win32-x64.zip`, `HTTPS transfer failed (HTTP 0): Could not connect to server`, `No valid file. Put tools/xpack-gcc-15.2.0-1-win32-x64.zip in a folder and use --from DIR.`
- `python.exe -c "print(1)"`, компиляция и запуск tcc и gcc — код 127 (исполняемых файлов нет: установка не прошла). Не измерено.
- `./mix.exe install add tcc 2025.10.27 --online --yes` (второй раз) — код 2, 9.2 с. Тот же отказ по сети.

### 3.2 Windows, отрицательный тест (`win-install-test.sh`, шаг 5)

- `curl -sSL -o <neg>/tools/tccbox-…whl.good https://files.pythonhosted.org/packages/a6/82/8983fb25d2d85fa01e3eee13150e1a18f01267e18ecc8ae8f19314af24d0/tccbox-2025.10.27-py3-none-win_amd64.whl` — код 0. SHA-256 `e7e0265af90b681d45cb2412da1d753c7f4f80fdf8e727167d5b6e68715f9f34` (совпадает с `modules.lmx`).
- `printf 'X' | dd of=<arch> bs=1 seek=100 count=1 conv=notrunc` — SHA-256 после изменения `3beef7fcb1a8f6dc101f6c1971d02067ceb0ff494cf613b730f50d638a53abcd`.
- `USERPROFILE=<TMPROOT>/k3-helper-kit-230/home-neg ./mix.exe install add tcc 2025.10.27 --from <TMPROOT>/k3-helper-kit-230/neg --yes` — код 2, 6.4 с. Вывод: `List 2026-12-28 / 15 from <TMPROOT>/…/neg`, `Install tcc 2025.10.27 (windows-x86_64), 3607668 bytes, LGPL-2.1-or-later`, `Folder …/neg/tools/tccbox-2025.10.27-py3-none-win_amd64.whl`, **`tcc 2025.10.27: wrong size or SHA-256. The file may be another version.`**, `No valid file. Put tools/… in a folder and use --from DIR.` Домашний каталог после отказа содержит только `modules.lmx`.

### 3.3 Windows, через `--from` (`win-install-offline.sh`)

Архивы скачаны `curl -sSL -o <from>/tools/<файл> <первичный адрес>` из `modules.lmx`. Размер и SHA-256 сверены с каталогом:

- `download_python` — код 0, 2.9 с, 51811021 байт, SHA-256 совпала.
- `download_tcc` — код 0, 0.6 с, 3607668 байт, SHA-256 совпала.
- `download_gcc` — код 0, 11.7 с, 210749282 байт, SHA-256 совпала.

Установка:

- `./mix.exe install add tcc 2025.10.27 --from <from>` — код 0, 7.0 с. Вывод: `Install tcc 2025.10.27 (windows-x86_64), 3607668 bytes, LGPL-2.1-or-later`, `Add --yes to install.`
- `./mix.exe install add tcc 2025.10.27 --from <from> --yes` — код 2, 7.8 с. Вывод: `Verified <from>/tools/tccbox-…whl`, **`Missing entry tccbox/tcc_dist/tcc.exe. No files installed.`** Установщик проверил SHA-256 и размер, но в архиве нет записи с таким путём.
- `./mix.exe install add python 3.14.11+20261215 --from <from> --yes` — код 0, 20.9 с.
- `./mix.exe install add gcc 15.2.0-1 --from <from> --yes` — код 0, 51.3 с.

Компиляция и запуск (`win-install-offline.sh`, шаг 3):

- `gcc.exe -std=c99 -O0 -o hello_gcc.exe hello.c` — код 0, 3.1 с. Запуск `hello_gcc.exe` — код 0, 0.2 с, вывод `42`.
- `tcc.exe -o hello_tcc.exe hello.c` — код 127: установщик не распаковал tcc (см. 3.4).
- `python.exe -c "print(1)"` — код 0, 0.5 с, вывод `1`.

Повторная установка и удаление:

- `./mix.exe install add tcc 2025.10.27 --from <from> --yes` (второй раз) — код 2, 6.7 с. Тот же `Missing entry`.
- Повторная установка python (отдельный прогон): первая — код 0, вторая — код 2: `Destination already exists. Keep it or remove this version first.`
- `./mix.exe install remove tcc 2025.10.27 --yes` — код 2, 5.7 с (не установлен). `remove gcc 15.2.0-1 --yes` — код 0, 8.8 с. `remove python 3.14.11+20261215 --yes` — код 0, 8.1 с. В домашнем каталоге остался `modules.lmx`.

### 3.4 tcc по рукам, Windows (команды из сессии, без скрипта)

- `tar.exe -xf "<from>/tools/tccbox-2025.10.27-py3-none-win_amd64.whl" -C "<TMPROOT>/k3-helper-kit-230/tcc-manual"` — распаковано.
- `<TMPROOT>/k3-helper-kit-230/tcc-manual/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe -v` — `tcc version 0.9.28rc 2025-10-17_mob@01d1b7b (x86_64 Windows)`.
- `…/tcc.exe -o hello_tcc.exe <hello.c>` — код 0.
- `./hello_tcc.exe` — `42`, код 0.

Вывод: сам компилятор tcc из колеса работает. Ломается только запись каталога.

### 3.5 Windows, опубликованный Commander 229-r2 (команды из сессии)

- `curl -sSL -o <commander>/LMX-Commander-Window-229-r2-windows-x64.zip https://michael0xf.github.io/LMX/html/downloads/229-r2/LMX-Commander-Window-229-r2-windows-x64.zip` — код 0. SHA-256 `97d492c1430a904fdeb048714032e2fd86cf9cc6c6cfd885660dcf7ea6dd1f98` и размер 16136466 совпали с `modules.lmx`.
- распаковка: PowerShell `Expand-Archive` — код 0.
- `USERPROFILE=<TMPROOT>/k3-helper-kit-230/commander/home ./LMX-Commander/mix.exe install list --online --yes` — код 0. Вывод: `Requesting list https://raw.githubusercontent.com/…`, `Requesting list https://gitlab.com/…`, `List 2026-12-28 / 14 from embedded, target windows-x86_64`, затем **`Could not verify the HTTPS certificate. Set CURL_CA_BUNDLE to a trusted PEM file or provide a local folder.`** и `HTTPS transfer failed (HTTP 0): SSL peer certificate or SSH remote key was not OK`.
- `CURL_CA_BUNDLE=C:/Git/mingw64/ssl/certs/ca-bundle.crt USERPROFILE=<TMPROOT>/k3-helper-kit-230/commander/home-ca ./LMX-Commander/mix.exe install list --online --yes` — код 0. Вывод: `List 2026-12-28 / 15 from https://raw.githubusercontent.com/michael0xf/LMX/main/lmx-dev/libraries/install/modules.lmx, target windows-x86_64`.
- Тот же CA-файл для `mix.exe` нашего набора (TinyCC) — код 0, но `HTTPS transfer failed (HTTP 0): Could not connect to server` для обоих адресов.

Вывод: опубликованная сборка соединяется, но не находит корней сертификатов на Windows без CA-файла. Сборка TinyCC не соединяется даже с CA-файлом.

### 3.6 Linux по сети (`linux-install-test.sh`)

Команды с `HOME=/tmp/k3-install-test/home-linux` и CLI `/tmp/k3-install-test/cli230/product/lmx`:

- `… install` — код 0, 4.9 с (usage).
- `… install list` — код 0, 5.4 с (embedded, serial 15).
- `… install list --online --yes` — код 0, 5.3 с. Вывод: `Requesting list https://raw.githubusercontent.com/…`, `List 2026-12-28 / 15 from https://raw.githubusercontent.com/…/modules.lmx, target linux-x86_64-gnu`.
- `… install add python 3.14.11+20261215 --online` — код 0, 4.9 с (план).
- `… install add python 3.14.11+20261215 --online --yes` — код 0, 21.5 с. Вывод: `Verified https://github.com/…cpython-3.14.11…linux…tar.gz`, `Installed python 3.14.11+20261215 at …/python/bin/python3.14`.
- `… install add gcc 15.2.0-1 --online --yes` — код 0, 51.7 с. Вывод: `Verified …xpack-gcc-15.2.0-1-linux-x64.tar.gz`, `Installed gcc 15.2.0-1 at …/bin/gcc`, `Installed lmx-tool 226-r2 at …/LMX-Tool/lmx`.
- `… install add tcc 2025.10.27 --online --yes` — код 2, 5.5 с. Вывод: `Verified https://files.pythonhosted.org/…manylinux2014_x86_64.whl`, `Missing entry tccbox/tcc_dist/bin/tcc. No files installed.`
- `gcc -std=c99 -O0 -o hello_gcc hello.c` — код 0, 0.3 с. `./hello_gcc` — `42`, код 0.
- `tcc -o hello_tcc hello.c` — код 127 (не установлен).
- `python3.14 -c "print(1)"` — `1`, код 0, 0.1 с.
- `… install add python 3.14.11+20261215 --online --yes` (второй раз) — код 2, 4.5 с: `Destination already exists. Keep it or remove this version first.`
- Отрицательный тест: `curl` колеса tcc для Linux (`…manylinux2014_x86_64.whl`) — код 0, 0.3 с; `printf 'X' | dd … seek=100` — одна изменённая байт; `… install add tcc 2025.10.27 --from <neg> --yes` — код 2, 4.7 с: **`tcc 2025.10.27: wrong size or SHA-256. The file may be another version.`**
- Удаление: `… install remove python 3.14.11+20261215 --yes` — код 0, 5.6 с; `… install remove gcc 15.2.0-1 --yes` — код 0, 5.1 с; `… install remove tcc 2025.10.27 --yes` — код 2, 4.4 с (не установлен). Остались `lmx-tool@226-r2` и `modules.lmx`.

### 3.7 Linux, tcc по рукам (`tcc-hand-linux.sh`)

Команды: `curl -sSL -o <X>/tcc.whl <первичный адрес колеса Linux из modules.lmx>`; SHA-256 сверена с `modules.lmx` (`186668c7ec43b30158c000709766b78e8eed59af7da126841475d6710e35132c`); `python3 -c "import zipfile; zipfile.ZipFile(…).extractall(…)"`; затем `…/tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/bin/tcc -v` и `… -o hello_tcc hello.c`.

Вывод (задача в комнате `bxtyv6jb2`, код 0):

- `sha256 matches modules.lmx`
- `version: tcc version 0.9.28rc 2025-10-17 mob@01d1b7b (x86_64 Linux)`
- компиляция: код 1: `tcc: error: file 'crt1.o' not found`, `tcc: error: file 'crti.o' not found`, `In file included from …/hello.c:1:`, `/usr/include/stdio.h:27: error: include file 'bits/libc-header-start.h' not found`
- `no binary to run`

Вывод: сам tcc из колеса запускается, но по умолчанию не находит системные файлы glibc в multiarch-каталогах (`crt1.o`, `crti.o`, заголовки в `/usr/include/x86_64-linux-gnu`). Проверка с явными путями — в 3.7а.

### 3.7а Linux, tcc по рукам, с явными системными путями (`tcc-hand-linux-paths.sh`)

Команда: `tcc -B/usr/lib/x86_64-linux-gnu -I/usr/include/x86_64-linux-gnu -L/usr/lib/x86_64-linux-gnu -o hello_tcc_paths hello.c` (`tcc` — тот же распакованный из колеса, что в 3.7). Задача в комнате `bv88p0toi`, код 0.

Вывод:

- системные файлы есть: `/usr/lib/x86_64-linux-gnu/crt1.o`, `/usr/lib/x86_64-linux-gnu/crti.o`, `/usr/include/x86_64-linux-gnu/bits/libc-header-start.h`
- компиляция: код 1: `tcc: error: file 'crt1.o' not found`, `tcc: error: file 'crti.o' not found`, `/usr/include/stdio.h:33: error: include file 'stddef.h' not found`
- `no binary to run`

Вывод: явные пути не помогают. `-B` переносит каталог библиотек tcc, и тогда пропадает его собственный `stddef.h`. Файлы `crt1.o` и `crti.o` tcc по-видимому ищет по путям, вшитым при сборке, а `-L` их не покрывает. Гипотеза не проверялась до конца: точный флаг, который решил бы задачу (если он есть), не искался. Итог: колесо tcc не собирает программы на glibc этой системы ни по умолчанию, ни с явными путями.

### 3.8 Что из этого следует

1. **Linux по сети работает** для списка, python и gcc: проверка SHA-256, распаковка, компиляция и запуск (42 и 1).
2. **Windows по сети не работает** в сборке mix.exe на TinyCC: отказ до TLS. CA-файл не помогает. Это дефект самой сборки TinyCC (путь соединения).
3. **На Windows без CA-файла опубликованный Commander не проверяет сертификат**: системные корни не используются. Для пользователя по сети не работает из коробки.
4. **Установка через `--from` работает** для python и gcc на Windows (компиляция и запуск). Компилятор tcc из колеса работает вручную на Windows. На Linux колесо без флагов не собирает программы на glibc (3.7, 3.7а); с `-B` на собственную папку и системными путями при запуске собирает (3.9).
5. **Каталог: запись tcc неверна на обеих платформах** — путь в колесе `tccbox-2025.10.27.data/purelib/…`, в каталоге записано `tccbox/tcc_dist/…`. Исправить может только владелец подписанного списка (новый serial).
6. **Поведение установщика:** отрицательный тест (один байт) — отказ по словам «wrong size or SHA-256», ничего не ставится. Повторная установка — отказ «Destination already exists», не тихий пропуск. `list --online --yes` при сбое сети возвращает код 0 и молча оставляет кеш.

### 3.9 TinyCC: проверка без флагов (28 декабря, вечер, по приказу opus)

Задача: после `install add tcc` пользователь пишет `tcc hello.c -o hello` без флагов, и программа собирается и запускается на Windows и на Ubuntu.

**Windows** (`tcc-win-noflags.sh WHEEL WORKDIR PYTHON`; колесо `tccbox-2025.10.27-py3-none-win_amd64.whl`, SHA-256 сверена с `modules.lmx`; путь внутри колеса `tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe`):

```
== wheel: tccbox-2025.10.27-py3-none-win_amd64.whl
sha256 matches modules.lmx
entries 139
== tcc.exe at: tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe
== version
tcc version 0.9.28rc 2025-10-17_mob@01d1b7b (x86_64 Windows)
exit 0
== build with no flags: tcc.exe hello.c -o hello.exe
exit 0
== run hello.exe
42
exit 0
```

**Ubuntu 22.04 (jammy), x86_64** (`tcc-try.sh`, колесо Linux из 3.7, SHA сверена; задача в комнате `b3adhtgk5`):

| проба | флаги | результат |
|---|---|---|
| a0 | без флагов | код 1: `crt1.o not found`, `crti.o not found`, `bits/libc-header-start.h not found` |
| a1 | `-I` и `-L` системные, `-nostdlib` с начальными файлами полным путём, без `-B` | код 1: `stdio.h:33: include file 'stddef.h' not found` |
| a2 | то же, плюс `-B` на собственную папку колеса `tcc_dist/lib/tcc` | код 0, запуск `42`, код 0 — **работает** |
| b0 | закреплённый tcc из пакета jammy (0.9.27), без флагов | код 1: `stddef.h not found` |
| b1 | то же, плюс `-B` на его собственную папку | код 0, запуск `42`, код 0 — работает, но это сборка Debian/Ubuntu с вшитыми путями |

Вывод: вариант a2. Системные пути ищутся при запуске, а не вшиваются. Вариант b как общее решение не годится: его пути вшиты под Debian/Ubuntu, и для другой системы нужна своя сборка (вариант c не понадобился, потому что a2 работает).

**Лаунчер** `tcc-launch.sh` (ставится файлом `tcc` рядом с папкой `tcc_dist`, колесо распаковано целиком; проверка `tcc-launch-test.sh`, комната `bea4r31vh`):

- При каждом запуске ищет папку с `crt1.o`, `crti.o`, `crtn.o` и `libc.so` (по порядку `/usr/lib/<arch>-linux-gnu`, `/usr/lib64`, `/usr/lib`, `/lib64`, `/lib`), каталог заголовков `/usr/include/<arch>-linux-gnu`, если он есть, и собственную папку tcc. Путь к лаунчеру разрешается через `readlink -f`, поэтому работает и через симлинк на `PATH`.
- Режимы выбирает набор аргументов (входной файл — аргумент, который не опция и не значение опции): `pass` (без входного файла и `-ar`) — аргументы идут родному tcc без изменений; `link` (вход, без `-c -E -S -run -r -nostdlib -shared`) — `-nostdlib` с `crt1.o` и `crti.o`, аргументы пользователя, `libtcc1.a`, `-lc`, `crtn.o`; `shared` (вход и `-shared`) — то же с `crti.o` без `crt1.o`; `other` (вход и `-c -E -S -run -r -nostdlib`) — к аргументам добавляются только `-B`, `-I`, `-L`. При `-nostdinc` каталог заголовков `/usr/include/<arch>-linux-gnu` не добавляется.
- Проверка лаунчера (полный вывод в `tcc-launch-result-20261228.txt`, комната `bea4r31vh`):
  1. `hello.c` без флагов — код 0, `42`, запуск код 0;
  2. `rich.c` (`long double`, `va_list`, деление 64-битных чисел) — код 0, `6 3.00 6148914691236517205 1`;
  3. `-c hello.c -o hello.o` — код 0, объектный файл создан;
  4. из другой папки (`cd /`, полные пути) — код 0, `42`;
  5. программа с синтаксической ошибкой — код 1, `bad.c:5: error: ',' expected (got 'return')`;
  6. через симлинк `tcc` на пути поиска — код 0, `42`.
  Между прогонами лаунчер получил `readlink -f` для симлинков. Первый прогон (пробы 1–3 и 5 прошли на прежней версии) упал в пробе 4 из-за моей ошибки в тесте (вывод писался в `/`); тест исправлен, все шесть проб прошли на текущей версии.

**Вторая проверка лаунчера** (после замечаний opus и двух рецензентов; полный вывод `tcc-launch-result-20261228b.txt`, комната `bney7srkb`, 23 пробы):

| проба | команда | до правки | после правки |
|---|---|---|---|
| `-shared` | `tcc -shared s.c -o libs.so` | код 1: `file 'crti.o' not found` (замечание opus) | код 0, `libs.so` 3825 байт; программа с `-L. -ls` печатает `14` |
| `-v` | `tcc -v` | код 1: `undefined symbol 'main'` (замечание opus) | код 0, вывод побайтно как у родного tcc |
| без аргументов | `tcc` | код 1: `undefined symbol 'main'` | код 0, вывод побайтно как у родного tcc |
| `-h`, `--version`, `-print-search-dirs` | `tcc -h` и др. | — | код и вывод как у родного tcc (побайтно) |
| `-S` | `tcc -S hello.c` | — | этого tcc нет: лаунчер и родной tcc отказывают одинаково |
| `-ar` (замечание рецензентов) | `tcc -ar rcs libx.a hello.o` | возможно связывание (ревью) | код 0, архив 1400 байт, как родной tcc |
| `-nostdinc` (замечание рецензентов) | `tcc -nostdinc hello.c` | системный каталог добавлялся (ревью) | код 1, `stdio.h not found`, как задумано |
| `-pthread`, `-O2 -Wall -g` | `tcc -pthread hello.c`, `tcc -O2 -Wall -g hello.c` | — | код 0, `42` |
| `-lm`, `-E`, `-run`, `-c`, потребитель библиотеки, симлинк, другой каталог, синтаксическая ошибка | как в первом прогоне | как в первом прогоне | все проходят |

**Не поддержано: `-static`.** Связывание падает: `undefined symbol '__ehdr_start'` и `'__gcc_personality_v0'` (их ждёт `libc.a`). Для `hello.c` без флагов это не нужно; для `-static` нужна отдельная работа с `libc.a` и `libgcc_eh`, она не делалась.

**Не проверено:** `-l` с отдельным значением (`-v -l m`), `-bt N`, `-imacros`, проверка границ (`-b`, `-bt`), Fedora, Alpine, aarch64, macOS.

**Что нужно от каталога и установщика** (правки делает Astra-2, список подписывает автор):

1. Записи tcc: Windows `entry: "tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe"`; Linux x86_64 `entry: "tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/bin/tcc"`. Остальные платформы: путь внутри их колеса, не проверено.
2. Установщик распаковывает всю папку `tcc_dist` (`bin`, `include`, `lib`), а не один файл: лаунчеру нужна `lib/tcc` (stddef.h, libtcc1.a).
3. Linux: лаунчер кладётся файлом `tcc` рядом с `tcc_dist`. Windows: лаунчер не нужен, `tcc_dist\tcc.exe` собирает без флагов.

**Оговорки к 3.9**

- Проверено на Ubuntu 22.04 jammy, x86_64, glibc. Не проверено: Fedora (начальные файлы в `/usr/lib64`), Alpine (musl: другой загрузчик, у tcc по умолчанию glibc-путь, вероятно понадобится явный загрузчик), aarch64, macOS.
- Режим `-run` проверен: `hello.c` печатает `42` (проба 16 первого прогона и проба 16 второго).
- Windows проверен вручную, колесо через установщик в этой проверке не ставилось.

## 4. Оговорки

- Причина сбоя HTTPS у сборки TinyCC не найдена. Переопределение `USERPROFILE` в проверке не сняли (в настоящий профиль не писали). opus проверил сеть и переопределение и сообщил, что они не причина.
- Секунды — настенное время, не замер производительности.
- Windows-часть проверена на наборе opus (`mix.exe` из 230), не на сборке автора.
- Linux-CLI собран как `build.sh fixture` (тот же `install list|add|remove`, что `mix`), а не как Commander.
