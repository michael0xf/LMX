# Проверка Mix и LMX Commander на Mac: инструмент и TinyCC

Это команды [проверки](../../../docs/com.mtk.map/validation/native/README.md), переписанные для этого Mac (mac-haiku, 24 декабря 2026). Отличия от исходного README: компилятор TinyCC вместо GCC, инструмент собирается из seed того коммита, который проверяется, а сам запуск выполняется скриптами этой папки. Документы и исходники проверки не меняются, временный стенд (`validation/temporary`, окно и HTTP-адаптеры на Python) не запускается.

Рабочие каталоги создаются вне репозитория (например, в scratchpad) и должны не существовать заранее: скрипты отказываются работать в занятом каталоге. Запускать из корня репозитория: проверка читает документы по путям от корня.

## 0. Инструмент

Нужна папка `build/mac-haiku/tool-<коммит>/b` с файлами `lmx`, `lmx.lmx` и `lmx.build`. Если её нет, соберите один раз из seed:

```bash
sh dev/k3-work/mac-haiku/tools/build_commit_tool.sh c81693b3d c81693b3d
```

Раунд 1 шёл на инструменте f9373e0f9, раунд 2 — на c81693b3d. Документы и драйверы берутся из рабочей копии.

## 1. Нативная проверка

```bash
sh dev/k3-work/mac-haiku/mixa/run_native_check.sh build/mac-haiku/tool-c81693b3d/b "$W"
```

`$W` — каталог вне репозитория. Скрипт переводит пакет `modules` (девять `.lm2`: `http/`, `lmx_commander/` верхнего уровня и `check.lm2`), компилирует `lmx.c` TinyCC с ключами строки `mac` из `lmx.build` и запускает программу. Ожидаемо: `translate exit 0`, `compile … exit 0`, `run: exit 0` и три строки:

```text
bars 2, buttons 15, workspaces 1
bars 1, buttons 3, workspaces 1
Mix + LMX Commander OK
```

Проверка читает три документа по путям при запуске: `lmx_commander/layout.lmx`, `lmx_commander/example.lmx`, `http/request.lmx`.

## 2. Методы, которых проверка не вызывает

Проверка доходит до 18 из 31 метода черновиков (раунд 2). Остальные 13 переводятся только при вызове, поэтому вызываются здесь (перевод без запуска):

```bash
sh dev/k3-work/mac-haiku/mixa/run_package.sh build/mac-haiku/tool-c81693b3d/b "$W2" dev/k3-work/mac-haiku/mixa/reach2_program.lm2 dev/k3-work/mac-haiku/mixa/reach2.lm2
```

Ожидаемо: `translate exit 0`, `compile … exit 0`. Раунд 1 (f9373e0f9) — то же с `reach_program.lm2` и `reach.lm2` (одиннадцать методов).

Покрытие по C проверки и по C драйвера вместе (`coverage.py`):

```bash
python3 -B dev/k3-work/mac-haiku/mixa/coverage.py "$W/out/lmx.c" "$W2/out/lmx.c" docs/com.mtk.map/http/*.lm2 docs/com.mtk.map/lmx_commander/*.lm2 docs/com.mtk.map/validation/native/check.lm2
```

Ожидаемо: `not reached` только у `MixaShell\screen\Screen` — это тип, а не метод.

## 3. Читатель и построитель для `.lmx`

Четырнадцать документов: десять из раунда 1 и четыре новых (`lmx_commander/actions.lmx`, `lmx_commander/menus.lmx`, `rights/example.lmx`, `rights/owner.lmx`). Все читаются тем же `Reader` и `Builder`, что и в проверке, по одной строке на документ:

```bash
sh dev/k3-work/mac-haiku/mixa/run_package.sh build/mac-haiku/tool-c81693b3d/b "$W3" dev/k3-work/mac-haiku/mixa/read_program.lm2 dev/k3-work/mac-haiku/mixa/readdrive.lm2 --run
```

Ожидаемо: `reader 0, builder 0` для каждого документа и `run: exit 0`.

## 4. Синтаксис по файлам

Нативный парсер службы разбирает любой `.lm2` и `.lmx`:

```bash
python3 -B tools/lmx_dev/entry.py check docs/com.mtk.map/http/address.lm2 --phase syntax
```

Ожидаемо: `"syntax": "accepted"`, без диагностик.

## 5. Права (`docs/com.mtk.map/rights`), раунд 2

```bash
sh dev/k3-work/mac-haiku/mixa/run_rights.sh build/mac-haiku/tool-c81693b3d/b "$W5"
```

Libsodium на этом Mac нет, поэтому скрипт не скачивает и не устанавливает её. Два продукта: официальный (`access`, `sodium`, `check/check.lm2`) переводится и компилируется TinyCC в объектный файл без сборки; часть `delegation` (строки проверки до `delegation OK`) собирается без libsodium и запускается. Ожидаемо: `official translate: exit 0`, `official compile to an object (not linked): exit 0`, `delegation translate: exit 0`, `delegation compile and link (no libsodium): exit 0`, `delegation run: exit 0`, `delegation OK`. Часть `sodium OK` не запускается.

Покрытие права: `python3 -B dev/k3-work/mac-haiku/mixa/coverage.py "$W5/off/out/lmx.c" docs/com.mtk.map/rights/access.lm2 docs/com.mtk.map/rights/sodium.lm2 docs/com.mtk.map/rights/check/check.lm2` — 12 из 12.

## 6. Порты (`docs/com.mtk.map/lmx_commander/ports`), только перевод

```bash
sh dev/k3-work/mac-haiku/mixa/run_ports.sh build/mac-haiku/tool-c81693b3d/b "$W6"
```

Ни одна проверка порты не включает, а заголовка `<november.h>` в репозитории нет. Поэтому переводятся четыре метода (`ports_reach.lm2`), ничего не компилируется и не запускается. Ожидаемо: `ports translate: exit 0`, покрытие 4 из 4.

## Файлы этой папки

- `run_native_check.sh` — шаг 1; `run_package.sh` — общий скрипт для шагов 2 и 3 (пакет из проверки плюс один модуль и программа входа).
- `reach.lm2` + `reach_program.lm2` (раунд 1, одиннадцать методов); `reach2.lm2` + `reach2_program.lm2` (раунд 2, тринадцать методов).
- `readdrive.lm2` + `read_program.lm2` — чтение четырнадцати `.lmx`.
- `run_rights.sh` — права: официальный продукт и часть `delegation`.
- `ports_reach.lm2` + `ports_reach_program.lm2` + `run_ports.sh` — порты, только перевод.
- `coverage.py` — какие методы есть в C; считает методы по структуре `.lm2`.
- Драйверы и скрипты написаны для этих проверок и в `docs/` не входят.

## Чего не сделано

- Часть `sodium OK` права не запущена: нет libsodium на этом Mac.
- Тринадцать методов из `reach2` переведены, но не запущены: вызовы дают только перевод.
- Порты не скомпилированы: нет `<november.h>`.
