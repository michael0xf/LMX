# GRAPH-COUNTS-20261228 (finder, для coder; только чтение; ничего не запускал)

## 1. 28 МБ описаний записей на старте — кто и чем мерил

- dev/k3-actors/fable/TOOL-START-COST-20261227.md:140–143 — замер старта инструмента (fable, 27 декабря): «Memory of the start: 194 MiB resident, 199.5 MB in 3.76 M allocations — the names' rows about 72 MB, the name table reserved at the start 33.6 MB, the Reader's lists 31 MB, the records' descriptions 28 MB; «no plain waste».»
- Команда и файл замера в этой строке не выписаны; автор замера — fable (по имени файла). Для точной команды и цифр по видам строк надо открыть файл целиком (он содержит замер памяти на старте, строки 140–143).
- dev/k3-work/speed/interp/README.md:10 — другой замер (код `code_deep_named` 36 %, `Tables head_key_find` 10.5 %, пик 1.36 GB, names rows 528 MB asked bytes) — не про описания записей.

## 2. Замеры числа живых структур после старта

- Прямых отчётов «живых структур по видам» по поиску «live structures» / «живых структур» / «structures alive» в dev/k3-work и dev/k3-actors не найдено в явном виде; найдены совпадения в dev/k3-work/helper/C99-SENTENCES.md и в копиях lmx-dev/old/redesign/haiku/MODULE-LEDGER.md (внутри helper/run/…) — их не разбирал, это не замер по видам.
- Замер из пункта 1 (TOOL-START-COST) — единственный найденный с цифрами по видам памяти на старте.

## 3. Места, где на строку таблицы выделяется Structure или запись арены (kernel)

Отдельно отмеченные файлы:
- kernel/modifiers.lm2:66–85 — `allocate` в этом диапазоне не найдено (grep `allocate` по modifiers.lm2 — пусто).
- kernel/tables.lm2:19–141 — `allocate` в tables.lm2 по grep пусто; в этом файле выделение не найдено.
- kernel/native_rows.lm2 — `shaped :@KernelNativeRow (cast: (@KernelNativeRow) Memory\count_size\allocate(1U sizeof(KernelNativeRow)))` — строки 740, 910, 957, 1016, 1420 (одна запись `KernelNativeRow` на строку таблицы нативных строк); тип записи — `KernelNativeRow:` (kernel/layout.lm2:544).
- kernel/conversion_table.lm2:120 — `numeral :@char (cast: (@char) Memory\count_size\allocate(64U 1U))` (буфер 64 байта, не Structure строки).
- kernel/address_table.lm2:14 — `made :@size_t (cast: (@size_t) Memory\count_size\allocate(room sizeof(size_t)))` (массив адресов, не строка); :60 — `grown :@@ (cast: (@@) Memory\count_size\allocate(wider sizeof(@)))` (рост массива адресов).
- Поля-описатели: kernel/layout.lm2:128 `KernelIndexedAssociationFields:`, :140 `KernelCommonFields:`; использование в common_table.lm2, conversion_index.lm2, conversion_table.lm2 (по grep файлов, где эти имена встречаются).
- names.lm2 не разбирал (исключён по заданию).

Не найдено: явного выделения «отдельная Structure на строку» в modifiers.lm2 и tables.lm2 по grep `allocate`; возможно, строки создаются через другие методы (например, `Arena\…`), это не проверено.

Хеш файла: см. коммит ниже.
