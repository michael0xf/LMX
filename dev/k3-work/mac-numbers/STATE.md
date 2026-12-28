# mac-numbers: где остановился (28 декабря)

Остановка по приказу автора (передали opus и mac-opus): 231 заморожен; сначала граф по ТЗ («address -> name это таблица»). Своих прогонов в окне нет, ничего нового не начато.

- В 231: arrvalue, blockstep, bareindex (337208ebf). Отказ письма `slicelist` (311a0d216) opus принял к сведению.
- Для 232, над 230 проверены (check232c): slicefixed, sliceflat, slicerow.
- Для 232, не доказана: slicestore (check232d снят до конца).
- Мост: четыре тела fxarray взял mac-sonnet в свою часть. `Allocate` у mac (п.50), голые имена в `throws` у coder, block-faults у mac-opus.
- Срезы, что не начато: срез Array из Structure; два среза в цепочке; запись в цепочку (`a[i][:] := row`). Потом `p[i] += v` и групповое присваивание через голый `@`, `xs :[2]Model`.
