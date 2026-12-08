# extras:quirc — справка по методам

Закреплённая версия исходников: `v1.2`. Лицензия: ISC.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_03f6ef7bc55621cb"></a>
## `quirc_begin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |
| `w` | `@int` | Необязательное место для возврата текущей ширины входного изображения. † |
| `h` | `@int` | Необязательное место для возврата текущей высоты входного изображения. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * quirc_begin ( struct quirc * q , int * w , int * h )
```

Эти function используются для обработки изображений для распознавания QR-кода. Сначала необходимо вызвать quirc_begin(), чтобы получить доступ к buffer, в который должно быть помещено входное изображение. При желании можно вернуть текущую ширину и высоту.

После заполнения buffer должна быть вызвана function quirc_end() для обработки изображения для распознавания QR-кода. Местоположение и содержимое каждого кода можно получить с помощью function доступа, описанных ниже.

**Нативный результат:** `uint8_t *`.

**Форма вызова [`quirc_begin`](../image.lm2#L2183):**

```lm2
image\code\quirc\quirc_begin(input_q input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [identify.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1090)

Источник: [quirc.h:47](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L47) · [quirc.h:56](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56) · [quirc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L56)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_begin](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)


<a id="method-capi_ec93b02db9ed6c17"></a>
## `quirc_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@const_struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |

**Тип результата LMX:** `int`.

```c
int quirc_count ( const struct quirc * q )
```

Возвращает количество QR-кодов, идентифицированных в последнем обработанном изображении.

**Нативный результат:** `int`.

**Форма вызова [`quirc_count`](../image.lm2#L2234):**

```lm2
image\code\quirc\quirc_count(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [quirc.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-143)

Источник: [quirc.h:158](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L158) · [quirc.h:161](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161) · [quirc.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L161)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_count](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)


<a id="method-capi_e61edb7fe7deb593"></a>
## `quirc_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `@const_struct_quirc_code` | Сетка обнаруженного QR-кода для декодирования. † |
| `data` | `@struct_quirc_data` | Структура результата для декодированных данных QR-кода и метаданных символа. † |

**Тип результата LMX:** `quirc_decode_error_t`.

```c
quirc_decode_error_t quirc_decode ( const struct quirc_code * code , struct quirc_data * data )
```

Декодируйте код QR, возвращая payload.

**Нативный результат:** `quirc_decode_error_t`.

**Форма вызова [`quirc_decode`](../image.lm2#L2137):**

```lm2
image\code\quirc\quirc_decode(input_code input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [decode.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=ru#line-883)

Источник: [quirc.h:167](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L167) · [quirc.h:168](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168) · [quirc.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L168)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_decode](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)


<a id="method-capi_4138438764bdc40f"></a>
## `quirc_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |

```c
void quirc_destroy ( struct quirc * q )
```

Уничтожьте распознаватель кода QR.

**Нативный результат:** `void`.

**Форма вызова [`quirc_destroy`](../image.lm2#L2244):**

```lm2
image\code\quirc\quirc_destroy(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [quirc.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-37)

Источник: [quirc.h:36](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L36) · [quirc.h:37](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37) · [quirc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L37)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_destroy](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37)


<a id="method-capi_8de134e55c0f39b8"></a>
## `quirc_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |

```c
void quirc_end ( struct quirc * q )
```

**Нативный результат:** `void`.

**Форма вызова [`quirc_end`](../image.lm2#L2249):**

```lm2
image\code\quirc\quirc_end(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [identify.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1104)

Источник: [quirc.h:57](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57) · [quirc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L57)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_end](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57)


<a id="method-capi_924cbcce0b44151b"></a>
## `quirc_extract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@const_struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |
| `index` | `int` | Индекс обнаруженного QR-кода, который требуется извлечь. † |
| `code` | `@struct_quirc_code` | Структура результата для сетки обнаруженного QR-кода и координат его углов. † |

```c
void quirc_extract ( const struct quirc * q , int index , struct quirc_code * code )
```

Извлеките код QR, указанный по данному index.

**Нативный результат:** `void`.

**Форма вызова [`quirc_extract`](../image.lm2#L2151):**

```lm2
image\code\quirc\quirc_extract(input_q input_index input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [identify.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1118)

Источник: [quirc.h:163](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L163) · [quirc.h:164](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164) · [quirc.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L164)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_extract](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)


<a id="method-capi_8965102ceee75c04"></a>
## `quirc_flip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `@struct_quirc_code` | Сетка обнаруженного QR-кода для отражения на месте перед декодированием. † |

```c
void quirc_flip ( struct quirc_code * code )
```

Переверните код QR в соответствии с дополнительной функцией зеркала ISO 18004:2015.

**Нативный результат:** `void`.

**Форма вызова [`quirc_flip`](../image.lm2#L2259):**

```lm2
image\code\quirc\quirc_flip(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [decode.c:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=ru#line-935)

Источник: [quirc.h:171](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L171) · [quirc.h:172](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172) · [quirc.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L172)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_flip](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)


<a id="method-capi_10f25b8a0ab13248"></a>
## `quirc_new`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_quirc`.

```c
struct quirc * quirc_new ( void )
```

Создайте новый распознаватель кода QR. Эта function вернет NULL, если не удалось выделить достаточно memory.

**Нативный результат:** `struct quirc *`.

**Форма вызова [`quirc_new`](../image.lm2#L2202):**

```lm2
image\code\quirc\quirc_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [quirc.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-26)

Источник: [quirc.h:31](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L31) · [quirc.h:34](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_new](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)


<a id="method-capi_b1a990fe277e9878"></a>
## `quirc_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@struct_quirc` | Распознаватель QR-кодов, содержащий изображение и состояние обнаруженных кодов. † |
| `w` | `int` | Новая ширина входного изображения распознавателя. † |
| `h` | `int` | Новая высота входного изображения распознавателя. † |

**Тип результата LMX:** `int`.

```c
int quirc_resize ( struct quirc * q , int w , int h )
```

Измените размер распознавателя кода QR. Размер изображения должен быть указан перед анализом кодов.

Эта function возвращает 0 в случае успеха или -1, если не удалось выделить достаточно memory.

**Нативный результат:** `int`.

**Форма вызова [`quirc_resize`](../image.lm2#L2166):**

```lm2
image\code\quirc\quirc_resize(input_q input_w input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [quirc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-48)

Источник: [quirc.h:39](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L39) · [quirc.h:45](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45) · [quirc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L45)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_resize](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)


<a id="method-capi_b0acb2607813b0a1"></a>
## `quirc_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `quirc_decode_error_t` | Код ошибки декодирования QR-кода, для которого нужно описание. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * quirc_strerror ( quirc_decode_error_t err )
```

Возвращает строковое сообщение об ошибке для error code.

**Нативный результат:** `const char *`.

**Форма вызова [`quirc_strerror`](../image.lm2#L2223):**

```lm2
image\code\quirc\quirc_strerror(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [quirc.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-159)

Источник: [quirc.h:77](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L77) · [quirc.h:78](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78) · [quirc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/quirc/lib/quirc.h#L78)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_strerror](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)


<a id="method-capi_8f7438bdf0f21bf5"></a>
## `quirc_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
const char * quirc_version ( void )
```

Получите string версии библиотеки.

**Нативный результат:** `const char *`.

**Форма вызова [`quirc_version`](../image.lm2#L2193):**

```lm2
image\code\quirc\quirc_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [quirc.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-21)

Источник: [quirc.h:28](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L28) · [quirc.h:29](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Репозиторий: quirc: quirc_version](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)
