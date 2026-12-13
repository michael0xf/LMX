# netsurf_extra:libwapcaplet — справка по методам

Закреплённая версия исходников: `0.4.3`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lwc_intern_string`

Передадим три байта `LMX` и место под пустой указатель. Библиотека сохранит общее представление строки, чтобы одинаковые имена могли использовать его повторно.

```lm2
SharedName:
    const: @char: letters
    @@text\libwapcaplet\lwc_string: result
    return: text\libwapcaplet\lwc_error
    run:
        size_t: length := 3
        return: text\libwapcaplet\lwc_intern_string(letters length result)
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

**Форма вызова [`lwc_intern_string`](../text.lm2#L3900):**

```lm2
text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возьмите копию строковых данных, на которые ссылаются `s` и `slen`, и интернируйте их.  Полученный результат ::lwc_string можно использовать для простых и безрегистровых сравнений с помощью ::lwc_string_isequal и ::lwc_string_caseless_isequal соответственно.

примечание: результат не ссылается на memory, на которую указывает `s`.
Примечание. Если string уже присутствовала, ее reference count увеличивается, а не выделяется дополнительная memory.

примечание: возвращаемая string в настоящее время завершается NULL, но это не обязательно будет иметь место в будущем.  Постарайтесь не полагаться на это.

</details>

**Реализация C:** [libwapcaplet.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-143)

Источник: [libwapcaplet.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-67) · [Адаптер LMX: text.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3889) · [libwapcaplet.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3889)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:90 (libwapcaplet: lwc_intern_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3889)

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
        @text\libwapcaplet\lwc_string: first
        @text\libwapcaplet\lwc_string: again
        @text\libwapcaplet\lwc_string: upper
        native_bool: equal := false
        Standard\assert(text\lwc_intern_string("color", 5, @first) = WapcapletNative\lwc_error_ok())
        Standard\assert(text\lwc_intern_string("color", 5, @again) = WapcapletNative\lwc_error_ok())
        Standard\assert(text\lwc_intern_string("COLOR", 5, @upper) = WapcapletNative\lwc_error_ok())
        Standard\assert(first = again)
        Standard\assert(text\lwc_string_caseless_isequal(first, upper, @equal) = WapcapletNative\lwc_error_ok() && equal)
        WapcapletNative\unref(first)
        WapcapletNative\unref(again)
        WapcapletNative\unref(upper)
        Standard\puts("shared name: color; case-insensitive match")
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

**Форма вызова [`lwc_intern_substring`](../text.lm2#L3974):**

```lm2
text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Интернировать подпоследовательность предоставленного ::lwc_string.

</details>

**Реализация C:** [libwapcaplet.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-152)

Источник: [libwapcaplet.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-93) · [Адаптер LMX: text.lm2:3961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3961) · [libwapcaplet.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-105) · [Адаптер LMX: text.lm2:3961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3961)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:105 (libwapcaplet: lwc_intern_substring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-105) · [Адаптер LMX: text.lm2:3961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3961)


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

**Форма вызова [`lwc_iterate_strings`](../text.lm2#L3912):**

```lm2
text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если в context не найдено ни одной string, то это имеет побочный эффект удаления глобального context, что уменьшит вероятность ложных срабатываний при проверке утечек.

* Итерация ***

</details>

**Реализация C:** [libwapcaplet.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-270)

Источник: [libwapcaplet.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-267) · [libwapcaplet.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-323) · [Адаптер LMX: text.lm2:3905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3905) · [libwapcaplet.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-333) · [Адаптер LMX: text.lm2:3905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3905)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:333 (libwapcaplet: lwc_iterate_strings)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-333) · [Адаптер LMX: text.lm2:3905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3905)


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

**Форма вызова [`lwc_string_caseless_hash_value`](../text.lm2#L3926):**

```lm2
text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
```

**Реализация в заголовке:** [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [Адаптер LMX: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3917)

Источник: [libwapcaplet.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-300) · [Адаптер LMX: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3917) · [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [Адаптер LMX: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:308 (libwapcaplet: lwc_string_caseless_hash_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [Адаптер LMX: text.lm2:3917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3917)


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

**Форма вызова [`lwc_string_caseless_isequal`](../text.lm2#L3942):**

```lm2
text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
```

**Реализация в заголовке:** [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [Адаптер LMX: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3931)

Источник: [libwapcaplet.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-233) · [Адаптер LMX: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3931) · [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [Адаптер LMX: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3931)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:243 (libwapcaplet: lwc_string_caseless_isequal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [Адаптер LMX: text.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3931)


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

**Форма вызова [`lwc_string_destroy`](../text.lm2#L3995):**

```lm2
text\libwapcaplet\lwc_string_destroy(input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это уничтожает lwc_string, reference count которого указывает, что это должно быть так.

</details>

**Реализация C:** [libwapcaplet.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-187)

Источник: [libwapcaplet.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-170) · [Адаптер LMX: text.lm2:3990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3990) · [libwapcaplet.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-177) · [Адаптер LMX: text.lm2:3990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3990)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:177 (libwapcaplet: lwc_string_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-177) · [Адаптер LMX: text.lm2:3990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3990)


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

**Форма вызова [`lwc_string_ref`](../text.lm2#L3986):**

```lm2
text\libwapcaplet\lwc_string_ref(input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это увеличивает количество ссылок на данную string. Вы должны использовать это при копировании pointer string в постоянную structure данных.

Примечание. Используйте это, если копируете string и хотите, чтобы обе стороны сохранили право собственности.

</details>

**Реализация в заголовке:** [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [Адаптер LMX: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3979)

Источник: [libwapcaplet.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-119) · [Адаптер LMX: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3979) · [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [Адаптер LMX: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3979)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:140 (libwapcaplet: lwc_string_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [Адаптер LMX: text.lm2:3979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3979)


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

**Форма вызова [`lwc_string_tolower`](../text.lm2#L3956):**

```lm2
text\libwapcaplet\lwc_string_tolower(input_str input_ret)
```

**Реализация C:** [libwapcaplet.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-168)

Источник: [libwapcaplet.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-109) · [Адаптер LMX: text.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3947) · [libwapcaplet.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-117) · [Адаптер LMX: text.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3947)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Исходник C: libwapcaplet.h:117 (libwapcaplet: lwc_string_tolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-117) · [Адаптер LMX: text.lm2:3947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3947)
