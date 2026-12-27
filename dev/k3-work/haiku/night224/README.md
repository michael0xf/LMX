# night224: ночь на выпуске 224 (haiku, 26 декабря 2026)

**Остановлена 27 декабря в 01:55.** Инструмент 224 (C с sha `1b1bc0b3`) не был закоммиченным seed, а корень ночи (`src/`) был от 223:
самопроверка (@self) честно сообщала BYTES. Ночь перенесена на выпуск 225: `../night225/README.md`. Результаты этой ночи не считать.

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
4. Санитайзеры и ASLR (27 декабря, приказ Опуса): в копии `cases.py` прогоны инструмента идут через `setarch x86_64 -R`, когда `cases.ASLR_OFF` истинно. Флаг выставляет `main` инструмента из `WATCH_NO_ASLR=1` (его задаёт `night224_run.sh`). Раздел layouts флаг не получает: его прогоны остаются со случайными адресами. Строка `FATAL: …Sanitizer` в журнале даёт статус ERROR, а не REPORT (`instrument.one`). Применяет `mend_sanitize.py` (версия 2; копии в `/tmp/k3-night224/scripts`).
5. Предзагрузка layouts: раздел сам задаёт `LD_PRELOAD` (семена 57 и 89 — `libjemalloc.so.2`, семя 145 — `libtbbmalloc_proxy.so.2`); библиотеки установлены из Ubuntu (`libjemalloc2`, `libtbbmalloc2`). Строка `env -u LD_PRELOAD` в `night.py` была моей ошибкой: она выключала бы этот контроль; её убрали во всех копиях. Правило «любой stderr — сбой» в `layouts.translate` оставлено: оно и сообщило об отсутствии библиотеки.

## Вердикт пробы и старт цикла

Вердикт — файл `trial-N/memory/cases/@self.json` со статусом не `ERROR` (`ERROR` — сбой сборки). Тогда цикл стартует сам.
Трассировка Python без файла вердикта цикл не запускает: отчёт утром покажет, что случилось.

## Контроли перед перезапуском (27 декабря, 01:11–01:13)

- Потоки (`control.sh`): планированная гонка `control/race.c` — код 87, один отчёт ThreadSanitizer, строк `FATAL` нет; чистая `control/clean.c` — код 0, отчётов нет. Гонка найдена, чистая программа не отмечена.
- `two_threads` руками (инструмент, `-fsanitize=thread`, gcc, ASLR выключен через `setarch x86_64 -R`): PASS; translate, compile и run — код 0, диагностик и строк `FATAL` нет.
- Раздел layouts (`layouts_control.py`, контроль раздела): строка `typed_head_letters` через `layouts.case` раздела; статус PASS, различий нет. Карты `/proc/<pid>/maps` каждого прогона: без предзагрузки библиотек нет (два прогона, семена 1 и 25); `libjemalloc.so.2` есть в прогонах семян 57 и 89; `libtbbmalloc_proxy.so.2.5` — в прогоне семени 145. Предзагрузка работает; без неё раздел ничего бы не проверял. Запись: `/tmp/k3-haiku-control/layouts/control.json`.

## Перезапуск 27 декабря

- Цикл запущен в 01:14:01 через `night224_run.sh` до 08:00, без пробы: секция памяти первая (`@self`, `interpreter_check`), затем потоки, layouts и адрес. Папка первого прогона: `nights/night-2026-12-27-011401`.
- Кумулятивные сроки для часовой серии, в минутах: память 25, потоки 42, layouts 50, адрес 59.
- Прежние результаты перенесены в `/tmp/k3-night224/before-aslr-fix/`, чтобы утренний отчёт их не считал: прогон `night-2026-12-27-002839` (layouts ERROR из-за отсутствующих библиотек; потоки REPORT по строкам `FATAL`) и пробы `trial-1…13` (trial-13: сегфолт самопереводчика под MemorySanitizer, код −11, без ASLR). Воспроизведётся ли сегфолт при выключенном ASLR, покажет первый прогон памяти нового цикла.
- Утренний отчёт `night224_run.sh` не пишет. После 08:00: `python3 -B /tmp/k3-night224/scripts/morning224.py` (корень по умолчанию `/tmp/k3-night224`) создаёт `MORNING.txt`.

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
