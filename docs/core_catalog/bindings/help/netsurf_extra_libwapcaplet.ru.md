# netsurf_extra:libwapcaplet — справка по методам

Закреплённая версия исходников: `0.4.3`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lwc_intern_string`

Передадим три байта `LMX` и место под пустой указатель. Библиотека сохранит общее представление строки, чтобы одинаковые имена могли использовать его повторно.

```lm2
SharedName:
    const: letters :@char
    result :@@text.libwapcaplet\lwc_string
    return: text.libwapcaplet\lwc_error
    run:
        length :size_t 3
        return: text.libwapcaplet\lwc_intern_string(letters length result)
```

Код 0 означает, что в `result` записана ссылка на строку. Верните её вызовом `lwc_string_unref`, когда имя больше не нужно.

[`lwc_intern_string`](#method-capi_6ed903f5d6d05d4f)

## Практические примеры

- [Сопоставить интернированные имена](#scenario-more_data_wapcaplet_intern)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_6ed903f5d6d05d4f"></a>
## `lwc_intern_string`

Интернировать string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | pointer на начало string для стажировки. |
| `slen` | `size_t` | Длина string в символах. (без учета терминаторов) |
| `ret` | `@@lwc_string` | pointer на pointer ::lwc_string для заполнения. |

**Тип результата LMX:** `lwc_error`.

```c
extern lwc_error lwc_intern_string ( const char * s , size_t slen , lwc_string * * ret )
```

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_intern_string`](../text.lm2#L3716):**

```lm2
text.libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возьмите копию строковых данных, на которые ссылаются `s` и `slen`, и интернируйте их.  Полученный результат ::lwc_string можно использовать для простых и безрегистровых сравнений с помощью ::lwc_string_isequal и ::lwc_string_caseless_isequal соответственно.

примечание: результат не ссылается на memory, на которую указывает `s`.
Примечание. Если string уже присутствовала, ее reference count увеличивается, а не выделяется дополнительная memory.

примечание: возвращаемая string в настоящее время завершается NULL, но это не обязательно будет иметь место в будущем.  Постарайтесь не полагаться на это.

</details>

**Реализация C:** [libwapcaplet.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-143)

Источник: [libwapcaplet.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-67) · [LMX adapter: text.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3705) · [libwapcaplet.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-90) · [LMX adapter: text.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3705)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="scenario-more_data_wapcaplet_intern"></a>
**Сопоставить интернированные имена**

Интернирование хранит одинаковые строки в общей записи. Получим два имени color и одно COLOR, затем сравним имена без учёта регистра.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libwapcaplet.lm2"

WapcapletIntern:
    return: int
    run:
        @text.libwapcaplet\lwc_string: first again upper
        equal :native_bool false
        standard.assert(text.lwc_intern_string("color", 5, @first) = netsurf_extra_libwapcaplet.lwc_error_ok())
        standard.assert(text.lwc_intern_string("color", 5, @again) = netsurf_extra_libwapcaplet.lwc_error_ok())
        standard.assert(text.lwc_intern_string("COLOR", 5, @upper) = netsurf_extra_libwapcaplet.lwc_error_ok())
        standard.assert(first = again)
        standard.assert(text.lwc_string_caseless_isequal(first, upper, @equal) = netsurf_extra_libwapcaplet.lwc_error_ok() && equal)
        netsurf_extra_libwapcaplet.unref(first)
        netsurf_extra_libwapcaplet.unref(again)
        netsurf_extra_libwapcaplet.unref(upper)
        standard.puts("shared name: color; case-insensitive match")
        return: 0
```

Одинаковые имена имеют один адрес, а сравнение с COLOR возвращает истину. Каждую полученную ссылку освобождаем; общая запись удаляется при последней ссылке.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_6572edc5705ca087"></a>
## `lwc_intern_substring`

Интернировать подстроку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, из которой извлекается подстрока. |
| `ssoffset` | `size_t` | offset подстроки в `str.` |
| `sslen` | `size_t` | Длина подстроки. |
| `ret` | `@@lwc_string` | pointer на pointer на ::lwc_string для заполнения. |

**Тип результата LMX:** `lwc_error`.

```c
extern lwc_error lwc_intern_substring ( lwc_string * str , size_t ssoffset , size_t sslen , lwc_string * * ret )
```

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_intern_substring`](../text.lm2#L3788):**

```lm2
text.libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Интернировать подпоследовательность предоставленного ::lwc_string.

</details>

**Реализация C:** [libwapcaplet.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-152)

Источник: [libwapcaplet.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-93) · [LMX adapter: text.lm2:3776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3776) · [libwapcaplet.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-105) · [LMX adapter: text.lm2:3776](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3776)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_e1a5f51567a009c5"></a>
## `lwc_iterate_strings`

Переберите context и верните каждую string в нем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `lwc_iteration_callback_fn` | callback, которому передается string. |
| `pw` | `@` | Личное слово для callback. |

```c
extern void lwc_iterate_strings ( lwc_iteration_callback_fn cb , void * pw )
```

**Нативный результат:** `void`.

**Форма вызова [`lwc_iterate_strings`](../text.lm2#L3728):**

```lm2
text.libwapcaplet\lwc_iterate_strings(input_cb input_pw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если в context не найдено ни одной string, то это имеет побочный эффект удаления глобального context, что уменьшит вероятность ложных срабатываний при проверке утечек.

* Итерация ***

</details>

**Реализация C:** [libwapcaplet.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-270)

Источник: [libwapcaplet.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-267) · [libwapcaplet.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-323) · [LMX adapter: text.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3721) · [libwapcaplet.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-333) · [LMX adapter: text.lm2:3721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3721)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_7995c4ac604c4f7b"></a>
## `lwc_string_caseless_hash_value`

Получите хэш-значение для безрегистрового содержимого string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, для которой нужно получить безрегистровое хеш-значение. |
| `hash` | `@lwc_hash` | pointer на значение хеш-функции, которое будет заполнено результатом. |

**Тип результата LMX:** `lwc_error`.

```c
static inline lwc_error lwc_string_caseless_hash_value ( lwc_string * str , lwc_hash * hash )
```

**Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_string_caseless_hash_value`](../text.lm2#L3742):**

```lm2
text.libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
```

**Реализация в заголовке:** [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [LMX adapter: text.lm2:3733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3733)

Источник: [libwapcaplet.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-300) · [LMX adapter: text.lm2:3733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3733) · [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [LMX adapter: text.lm2:3733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3733)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_f546403665630b2b"></a>
## `lwc_string_caseless_isequal`

Проверьте, равны ли две интернированные string без учета регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `@lwc_string` | Первая string в сравнении. |
| `str2` | `@lwc_string` | Вторая string в сравнении. |
| `ret` | `@native_bool` | pointer на boolean значение, которое будет заполнено результатом. |

**Тип результата LMX:** `lwc_error`.

```c
static inline lwc_error lwc_string_caseless_isequal ( lwc_string * str1 , lwc_string * str2 , bool * ret )
```

**Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_string_caseless_isequal`](../text.lm2#L3757):**

```lm2
text.libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
```

**Реализация в заголовке:** [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [LMX adapter: text.lm2:3747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3747)

Источник: [libwapcaplet.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-233) · [LMX adapter: text.lm2:3747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3747) · [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [LMX adapter: text.lm2:3747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3747)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_5c3711198e4ab1eb"></a>
## `lwc_string_destroy`

Уничтожьте необработанный lwc_string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, ссылку на которую нужно отменить. |

```c
extern void lwc_string_destroy ( lwc_string * str )
```

**Нативный результат:** `void`.

**Форма вызова [`lwc_string_destroy`](../text.lm2#L3809):**

```lm2
text.libwapcaplet\lwc_string_destroy(input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это уничтожает lwc_string, reference count которого указывает, что это должно быть так.

</details>

**Реализация C:** [libwapcaplet.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-187)

Источник: [libwapcaplet.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-170) · [LMX adapter: text.lm2:3804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3804) · [libwapcaplet.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-177) · [LMX adapter: text.lm2:3804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3804)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_2f48884dda930af0"></a>
## `lwc_string_ref`

Увеличьте reference count на lwc_string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, на которую нужно создать еще одну ссылку. |

**Тип результата LMX:** `@lwc_string`.

```c
static inline lwc_string * lwc_string_ref ( lwc_string * str )
```

**Результат:** Строковый pointer, который будет использоваться в новой structure данных.

**Пример из документации:**

```c
  myobject->str = lwc_string_ref(myparent->str);
```

**Форма вызова [`lwc_string_ref`](../text.lm2#L3800):**

```lm2
text.libwapcaplet\lwc_string_ref(input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это увеличивает количество ссылок на данную string. Вы должны использовать это при копировании pointer string в постоянную structure данных.

Примечание. Используйте это, если копируете string и хотите, чтобы обе стороны сохранили право собственности.

</details>

**Реализация в заголовке:** [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [LMX adapter: text.lm2:3793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3793)

Источник: [libwapcaplet.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-119) · [LMX adapter: text.lm2:3793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3793) · [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [LMX adapter: text.lm2:3793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3793)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_f0ca87d2c53bdd5c"></a>
## `lwc_string_tolower`

Получите строчную букву lwc_string от заданного lwc_string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, из которой создается строчная string. |
| `ret` | `@@lwc_string` | pointer на pointer ::lwc_string для заполнения. |

**Тип результата LMX:** `lwc_error`.

```c
extern lwc_error lwc_string_tolower ( lwc_string * str , lwc_string * * ret )
```

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_string_tolower`](../text.lm2#L3771):**

```lm2
text.libwapcaplet\lwc_string_tolower(input_str input_ret)
```

**Реализация C:** [libwapcaplet.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-168)

Источник: [libwapcaplet.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-109) · [LMX adapter: text.lm2:3762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3762) · [libwapcaplet.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-117) · [LMX adapter: text.lm2:3762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3762)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)
