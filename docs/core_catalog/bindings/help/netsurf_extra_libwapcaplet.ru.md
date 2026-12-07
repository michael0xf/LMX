# netsurf_extra:libwapcaplet — справка по методам

Закреплённая версия исходников: `0.4.3`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_6ed903f5d6d05d4f"></a>
## `lwc_intern_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | pointer на начало string для стажировки. |
| `slen` | `size_t` | Длина string в символах. (без учета терминаторов) |
| `ret` | `lwc_string * *` | pointer на pointer ::lwc_string для заполнения. |

```c
extern lwc_error lwc_intern_string ( const char * s , size_t slen , lwc_string * * ret )
```

Интернировать string.

Возьмите копию строковых данных, на которые ссылаются `s` и `slen`, и интернируйте их.  Полученный результат ::lwc_string можно использовать для простых и безрегистровых сравнений с помощью ::lwc_string_isequal и ::lwc_string_caseless_isequal соответственно.

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

примечание: результат не ссылается на memory, на которую указывает `s`.
Примечание. Если string уже присутствовала, ее reference count увеличивается, а не выделяется дополнительная memory.

примечание: возвращаемая string в настоящее время завершается NULL, но это не обязательно будет иметь место в будущем.  Постарайтесь не полагаться на это.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_intern_string(s := input_s; slen := input_slen; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:67](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L67) · [libwapcaplet.h:90](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L90)


<a id="method-capi_6572edc5705ca087"></a>
## `lwc_intern_substring`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `lwc_string *` | string, из которой извлекается подстрока. |
| `ssoffset` | `size_t` | offset подстроки в `str.` |
| `sslen` | `size_t` | Длина подстроки. |
| `ret` | `lwc_string * *` | pointer на pointer на ::lwc_string для заполнения. |

```c
extern lwc_error lwc_intern_substring ( lwc_string * str , size_t ssoffset , size_t sslen , lwc_string * * ret )
```

Интернировать подстроку.

Интернировать подпоследовательность предоставленного ::lwc_string.

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_intern_substring(str := input_str; ssoffset := input_ssoffset; sslen := input_sslen; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:93](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L93) · [libwapcaplet.h:105](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L105)


<a id="method-capi_e1a5f51567a009c5"></a>
## `lwc_iterate_strings`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cb` | `lwc_iteration_callback_fn` | callback, которому передается string. |
| `pw` | `void *` | Личное слово для callback. |

```c
extern void lwc_iterate_strings ( lwc_iteration_callback_fn cb , void * pw )
```

Переберите context и верните каждую string в нем.

Если в context не найдено ни одной string, то это имеет побочный эффект удаления глобального context, что уменьшит вероятность ложных срабатываний при проверке утечек.

* Итерация ***

**Native result:** `void`.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_iterate_strings(cb := input_cb; pw := input_pw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.c:267](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/src/libwapcaplet.c#L267) · [libwapcaplet.h:323](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L323) · [libwapcaplet.h:333](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L333)


<a id="method-capi_7995c4ac604c4f7b"></a>
## `lwc_string_caseless_hash_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `lwc_string *` | string, для которой нужно получить безрегистровое хеш-значение. |
| `hash` | `lwc_hash *` | pointer на значение хеш-функции, которое будет заполнено результатом. |

```c
static inline lwc_error lwc_string_caseless_hash_value ( lwc_string * str , lwc_hash * hash )
```

Получите хэш-значение для безрегистрового содержимого string.

**Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_string_caseless_hash_value(str := input_str; hash := input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:300](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L300) · [libwapcaplet.h:308](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L308)


<a id="method-capi_f546403665630b2b"></a>
## `lwc_string_caseless_isequal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str1` | `lwc_string *` | Первая string в сравнении. |
| `str2` | `lwc_string *` | Вторая string в сравнении. |
| `ret` | `bool *` | pointer на boolean значение, которое будет заполнено результатом. |

```c
static inline lwc_error lwc_string_caseless_isequal ( lwc_string * str1 , lwc_string * str2 , bool * ret )
```

Проверьте, равны ли две интернированные string без учета регистра.

**Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_string_caseless_isequal(str1 := input_str1; str2 := input_str2; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:233](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L233) · [libwapcaplet.h:243](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L243)


<a id="method-capi_5c3711198e4ab1eb"></a>
## `lwc_string_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `lwc_string *` | string, ссылку на которую нужно отменить. |

```c
extern void lwc_string_destroy ( lwc_string * str )
```

Уничтожьте необработанный lwc_string.

Это уничтожает lwc_string, reference count которого указывает, что это должно быть так.

**Native result:** `void`.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_string_destroy(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:170](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L170) · [libwapcaplet.h:177](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L177)


<a id="method-capi_2f48884dda930af0"></a>
## `lwc_string_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `lwc_string *` | string, на которую нужно создать еще одну ссылку. |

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

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_string_ref(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:119](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L119) · [libwapcaplet.h:140](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L140)


<a id="method-capi_f0ca87d2c53bdd5c"></a>
## `lwc_string_tolower`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `lwc_string *` | string, из которой создается строчная string. |
| `ret` | `lwc_string * *` | pointer на pointer ::lwc_string для заполнения. |

```c
extern lwc_error lwc_string_tolower ( lwc_string * str , lwc_string * * ret )
```

Получите строчную букву lwc_string от заданного lwc_string.

**Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

**Форма вызова:**

```lm2
text\libwapcaplet\lwc_string_tolower(str := input_str; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libwapcaplet.h:109](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L109) · [libwapcaplet.h:117](https://github.com/netsurf-browser/libwapcaplet/blob/74e49210e9c56381c1e60aea309dc80074a54ede/include/libwapcaplet/libwapcaplet.h#L117)
