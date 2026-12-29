# Проверка последнего инструмента 232 (jk232), 29 декабря 2026 (helper)

Что сделано (по указанию opus: «jk232's tool with the threshold 4096: its kernel, then the batches»).

1. Инструмент — поколение b/3 (`/tmp/k3-coder-fast-jk232/generations/b/3`, lmx.c sha256 `11716bd522ad3dff`). Поколение b/4 побайтно равно b/3 (неподвижная точка).
2. Из одного lmx.c собраны два инструмента TinyCC: обычный и квантованный (`quarantine.py`, порог 4096, `quarantine_pages.py`). Оба названы `tool`, рядом лежит `tool.lmx` (текст поколения), `tool.c` нет — штамп `writer` у обоих 0.
3. Каждый переводит ядро дерева `/tmp/k3-tree-opus-jk232` (обычный без переменных, квантованный с `LMX_QUARANTINE=1`).
   Результат: оба exit 0, C 8138338 байт; `lmx.c`, `lmx.build`, `lmx.lmx` побайтно совпадают; строк различия в lmx.c 0.
   Сборка: `jk232-check.sh` (через очередь комнаты, `ROOM_WHO=helper`). Сводка: `/tmp/k3-helper-jk232-check/summary.txt`.

Партии (`jk232-batches.sh`), по состоянию на 29 декабря:
- состав по указанию opus: merge 58, instance 11, thread 20, collect 2, и первые 60 letter (по порядку таблицы);
  кейс, подходящий под две семьи, относится к первой по порядку (merge, instance, thread, collect, letter);
- остальные letter ждут 232L (opus: будут две правки Mix, дерево станет 232L);
- кейс конца программы (root_ends_before_children): 0 строк в таблице 232 и в дереве jk232 — не запускается, ждёт haiku.

Строки coder (срез 1a): `dev/k3-work/helper/slice1a/run-rows.sh`, копия дерева `/tmp/k3-helper-s1a-tree`.
Имена модулей H, Inner, Outer, Pick, Scrambled переименованы в S1a* (кроме книжного T01): харнесс подтягивает
по `Модуль\` все файлы tests/, которые определяют этот модуль.
