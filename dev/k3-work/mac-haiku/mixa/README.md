# Проверка Mix и MixaManager на Mac: инструмент f9373e0f9 и TinyCC

Это команды [проверки](../../../docs/com.mtk.map/validation/native/README.md), переписанные для этого Mac (mac-haiku, 24 декабря 2026). Отличия от исходного README: компилятор TinyCC вместо GCC, инструмент уже собран из seed f9373e0f9 и не собирается заново, а сам запуск выполняется скриптами этой папки. Документы и исходники проверки не меняются, временный стенд (`validation/temporary`, окно и HTTP-адаптеры на Python) не запускается.

Рабочие каталоги создаются вне репозитория (например, в scratchpad) и должны не существовать заранее: скрипты отказываются работать в занятом каталоге.

## 0. Инструмент

Нужна папка `build/mac-haiku/tool-f9373e0f9/b` с файлами `lmx`, `lmx.lmx` и `lmx.build`. Если её нет, соберите один раз из seed:

```bash
sh dev/k3-work/mac-haiku/tools/build_commit_tool.sh f9373e0f9 f9373e0f9
```

## 1. Нативная проверка

```bash
sh dev/k3-work/mac-haiku/mixa/run_native_check.sh build/mac-haiku/tool-f9373e0f9/b "$W"
```

`$W` — каталог вне репозитория. Скрипт переводит пакет `modules` (восемь `.lm2`: `http/`, `mixamanager/` и `check.lm2`) инструментом, компилирует `lmx.c` TinyCC с ключами строки `mac` из `lmx.build` и запускает программу. Ожидаемо: `translate exit 0`, `compile … exit 0`, `run: exit 0` и три строки:

```text
bars 2, buttons 15, workspaces 1
bars 1, buttons 3, workspaces 1
Mix + MixaManager OK
```

## 2. Методы, которых проверка не вызывает

Проверка доходит до 15 из 26 методов черновиков. Остальные 11 переводятся только при вызове, поэтому вызываются здесь (перевод без запуска):

```bash
sh dev/k3-work/mac-haiku/mixa/run_package.sh build/mac-haiku/tool-f9373e0f9/b "$W2" dev/k3-work/mac-haiku/mixa/reach_program.lm2 dev/k3-work/mac-haiku/mixa/reach.lm2
```

Ожидаемо: `translate exit 0`, `compile … exit 0`.

## 3. Читатель и построитель для `.lmx`

Десять документов читаются тем же `Reader` и `Builder`, что и в проверке, по одной строке на документ:

```bash
sh dev/k3-work/mac-haiku/mixa/run_package.sh build/mac-haiku/tool-f9373e0f9/b "$W3" dev/k3-work/mac-haiku/mixa/read_program.lm2 dev/k3-work/mac-haiku/mixa/readdrive.lm2 --run
```

Ожидаемо: `reader 0, builder 0` для каждого документа и `run: exit 0`.

## 4. Синтаксис по файлам

Нативный парсер службы разбирает любой `.lm2` и `.lmx`:

```bash
python3 -B tools/lmx_dev/entry.py check docs/com.mtk.map/http/address.lm2 --phase syntax
```

Ожидаемо: `"syntax": "accepted"`, без диагностик.

## Файлы этой папки

- `run_native_check.sh` — шаг 1; `run_package.sh` — общий скрипт для шагов 2 и 3 (пакет из проверки плюс один модуль и программа входа).
- `reach.lm2` + `reach_program.lm2` — вызовы 11 непокрытых методов; `readdrive.lm2` + `read_program.lm2` — чтение `.lmx`.
- Драйверы и скрипты написаны для этой проверки и в `docs/` не входят.
