# Шаг 2 пункта 29.12: объявление Array создаёт экземпляр

Opus, 2 декабря 2026. Пункт плана — `next_core_tasks_v3.md#revision-20261202`, шаг 2. Кода нет. Исполнитель — Sonnet.
Места в коде — его опись `dev/pointer_forms/sonnet/p2912/STEP2-SITES.md` (`8b9194738`, строки по сцене `r1a`).

## Норма

`ARRAY_STORAGE.en.md#array-declaration`: «Every Array declaration, including one without an initializer, immediately
creates the instance's primary `Lmx(parent/length/storage)` in the record's `value`. Its `type` points to the shared
canonical Array TYPE description. Missing initialization does not produce `uninit:Array`; creation of the descriptor
does not promise zero-filled primitive elements». `LMX_semantics.en.md#pointer-assignment`: «There is no
`uninit:Array`: generic `uninit:T` statements in this specification apply only to types admitting an absent value,
including typed pointers». Фиксированный и динамический Array — `ARRAY_STORAGE.en.md#fixed-and-dynamic`, карта ревизии
`REVISION_2026-12-02_ARRAYS.md` §2.

## Правило реализации

1. **Где.** Каждое место, которое сегодня строит отсутствие Array (`lmx_types_uninit_composed` над описанием Array),
   строит экземпляр одним конструктором — описанным конструктором шага ARRAY-ELEMENT-ROW
   (`lmx_array_new_described`, элемент и оси из TypeRef): построитель (`lm_graph_build_absence`, объявление без
   инициализатора и формал DATA в `lm_graph_build_typed_composition`), публикация (`lmx_graph_publish_typed`), место
   времени исполнения (`lmx_graph_array_place`, вычисляемые счётчики) и выпущенный эмиттером код
   (`l2_graph_tool.lm2:114-115`: вызов `lmx_types_uninit_composed` и его `if:` уходят, код зовёт тот же конструктор).
   Отдельной ветви на строку элемента нет: `int`, `char`, `double`, указатель, модель — одно описание элемента.
2. **Фиксированный или динамический.** Решает полное требование TYPE в момент его потребления: длина оси задана, если
   она известна, когда исполнение достигает объявления (литерал или вычисленное значение — `[n]int` с вычисленным `n`,
   `[](sizes)T` с массивом длин). Все длины заданы (и нулевые) — фиксированный: storage всего произведения выделяется
   сразу, записи резерва нет, длина не меняется. Хотя бы одна длина не задана (`[]int`, `[][3]int`, `[](2)int` — число
   осей без длин) — динамический: длина 0.
3. **Резерв динамического** (политика реализации, наблюдаема только через `sys\capacity`; норма коэффициента не
   задаёт): произведение заданных длин — одна единица каждой незаданной оси (`[][3]int` — резерв 3 элемента); без
   заданных длин (`[]int`) — резерв 0. Контроли проверяют только, что резерв кратен произведению заданных длин и не
   меньше длины.
4. **Чтение ненаписанного элемента фиксированного Array.** Как у элементов, открытых `sys\resize` («resizing does not
   acquire an invented promise that newly exposed elements have numeric value zero», `TYPE_DECLARATION_FORMS.md`):
   чтение возвращает байты storage; выделитель их обнуляет (гигиена памяти), но язык нуль не обещает. Учёта
   "написан/не написан" по элементам этот шаг не вводит. Контроли ненаписанные элементы не читают.
5. **`nil` у Array.** `T: name nil` с TYPE Array — отказ построения 2 (`graph: FILE:LINE:COL: an Array has no absent
   value`): у Array нет отсутствия, `nil: T` для него не определён. Пустой Array пишется `[]` или объявлением без
   значения.
6. **Читатели.** Ветви, проверяющие отсутствие Array (`LMX_TYPE_UNINIT_COMPOSED` над описанием Array): `is_nil`,
   `dump_formal`, `dump_at`, оба ответа 5 в `eval_value`, ветвь "TypeRef alone" в `lmx_graph_own_kind`, ветвь в
   `lmx_types_record_reference`, — для Array уходят; экземпляр читается как любой Array. `length` без записей — 0
   (динамический) или произведение (фиксированный); `required: a` выполнено. Сборщик мусора трассирует экземпляр как
   любой Array.
7. **Что не меняется.** Отсутствие указателя (`@[]int: p` — `uninit:@[]int`, цели нет), отсутствие листа строки,
   нулевой указатель, отсутствие требования модели без значения (см. ниже).

## Не решено нормой: требование модели без значения

`uninit_composed` сегодня представляет и `Model: x` — место с требованием модели без значения. Норма 2 декабря
говорит об Array; является ли тип модели типом "с отсутствием" (как указатель), не сказано. Вопрос автору —
`LMX_blog/q/current/model-requirement-without-value-20261202.md`. До ответа этот шаг модели не трогает: ветвь
отсутствия сохраняется только для описаний модели, условие — вид описания, а не написание.

Снято 2 декабря (вечер): ответ в книге, `#colon-declares` — в данных `Model: x` объявляет Structure `Model`
с содержимым `x`, а не переменную типа модели; голова TYPE с моделью — только префиксная (`@Model:`, `[]Model:`).
Вопрос — `LMX_blog/q/model-requirement-without-value-found-in-norm-20261202.md`.

## Контроли и самопроверки

До сборки (Sonnet, `dev/pointer_forms/sonnet/controls`), ожидания по правилу выше:
- `[]int: a` — экземпляр, `length` 0, `sys\capacity` 0, `required: a` выполнено, `typeof(a)` — TypeRef `[]int`;
- `[3]int: a` — фиксированный, `length` 3, запись `a[1] := 5` и чтение `a[1]` дают 5 (ненаписанное не читать);
- `[0]int: a` — фиксированный пустой; `[][3]int: a` — динамический, резерв кратен 3;
- `[n]int: a` с вычисленным `n` — фиксированный длины `n`; `[](2)int: a` — динамический;
- `@[]int: p` — отсутствие указателя, экземпляра цели нет;
- `[]int: a nil` — отказ построения 2;
- контроли с головой Array из списка `_absent` (T03, T04, C03, C05–C11, C13, D08, Z01) переписываются под экземпляр с
  этим правилом, строки с головой указателя (C04, C12, C14, Q02) остаются.
Строки набора, где печать или ответ меняется (Array без значения печатался отсутствием, чтение отвечало 5), Sonnet
находит поиском по набору до сборки и записывает с правилом; ожидания по правилу записывает Opus.

## Дополнения до сборки (Opus, 2 декабря)

- **Array без типа элемента** (`[]: a`, `[](3): a`): норма — `TYPE_DECLARATION_FORMS.md:193`, `ARRAY_STORAGE.en.md:69-73`
  («the generic void form does not invent an element layout, machine size or zero values. A void Array requirement is
  not `[]@`»). Описание элемента — void (TYPE `[]` как написан), не универсальный указатель; экземпляр динамический
  пустой: длина 0, storage нет, резерв 0. Фиксированный void Array ненулевой длины (`[3]: a`) без выдуманной раскладки
  не строится: отказ построения 2 (`an Array of void has no element layout`); `[0]: a` — фиксированный пустой.
- **Строки набора** (опись Sonnet `dev/pointer_forms/sonnet/p2912/STEP2-SET-ROWS.md`): у эталонов
  `address_array_type_refs`, `array_axis_sizes`, `array_axis_expression`, `formal_declarations`, `receiving_names`
  ответы не меняются; меняется печать объявлений Array без значения — вместо записи отсутствия (`$array-place:` и
  объявления отсутствия) печатается экземпляр. Исход по правилу этого шага; эталоны выводятся заново при публикации.
  `pointer_type_expression` (указатель с вычисленной глубиной) этим шагом не меняется.
- Контроль Q01 (`[]@Lib\T`, Array указателей) входит в шаг: Array указателей — Array.

## Приёмка (Opus, 2 декабря)

Шаг принят на сборке `a3c` (из `08fc996b7`; первая сборка шага `a2a` из `655981a5e`, исправления `f19b272f9` —
void-элемент и основа вычисляемого TYPE в `lmx_graph_array_place`, давний дефект, который шаг сделал видимым;
`5e43d898e` —
выпущенный код для void-формала зовёт `lmx_array_new_declared`):
- контроли: строки экземпляра (`T03`, `T04`, `C03`, `C05`–`C11`, `C13`, `D08`, `Z01`), `A1` (без `sys\capacity`), `A2`
  (длина), `A3`, `A5`, `A6`, `A8`–`A11` проходят; `V3_same_type` — отказ по правилу void (как `A9`), равенство TYPE
  проверяет `V3p_same_type` через указатель; ни один контроль, проходивший на `r1a`, не падает;
- самопроверки: 19 программ, 0 отказов;
- набор: 378 проходят, 471 совпадают; против `r1a` меняется только `formal_declarations` — во всех трёх режимах ответ
  `ok`, печать формала показывает экземпляр (`[]…: rectangle []`), исход по правилу этого шага.
Открыто: `sys\capacity` в интерпретаторе (`A1_capacity_zero`, `A4`), запись элемента `int` по индексу (`A2`, `V8g/h`),
единый конструктор во всём выпущенном коде для Array без значения (сейчас три пути; правка Sonnet после этой сборки).

