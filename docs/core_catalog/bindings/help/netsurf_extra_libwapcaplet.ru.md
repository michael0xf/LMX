# netsurf_extra:libwapcaplet — справка по методам

Закреплённая версия исходников: `0.4.3`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_6ed903f5d6d05d4f"></a>
## `lwc_intern_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | pointer на начало string для стажировки. |
| `slen` | `size_t` | Длина string в символах. (без учета терминаторов) |
| `ret` | `@@lwc_string` | pointer на pointer ::lwc_string для заполнения. |

**Тип результата LMX:** `lwc_error`.

```c
extern lwc_error lwc_intern_string ( const char * s , size_t slen , lwc_string * * ret )
```

Интернировать string.

Возьмите копию строковых данных, на которые ссылаются `s` и `slen`, и интернируйте их.  Полученный результат ::lwc_string можно использовать для простых и безрегистровых сравнений с помощью ::lwc_string_isequal и ::lwc_string_caseless_isequal соответственно.

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

примечание: результат не ссылается на memory, на которую указывает `s`.
Примечание. Если string уже присутствовала, ее reference count увеличивается, а не выделяется дополнительная memory.

примечание: возвращаемая string в настоящее время завершается NULL, но это не обязательно будет иметь место в будущем.  Постарайтесь не полагаться на это.

**Форма вызова [`lwc_intern_string`](../text.lm2#L3945):**

```lm2
text\libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libwapcaplet.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-143)

Источник: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_intern_string](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)


<a id="method-capi_6572edc5705ca087"></a>
## `lwc_intern_substring`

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

Интернировать подстроку.

Интернировать подпоследовательность предоставленного ::lwc_string.

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_intern_substring`](../text.lm2#L4019):**

```lm2
text\libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libwapcaplet.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-152)

Источник: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_intern_substring](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)


<a id="method-capi_e1a5f51567a009c5"></a>
## `lwc_iterate_strings`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `lwc_iteration_callback_fn` | callback, которому передается string. |
| `pw` | `@` | Личное слово для callback. |

```c
extern void lwc_iterate_strings ( lwc_iteration_callback_fn cb , void * pw )
```

Переберите context и верните каждую string в нем.

Если в context не найдено ни одной string, то это имеет побочный эффект удаления глобального context, что уменьшит вероятность ложных срабатываний при проверке утечек.

* Итерация ***

**Нативный результат:** `void`.

**Форма вызова [`lwc_iterate_strings`](../text.lm2#L3957):**

```lm2
text\libwapcaplet\lwc_iterate_strings(input_cb input_pw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libwapcaplet.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-270)

Источник: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323) · [libwapcaplet.h:333](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_iterate_strings](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)


<a id="method-capi_7995c4ac604c4f7b"></a>
## `lwc_string_caseless_hash_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, для которой нужно получить безрегистровое хеш-значение. |
| `hash` | `@lwc_hash` | pointer на значение хеш-функции, которое будет заполнено результатом. |

**Тип результата LMX:** `lwc_error`.

```c
static inline lwc_error lwc_string_caseless_hash_value ( lwc_string * str , lwc_hash * hash )
```

Получите хэш-значение для безрегистрового содержимого string.

**Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_string_caseless_hash_value`](../text.lm2#L3971):**

```lm2
text\libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libwapcaplet.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308)

Источник: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_caseless_hash_value](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)


<a id="method-capi_f546403665630b2b"></a>
## `lwc_string_caseless_isequal`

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

Проверьте, равны ли две интернированные string без учета регистра.

**Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_string_caseless_isequal`](../text.lm2#L3987):**

```lm2
text\libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libwapcaplet.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243)

Источник: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_caseless_isequal](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)


<a id="method-capi_5c3711198e4ab1eb"></a>
## `lwc_string_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, ссылку на которую нужно отменить. |

```c
extern void lwc_string_destroy ( lwc_string * str )
```

Уничтожьте необработанный lwc_string.

Это уничтожает lwc_string, reference count которого указывает, что это должно быть так.

**Нативный результат:** `void`.

**Форма вызова [`lwc_string_destroy`](../text.lm2#L4040):**

```lm2
text\libwapcaplet\lwc_string_destroy(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libwapcaplet.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-187)

Источник: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_destroy](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)


<a id="method-capi_2f48884dda930af0"></a>
## `lwc_string_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, на которую нужно создать еще одну ссылку. |

**Тип результата LMX:** `@lwc_string`.

```c
static inline lwc_string * lwc_string_ref ( lwc_string * str )
```

Увеличьте reference count на lwc_string.

Это увеличивает количество ссылок на данную string. Вы должны использовать это при копировании pointer string в постоянную structure данных.

**Результат:** Строковый pointer, который будет использоваться в новой structure данных.

Примечание. Используйте это, если копируете string и хотите, чтобы обе стороны сохранили право собственности.

**Пример из документации:**

```c
  myobject->str = lwc_string_ref(myparent->str);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`lwc_string_ref`](../text.lm2#L4031):**

```lm2
text\libwapcaplet\lwc_string_ref(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [libwapcaplet.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140)

Источник: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_ref](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)


<a id="method-capi_f0ca87d2c53bdd5c"></a>
## `lwc_string_tolower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@lwc_string` | string, из которой создается строчная string. |
| `ret` | `@@lwc_string` | pointer на pointer ::lwc_string для заполнения. |

**Тип результата LMX:** `lwc_error`.

```c
extern lwc_error lwc_string_tolower ( lwc_string * str , lwc_string * * ret )
```

Получите строчную букву lwc_string от заданного lwc_string.

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова [`lwc_string_tolower`](../text.lm2#L4001):**

```lm2
text\libwapcaplet\lwc_string_tolower(input_str input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [libwapcaplet.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-168)

Источник: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Пул строк](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D0%BB_%D1%81%D1%82%D1%80%D0%BE%D0%BA) · [Репозиторий: libwapcaplet: lwc_string_tolower](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)
