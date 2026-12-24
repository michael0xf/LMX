<details>
<summary>Связанные материалы (7)</summary>

- [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io)
- [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)
- [Репозиторий: libxls](https://github.com/libxls/libxls)
- [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel)
- [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML)

</details>

<a id="reading-navigation-top"></a>

<details>
<summary>К разделам занимательного чтения (9)</summary>

**index.ru.md**

- [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing)

**sql.ru.md**

- [Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru#reading-connection-spreadsheets)

**scientific-arrays.ru.md**

- [Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru#reading-connection-spreadsheets)

**arrays-lists.ru.md**

- [Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru#reading-connection-spreadsheets)

**xml.ru.md**

- [Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru#reading-connection-spreadsheets)

**floating-point.ru.md**

- [Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru#reading-connection-spreadsheets)

**maps-hashes.ru.md**

- [Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru#reading-connection-spreadsheets)

**archives.ru.md**

- [Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru#reading-connection-spreadsheets)

**big-integers.ru.md**

- [Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru#reading-connection-spreadsheets)

</details>

<a id="reading-content"></a>

# Как spreadsheet хранит cells, formulas и их dependencies

В одной cell, ячейке таблицы, изменили цену, а итог заказа пересчитался. Spreadsheet соединяет сетку данных с зависимостями между вычислениями. Документ называется workbook; его worksheets — отдельные листы со своими сетками.

## Координата находит значение, но не объясняет его

Адрес C4 указывает на ячейку (cell) в столбце C (column) и строке 4 (row). Чтобы понять, что измеряли и в каких единицах, понадобятся ещё и заголовки, headings.

В ячейке хранится число 0,25. Процентный формат (number format) покажет 25 %. В вычислениях по-прежнему участвует 0,25.

У номера билета `0012` другая задача. Это идентификатор, identifier. Если хранить его как [текстовую строку](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru#reading-content), сохранятся и начальные нули. При переводе в целое число, integer, они потеряются.

<a id="reading-connection-scientific-arrays"></a>

В [scientific array](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru#reading-content) значения измерений связаны с осями и единицами. Такой смысл нужен поверх одного адреса cell.

<a id="reading-connection-floating-point"></a>

Числовой формат может скрыть округление. [Floating-point](../read.html?doc=html/reading/floating-point.ru.md&lang=ru#reading-content), представление числа с ограниченным количеством значащих цифр, объясняет, почему два знака после точки на экране не делают внутреннее значение точной десятичной дробью.

<a id="reading-connection-big-integers"></a>

Когда важна каждая цифра большого целого, полезна модель [big integer — числа с расширяемой точной записью](../read.html?doc=html/reading/big-integers.ru.md&lang=ru#reading-content). Преобразование в обычную числовую ячейку требует отдельной проверки точности.

<a id="reading-figure-1"></a>

![Положение и значение — разные вещи](images/spreadsheets-1.ru.svg)

Координата находит cell, а заголовки и тип значения объясняют её смысл.

<a id="reading-quote-1"></a>

Как устроен лист Excel?

> сетка ячеек, расположенных в пронумерованных строках

перевод [сетка ячеек, расположенных в пронумерованных строках…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=Microsoft%20Excel%20has%20the%20basic%20features%20of%20all%20spreadsheets).

У строки 17 после сортировки может оказаться другое содержимое. Чтобы снова найти тот же заказ, удобно хранить его номер в отдельном столбце и использовать как [ключ поиска](../read.html?doc=html/reading/key-value.ru.md&lang=ru#reading-content).


<a id="reading-quote-5"></a>

> нумерация строк и столбцов от нуля

перевод [нумерация строк…](https://xlsxwriter.readthedocs.io/working_with_cell_notation.html#:~:text=zero%20based%20index%20for%20both%20row%20and%20column).

Для XlsxWriter адрес C4 означает строку 3 и столбец 2. У листа и у программы разные начала счёта, поэтому единицу вычитают из обеих координат.


<a id="reading-example-offset-spreadsheets"></a>

### Адрес C4 в одномерном массиве

Перенесём диапазон A1:C4 в [массив](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru#reading-content) по строкам. Заполним отдельное место для каждой ячейки, включая пустые.

```lmx
rowNumber :int 4
columnNumber :int 3
columns :int 3
return: (rowNumber - 1) * columns + columnNumber - 1
```

Перед C4 идут девять ячеек первых трёх строк и ещё две в четвёртой. Поэтому индекс C4 равен 11. При пропуске пустых ячеек эта формула уже не годится.

Полный пример: [reading\_offsets.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_offsets.lm2&lang=ru#line-24).

<a id="reading-figure-7"></a>

![Индексы ячеек от A1 до C4](images/spreadsheets-7.ru.svg)

Столбцы слева направо соответствуют A, B и C. Переход на строку ниже прибавляет 3 к индексу. Так же устроен [переход между рядами карты](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-content).

## Как формула связывает данные и результат

Formula — выражение, вычисляющее значение по другим cells. Relative reference меняет адрес при копировании, а absolute reference закрепляет выбранную координату. Зависимости образуют цепочку; замкнутая цепочка требует особого режима вычисления или ошибки. Для обзора большого набора полезна PivotTable, сводная таблица: она группирует записи по выбранным fields, полям данных, и считает итоги. Scenario manager хранит наборы входных значений для сравнения вариантов. Эти инструменты опираются на смысл данных, а не только на их позиции.

<a id="reading-figure-2"></a>

![Результаты зависят от исходных cells](images/spreadsheets-2.ru.svg)

Изменение исходных данных требует пересчитать зависящие от них formula.

<a id="reading-quote-2"></a>

Какую возможность даёт программа Excel?

> Она позволяет разбивать данные на группы, чтобы увидеть зависимости между ними

перевод [Она позволяет разбивать данные на группы, чтобы увидеть…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=It%20allows%20sectioning%20of%20data%20to%20view%20its%20dependencies).

В журнале продаж каждая строка соответствует одной покупке. Сгруппируем записи по месяцам и сравним выручку за лето и зиму. Теперь разделим те же записи по магазинам и выясним, во всех ли магазинах заметна такая разница.


## Что хранит книга помимо самих ячеек

XLSX хранит книгу в виде [архива](../read.html?doc=html/reading/archives.ru.md&lang=ru#reading-content). Внутри лежат связанные друг с другом файлы [XML](../read.html?doc=html/reading/xml.ru.md&lang=ru#reading-content), в которых именованные элементы описывают листы, оформление и другие части книги. Этот способ записи относится к семейству Office Open XML.

Чтобы передать только значения одного листа, часто хватает CSV (comma-separated values), текстовых полей с разделителями. Проверим, что потеряется при таком обмене. Пусть в ячейке стояла формула `=2*3`. Если передать только результат `6`, его можно будет прочитать, но восстановить множители по нему уже нельзя.

<a id="reading-connection-sql"></a>

Когда нужны выборки и согласованные изменения многих строк, worksheet полезно сравнить с [SQL table](../read.html?doc=html/reading/sql.ru.md&lang=ru#reading-content), таблицей database с явными правилами запросов и обновления.

<a id="reading-connection-xml"></a>

Части workbook удобно понять через [XML](../read.html?doc=html/reading/xml.ru.md&lang=ru#reading-content): tags задают структуру, но связи между worksheets, formulas и сохранёнными values определяет уже формат книги.

<a id="reading-connection-archives"></a>

В XLSX отдельные части документа объединяет [archive](../read.html?doc=html/reading/archives.ru.md&lang=ru#reading-content), один файл с набором именованных записей.

<a id="reading-figure-3"></a>

![Workbook хранит больше, чем значения клеток](images/spreadsheets-3.ru.svg)

Большая рамка объединяет части workbook и связи между ними. CSV в правой рамке передаёт гораздо более простую таблицу значений; при обмене нужно заранее решить, какие формулы, оформление и связанные части следует сохранить.

<a id="reading-quote-4"></a>

> возвращается в виде списка строк

перевод [возвращается в виде…](https://docs.python.org/3/library/csv.html#:~:text=is%20returned%20as%20a%20list%20of%20strings).

Так [читается строка таблицы](../read.html?doc=html/operators/document-table.ru.md&lang=ru#purpose-reading) в Python при обычных настройках `csv.reader`. Для строки `007,6` это удобно. Первый столбец — код товара, и ведущие нули нужны. Второй — количество, его можно преобразовать в число для подсчёта суммы.


## У пустой ячейки тоже есть адрес

Reader, программа чтения, может пропускать пустые cells. Тогда третий полученный value не обязательно относится к column C. Нужен договор о сохранении координат и empty cells. Schema таблицы описывает ожидаемые columns, types и допустимость пустоты; по ней number 12 становится количеством предметов, а не частью даты. В примерах XLSXIO handle обозначает открытый worksheet, pointer — адрес места для результата. Сначала проверяют успешное чтение row или cell, затем используют value.

<a id="reading-connection-arrays-lists"></a>

Поток непустых значений и исходная сетка — разные [представления коллекции](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru#reading-content). Номер очередного результата нельзя автоматически считать номером column.

<a id="reading-connection-maps-hashes"></a>

После распознавания headings columns можно находить через [map](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru#reading-content), связь имени с сохранённым значением. Тогда перестановка столбцов не требует угадывать их смысл по номеру.

<a id="reading-quote-3"></a>

> Library не требует установленного Microsoft Excel.

перевод [Library не требует установленного Microsoft Excel…](https://brechtsanders.github.io/xlsxio/#:~:text=This%20library%20does%20not%20require%20Microsoft%28R%29%20Excel%28TM%29%20to%20be%20installed.).


<a id="reading-example-spreadsheets-next-row"></a>

### Перейти к следующей строке

sheet — открытый XLSXIO read handle; приложение обходит worksheet по rows.

```lmx
writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx" "Measures")
document.sheet\xlsxiowrite_add_cell_int(writer 12)
document.sheet\xlsxiowrite_next_row(writer)
document.sheet\xlsxiowrite_close(writer)
reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
sheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader "Measures" XlsxioNative.XLSXIOREAD_SKIP_EMPTY_ROWS())
document.sheet\xlsxio\xlsxioread_sheet_next_row(sheet)
```

Ненулевой результат сообщает, что доступна следующая row. Параметры пропуска пустых cells выбирают заранее: они влияют на сохранение column positions.

<a id="reading-figure-4"></a>

![Пустая B не превращает C в B](images/spreadsheets-4.ru.svg)

Пропуск пустой cell меняет поток values, но не координаты исходного листа.

<a id="reading-example-spreadsheets-integer-cell"></a>

### Прочитать целое число из текущей строки

Следующая cell содержит 12; amount указывает на writable int64_t.

```lmx
writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx" "Measures")
document.sheet\xlsxiowrite_add_cell_int(writer 12)
document.sheet\xlsxiowrite_next_row(writer)
document.sheet\xlsxiowrite_close(writer)
reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
sheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader "Measures" XlsxioNative.XLSXIOREAD_SKIP_EMPTY_ROWS())
document.sheet\xlsxio\xlsxioread_sheet_next_row(sheet)
amount :int64_t 0
document.sheet\xlsxio\xlsxioread_sheet_next_cell_int(sheet @amount)
```

После проверки успеха amount получает 12. Прикладной смысл — количество, номер или часть даты — задаётся schema таблицы, а не самим integer type.

<a id="reading-figure-5"></a>

![Один integer, разные возможные meanings](images/spreadsheets-5.ru.svg)

Для этого примера schema задаёт количество предметов, а не месяц или identifier.

## Сохранённый результат может ждать пересчёта

Cached result — сохранённый итог предыдущего вычисления. XLSX может хранить рядом formula и такой value; изменение её inputs не делает старый результат новым. Reader вроде XLSXIO извлекает данные, но не становится полноценным движком пересчёта. Поэтому стороны согласуют, кто и когда пересчитывает workbook. После чтения строки учитывают ownership, ответственность за освобождение памяти: возвращённый текст используют до соответствующего free, а заимствованные addresses не сохраняют дольше строки. [Formula и cached value в Open XML](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/working-with-formulas#formulas-in-spreadsheetml).

<a id="reading-example-spreadsheets-text-cell"></a>

### Прочитать текст и вернуть его память

text_out указывает на writable variable text типа XLSXIOCHAR pointer. Показан путь успешного чтения: между read и free приложение использует полученную text.

```lmx
reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")
sheet :document.sheet\xlsxio\xlsxioreadersheet document.sheet\xlsxioread_sheet_open(reader "Measures" XlsxioNative.XLSXIOREAD_SKIP_EMPTY_ROWS())
document.sheet\xlsxio\xlsxioread_sheet_next_row(sheet)
text :@char 0
document.sheet\xlsxio\xlsxioread_sheet_next_cell_string(sheet @text)
document.sheet\xlsxio\xlsxioread_free(text)
```

String освобождается после использования. Освобождение не выполняют для неуспешного чтения, а borrowed pointers на characters не сохраняют дольше строки.

<a id="reading-figure-6"></a>

![Строка живёт между read и free](images/spreadsheets-6.ru.svg)

Работа со строкой происходит только после успеха и до освобождения.

<a id="reading-navigation-bottom"></a>

<details>
<summary>К разделам занимательного чтения (9)</summary>

**index.ru.md**

- [Текст, документы и форматы / Документы для человека](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-text-publishing)

**sql.ru.md**

- [Как SQL queries, indexes и transactions организуют базу данных](../read.html?doc=html/reading/sql.ru.md&lang=ru#reading-connection-spreadsheets)

**scientific-arrays.ru.md**

- [Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru#reading-connection-spreadsheets)

**arrays-lists.ru.md**

- [Как выбирать между array, linked list, queue и tree](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru#reading-connection-spreadsheets)

**xml.ru.md**

- [Как XML хранит document tree и выбирает нужные nodes](../read.html?doc=html/reading/xml.ru.md&lang=ru#reading-connection-spreadsheets)

**floating-point.ru.md**

- [Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru#reading-connection-spreadsheets)

**maps-hashes.ru.md**

- [Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru#reading-connection-spreadsheets)

**archives.ru.md**

- [Как archive объединяет файлы и возвращает их при extraction](../read.html?doc=html/reading/archives.ru.md&lang=ru#reading-connection-spreadsheets)

**big-integers.ru.md**

- [Как big integers и modular arithmetic расширяют возможности вычислений](../read.html?doc=html/reading/big-integers.ru.md&lang=ru#reading-connection-spreadsheets)

</details>

<details>
<summary>К разделам полной справки (134)</summary>

**knowledge\_extra:libxls — справка по методам**

- [codepage\_decode](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_f91225f3e3679465)
- [get\_string](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_4d6e3214891075f1)
- [transcode\_utf16\_to\_utf8](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_01b131cd2962fa7a)
- [unicode\_decode](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_be2c6a85a71d6ef9)
- [verbose](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_7c4fafdf5f185b00)
- [xls](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_98e5bc973eafaddd)
- [xls\_cell](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_1f58092a9bb2c740)
- [xls\_close\_WB](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_d67d553341954d94)
- [xls\_close\_WS](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_1821ddb66162cc4a)
- [xls\_close\_summaryInfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_bea9aa3ea4ae67f0)
- [xls\_getCSS](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_d84bf9d1ce5965e3)
- [xls\_getColor](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_ae34785fdcd44863)
- [xls\_getError](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_2cacd2a0f64e557d)
- [xls\_getVersion](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_30011475b41714eb)
- [xls\_getWorkSheet](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_ebc55cf8cb3dc39b)
- [xls\_getfcell](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_6cfd47a35de98340)
- [xls\_open](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_522df0bb30c79432)
- [xls\_open\_buffer](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_fd9de24b3fa4b246)
- [xls\_open\_file](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_c3173d4f986fb965)
- [xls\_parseWorkBook](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_cb8934b986ec8584)
- [xls\_parseWorkSheet](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_3dc46c6009dda7cf)
- [xls\_row](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_57b635c37b2d674b)
- [xls\_set\_formula\_hander](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_4a03f59f5356a653)
- [xls\_showBOF](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_8a0df3afbdacee4a)
- [xls\_showBookInfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_b918a3a435f86934)
- [xls\_showCell](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_c7c4829f272a522e)
- [xls\_showColinfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_51680f100faddefa)
- [xls\_showFont](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_350c63804c7d8663)
- [xls\_showFormat](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_61d28ee1b1af92fa)
- [xls\_showROW](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_b1c61a26b91b3cbd)
- [xls\_showXF](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_dedeebe76c3fb80a)
- [xls\_summaryInfo](../read.html?doc=docs/core_catalog/bindings/help/knowledge_extra_libxls.ru.md&lang=ru#method-capi_530214781561285b)

**xlsxio:xlsxio — справка по методам**

- [xlsxioread\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_11a525c6caed3e82)
- [xlsxioread\_free](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_2eb5cd088f181547)
- [xlsxioread\_get\_version](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_0e69d1224d59f5f8)
- [xlsxioread\_get\_version\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_1c4ef32bf739d583)
- [xlsxioread\_list\_sheets](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_e87ef7dcf5091c48)
- [xlsxioread\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_210bdec5f25235a8)
- [xlsxioread\_open\_filehandle](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_c8d6d5641837eaad)
- [xlsxioread\_open\_memory](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_107dec41e596c56e)
- [xlsxioread\_process](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_849fdb384d78db55)
- [xlsxioread\_sheet\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_d8589d412f9b74a6)
- [xlsxioread\_sheet\_flags](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_df3a4842457b8333)
- [xlsxioread\_sheet\_last\_column\_index](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_85ce5360743d7f46)
- [xlsxioread\_sheet\_last\_row\_index](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_cf1e0de7a69dedbd)
- [xlsxioread\_sheet\_next\_cell](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_c33f072b8320031d)
- [xlsxioread\_sheet\_next\_cell\_datetime](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_78083f17b8e27f2e)
- [xlsxioread\_sheet\_next\_cell\_float](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_f6720120dacee81d)
- [xlsxioread\_sheet\_next\_cell\_int](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_c91a313c73523c8a)
- [xlsxioread\_sheet\_next\_cell\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_47be77d0787c74b8)
- [xlsxioread\_sheet\_next\_row](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_93109e54cdf2bc27)
- [xlsxioread\_sheet\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_dba8273eb57c1e31)
- [xlsxioread\_sheetlist\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_9d6dda828b04ad51)
- [xlsxioread\_sheetlist\_next](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_a10b1e417d45444b)
- [xlsxioread\_sheetlist\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_18754a1dc848a110)
- [xlsxiowrite\_add\_cell\_datetime](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_a4b155b0a97fc12b)
- [xlsxiowrite\_add\_cell\_float](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_a01ed746aff697cb)
- [xlsxiowrite\_add\_cell\_int](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_941cc99e6c74759c)
- [xlsxiowrite\_add\_cell\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_b8cc93078719cbc4)
- [xlsxiowrite\_add\_column](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_ab90d0aeee5f2d07)
- [xlsxiowrite\_close](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_c7dab37e1f0e013c)
- [xlsxiowrite\_get\_version](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_7532dd7e7737976d)
- [xlsxiowrite\_get\_version\_string](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_17dde5691e77b755)
- [xlsxiowrite\_next\_row](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_08dda6b982f5c8e4)
- [xlsxiowrite\_open](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_1dadf87a7cf6a4cc)
- [xlsxiowrite\_set\_detection\_rows](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_9607109599d02be9)
- [xlsxiowrite\_set\_row\_height](../read.html?doc=docs/core_catalog/bindings/help/xlsxio_xlsxio.ru.md&lang=ru#method-capi_4157a6593ace0f67)

**Электронные таблицы**

- [xls\_cell](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_1f58092a9bb2c740)
- [xls\_getColor](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_ae34785fdcd44863)
- [xls\_getfcell](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_6cfd47a35de98340)
- [xls\_row](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_57b635c37b2d674b)
- [xls\_showCell](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_c7c4829f272a522e)
- [xls\_showColinfo](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_51680f100faddefa)
- [xls\_showROW](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_b1c61a26b91b3cbd)
- [xlsxioread\_sheet\_last\_column\_index](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_85ce5360743d7f46)
- [xlsxioread\_sheet\_last\_row\_index](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_cf1e0de7a69dedbd)
- [xlsxioread\_sheet\_next\_cell](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_c33f072b8320031d)
- [xlsxioread\_sheet\_next\_cell\_datetime](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_78083f17b8e27f2e)
- [xlsxioread\_sheet\_next\_cell\_float](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_f6720120dacee81d)
- [xlsxioread\_sheet\_next\_cell\_int](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_c91a313c73523c8a)
- [xlsxioread\_sheet\_next\_cell\_string](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_47be77d0787c74b8)
- [xlsxioread\_sheet\_next\_row](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_93109e54cdf2bc27)
- [xlsxiowrite\_add\_cell\_datetime](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_a4b155b0a97fc12b)
- [xlsxiowrite\_add\_cell\_float](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_a01ed746aff697cb)
- [xlsxiowrite\_add\_cell\_int](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_941cc99e6c74759c)
- [xlsxiowrite\_add\_cell\_string](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_b8cc93078719cbc4)
- [xlsxiowrite\_add\_column](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_ab90d0aeee5f2d07)
- [xlsxiowrite\_next\_row](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_08dda6b982f5c8e4)
- [xlsxiowrite\_set\_detection\_rows](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_9607109599d02be9)
- [xlsxiowrite\_set\_row\_height](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_4157a6593ace0f67)
- [xls\_getWorkSheet](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_ebc55cf8cb3dc39b)
- [xls\_parseWorkSheet](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_3dc46c6009dda7cf)
- [xlsxioread\_list\_sheets](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_e87ef7dcf5091c48)
- [xlsxioread\_sheet\_close](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_d8589d412f9b74a6)
- [xlsxioread\_sheet\_flags](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_df3a4842457b8333)
- [xlsxioread\_sheet\_open](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_dba8273eb57c1e31)
- [xlsxioread\_sheetlist\_close](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_9d6dda828b04ad51)
- [xlsxioread\_sheetlist\_next](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_a10b1e417d45444b)
- [xlsxioread\_sheetlist\_open](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_18754a1dc848a110)
- [codepage\_decode](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_f91225f3e3679465)
- [get\_string](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_4d6e3214891075f1)
- [transcode\_utf16\_to\_utf8](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_01b131cd2962fa7a)
- [unicode\_decode](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_be2c6a85a71d6ef9)
- [verbose](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_7c4fafdf5f185b00)
- [xls](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_98e5bc973eafaddd)
- [xls\_close\_WB](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_d67d553341954d94)
- [xls\_close\_WS](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_1821ddb66162cc4a)
- [xls\_close\_summaryInfo](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_bea9aa3ea4ae67f0)
- [xls\_getCSS](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_d84bf9d1ce5965e3)
- [xls\_getError](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_2cacd2a0f64e557d)
- [xls\_getVersion](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_30011475b41714eb)
- [xls\_open](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_522df0bb30c79432)
- [xls\_open\_buffer](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_fd9de24b3fa4b246)
- [xls\_open\_file](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_c3173d4f986fb965)
- [xls\_parseWorkBook](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_cb8934b986ec8584)
- [xls\_set\_formula\_hander](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_4a03f59f5356a653)
- [xls\_showBOF](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_8a0df3afbdacee4a)
- [xls\_showBookInfo](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_b918a3a435f86934)
- [xls\_showFont](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_350c63804c7d8663)
- [xls\_showFormat](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_61d28ee1b1af92fa)
- [xls\_showXF](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_dedeebe76c3fb80a)
- [xls\_summaryInfo](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_530214781561285b)
- [xlsxioread\_close](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_11a525c6caed3e82)
- [xlsxioread\_free](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_2eb5cd088f181547)
- [xlsxioread\_get\_version](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_0e69d1224d59f5f8)
- [xlsxioread\_get\_version\_string](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_1c4ef32bf739d583)
- [xlsxioread\_open](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_210bdec5f25235a8)
- [xlsxioread\_open\_filehandle](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_c8d6d5641837eaad)
- [xlsxioread\_open\_memory](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_107dec41e596c56e)
- [xlsxioread\_process](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_849fdb384d78db55)
- [xlsxiowrite\_close](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_c7dab37e1f0e013c)
- [xlsxiowrite\_get\_version](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_7532dd7e7737976d)
- [xlsxiowrite\_get\_version\_string](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_17dde5691e77b755)
- [xlsxiowrite\_open](../read.html?doc=html/operators/document-sheet.ru.md&lang=ru#reading-method-capi_1dadf87a7cf6a4cc)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Microsoft Excel — перевод [сетка ячеек, расположенных в пронумерованных строках…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=Microsoft%20Excel%20has%20the%20basic%20features%20of%20all%20spreadsheets).

<a id="reading-source-2"></a>

2. Microsoft Excel — перевод [Она позволяет разбивать данные на группы, чтобы увидеть…](https://en.wikipedia.org/wiki/Microsoft_Excel#:~:text=It%20allows%20sectioning%20of%20data%20to%20view%20its%20dependencies).

<a id="reading-source-3"></a>

3. XLSX I/O — Documentation — перевод [Library не требует установленного Microsoft Excel…](https://brechtsanders.github.io/xlsxio/#:~:text=This%20library%20does%20not%20require%20Microsoft%28R%29%20Excel%28TM%29%20to%20be%20installed.).

<a id="reading-source-4"></a>

4. Python — csv.reader — перевод [возвращается в виде…](https://docs.python.org/3/library/csv.html#:~:text=is%20returned%20as%20a%20list%20of%20strings).

<a id="reading-source-5"></a>

5. XlsxWriter — Working with cell notation — перевод [нумерация строк…](https://xlsxwriter.readthedocs.io/working_with_cell_notation.html#:~:text=zero%20based%20index%20for%20both%20row%20and%20column).

<details>
<summary>Связанные материалы (7)</summary>

- [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io)
- [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Репозиторий: xlsxio](https://github.com/brechtsanders/xlsxio)
- [Репозиторий: libxls](https://github.com/libxls/libxls)
- [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel)
- [Википедия: Office Open XML](https://ru.wikipedia.org/wiki/Office_Open_XML)

</details>


Wikipedia contributors: [Microsoft Excel — авторы и история изменений](https://en.wikipedia.org/wiki/Microsoft_Excel?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Brecht Sanders and XLSXIO contributors: [XLSX I/O — Documentation](https://brechtsanders.github.io/xlsxio/). [Условия источника](https://brechtsanders.github.io/xlsxio/).

Python Software Foundation: [Python — csv.reader](https://docs.python.org/3/library/csv.html). [Условия источника](https://docs.python.org/3/license.html).

John McNamara: [XlsxWriter — Working with cell notation](https://xlsxwriter.readthedocs.io/working_with_cell_notation.html). [Условия источника](https://xlsxwriter.readthedocs.io/license.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
