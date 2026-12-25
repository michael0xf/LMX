# Шаг сборки продукта из C по lmx.build — факты

Снимок: HEAD (origin/main, c580c514c). Только чтение, правок кода нет. Исключены dev/ и LMX_blog/.

## Что делает шаг

Продукт — файлы `lmx.c` и `lmx.build` рядом. Tool пишет `lmx.build` при переводе (`lmx-dev/kernel-3/kernel/tool.lm2:793–801`, строка `"lmx.build"`).
Шаг читает строки `<row>.switches=` и `<row>.libraries=`/`<row>.sources=` (`tools/lmx_dev/target_row.sh:1–6`, функция `lmx_target`).
Строка выбирается по системе: `mac` на Darwin, `win` под MINGW/MSYS/CYGWIN, иначе `default` (`target_row.sh:14–20`).
Результат: `CFLAGS`, `LIBS` и `LMX_CSOURCES`; `sources:` берутся из папки `LMX_LIBRARIES` (`target_row.sh:23–30`).
Потом шаг компилирует `lmx.c` тем `$CC` (`tcc` или `gcc`) с `$CFLAGS` и `$LIBS`.

## Скрипты и документы, которые делают этот шаг

| путь:строка | что делает | для кого |
| --- | --- | --- |
| `tools/lmx_dev/target_row.sh:6` | определение `lmx_target` | все перечисленные ниже (подключают через `.`) |
| `tools/build_from_seed.sh:98–99` | `lmx_target seed/lmx.build`; `$CC $CFLAGS -o $OUT/1/lmx seed/lmx.c` | приёмка: сборка из seed (шаг 1) |
| `tools/build_from_seed.sh:105–106` | то же для `$OUT/2/lmx.c` | приёмка: продукт (шаг 2) |
| `tools/build_from_seed.sh:11` | комментарий: флаги — `lmx.build` рядом с C | приёмка |
| `tools/lmx_dev/acceptance_by_tool_wsl.sh:93` | `lmx_target "$(dirname $TOOL)/lmx.build"` | приёмка (WSL, по инструменту) |
| `tools/lmx_dev/acceptance_by_tool_wsl.sh:113–115` | `lmx_target "$1/lmx.build"` для каждого случая, если есть `.sources=` | приёмка: случаи с библиотеками |
| `tools/lmx_dev/generations_wsl.sh:66` | `lmx_target "$(dirname $1)/lmx.build"` | приёмка: поколения |
| `tools/lmx_dev/form_gate_wsl.sh:58, 81` | `lmx_target` для seed и для `$BUILD/product/lmx.build` | приёмка: форм-гейт |
| `tools/lmx_dev/natives_by_tool_wsl.sh:101` | `lmx_target "$folder/product/lmx.build"` | приёмка: нативные сборки |
| `tools/lmx_dev/daily_wsl.sh:150–151` | `lmx_target` + `$CC $CFLAGS -o … lmx.c` для раскладки | ежедневная проверка (WSL) |
| `tools/lmx_dev/daily_wsl.sh:292` | `lmx_target "$W/gens/b/3/lmx.build"` | ежедневная проверка |
| `tools/lmx_dev/bounds_check_wsl.sh:11–12` | `lmx_target` + `tcc -B… -g -b $CFLAGS … lmx.c $LIBS` | проверка границ |
| `tools/lmx_dev/tool_check_wsl.sh:36` | `lmx_target "$(dirname $seed)/lmx.build"` | проверка инструмента |
| `tools/lmx_dev/packages.sh:4, 114` | комментарий: строки пакетов добавляются после `lmx_target` | приёмка: пакеты случаев |
| `docs/com.mtk.map/validation/native/README.md:14–20` | `lmx_target` и `gcc $CFLAGS -O0 -o … lmx.c $LIBS` для seed и tool | читатель (документ проверки Mix и LMX Commander, раздел «Получение Tool из seed») |
| `docs/com.mtk.map/validation/native/README.md:36–38` | `lmx_target "$T/lmx.build"` и `gcc` для программы | читатель (раздел «Запуск») |
| `docs/com.mtk.map/http/app/README.md:71–73` | `. tools/lmx_dev/target_row.sh`, `lmx_target`, `gcc $CFLAGS -O0 -I… -o` | читатель (приложение http) |
| `docs/com.mtk.map/http/app/check/build.sh:37–40, 62–65` | `FLAGS=$OUT/product/lmx.build`, `lmx_target`, `${CC:-tcc} … lmx.c $OBJECTS $LIBS` | приложение: сборка проверки http (скрипт, не читатель) |
| `docs/com.mtk.map/rights/README.md:50–52` | `lmx_target`, `gcc $CFLAGS -O0 … libsodium` | читатель (раздел прав) |
| `docs/com.mtk.map/world/README.md:80–82` | `lmx_target`, `gcc $CFLAGS -O0 … libsodium` | читатель (мир) |
| `docs/com.mtk.map/validation/temporary/build.sh:17, 21` | `lmx_target`, `gcc $CFLAGS -O0 … -DDECNUMDIGITS=34` | приложение (временная сборка, скрипт) |
| `docs/runtime_server/sljit/README.md:104–106` | `lmx_target`, `gcc $CFLAGS -O0 -I…sljit…` | читатель (sljit) |
| `docs/runtime_server/sljit/STRUCTURES.md:79–80` | то же | читатель (структуры sljit) |
| `lmx-dev/libraries/numbers/tests/run.sh:39, 42` | `lmx_target seed/linux/lmx.build`; `lmx_target` для `product/lmx.build` при `.sources=` | приёмка: числа (тесты пакета) |
| `lmx-dev/review/astra/23-Dec-2026/reproduce.md:20–30`, `…/24-Dec-2026/reproduce.md:16–20, 68–69` | `lmx_target` + `gcc $CFLAGS -O0` | обзор (воспроизведение, читатель обзора) |
| `lmx-dev/review/astra/23-Dec-2026/replay.py:47`, `…/24-Dec-2026/replay.py:162–163` | `lmx_target` из скрипта обзора | обзор (воспроизведение) |
| `seed/README.md:8` | `sh tools/build_from_seed.sh` (WSL Ubuntu) | читатель (сборка из seed); без прямого lmx_target |
| `seed/README.md:13–17` | `$CC` = tcc; установка TinyCC 0.9.27 из `apt-get download tcc` | читатель |

## html/ (книга и гид, обе редакции)

- В `html/` ни одна страница не упоминает `lmx.build`, `lmx_target`, `target_row` или `build_from_seed`. Проверено по `html/*.md`, `html/*.html`, `html/**/*.md`.
- Инструкций по компиляции из C в html нет. Единственная ссылка на сборку: `html/commander-service.en.md:69` и `html/commander-service.ru.md:69` — «соберите Tool» → `docs/com.mtk.map/validation/native/README.md#получение-tool-из-seed`.

## Корень, seed/, lmx-dev/, docs/, tools/

- Корневой `README*` не содержит шага `lmx_target` (поиск по `README*` в HEAD: пусто).
- `seed/README.md` описывает `tools/build_from_seed.sh` и TinyCC (см. выше).
- `lmx-dev/` содержит шаг только в обзорах (`review/astra/*`) и в тестах пакета `libraries/numbers/tests/run.sh`.
- `docs/` содержит шаг в README и в `build.sh` приложений (см. таблицу).

## Что не проверено

- Не выполнял скрипты и не сравнивал выходы. Факты — только чтение строк.
- Строки в таблице — по текущему HEAD c580c514c; `docs/.../http/app/README.md:71–73` дан по выводу `git show`, номера строк совпадают с поиском.
