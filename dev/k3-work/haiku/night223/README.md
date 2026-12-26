# night223: ночной прогон Astra-1 на выпуске 223 (haiku, 26 декабря 2026)

В этой папке только `night.py` (правка: `invoke()` запускает каждую проверку через очередь комнаты WSL, `ROOM_WHO=night-223`; код 75, 0 и 1 сохраняет) и эта справка. Остальные модули — оригинал из `dev/k3-work/astra-1/watch/` (не менялся): при подготовке они копируются на WSL.

Подготовка на WSL, один раз, после 319 строк:

- модули: `mkdir -p /tmp/k3-night223/scripts && cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-1/watch/*.py /mnt/c/Nyasha_Planet/LMX/dev/k3-work/astra-1/watch/gaps.c /tmp/k3-night223/scripts/ && cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/night223/night.py /tmp/k3-night223/scripts/night.py`
- корень: `/tmp/k3-night223/root` из `git archive b194e2387 src lmx-dev/kernel-3 tools seed html/LMX_grammar.en.md html/LMX_semantics.en.md`;
- `/tmp/k3-night223/tool/lmx` рядом с `lmx.c`, `lmx.lmx` и `lmx.build` того же выпуска;
- библиотека: `cd /tmp/k3-night223/scripts && gcc -std=c11 -O2 -Wall -Wextra -Werror -fPIC -shared gaps.c -o /tmp/k3-night223/gaps.so`;
- clang с MemorySanitizer: путь в `WATCH_CLANG`.

Запуск одной строкой (из `/tmp/k3-night223/scripts`). Цикл сам заканчивается в 08:00: каждая серия идёт не дольше остатка до этого времени, а после короткой или аварийной серии цикл выходит.

```sh
cd /tmp/k3-night223/scripts && export WATCH_FREE_MIB=2300 WATCH_DISK_MIB=780 OUT=/tmp/k3-night223/nights ROOT=/tmp/k3-night223/root TOOL=/tmp/k3-night223/tool/lmx GAPS=/tmp/k3-night223/gaps.so END=$(date -d "$([ $(date +%-H) -ge 12 ] && echo tomorrow || echo today) 08:00" +%s) && mkdir -p "$OUT" && while [ "$(date +%s)" -lt "$END" ] && [ ! -e "$OUT/STOP" ]; do M=$(( (END - $(date +%s)) / 60 )); [ "$M" -gt 60 ] && M=60; [ "$M" -lt 1 ] && break; S0=$(date +%s); python3 -B night.py --root "$ROOT" --tool "$TOOL" --gaps "$GAPS" --out "$OUT/night-$(date +%F-%H%M%S)" --cursor "$OUT/cursor.json" --minutes "$M"; rc=$?; E=$(( $(date +%s) - S0 )); { [ "$rc" -eq 75 ] || [ "$rc" -gt 1 ] || [ "$E" -lt 120 ]; } && break; done
```

Остановить раньше, одной строкой: `touch /tmp/k3-night223/nights/STOP; for d in /tmp/k3-night223/nights/night-*; do touch "$d/PAUSE"; done` (текущая проверка доходит до своего предела, следующая не начинается, цикл выходит).

Результаты: `$OUT/night-*/` (`night.json`, `<раздел>/cases/*.json`, `<раздел>/logs/*.log`). Утреннюю таблицу сделает `summary.py` из этих файлов после пробного запуска на 5 минут.
