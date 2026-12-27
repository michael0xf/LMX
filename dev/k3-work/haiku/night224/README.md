# night224: ночь на выпуске 224 (haiku, 26 декабря 2026)

Тот же сценарий, что `night223` (Astra-1, `dev/k3-work/astra-1/watch/`), с инструментом и корнем 224 (`a705e6c4e`).
Всё одним скриптом, чтобы никто не ждал у экрана (приказ Опуса, 26 декабря):

- `night224_all.sh` — главный скрипт: проба памяти, затем цикл до 08:00, затем утренний отчёт;
- `trial_once.sh N` — одна попытка пробы (пять минут, секция памяти, только `@self`);
- `night224_run.sh` — цикл `night.py` до 08:00;
- `morning224.py` — утренний отчёт: сколько реально шло каждой секцией и что найдено;
- `mend_py310.py` — починка 1 (ниже); `night.py` — копия night223 с меткой комнаты `night-224`.

## Починки (по одной строке на каждую)

1. Python 3.10 в WSL: `hashlib.file_digest` (есть с 3.11) в копии `cases.py` заменён тем же SHA-256 по блокам (`mend_py310.py`; файл в `astra-1/watch` не менялся).
2. Ворота закрыты (код 75: нагрузка, память или занятый замок): ждём четыре минуты и пробуем снова без предела до 08:00 (в night223 цикл там заканчивался).
3. MemorySanitizer: `WATCH_CLANG=/home/mtk/.local/opt/lmx-clang14/clang` (Ubuntu clang 14.0.0, распакован без root; символизатора нет, отчёты с адресами).

## Вердикт пробы и старт цикла

Вердикт — файл `trial-N/memory/cases/@self.json` со статусом не `ERROR` (`ERROR` — сбой сборки). Тогда цикл стартует сам.
Трассировка Python без файла вердикта цикл не запускает: отчёт утром покажет, что случилось.

## Запуск (один раз, фоном; без обёртки `timeout`)

```sh
MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu --exec sh -c 'R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/night224; S=/tmp/k3-night224; cp $R/night224_all.sh $R/night224_run.sh $R/trial_once.sh $R/morning224.py $R/mend_py310.py $S/scripts/ && python3 -B $S/scripts/mend_py310.py $S/scripts/cases.py && sh $S/scripts/night224_all.sh'
```

Запускать через `run_in_background` (правило `wsl-background-launch-rules`). Подготовка (`night224_prep.sh`) уже сделана: модули, корень 224, инструмент 224 (sha256 `6a89d40425a7`), `gaps.so`, `machines/alignment.tsv`.

## Остановить

`touch /tmp/k3-night224/STOP`: текущая проверка доходит до конца, следующая не начинается.

## Утром

- `/tmp/k3-night224/MORNING.txt` — отчёт пишет сам скрипт в конце (время по секциям и что найдено);
- `/tmp/k3-night224/all.log` — журнал попыток пробы и цикла;
- `/tmp/k3-night224/trial-N/` и `/tmp/k3-night224/nights/night-*/` — прогоны (`night.json`, `<раздел>/cases/*.json`).

Таблица 225 (`j225c`) идёт рядом; `WATCH_FREE_MIB=2300` оставлено как есть.
