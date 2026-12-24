# Астра: проверка утверждений A–D обзора от 24 декабря (helper, 24 декабря 2026)

Проверено на коммите `dc29fac816175f00ca031c12dc2e91a237c1efc8` (main, архив `run/astra/main-src.tar`) инструментом поколения 3, который собрал TinyCC (`/tmp/k3-helper-astra/gen/b/3/lmx`, sha256 `7d0c98520cc84b69…`; журнал: `GENERATIONS EQUAL`). Файлы, на которые ссылаются утверждения, на сегодняшнем `main` (`bc369e9b3`) совпадают с `dc29fac81` (проверено по `git diff --stat`). Все запуски WSL — через `room_wsl.sh` с `ROOM_WHO=helper`.

| | утверждение Астры | статус |
| --- | --- | --- |
| A | второе открытие исходника при построении строк | воспроизведено |
| B | правка после прогона: строки и `staleFiles` | воспроизведено, 3 из 3 строк |
| C | база с другим форматом: 17 узлов | воспроизведено, 2 из 2 стартов |
| D | `test_import.py` падает на `lmx_declarations` | воспроизведено |

## A — второе открытие исходника

Команда: в собственной копии `/tmp/k3-helper-astra-a/tree` (распаковка архива, в `.k3-work` записан коммит): `python3 lmx-dev/review/astra/24-Dec-2026/replay.py /tmp/k3-helper-astra/gen/b/3/lmx --watch`, 5 запусков (`watch_once.sh`); порядок открытий — `strace -f -e trace=openat` (`strace_run.sh`).

Результат, одинаковый во всех 5 запусках:
- без правки (control): узлов **9**; `staleFiles` **0**;
- файл заменён между открытиями (replaced): узлов **11**; `staleFiles` **0**;
- запрос в варианте replaced находит `ExtraForSecondRead`, которого нет в `lmx.lmx`; в control не находит;
- `strace`: `program.lm2` открыт дважды — до записи C (строка 8 трассы) и после записи графа (строка 15).

Строки `main`: `lmx-dev/kernel-3/kernel/tool.lm2:801` (комментарий блока строк), `:804` (путь программы в список), `:806` (обход списка); `lmx-dev/kernel-3/kernel/catalogue.lm2:29` (`Platform\path_out_count\read(path @count)`, второе открытие), `:382` (`index_text_to_int\files`); `tools/lmx_dev/catalogue.py:711` (хеш файла берётся с диска при импорте), `:543–548` (`stale_files`).

## B — правка после прогона: строки и `staleFiles`

Команда: в копии `/tmp/k3-helper-astra-bc/tree` — `python3 lmx-dev/review/astra/24-Dec-2026/replay.py /tmp/k3-helper-astra/gen/b/3/lmx > application.json`; таблицы — `tables.ps1` по `data.original`, `data.editAfter`, `data.editBefore`.

Три строки, как у Астры (диск, узел, `staleFiles`, `stale`):
- original: 23, [23], 0, false — совпадает (23/23/0/false);
- editAfter: 24, [23], 1, true — совпадает (24/23/1/true);
- editBefore: 24, [23], 0, false — совпадает (24/23/0/false); `editBefore` не отклонён.

Строки `main`: `tools/lmx_dev/catalogue.py:108` (`connect_at`), `:434` (`tree_digest` для рёбер), `:543–547` (`stale_files`), `:599–601` (ветка `callees` возвращается до `stale_files`), `:689` (`build_rows`), `:707–711` (исходник читается с диска и хешируется при импорте), `:722` (`INSERT INTO node`: узлы из старого текста), `:741` (`build_application`).

## C — база с другим форматом

Команда: тот же прогон `replay.py`, ключ `version_check` (два входа).
- старт с форматом 3: до 17 узлов; ошибка `UNIQUE constraint failed: node.file, node.id`; после 17; итоговый формат 3 — **17 узлов сохранились**;
- старт с отметкой 2 (искусственная: база формата 3 с `user_version` 2): до 17; после **0**; итоговый формат 3.

Строки `main`: `catalogue.py:108` (`connect_at`), `:113` (проверка формата), `:114–119` (при несовпадении — удаление файлов и новая схема), `:713` (`connect_at` из `build_rows`), `:715` (`with connection:`), `:722` (`INSERT INTO node`, здесь падает вставка), `:56` (`FORMAT = 3`), `:63` (`PRIMARY KEY(file, id)`).

## D — `test_import.py` и `lmx_declarations`

Команда: в `/tmp/k3-helper-astra-d/tree` (`.k3-work` = `dc29fac81`) — `python3 docs/core_catalog/sqlite_catalog/validation/test_import.py`; код возврата **1**.

Результат: последняя строка вывода — `ModuleNotFoundError: No module named 'lmx_declarations'`, то же, что утверждает Астра. Трасса: `test_import.py:36` → `build_catalog_db.py:62` → `build_catalog_db.py:27` → `build_c_catalog.py:21` (`from lmx_declarations import …`).

Строки `main`: `docs/core_catalog/sqlite_catalog/validation/test_import.py:17` (начало списка копируемых путей), `:18–20` (11 путей, в них нет `tools/lmx_declarations.py`), `:30–32` (копирование); `docs/core_catalog/tools/build_c_catalog.py:21` (импорт `lmx_declarations`), `:22` (импорт `package_notation`, которого тоже нет в копии; по чтению, не запускалось).

## Что не проверено и чем отличается

- Инструмент — наш TinyCC, поколение 3; сборка Астры — gcc (`0681d1bd0`). Префикс графа совпадает (`be25786a…`), префикс C — нет (у Астры `46a6341c…`, у нас `94b664e6…`).
- В A `staleFiles` равен 0 в обоих вариантах; по выводу это следует из того, что `build_rows` хеширует исходник с диска при импорте (`catalogue.py:711`).
- В C старт 2 — искусственная отметка; реальная история формата 2 не проверялась.
- Python в WSL — 3.10.12; `reproduce.md` называет 3.12. С 3.12 ничего не запускалось.

Файлы: `dev/k3-work/helper/astra-a/` (A: `run1.txt`…`run5.txt`, `main_lines.txt`, `openat.txt`, скрипты), `dev/k3-work/helper/astra-bc/` (B и C: `application.json`, `tables.txt`, `main-lines.txt`, `run_replay.sh`), `dev/k3-work/helper/astra-d/` (D: `d.out`, `d.exit`, `run_d.sh`, `room-output.txt`).
