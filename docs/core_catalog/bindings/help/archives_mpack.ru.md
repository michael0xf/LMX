# archives:mpack — справка по методам

Закреплённая версия исходников: `v1.1.1`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_fc6b05a21c9a44cf"></a>
## `mpack_assert_fail`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `message` | `const_char_ptr` | Диагностическое сообщение о неудачной проверке или остановке отладки. † |

```c
void mpack_assert_fail ( const char * message )
```

Реализуйте это и определите `MPACK_CUSTOM_ASSERT` для использования пользовательской function утверждения.

Эта function не должна возвращать значение. Если это так, MPack выполнит `abort`().

Если вы используете C++, обязательно включите `mpack.h` туда, где вы определяете это, чтобы получить правильную связь (или определите его extern "C" .)

Утверждения используются только тогда, когда включен `MPACK_DEBUG`, и могут быть вызваны ошибками в MPack или ошибками из-за неправильного использования MPack.

**Нативный результат:** `void`.

**Форма вызова [`mpack_assert_fail`](../document.lm2#L2584):**

```lm2
document\binary\mpack\mpack_assert_fail(input_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-59)

Источник: [mpack-platform.h:891](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L891) · [mpack-platform.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L903)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_259c0718e55d36e3"></a>
## `mpack_break_hit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `message` | `const_char_ptr` | Диагностическое сообщение о неудачной проверке или остановке отладки. † |

```c
void mpack_break_hit ( const char * message )
```

Если у нас есть собственный обработчик утверждений, по умолчанию он оборачивается функцией разрыва. Это позволяет пользователям MPack реализовывать только mpack_assert_fail(), не беспокоясь о разнице между утверждением и прерыванием.

MPACK_CUSTOM_BREAK доступен для определения отдельного обработчика прерывания (который необходим для набора модульных тестов), но для простоты он не предлагается в mpack-config.h.

**Нативный результат:** `void`.

**Форма вызова [`mpack_break_hit`](../document.lm2#L2591):**

```lm2
document\binary\mpack\mpack_break_hit(input_message)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [mpack-platform.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-112) · [mpack-platform.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-116)

Источник: [mpack-platform.c:103](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L103) · [mpack-platform.h:1699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1699)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_dd858b6825ec94b2"></a>
## `mpack_break_hit_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void mpack_break_hit_format ( const char * format , ... )
```

**Нативный результат:** `void`.

**Форма вызова `mpack_break_hit_format`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mpack-platform.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-47)

Источник: [mpack-platform.h:1701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1701)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7f5fd06cbe309516"></a>
## `mpack_build_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_build_array ( struct mpack_writer_t * writer )
```

Начинает создавать array.

После этого должны следовать элементы, и после завершения необходимо вызвать mpack_complete_array(). Количество элементов определяется автоматически.

Если вы заранее знаете количество элементов в array, более эффективно вместо этого вызвать mpack_start_array(), даже если вы уже находитесь в другой открытой сборке.

Контейнеры Builder могут быть вложены в обычные контейнеры (известного размера) и наоборот. Вы можете вызвать mpack_build_array(), затем внутри него mpack_start_array(), затем внутри него mpack_build_array() и так далее.

**Нативный результат:** `void`.

см.: mpack_complete_array() для завершения этого array.
см.: mpack_start_array(), если вы уже знаете размер array.
подробности реализации см. в mpack_build_map().

**Форма вызова [`mpack_build_array`](../document.lm2#L6844):**

```lm2
document\binary\mpack\mpack_build_array(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1815)

Источник: [mpack-writer.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L763) · [mpack-writer.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L781)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_67770a2733cdbc24"></a>
## `mpack_build_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_build_map ( struct mpack_writer_t * writer )
```

Начинает строить карту.

Должно следовать четное количество элементов, и по завершении необходимо вызвать mpack_complete_map(). Количество элементов определяется автоматически.

Если вы заранее знаете количество элементов на карте, более эффективно вместо этого вызвать mpack_start_map(), даже если вы уже находитесь в другой открытой сборке.

Контейнеры Builder могут быть вложены в обычные контейнеры (известного размера) и наоборот. Вы можете вызвать mpack_build_map(), затем внутри него mpack_start_map(), затем внутри него mpack_build_map() и так далее.

Модуль записи в режиме сборки перенаправляет запись в buffer компоновщика, который распределяет память по мере необходимости. После завершения построения последней карты или array отложенное сообщение включает в себя вычисленные размеры array и карты в записывающее устройство.
Карты и array Builder кодируются точно так же, как и обычные карты и array в итоговом сообщении.

Такое косвенное кодирование является дорогостоящим, поскольку требует как минимум дополнительной копии всех данных, записанных в построителе (но не дополнительных копий для вложенных построителей). Ожидайте снижения скорости вдвое или более.

Хорошая стратегия — использовать это на ранних этапах разработки, когда ваши сообщения постоянно меняются, а затем ближе к выпуску, когда format сообщений стабилизируются, заменить все вызовы сборки вызовами запуска с заранее вычисленными размерами. Или не делайте этого, если обнаружите, что сборщик мало влияет на производительность, потому что даже со сборщиками MPack работает чрезвычайно быстро.

**Нативный результат:** `void`.

Примечание. Когда array или карта начинает создаваться, ничего не будет сброшено до завершения. Если вы создаете большое сообщение, которое не помещается в output stream, вы не получите сообщение об ошибке, пока все не будет записано.

см.: mpack_complete_map(), чтобы завершить эту карту.
см.: mpack_start_map(), если вы уже знаете размер карты.

**Форма вызова [`mpack_build_map`](../document.lm2#L6850):**

```lm2
document\binary\mpack\mpack_build_map(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1811)

Источник: [mpack-writer.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L783) · [mpack-writer.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L821)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bdc3b3e486d7cbc8"></a>
## `mpack_builder_compound_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_builder_compound_pop ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_builder_compound_pop`](../document.lm2#L6775):**

```lm2
document\binary\mpack\mpack_builder_compound_pop(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-719)

Источник: [mpack-writer.h:719](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L719)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_733a67333bb950fd"></a>
## `mpack_builder_compound_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_builder_compound_push ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_builder_compound_push`](../document.lm2#L6780):**

```lm2
document\binary\mpack\mpack_builder_compound_push(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-708)

Источник: [mpack-writer.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2f54a3195e816cc1"></a>
## `mpack_complete_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_complete_array ( struct mpack_writer_t * writer )
```

Завершает строящийся array.

**Нативный результат:** `void`.

см.: mpack_build_array()

**Форма вызова [`mpack_complete_array`](../document.lm2#L6856):**

```lm2
document\binary\mpack\mpack_complete_array(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1823)

Источник: [mpack-writer.h:823](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L823) · [mpack-writer.h:828](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L828)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e869dc675c38adb"></a>
## `mpack_complete_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_complete_map ( struct mpack_writer_t * writer )
```

Завершает построение карты.

**Нативный результат:** `void`.

см.: mpack_build_map()

**Форма вызова [`mpack_complete_map`](../document.lm2#L6862):**

```lm2
document\binary\mpack\mpack_complete_map(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1819)

Источник: [mpack-writer.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L830) · [mpack-writer.h:835](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L835)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_46747a9af8028c51"></a>
## `mpack_discard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_discard ( mpack_reader_t * reader )
```

Считывает и отбрасывает следующий object. Это также прочитает и отбросит все содержащиеся данные, если это составной type.

**Нативный результат:** `void`.

**Форма вызова [`mpack_discard`](../document.lm2#L6477):**

```lm2
document\binary\mpack\mpack_discard(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-991)

Источник: [mpack-reader.h:813](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L813) · [mpack-reader.h:817](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L817)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b5547c56cca24bd5"></a>
## `mpack_done_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_array ( mpack_reader_t * reader )
```

Завершает чтение array.

Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_array`](../document.lm2#L6483):**

```lm2
document\binary\mpack\mpack_done_array(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761)

Источник: [mpack-reader.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L756) · [mpack-reader.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L761)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_76e486aef97526b1"></a>
## `mpack_done_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_bin ( mpack_reader_t * reader )
```

mpack_done_bin(mpack_reader_t* читатель)

Завершает чтение двоичного объекта данных.

Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_bin`](../document.lm2#L6489):**

```lm2
document\binary\mpack\mpack_done_bin(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794)

Источник: [mpack-reader.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L787) · [mpack-reader.h:794](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L794)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d9269ae8662241ac"></a>
## `mpack_done_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_ext ( mpack_reader_t * reader )
```

mpack_done_ext(mpack_reader_t* читатель)

Завершает чтение двоичного объекта расширенного type.

Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_done_ext`](../document.lm2#L6495):**

```lm2
document\binary\mpack\mpack_done_ext(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808)

Источник: [mpack-reader.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L799) · [mpack-reader.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L808)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_aa81a29cab74ad25"></a>
## `mpack_done_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_map ( mpack_reader_t * reader )
```

mpack_done_map(mpack_reader_t* читатель)

Заканчивает чтение карты.

Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_map`](../document.lm2#L6501):**

```lm2
document\binary\mpack\mpack_done_map(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772)

Источник: [mpack-reader.h:765](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L765) · [mpack-reader.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L772)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8d5c5547070ece5b"></a>
## `mpack_done_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_str ( mpack_reader_t * reader )
```

mpack_done_str(mpack_reader_t* читатель)

Завершает чтение string.

Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_str`](../document.lm2#L6507):**

```lm2
document\binary\mpack\mpack_done_str(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783)

Источник: [mpack-reader.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L776) · [mpack-reader.h:783](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L783)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_90826e0023519bcc"></a>
## `mpack_done_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
void mpack_done_type ( mpack_reader_t * reader , mpack_type_t type )
```

Завершает чтение данного type.

Это будет отслеживать операции чтения, чтобы гарантировать, что будет прочитано правильное количество элементов или byte.

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_type`](../document.lm2#L3887):**

```lm2
document\binary\mpack\mpack_done_type(input_reader input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1082)

**Реализация в заголовке:** [mpack-reader.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-750)

Источник: [mpack-reader.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L742) · [mpack-reader.h:748](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L748)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f23c0e829806d130"></a>
## `mpack_error_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_error_to_string ( mpack_error_t error )
```

Преобразует ошибку MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_error_to_string`](../document.lm2#L5545):**

```lm2
document\binary\mpack\mpack_error_to_string(input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-28)

Источник: [mpack-common.h:174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L174) · [mpack-common.h:178](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L178)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_error_to_string](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L178)


<a id="method-capi_9f6760b4349cb649"></a>
## `mpack_expect_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_array ( mpack_reader_t * reader )
```

Считывает начало array, возвращая количество его элементов.

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

**Нативный результат:** `uint32_t`.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого array вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее array из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_array_max() с безопасным максимальным размером.

**Форма вызова [`mpack_expect_array`](../document.lm2#L6411):**

```lm2
document\binary\mpack\mpack_expect_array(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-411)

Источник: [mpack-expect.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L758) · [mpack-expect.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L773)


<a id="method-capi_7ef73a778685a783"></a>
## `mpack_expect_array_alloc_impl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `element_size` | `size_t` | Размер одного C-элемента выделяемого массива в байтах. † |
| `max_count` | `uint32_t` | Максимальное допустимое число элементов массива. † |
| `out_count` | `@uint32_t` | Принимает прочитанное число элементов массива; вариант с nil не содержит элементов контейнера. † |
| `allow_nil` | `native_bool` | Разрешает MessagePack nil вместо массива. † |

**Тип результата LMX:** `@`.

```c
void * mpack_expect_array_alloc_impl ( mpack_reader_t * reader , size_t element_size , uint32_t max_count , uint32_t * out_count , bool allow_nil )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_expect_array_alloc_impl`](../document.lm2#L4366):**

```lm2
document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-454)

Источник: [mpack-expect.h:912](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L912) · [mpack-expect.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array_alloc_impl](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L914)


<a id="method-capi_d2dfe3f11d0f4cc4"></a>
## `mpack_expect_array_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_expect_array_match ( mpack_reader_t * reader , uint32_t count )
```

Считывает начало array заданного точного размера.

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является array или его размер не соответствует заданному счетчику.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_array_match`](../document.lm2#L4419):**

```lm2
document\binary\mpack\mpack_expect_array_match(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-419)

Источник: [mpack-expect.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L805) · [mpack-expect.h:814](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L814)


<a id="method-capi_6da1293e72cb83a7"></a>
## `mpack_expect_array_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_count` | `uint32_t` | Максимальное допустимое число элементов массива. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_array_max ( mpack_reader_t * reader , uint32_t max_count )
```

Считывает начало array с числом элементов не более `max_count`, возвращая количество его элементов.

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

Ноль возвращается в случае возникновения ошибки.

mpack_error_type, если значение не является array или его размер больше max_count.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_array_max`](../document.lm2#L4453):**

```lm2
document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801)

Источник: [mpack-expect.h:789](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L789) · [mpack-expect.h:801](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L801)


<a id="method-capi_fb47e23f4183e06d"></a>
## `mpack_expect_array_max_or_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_count` | `uint32_t` | Максимальное допустимое число элементов массива. † |
| `count` | `@uint32_t` | Принимает прочитанное число элементов массива; вариант с nil не содержит элементов контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_array_max_or_nil ( mpack_reader_t * reader , uint32_t max_count , uint32_t * count )
```

Считывает нулевой узел или начало array с числом элементов не более max_count, возвращает информацию о том, был ли array прочитан, и подсчитывает количество пар ключ/значение.

Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

mpack_error_type, если значение не равно нулю или array.

**Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

**Форма вызова [`mpack_expect_array_max_or_nil`](../document.lm2#L4509):**

```lm2
document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-441)

Источник: [mpack-expect.h:839](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L839) · [mpack-expect.h:852](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array_max_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L852)


<a id="method-capi_1e82a50ef8dea3e4"></a>
## `mpack_expect_array_or_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `@uint32_t` | Принимает прочитанное число элементов массива; вариант с nil не содержит элементов контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_array_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

Считывает нулевой узел или начало array, возвращает информацию о том, был ли array прочитан, и подсчитывает количество его элементов.

Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

mpack_error_type, если значение не равно нулю или array.

**Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого array вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее array из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_array_max_or_nil() с безопасным максимальным размером.

**Форма вызова [`mpack_expect_array_or_nil`](../document.lm2#L4183):**

```lm2
document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-424)

Источник: [mpack-expect.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L816) · [mpack-expect.h:837](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L837)


<a id="method-capi_5c3868ed453f38fb"></a>
## `mpack_expect_array_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_count` | `uint32_t` | Минимальное допустимое число элементов массива. † |
| `max_count` | `uint32_t` | Максимальное допустимое число элементов массива. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_array_range ( mpack_reader_t * reader , uint32_t min_count , uint32_t max_count )
```

Считывает начало array с количеством элементов в заданном диапазоне, возвращая количество элементов.

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

min_count возвращается в случае возникновения ошибки.

mpack_error_type, если значение не является array или его размер не попадает в заданный диапазон.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_array_range`](../document.lm2#L4534):**

```lm2
document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-304)

Источник: [mpack-expect.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L775) · [mpack-expect.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_array_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L787)


<a id="method-capi_61ba915b28277fbb"></a>
## `mpack_expect_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_bin ( mpack_reader_t * reader )
```

Считывает начало двоичного объекта, возвращая его размер в byte.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является двоичным двоичным объектом.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_bin`](../document.lm2#L6417):**

```lm2
document\binary\mpack\mpack_expect_bin(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-555)

Источник: [mpack-expect.h:1093](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1093) · [mpack-expect.h:1102](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1102)


<a id="method-capi_4bec8d8708d6a29a"></a>
## `mpack_expect_bin_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `size_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |
| `size` | `@size_t` | Принимает длину прочитанных данных в байтах. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_expect_bin_alloc ( mpack_reader_t * reader , size_t maxsize , size_t * size )
```

Считывает двоичный объект с заданным общим максимальным размером, выделяя для него storage.

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_bin_alloc`](../document.lm2#L4348):**

```lm2
document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-717)

Источник: [mpack-expect.h:1161](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1161) · [mpack-expect.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bin_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1164)


<a id="method-capi_80f6b11f7740e8a4"></a>
## `mpack_expect_bin_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_bin_buf ( mpack_reader_t * reader , char * buf , size_t size )
```

Считывает двоичный объект в заданный buffer, возвращая его размер в byte.

Для совместимости будет принято, является ли базовый type строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1).

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_bin_buf`](../document.lm2#L3968):**

```lm2
document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-563)

Источник: [mpack-expect.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1140) · [mpack-expect.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bin_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1147)


<a id="method-capi_9df0f8b5a44253a4"></a>
## `mpack_expect_bin_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `uint32_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_bin_max ( mpack_reader_t * reader , uint32_t maxsize )
```

Считывает начало двоичного объекта, вызывая ошибку, если его длина не превышает заданного количества byte.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является двоичным объектом или его длина не совпадает.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_bin_max`](../document.lm2#L4484):**

```lm2
document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115)

Источник: [mpack-expect.h:1104](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1104) · [mpack-expect.h:1115](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bin_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1115)


<a id="method-capi_cda85440eb3820c2"></a>
## `mpack_expect_bin_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Требуемая точная длина данных в байтах. † |

```c
MPACK_INLINE void mpack_expect_bin_size ( mpack_reader_t * reader , uint32_t count )
```

Считывает начало двоичного объекта, вызывая ошибку, если его длина не соответствует заданному количеству byte.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type, если значение не является двоичным объектом или его размер не соответствует.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_bin_size`](../document.lm2#L4426):**

```lm2
document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135)

Источник: [mpack-expect.h:1124](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1124) · [mpack-expect.h:1135](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bin_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1135)


<a id="method-capi_0d3fce4a8d03949e"></a>
## `mpack_expect_bin_size_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `uint32_t` | Требуемая точная длина двоичных данных в байтах; столько байтов записывается в buf. † |

```c
void mpack_expect_bin_size_buf ( mpack_reader_t * reader , char * buf , uint32_t size )
```

Считывает двоичный объект с точным заданным размером в заданный buffer.

В целях совместимости принимается, если базовый type является строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1.)

mpack_error_type , если значение не является двоичным объектом или его размер не совпадает.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_bin_size_buf`](../document.lm2#L4090):**

```lm2
document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-580)

Источник: [mpack-expect.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1149) · [mpack-expect.h:1159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bin_size_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1159)


<a id="method-capi_f7b8a7cc8e78cdb5"></a>
## `mpack_expect_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_bool ( mpack_reader_t * reader )
```

Считывает boolean значение.

**Нативный результат:** `bool`.

примечание: integer повышают mpack_error_type; значение должно быть строго boolean.

**Форма вызова [`mpack_expect_bool`](../document.lm2#L6371):**

```lm2
document\binary\mpack\mpack_expect_bool(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-327)

Источник: [mpack-expect.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L580) · [mpack-expect.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L585)


<a id="method-capi_091135d7919d9047"></a>
## `mpack_expect_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |

```c
void mpack_expect_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

Считывает string в заданный buffer, проверяет, что она не содержит null terminator, и добавляет в конец нулевой признак.

Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
Вызывает mpack_error_type, если значение не является string или содержит null terminator.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_cstr`](../document.lm2#L3981):**

```lm2
document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-620)

Источник: [mpack-expect.h:1010](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1010) · [mpack-expect.h:1017](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1017)


<a id="method-capi_41830da222113804"></a>
## `mpack_expect_cstr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `size_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_expect_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет, что в ней нет null terminator, и добавляет в конец нулевой терминатор. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_too_big Если string плюс нулевой знак-терминатор превышает заданный максимальный размер.
mpack_error_type Если значение не является string или содержит null terminator.

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_cstr_alloc`](../document.lm2#L4296):**

```lm2
document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-661)

Источник: [mpack-expect.h:1033](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1033) · [mpack-expect.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1045)


<a id="method-capi_0bd03dc4b30e7eec"></a>
## `mpack_expect_cstr_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
MPACK_INLINE void mpack_expect_cstr_match ( mpack_reader_t * reader , const char * cstr )
```

Считывает string, гарантируя, что она точно соответствует заданной string, завершающейся нулем.

Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_cstr_match`](../document.lm2#L3495):**

```lm2
document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079)

Источник: [mpack-expect.h:1072](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1072) · [mpack-expect.h:1079](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_cstr_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1079)


<a id="method-capi_0c1f15de022dd6ca"></a>
## `mpack_expect_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `double`.

```c
double mpack_expect_double ( mpack_reader_t * reader )
```

Считывает число, возвращая значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

mpack_error_type, если базовое значение не является integer float, double or.

**Нативный результат:** `double`.

Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

**Форма вызова [`mpack_expect_double`](../document.lm2#L6227):**

```lm2
document\binary\mpack\mpack_expect_double(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-202)

Источник: [mpack-expect.h:163](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L163) · [mpack-expect.h:172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L172)


<a id="method-capi_014fbbff67a8ec84"></a>
## `mpack_expect_double_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `double` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `double` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `double`.

```c
double mpack_expect_double_range ( mpack_reader_t * reader , double min_value , double max_value )
```

Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

mpack_error_type, если базовое значение не является integer float, double or.

**Нативный результат:** `double`.

Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

**Форма вызова [`mpack_expect_double_range`](../document.lm2#L3615):**

```lm2
document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-300)

Источник: [mpack-expect.h:475](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L475) · [mpack-expect.h:485](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_double_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L485)


<a id="method-capi_3d75b5d0d87914cc"></a>
## `mpack_expect_double_strict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `double`.

```c
double mpack_expect_double_strict ( mpack_reader_t * reader )
```

Читает double. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

mpack_error_type, если базовое значение не является float или double.

**Нативный результат:** `double`.

**Форма вызова [`mpack_expect_double_strict`](../document.lm2#L6234):**

```lm2
document\binary\mpack\mpack_expect_double_strict(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-228)

Источник: [mpack-expect.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L186) · [mpack-expect.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_double_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L192)


<a id="method-capi_a7aff0bee924c185"></a>
## `mpack_expect_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `strings` | `const_char_ptr_array_parameter` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_enum ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

Ожидает string, соответствующую одной из string в данном array, и возвращает index array.

Если значение не соответствует ни одной из заданных string, помечается mpack_error_type. Используйте mpack_expect_enum_optional(), если вы хотите разрешить другие значения, кроме заданных string.

Если возникает какая-либо ошибка или считыватель находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

Дополнительные примеры см. в `docs`/expect.md.

Максимальная длина string равна размеру buffer (string читаются на месте).

**Результат:** index совпавшей string или `count` в случае ошибки.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`mpack_expect_enum`](../document.lm2#L3547):**

```lm2
document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-771)

Источник: [mpack-expect.h:1349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1349) · [mpack-expect.h:1381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_enum](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1381)


<a id="method-capi_d666452d7ad60b87"></a>
## `mpack_expect_enum_optional`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `strings` | `const_char_ptr_array_parameter` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_enum_optional ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

Ожидает string, соответствующую одной из string в данном array, возвращая index array или `count`, если ни одна string не соответствует.

Если значение не является string или не соответствует ни одной из заданных string, возвращается `count` и ошибка не помечается.

Если возникает какая-либо ошибка или считыватель находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

Дополнительные примеры см. в `docs`/expect.md.

Максимальная длина string равна размеру buffer (string читаются на месте).

**Результат:** index совпавшей string или `count`, если он не совпадает или возникла ошибка.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`mpack_expect_enum_optional`](../document.lm2#L3557):**

```lm2
document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-794)

Источник: [mpack-expect.h:1383](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1383) · [mpack-expect.h:1416](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_enum_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1416)


<a id="method-capi_a8726fbcbe222ffa"></a>
## `mpack_expect_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_ext ( mpack_reader_t * reader , int8_t * type )
```

Считывает начало BLOB-объекта расширения, возвращая его размер в byte и помещая type в `type.`.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

type будет определяемым пользователем type в диапазоне [0,127] или зарезервированным type в диапазоне [-128,-2].

mpack_error_type ). Возникает, если значение не является большим двоичным объектом расширения. Значение type @p равно нулю, если возникает ошибка.

**Нативный результат:** `uint32_t`.

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

примечание: для этого требуется `MPACK_EXTENSIONS`.

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

**Форма вызова [`mpack_expect_ext`](../document.lm2#L4103):**

```lm2
document\binary\mpack\mpack_expect_ext(input_reader input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-588)

Источник: [mpack-expect.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1176) · [mpack-expect.h:1200](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1200)


<a id="method-capi_4361cac24b2e205b"></a>
## `mpack_expect_ext_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |
| `maxsize` | `size_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |
| `size` | `@size_t` | Принимает длину прочитанных данных в байтах. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_expect_ext_alloc ( mpack_reader_t * reader , int8_t * type , size_t maxsize , size_t * size )
```

Считывает BLOB-объект расширения с заданным общим максимальным размером, выделяя для него storage и помещая type в `type.`.

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

**Нативный результат:** `char *`.

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

примечание: для этого требуются `MPACK_EXTENSIONS` и `MPACK_MALLOC`.

см.: mpack_expect_ext()

**Форма вызова [`mpack_expect_ext_alloc`](../document.lm2#L4138):**

```lm2
document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-743)

Источник: [mpack-expect.h:1296](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1296) · [mpack-expect.h:1318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_ext_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1318)


<a id="method-capi_fc65c45bc0a16276"></a>
## `mpack_expect_ext_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_ext_buf ( mpack_reader_t * reader , int8_t * type , char * buf , size_t size )
```

Считывает большой двоичный объект расширения в заданный buffer, возвращая его размер в byte и помещая type в `type.`.

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

**Нативный результат:** `size_t`.

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_expect_ext()

**Форма вызова [`mpack_expect_ext_buf`](../document.lm2#L4120):**

```lm2
document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-599)

Источник: [mpack-expect.h:1270](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1270) · [mpack-expect.h:1292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_ext_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1292)


<a id="method-capi_48979184e1fc201f"></a>
## `mpack_expect_ext_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |
| `maxsize` | `uint32_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_ext_max ( mpack_reader_t * reader , int8_t * type , uint32_t maxsize )
```

Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не превышает заданного количества byte, и помещает type в `type.`.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

**Нативный результат:** `uint32_t`.

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

примечание: для этого требуется `MPACK_EXTENSIONS`.

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

см.: mpack_expect_ext()

**Форма вызова [`mpack_expect_ext_max`](../document.lm2#L4168):**

```lm2
document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228)

Источник: [mpack-expect.h:1202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1202) · [mpack-expect.h:1228](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_ext_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1228)


<a id="method-capi_35c52940cbb864c7"></a>
## `mpack_expect_ext_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |
| `count` | `uint32_t` | Требуемая точная длина данных в байтах. † |

```c
MPACK_INLINE void mpack_expect_ext_size ( mpack_reader_t * reader , int8_t * type , uint32_t count )
```

Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не соответствует заданному количеству byte, и помещает type в `type.`.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

**Нативный результат:** `void`.

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

примечание: для этого требуется `MPACK_EXTENSIONS`.

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

см.: mpack_expect_ext()

**Форма вызова [`mpack_expect_ext_size`](../document.lm2#L4153):**

```lm2
document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263)

Источник: [mpack-expect.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1237) · [mpack-expect.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_ext_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1263)


<a id="method-capi_1463c23e7fbfb69b"></a>
## `mpack_expect_false`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_expect_false ( mpack_reader_t * reader )
```

Считывает boolean значение, повышая `mpack_error_type`, если его значение не `false.`.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_false`](../document.lm2#L6513):**

```lm2
document\binary\mpack\mpack_expect_false(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-339)

Источник: [mpack-expect.h:592](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L592) · [mpack-expect.h:595](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L595)


<a id="method-capi_5c7c5c8dc24cefdd"></a>
## `mpack_expect_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `float`.

```c
float mpack_expect_float ( mpack_reader_t * reader )
```

Считывает число, возвращая значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

mpack_error_type, если базовое значение не является integer float, double or.

**Нативный результат:** `float`.

Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

**Форма вызова [`mpack_expect_float`](../document.lm2#L6245):**

```lm2
document\binary\mpack\mpack_expect_float(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-179)

Источник: [mpack-expect.h:150](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L150) · [mpack-expect.h:159](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L159)


<a id="method-capi_037a3434d1c147ad"></a>
## `mpack_expect_float_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `float` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `float` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `float`.

```c
float mpack_expect_float_range ( mpack_reader_t * reader , float min_value , float max_value )
```

Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

mpack_error_type, если базовое значение не является integer float, double or.

**Нативный результат:** `float`.

Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

**Форма вызова [`mpack_expect_float_range`](../document.lm2#L3631):**

```lm2
document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-297)

Источник: [mpack-expect.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L461) · [mpack-expect.h:471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_float_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L471)


<a id="method-capi_d4af8c0353aa4bdd"></a>
## `mpack_expect_float_strict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `float`.

```c
float mpack_expect_float_strict ( mpack_reader_t * reader )
```

Читает float. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

mpack_error_type, если базовое значение не float.

**Нативный результат:** `float`.

**Форма вызова [`mpack_expect_float_strict`](../document.lm2#L6252):**

```lm2
document\binary\mpack\mpack_expect_float_strict(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-218)

Источник: [mpack-expect.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L176) · [mpack-expect.h:182](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_float_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L182)


<a id="method-capi_a3a6feee3452cf2c"></a>
## `mpack_expect_i16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int16_t`.

```c
int16_t mpack_expect_i16 ( mpack_reader_t * reader )
```

Считывает 16-битное integer со знаком.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_expect_i16`](../document.lm2#L6272):**

```lm2
document\binary\mpack\mpack_expect_i16(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-140)

Источник: [mpack-expect.h:119](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L119) · [mpack-expect.h:127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L127)


<a id="method-capi_87e689fb634e9887"></a>
## `mpack_expect_i16_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int16_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_expect_i16_max ( mpack_reader_t * reader , int16_t max_value )
```

Считывает 16-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_expect_i16_max`](../document.lm2#L3657):**

```lm2
document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418)

Источник: [mpack-expect.h:409](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L409) · [mpack-expect.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i16_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L418)


<a id="method-capi_6047ed46ee3f45d2"></a>
## `mpack_expect_i16_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `int16_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `int16_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int16_t`.

```c
int16_t mpack_expect_i16_range ( mpack_reader_t * reader , int16_t min_value , int16_t max_value )
```

Считывает 16-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_expect_i16_range`](../document.lm2#L3672):**

```lm2
document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-292)

Источник: [mpack-expect.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L350) · [mpack-expect.h:358](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i16_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L358)


<a id="method-capi_bb4ab89d1895a207"></a>
## `mpack_expect_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpack_expect_i32 ( mpack_reader_t * reader )
```

Считывает 32-битное integer со знаком.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_expect_i32`](../document.lm2#L6282):**

```lm2
document\binary\mpack\mpack_expect_i32(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-153)

Источник: [mpack-expect.h:129](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L129) · [mpack-expect.h:137](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L137)


<a id="method-capi_9d4a18b8308423c7"></a>
## `mpack_expect_i32_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int32_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_expect_i32_max ( mpack_reader_t * reader , int32_t max_value )
```

Считывает 32-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_expect_i32_max`](../document.lm2#L3685):**

```lm2
document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431)

Источник: [mpack-expect.h:422](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L422) · [mpack-expect.h:431](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i32_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L431)


<a id="method-capi_667c1e9bbb335a78"></a>
## `mpack_expect_i32_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `int32_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `int32_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpack_expect_i32_range ( mpack_reader_t * reader , int32_t min_value , int32_t max_value )
```

Считывает 32-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_expect_i32_range`](../document.lm2#L3700):**

```lm2
document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-293)

Источник: [mpack-expect.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L360) · [mpack-expect.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i32_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L368)


<a id="method-capi_20876c501cd88a1d"></a>
## `mpack_expect_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_expect_i64 ( mpack_reader_t * reader )
```

Считывает 64-битное integer со знаком.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_i64`](../document.lm2#L6292):**

```lm2
document\binary\mpack\mpack_expect_i64(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-166)

Источник: [mpack-expect.h:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L139) · [mpack-expect.h:147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L147)


<a id="method-capi_1570642d089f3d89"></a>
## `mpack_expect_i64_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int64_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_expect_i64_max ( mpack_reader_t * reader , int64_t max_value )
```

Считывает 64-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_i64_max`](../document.lm2#L3713):**

```lm2
document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444)

Источник: [mpack-expect.h:435](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L435) · [mpack-expect.h:444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i64_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L444)


<a id="method-capi_cb257899bf67ab6f"></a>
## `mpack_expect_i64_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `int64_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `int64_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_expect_i64_range ( mpack_reader_t * reader , int64_t min_value , int64_t max_value )
```

Считывает integer со знаком 64, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_i64_range`](../document.lm2#L3739):**

```lm2
document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-294)

Источник: [mpack-expect.h:370](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L370) · [mpack-expect.h:378](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i64_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L378)


<a id="method-capi_506a0204980a8777"></a>
## `mpack_expect_i8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_expect_i8 ( mpack_reader_t * reader )
```

Считывает 8-битное integer со знаком.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_expect_i8`](../document.lm2#L6308):**

```lm2
document\binary\mpack\mpack_expect_i8(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-127)

Источник: [mpack-expect.h:109](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L109) · [mpack-expect.h:117](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L117)


<a id="method-capi_314b963af18503c1"></a>
## `mpack_expect_i8_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int8_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_expect_i8_max ( mpack_reader_t * reader , int8_t max_value )
```

Считывает 8-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_expect_i8_max`](../document.lm2#L3752):**

```lm2
document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405)

Источник: [mpack-expect.h:396](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L396) · [mpack-expect.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i8_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L405)


<a id="method-capi_5a3e8af6a0752132"></a>
## `mpack_expect_i8_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `int8_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `int8_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_expect_i8_range ( mpack_reader_t * reader , int8_t min_value , int8_t max_value )
```

Считывает integer со знаком 8, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_expect_i8_range`](../document.lm2#L3767):**

```lm2
document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-291)

Источник: [mpack-expect.h:340](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L340) · [mpack-expect.h:348](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_i8_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L348)


<a id="method-capi_f2bf8284f9403728"></a>
## `mpack_expect_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int`.

```c
MPACK_INLINE int mpack_expect_int ( mpack_reader_t * reader )
```

Читает подписанный int.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mpack_expect_int`](../document.lm2#L6262):**

```lm2
document\binary\mpack\mpack_expect_int(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528)

Источник: [mpack-expect.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L520) · [mpack-expect.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L528)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L528)


<a id="method-capi_a081dd9a25a06bbd"></a>
## `mpack_expect_int_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_expect_int_match ( mpack_reader_t * reader , int64_t value )
```

Считывает integer со знаком, гарантируя, что оно точно соответствует заданному значению.

mpack_error_type возникает, если значение не может быть представлено как integer со знаком или если оно не совсем соответствует заданному значению.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_int_match`](../document.lm2#L3724):**

```lm2
document\binary\mpack\mpack_expect_int_match(input_reader input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-314)

Источник: [mpack-expect.h:558](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L558) · [mpack-expect.h:564](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L564)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_int_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L564)


<a id="method-capi_25ec711bdab9964b"></a>
## `mpack_expect_int_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int`.

```c
MPACK_INLINE int mpack_expect_int_max ( mpack_reader_t * reader , int max_value )
```

Считывает int, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mpack_expect_int_max`](../document.lm2#L3644):**

```lm2
document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456)

Источник: [mpack-expect.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L448) · [mpack-expect.h:456](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L456)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_int_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L456)


<a id="method-capi_00ca852fbe767f76"></a>
## `mpack_expect_int_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `int` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `int` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int`.

```c
MPACK_INLINE int mpack_expect_int_range ( mpack_reader_t * reader , int min_value , int max_value )
```

Считывает integer со знаком, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `int`.

**Форма вызова [`mpack_expect_int_range`](../document.lm2#L3782):**

```lm2
document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388)

Источник: [mpack-expect.h:380](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L380) · [mpack-expect.h:388](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L388)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_int_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L388)


<a id="method-capi_728bef234dd6cd2e"></a>
## `mpack_expect_key_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `keys` | `const_char_ptr_array_parameter` | array ожидаемых строковых ключей определенной длины. |
| `found` | `native_bool_array_parameter` | array flag подсчета длины bool. |
| `count` | `size_t` | Количество значений в ключах и найденных array |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_key_cstr ( mpack_reader_t * reader , const char * keys [ ] , bool found [ ] , size_t count )
```

Ожидает ключ сопоставления string, соответствующий одной из string в заданном списке ключей, помечая его как найденный в заданном array bool и возвращая его index.

Это помощник для переключения между строковыми ключами на карте. Обычно он используется с перечислением, имена которого соответствуют string в array, для определения ключевых index. Его следует вызывать в выражении оператора switch(). См. пример `docs`/expect.md.

Найденный array должен быть очищен перед ожиданием первого ключа. Если flag для данного ключа уже установлен при его обнаружении (т. е. карта содержит дубликат ключа), помечается mpack_error_invalid.

Если ключ не распознан, возвращается счетчик и ошибка не отмечается. Если вам нужна ошибка для нераспознанных ключей, отметьте ошибку в случае по умолчанию в вашем коммутаторе; в противном случае вам придется вызвать mpack_discard(), чтобы удалить его содержимое.

Максимальная длина ключа равна размеру buffer (ключи считываются на месте).

**Нативный результат:** `size_t`.

см.: `docs`/expect.md

**Форма вызова [`mpack_expect_key_cstr`](../document.lm2#L3531):**

```lm2
document\binary\mpack\mpack_expect_key_cstr(input_reader input_keys input_found input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-863)

Источник: [mpack-expect.h:1445](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1445) · [mpack-expect.h:1471](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_key_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1471)


<a id="method-capi_ffe428eb0d09b6d3"></a>
## `mpack_expect_key_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `found` | `native_bool_array_parameter` | array flag подсчета длины bool. |
| `count` | `size_t` | Количество значений в найденном array и на одно больше, чем максимально допустимый ключ. |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_key_uint ( mpack_reader_t * reader , bool found [ ] , size_t count )
```

Ожидает unsigned integer ключ сопоставления между 0 и count-1, помечая его как найденный в заданном array bool и возвращая его.

Это помощник для переключения между ключами int на карте. Обычно он используется с перечислением для определения значений ключей. Его следует вызывать в выражении оператора switch(). Пример см. в @ref docs/expect.md.

Найденный array должен быть очищен перед ожиданием первого ключа. Если flag для данного ключа уже установлен при его обнаружении (т. е. карта содержит дубликат ключа), помечается mpack_error_invalid.

Если ключ не является неотрицательным integer или ключ имеет значение `count` или больше, возвращается `count` и ошибка не помечается. Если вам нужна ошибка для нераспознанных ключей, отметьте ошибку в случае по умолчанию в вашем коммутаторе; в противном случае вам придется вызвать mpack_discard(), чтобы удалить его содержимое.

**Нативный результат:** `size_t`.

см.: `docs`/expect.md

**Форма вызова [`mpack_expect_key_uint`](../document.lm2#L3903):**

```lm2
document\binary\mpack\mpack_expect_key_uint(input_reader input_found input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-827)

Источник: [mpack-expect.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1418) · [mpack-expect.h:1443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_key_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1443)


<a id="method-capi_2695176d71d17b37"></a>
## `mpack_expect_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_map ( mpack_reader_t * reader )
```

Считывает начало карты, возвращая количество ее элементов.

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой.

type соединений

**Нативный результат:** `uint32_t`.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого карты вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее карту из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_map_max() с безопасным максимальным размером.

**Форма вызова [`mpack_expect_map`](../document.lm2#L6423):**

```lm2
document\binary\mpack\mpack_expect_map(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-369)

Источник: [mpack-expect.c:367](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L367) · [mpack-expect.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L631) · [mpack-expect.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L653)


<a id="method-capi_ebcda0a4de06fc59"></a>
## `mpack_expect_map_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_expect_map_match ( mpack_reader_t * reader , uint32_t count )
```

Считывает начало карты точного заданного размера.

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой или его размер не соответствует заданному счетчику.

**Нативный результат:** `void`.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

**Форма вызова [`mpack_expect_map_match`](../document.lm2#L4433):**

```lm2
document\binary\mpack\mpack_expect_map_match(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-377)

Источник: [mpack-expect.h:695](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L695) · [mpack-expect.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L709)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_map_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L709)


<a id="method-capi_a9c8835183203dd0"></a>
## `mpack_expect_map_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_count` | `uint32_t` | Максимальное допустимое число пар ключ–значение. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_map_max ( mpack_reader_t * reader , uint32_t max_count )
```

Считывает начало карты с количеством элементов не более `max_count`, возвращая количество элементов.

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой или его размер превышает max_count.

**Нативный результат:** `uint32_t`.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

Ноль возвращается в случае возникновения ошибки.

**Форма вызова [`mpack_expect_map_max`](../document.lm2#L4460):**

```lm2
document\binary\mpack\mpack_expect_map_max(input_reader input_max_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691)

Источник: [mpack-expect.h:674](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L674) · [mpack-expect.h:691](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L691)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_map_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L691)


<a id="method-capi_83f1122d9b0e9f9f"></a>
## `mpack_expect_map_max_or_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_count` | `uint32_t` | Максимальное допустимое число пар ключ–значение. † |
| `count` | `@uint32_t` | Принимает прочитанное число пар ключ–значение; вариант с nil не содержит элементов контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_map_max_or_nil ( mpack_reader_t * reader , uint32_t max_count , uint32_t * count )
```

Считывает нулевой узел или начало карты с числом элементов не более max_count, возвращая информацию о том, была ли карта прочитана, и подсчитывает количество пар ключ/значение.

Если карта была прочитана, за ней следует количество значений, равное удвоенному количеству элементов карты, чередуясь между ключами и значениями. `mpack_done_map`() также следует вызывать после прочтения всех элементов (только если была прочитана карта).

mpack_error_type, если значение не равно нулю или карте.

**Результат:** `true`, если карта была прочитана успешно; `false`, если было прочитано ноль или произошла ошибка.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него. Рассмотрите возможность использования mpack_expect_key_cstr() или mpack_expect_key_uint() для включения ключа; примеры см. в `docs`/expect.md.

**Форма вызова [`mpack_expect_map_max_or_nil`](../document.lm2#L4519):**

```lm2
document\binary\mpack\mpack_expect_map_max_or_nil(input_reader input_max_count input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-399)

Источник: [mpack-expect.h:738](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L738) · [mpack-expect.h:756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L756)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_map_max_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L756)


<a id="method-capi_e6daeed1dae0a129"></a>
## `mpack_expect_map_or_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `@uint32_t` | Принимает прочитанное число пар ключ–значение; вариант с nil не содержит элементов контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_map_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

Считывает нулевой узел или начало карты, возвращая информацию о том, была ли карта прочитана, и подсчитывает количество пар ключ/значение.

Если карта была прочитана, за ней следует количество значений, равное удвоенному количеству элементов карты, чередуясь между ключами и значениями. `mpack_done_map`() также следует вызывать после прочтения всех элементов (только если была прочитана карта).

mpack_error_type, если значение не равно нулю или карте.

**Результат:** `true`, если карта была прочитана успешно; `false`, если было прочитано ноль или произошла ошибка.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого карты вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее карту из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_map_max_or_nil() с безопасным максимальным размером.

**Форма вызова [`mpack_expect_map_or_nil`](../document.lm2#L4192):**

```lm2
document\binary\mpack\mpack_expect_map_or_nil(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-382)

Источник: [mpack-expect.h:711](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L711) · [mpack-expect.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L736)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_map_or_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L736)


<a id="method-capi_fe34f26774ae497e"></a>
## `mpack_expect_map_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_count` | `uint32_t` | Минимальное допустимое число пар ключ–значение. † |
| `max_count` | `uint32_t` | Максимальное допустимое число пар ключ–значение. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_map_range ( mpack_reader_t * reader , uint32_t min_count , uint32_t max_count )
```

Считывает начало карты с количеством элементов в заданном диапазоне, возвращая количество элементов.

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой или ее размер не попадает в заданный диапазон.

**Нативный результат:** `uint32_t`.

примечание: Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в/из JSON.

min_count  возвращается в случае возникновения ошибки.

**Форма вызова [`mpack_expect_map_range`](../document.lm2#L4542):**

```lm2
document\binary\mpack\mpack_expect_map_range(input_reader input_min_count input_max_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-303)

Источник: [mpack-expect.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L655) · [mpack-expect.h:672](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L672)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_map_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L672)


<a id="method-capi_8e8b572be8ba15ca"></a>
## `mpack_expect_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_expect_nil ( mpack_reader_t * reader )
```

Считывает ноль, повышая `mpack_error_type`, если значение не равно нулю.

Другие основные type

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_nil`](../document.lm2#L6519):**

```lm2
document\binary\mpack\mpack_expect_nil(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-322)

Источник: [mpack-expect.c:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L320) · [mpack-expect.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L575) · [mpack-expect.h:578](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L578)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L578)


<a id="method-capi_2d6645d0c452875a"></a>
## `mpack_expect_raw_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_expect_raw_double ( mpack_reader_t * reader )
```

Считывает double как необработанный uint64_t. Базовое значение должно быть double, а не float или integer.

mpack_error_type, если базовое значение не double.

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_raw_double`](../document.lm2#L6451):**

```lm2
document\binary\mpack\mpack_expect_raw_double(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-250)

Источник: [mpack-expect.h:206](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L206) · [mpack-expect.h:212](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L212)


<a id="method-capi_a4c9af48cacde3dd"></a>
## `mpack_expect_raw_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_raw_float ( mpack_reader_t * reader )
```

Считывает float как необработанный uint32_t. Базовое значение должно быть float, а не double или integer.

mpack_error_type, если базовое значение не float.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_raw_float`](../document.lm2#L6429):**

```lm2
document\binary\mpack\mpack_expect_raw_float(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-240)

Источник: [mpack-expect.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L196) · [mpack-expect.h:202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L202)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L202)


<a id="method-capi_53a88264dfa354b5"></a>
## `mpack_expect_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_str ( mpack_reader_t * reader )
```

Считывает начало string, возвращая ее размер в byte.

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). mpack_done_str() , который должен вызываться после того, как все byte будут прочитаны.

В string разрешены byte NUL, проверки кодировки не выполняются.

mpack_error_type возникает, если значение не является string.

function Str, Bin и Ext

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_str`](../document.lm2#L6435):**

```lm2
document\binary\mpack\mpack_expect_str(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-491)

Источник: [mpack-expect.c:489](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L489) · [mpack-expect.h:925](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L925) · [mpack-expect.h:936](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L936)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L936)


<a id="method-capi_af21388162d283a7"></a>
## `mpack_expect_str_buf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `bufsize` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_str_buf ( mpack_reader_t * reader , char * buf , size_t bufsize )
```

Считывает string не более заданного размера, записывает ее в заданный buffer и возвращает ее размер в byte.

Это не добавляет нулевой терминатор! Используйте mpack_expect_cstr(), чтобы добавить нулевой терминатор.

В string разрешены byte NUL, проверки кодировки не выполняются.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_str_buf`](../document.lm2#L3946):**

```lm2
document\binary\mpack\mpack_expect_str_buf(input_reader input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-522)

Источник: [mpack-expect.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L938) · [mpack-expect.h:947](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L947)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_str_buf](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L947)


<a id="method-capi_b74af754eae42b81"></a>
## `mpack_expect_str_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Требуемая точная длина данных в байтах. † |

```c
MPACK_INLINE void mpack_expect_str_length ( mpack_reader_t * reader , uint32_t count )
```

Считывает начало string, вызывая ошибку, если ее длина не равна точно заданному количеству byte (без учета null terminator-терминатора).

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_str`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является string или если его длина не совпадает.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_str_length`](../document.lm2#L4441):**

```lm2
document\binary\mpack\mpack_expect_str_length(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997)

Источник: [mpack-expect.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L986) · [mpack-expect.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L997)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_str_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L997)


<a id="method-capi_bae4a17def543ac5"></a>
## `mpack_expect_str_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_expect_str_match ( mpack_reader_t * reader , const char * str , size_t length )
```

Считывает string, гарантируя, что она точно соответствует заданной string.

Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_str_match`](../document.lm2#L3599):**

```lm2
document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-688)

Источник: [mpack-expect.h:1002](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1002) · [mpack-expect.h:1008](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1008)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_str_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1008)


<a id="method-capi_566153917c9bf9ac"></a>
## `mpack_expect_str_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `uint32_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_str_max ( mpack_reader_t * reader , uint32_t maxsize )
```

Считывает начало string, вызывая ошибку, если ее длина не превышает заданного количества byte (не включая нуль-терминатор).

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_str`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type Если значение не является string.
mpack_error_too_big Если длина string в byte превышает заданный максимальный размер.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_str_max`](../document.lm2#L4492):**

```lm2
document\binary\mpack\mpack_expect_str_max(input_reader input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977)

Источник: [mpack-expect.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L966) · [mpack-expect.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_str_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L977)


<a id="method-capi_5fa7a2d8d2b5f434"></a>
## `mpack_expect_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

```c
void mpack_expect_tag ( mpack_reader_t * reader , mpack_tag_t tag )
```

Считывает заголовок object MessagePack (тег MPack), ожидая, что он точно соответствует данному тегу.

Если type является составным (т. е. является картой, array, string, двоичным type или type расширения), для получения содержащихся данных требуются дополнительные операции чтения, и после завершения должна быть вызвана соответствующая function Done.

mpack_error_type, если тег не соответствует

**Нативный результат:** `void`.

см.: mpack_read_bytes()
см.: mpack_done_array()
см.: mpack_done_map()
см.: mpack_done_str()
см.: mpack_done_bin()
см.: mpack_done_ext()

**Форма вызова [`mpack_expect_tag`](../document.lm2#L3875):**

```lm2
document\binary\mpack\mpack_expect_tag(input_reader input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-710)

Источник: [mpack-expect.h:1330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1330) · [mpack-expect.h:1347](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1347)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_tag](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1347)


<a id="method-capi_e1b2d28b4599b0a6"></a>
## `mpack_expect_timestamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_expect_timestamp ( mpack_reader_t * reader )
```

Считывает метку времени.

**Нативный результат:** `mpack_timestamp_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_expect_timestamp`](../document.lm2#L6361):**

```lm2
document\binary\mpack\mpack_expect_timestamp(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-345)

Источник: [mpack-expect.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L607) · [mpack-expect.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L612)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_timestamp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L612)


<a id="method-capi_3fc710510143c7a5"></a>
## `mpack_expect_timestamp_truncate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_expect_timestamp_truncate ( mpack_reader_t * reader )
```

Считывает метку времени в секундах, усекая наносекунды (если есть).

**Нативный результат:** `int64_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_expect_timestamp_truncate`](../document.lm2#L6298):**

```lm2
document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-361)

Источник: [mpack-expect.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L614) · [mpack-expect.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L619)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_timestamp_truncate](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L619)


<a id="method-capi_79f2e7587c7af157"></a>
## `mpack_expect_true`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_expect_true ( mpack_reader_t * reader )
```

Считывает boolean значение, повышая `mpack_error_type`, если его значение не `true.`.

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_true`](../document.lm2#L6525):**

```lm2
document\binary\mpack\mpack_expect_true(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-334)

Источник: [mpack-expect.h:587](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L587) · [mpack-expect.h:590](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L590)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L590)


<a id="method-capi_09bab1f53ec43ac3"></a>
## `mpack_expect_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t mpack_expect_u16 ( mpack_reader_t * reader )
```

Считывает 16-битное integer без знака.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_expect_u16`](../document.lm2#L6401):**

```lm2
document\binary\mpack\mpack_expect_u16(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-89)

Источник: [mpack-expect.h:79](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L79) · [mpack-expect.h:87](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L87)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L87)


<a id="method-capi_47fd46011a639476"></a>
## `mpack_expect_u16_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint16_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_expect_u16_max ( mpack_reader_t * reader , uint16_t max_value )
```

Считывает 16-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_expect_u16_max`](../document.lm2#L4392):**

```lm2
document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300)

Источник: [mpack-expect.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L292) · [mpack-expect.h:300](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u16_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L300)


<a id="method-capi_4bac13dc6229960b"></a>
## `mpack_expect_u16_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `uint16_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `uint16_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t mpack_expect_u16_range ( mpack_reader_t * reader , uint16_t min_value , uint16_t max_value )
```

Считывает 16-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_expect_u16_range`](../document.lm2#L4407):**

```lm2
document\binary\mpack\mpack_expect_u16_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-287)

Источник: [mpack-expect.h:234](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L234) · [mpack-expect.h:242](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L242)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u16_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L242)


<a id="method-capi_75d3b006576e23e5"></a>
## `mpack_expect_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_u32 ( mpack_reader_t * reader )
```

Считывает 32-битное integer без знака.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_u32`](../document.lm2#L6441):**

```lm2
document\binary\mpack\mpack_expect_u32(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-102)

Источник: [mpack-expect.h:89](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L89) · [mpack-expect.h:97](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L97)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L97)


<a id="method-capi_84737ce81f332b69"></a>
## `mpack_expect_u32_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint32_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_u32_max ( mpack_reader_t * reader , uint32_t max_value )
```

Считывает 32-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_u32_max`](../document.lm2#L4472):**

```lm2
document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312)

Источник: [mpack-expect.h:304](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L304) · [mpack-expect.h:312](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L312)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u32_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L312)


<a id="method-capi_f72275830625a29c"></a>
## `mpack_expect_u32_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `uint32_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `uint32_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_u32_range ( mpack_reader_t * reader , uint32_t min_value , uint32_t max_value )
```

Считывает 32-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_u32_range`](../document.lm2#L4556):**

```lm2
document\binary\mpack\mpack_expect_u32_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-288)

Источник: [mpack-expect.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L244) · [mpack-expect.h:252](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L252)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u32_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L252)


<a id="method-capi_a84ea7f7ebec7c62"></a>
## `mpack_expect_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_expect_u64 ( mpack_reader_t * reader )
```

Считывает 64-битное integer без знака.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_u64`](../document.lm2#L6457):**

```lm2
document\binary\mpack\mpack_expect_u64(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-115)

Источник: [mpack-expect.h:99](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L99) · [mpack-expect.h:107](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L107)


<a id="method-capi_b750c55b3350c29e"></a>
## `mpack_expect_u64_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint64_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_expect_u64_max ( mpack_reader_t * reader , uint64_t max_value )
```

Считывает 64-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_u64_max`](../document.lm2#L4569):**

```lm2
document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324)

Источник: [mpack-expect.h:316](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L316) · [mpack-expect.h:324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L324)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u64_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L324)


<a id="method-capi_f7491fc550158fc5"></a>
## `mpack_expect_u64_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `uint64_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `uint64_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_expect_u64_range ( mpack_reader_t * reader , uint64_t min_value , uint64_t max_value )
```

Считывает 64-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_u64_range`](../document.lm2#L4595):**

```lm2
document\binary\mpack\mpack_expect_u64_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-289)

Источник: [mpack-expect.h:254](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L254) · [mpack-expect.h:262](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L262)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u64_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L262)


<a id="method-capi_d570d5884efe3c5d"></a>
## `mpack_expect_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint8_t`.

```c
MPACK_SILENCE_WARNINGS_BEGIN MPACK_EXTERN_C_BEGIN uint8_t mpack_expect_u8 ( mpack_reader_t * reader )
```

Считывает 8-битное unsigned integer.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

Основные числовые function

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_expect_u8`](../document.lm2#L6467):**

```lm2
document\binary\mpack\mpack_expect_u8(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-76)

Источник: [mpack-expect.c:74](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L74) · [mpack-expect.h:69](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L69) · [mpack-expect.h:77](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L77)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L77)


<a id="method-capi_6403a3d0fc9843b4"></a>
## `mpack_expect_u8_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint8_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_expect_u8_max ( mpack_reader_t * reader , uint8_t max_value )
```

Считывает 8-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_expect_u8_max`](../document.lm2#L4608):**

```lm2
document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288)

Источник: [mpack-expect.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L280) · [mpack-expect.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L288)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u8_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L288)


<a id="method-capi_9054a6c98d5921b6"></a>
## `mpack_expect_u8_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `uint8_t` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `uint8_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t mpack_expect_u8_range ( mpack_reader_t * reader , uint8_t min_value , uint8_t max_value )
```

Считывает 8-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_expect_u8_range`](../document.lm2#L4623):**

```lm2
document\binary\mpack\mpack_expect_u8_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-286)

Источник: [mpack-expect.h:224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L224) · [mpack-expect.h:232](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L232)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_u8_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L232)


<a id="method-capi_fc299a26c547ba2b"></a>
## `mpack_expect_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint ( mpack_reader_t * reader )
```

Считывает unsigned int.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

Возвращает ноль в случае возникновения ошибки.

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_expect_uint`](../document.lm2#L6391):**

```lm2
document\binary\mpack\mpack_expect_uint(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509)

Источник: [mpack-expect.h:501](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L501) · [mpack-expect.h:509](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L509)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L509)


<a id="method-capi_628b53b4d678f805"></a>
## `mpack_expect_uint_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_expect_uint_match ( mpack_reader_t * reader , uint64_t value )
```

Считывает integer без знака, гарантируя, что оно точно соответствует заданному значению.

mpack_error_type возникает, если значение не может быть представлено как integer без знака или если оно не совсем соответствует заданному значению.

function сопоставления чисел

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_uint_match`](../document.lm2#L4580):**

```lm2
document\binary\mpack\mpack_expect_uint_match(input_reader input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-309)

Источник: [mpack-expect.c:307](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.c#L307) · [mpack-expect.h:550](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L550) · [mpack-expect.h:556](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L556)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_uint_match](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L556)


<a id="method-capi_02a4967853584783"></a>
## `mpack_expect_uint_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint_max ( mpack_reader_t * reader , unsigned int max_value )
```

Считывает unsigned integer, гарантируя, что оно не превышает `max_value.`.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

Возвращает 0 в случае возникновения ошибки.

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_expect_uint_max`](../document.lm2#L4379):**

```lm2
document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336)

Источник: [mpack-expect.h:328](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L328) · [mpack-expect.h:336](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L336)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_uint_max](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L336)


<a id="method-capi_9304db0c9d430523"></a>
## `mpack_expect_uint_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `min_value` | `uint` | Нижняя допустимая граница числового значения MessagePack. † |
| `max_value` | `uint` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint_range ( mpack_reader_t * reader , unsigned int min_value , unsigned int max_value )
```

Считывает integer без знака, гарантируя, что оно попадает в заданный диапазон.

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

Возвращает min_value в случае возникновения ошибки.

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_expect_uint_range`](../document.lm2#L4638):**

```lm2
document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-expect.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272)

Источник: [mpack-expect.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L264) · [mpack-expect.h:272](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L272)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_uint_range](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L272)


<a id="method-capi_d6ca39c32a2b0212"></a>
## `mpack_expect_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `bufsize` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_utf8 ( mpack_reader_t * reader , char * buf , size_t bufsize )
```

Считывает string в заданный buffer, проверяя, что она является допустимой string UTF-8 , и возвращает ее размер в byte.

Это не добавляет нулевой терминатор! Используйте mpack_expect_utf8_cstr(), чтобы добавить нулевой терминатор.

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

В string разрешены byte NUL (как и в UTF-8.)

. Поднимает mpack_error_too_big, если для string недостаточно места.
Вызывает mpack_error_type, если значение не является string или не является допустимой string UTF-8 .

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_utf8`](../document.lm2#L3954):**

```lm2
document\binary\mpack\mpack_expect_utf8(input_reader input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-542)

Источник: [mpack-expect.h:949](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L949) · [mpack-expect.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L964)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L964)


<a id="method-capi_fe8a49510e768682"></a>
## `mpack_expect_utf8_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |

```c
void mpack_expect_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

Считывает string в заданный buffer, проверяет, является ли она допустимой string UTF-8  без символов NUL, и добавляет в конец нулевой знак завершения.

Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с нулевым завершением.

Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
Вызывает mpack_error_type, если значение не является string или не является допустимой string UTF-8 .

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_utf8_cstr`](../document.lm2#L3990):**

```lm2
document\binary\mpack\mpack_expect_utf8_cstr(input_reader input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-626)

Источник: [mpack-expect.h:1019](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1019) · [mpack-expect.h:1030](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1030)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1030)


<a id="method-capi_56d5a1ef07d611bb"></a>
## `mpack_expect_utf8_cstr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `size_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_expect_utf8_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет ее правильность UTF-8  без null terminator и добавляет нулевой терминатор в конец. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

Длина string в byte, не включая нулевой знак-терминатор, будет записана в размер.

Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с нулевым завершением.

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен). Если вам нужен нулевой терминатор.

mpack_error_too_big Если string плюс нулевой знак-терминатор превышает заданный максимальный размер.
mpack_error_type Если значение не является string или содержит недопустимый UTF-8  или null terminator.

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_utf8_cstr_alloc`](../document.lm2#L4305):**

```lm2
document\binary\mpack\mpack_expect_utf8_cstr_alloc(input_reader input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-expect.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-674)

Источник: [mpack-expect.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1047) · [mpack-expect.h:1069](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1069)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_expect_utf8_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-expect.h#L1069)


<a id="method-capi_d71cbb29de71125c"></a>
## `mpack_finish_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_array ( mpack_writer_t * writer )
```

Завершает запись array.

Его следует вызывать только после соответствующего вызова mpack_start_array() и после записи содержимого array.

В режиме отладки (или если MPACK_WRITE_TRACKING не 0) будет отслеживаться запись, чтобы гарантировать запись правильного количества элементов.

**Нативный результат:** `void`.

см.: mpack_start_array()

**Форма вызова [`mpack_finish_array`](../document.lm2#L6786):**

```lm2
document\binary\mpack\mpack_finish_array(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-742)

Источник: [mpack-writer.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L731) · [mpack-writer.h:742](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L742)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7ccd7367ff5cd067"></a>
## `mpack_finish_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_bin ( mpack_writer_t * writer )
```

Завершает запись двоичного объекта.

Его следует вызывать только после соответствующего вызова mpack_start_bin() и после записи двоичных byte с помощью mpack_write_bytes().

Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество byte.

**Нативный результат:** `void`.

см.: mpack_start_bin()
см.: mpack_write_bytes()

**Форма вызова [`mpack_finish_bin`](../document.lm2#L6792):**

```lm2
document\binary\mpack\mpack_finish_bin(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1050)

Источник: [mpack-writer.h:1039](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1039) · [mpack-writer.h:1050](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1050)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2a8809877d0dec24"></a>
## `mpack_finish_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_ext ( mpack_writer_t * writer )
```

Завершает запись двоичного объекта расширенного type.

Его следует вызывать только после соответствующего вызова mpack_start_bin() и после записи двоичных byte с помощью mpack_write_bytes().

Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество byte.

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_start_ext()
см.: mpack_write_bytes()

**Форма вызова [`mpack_finish_ext`](../document.lm2#L6798):**

```lm2
document\binary\mpack\mpack_finish_ext(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1068)

Источник: [mpack-writer.h:1055](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1055) · [mpack-writer.h:1068](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1068)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9e61dcedef2fc997"></a>
## `mpack_finish_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_map ( mpack_writer_t * writer )
```

Заканчивает писать карту.

Его следует вызывать только после соответствующего вызова mpack_start_map() и после записи содержимого карты.

В режиме отладки (или если MPACK_WRITE_TRACKING не 0) будет отслеживаться запись, чтобы гарантировать запись правильного количества элементов.

**Нативный результат:** `void`.

см.: mpack_start_map()

**Форма вызова [`mpack_finish_map`](../document.lm2#L6804):**

```lm2
document\binary\mpack\mpack_finish_map(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-758)

Источник: [mpack-writer.h:747](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L747) · [mpack-writer.h:758](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9b51951e7af6ef4c"></a>
## `mpack_finish_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_str ( mpack_writer_t * writer )
```

Завершает запись string.

Его следует вызывать только после соответствующего вызова mpack_start_str() и после записи byte string с помощью mpack_write_bytes().

Это будет отслеживать записи, чтобы гарантировать запись правильного количества элементов.

**Нативный результат:** `void`.

см.: mpack_start_str()
см.: mpack_write_bytes()

**Форма вызова [`mpack_finish_str`](../document.lm2#L6810):**

```lm2
document\binary\mpack\mpack_finish_str(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1035)

Источник: [mpack-writer.h:1024](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1024) · [mpack-writer.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1035)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_614d576dd6da1bd1"></a>
## `mpack_finish_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
MPACK_INLINE void mpack_finish_type ( mpack_writer_t * writer , mpack_type_t type )
```

Завершает запись данного составного type.

Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество элементов или byte.

Ее можно вызвать с соответствующим type вместо соответствующей function mpack_finish_*(), если вы хотите завершить динамический type.

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_type`](../document.lm2#L5241):**

```lm2
document\binary\mpack\mpack_finish_type(input_writer input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1082)

Источник: [mpack-writer.h:1073](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1073) · [mpack-writer.h:1082](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1082)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ac084f2e86f8c33d"></a>
## `mpack_load_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `double`.

```c
MPACK_INLINE double mpack_load_double ( const char * p )
```

**Нативный результат:** `double`.

**Форма вызова [`mpack_load_double`](../document.lm2#L2600):**

```lm2
document\binary\mpack\mpack_load_double(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961)

Источник: [mpack-common.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L961)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L961)


<a id="method-capi_d6ad5b8b18ae7ae7"></a>
## `mpack_load_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `float`.

```c
MPACK_INLINE float mpack_load_float ( const char * p )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_load_float`](../document.lm2#L2609):**

```lm2
document\binary\mpack\mpack_load_float(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948)

Источник: [mpack-common.h:948](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L948)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L948)


<a id="method-capi_ea1d35da5185199d"></a>
## `mpack_load_i16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_load_i16 ( const char * p )
```

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_load_i16`](../document.lm2#L2618):**

```lm2
document\binary\mpack\mpack_load_i16(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939)

Источник: [mpack-common.h:939](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L939)


<a id="method-capi_81dc0dbe66d1c079"></a>
## `mpack_load_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_load_i32 ( const char * p )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_load_i32`](../document.lm2#L2627):**

```lm2
document\binary\mpack\mpack_load_i32(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940)

Источник: [mpack-common.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L940)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L940)


<a id="method-capi_807438a07dbf2212"></a>
## `mpack_load_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_load_i64 ( const char * p )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_load_i64`](../document.lm2#L2636):**

```lm2
document\binary\mpack\mpack_load_i64(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941)

Источник: [mpack-common.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L941)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L941)


<a id="method-capi_596d455ce88dd80c"></a>
## `mpack_load_i8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_load_i8 ( const char * p )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_load_i8`](../document.lm2#L2645):**

```lm2
document\binary\mpack\mpack_load_i8(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938)

Источник: [mpack-common.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L938)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L938)


<a id="method-capi_ee5b3617036a9f8a"></a>
## `mpack_load_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_load_u16 ( const char * p )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_load_u16`](../document.lm2#L2654):**

```lm2
document\binary\mpack\mpack_load_u16(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851)

Источник: [mpack-common.h:851](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L851)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L851)


<a id="method-capi_fabc9d138d370636"></a>
## `mpack_load_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_load_u32 ( const char * p )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_load_u32`](../document.lm2#L2663):**

```lm2
document\binary\mpack\mpack_load_u32(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862)

Источник: [mpack-common.h:862](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L862)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L862)


<a id="method-capi_ea2de03725d4048e"></a>
## `mpack_load_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_load_u64 ( const char * p )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_load_u64`](../document.lm2#L2672):**

```lm2
document\binary\mpack\mpack_load_u64(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875)

Источник: [mpack-common.h:875](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L875)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L875)


<a id="method-capi_64e6d84257f9a2fe"></a>
## `mpack_load_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_load_u8 ( const char * p )
```

Помощники для выполнения невыровненных сетевых загрузок и сохранений по произвольным address. Встроенные функции подкачки byte используются, если они доступны и повышают производительность.

Они останутся общедоступными в API, поэтому не стесняйтесь использовать их для других целей, но они недокументированы.

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_load_u8`](../document.lm2#L2683):**

```lm2
document\binary\mpack\mpack_load_u8(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847)

Источник: [mpack-common.h:838](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L838) · [mpack-common.h:847](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L847)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_load_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L847)


<a id="method-capi_7f3c487420302135"></a>
## `mpack_memcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const_void_ptr` | Одна из двух областей байтов для лексикографического сравнения. † |
| `s2` | `const_void_ptr` | Одна из двух областей байтов для лексикографического сравнения. † |
| `n` | `size_t` | Число байтов для сравнения, копирования, перемещения или заполнения. † |

**Тип результата LMX:** `int`.

```c
int mpack_memcmp ( const void * s1 , const void * s2 , size_t n )
```

Если у нас нет этих function stdlib, нам нужно определить их самостоятельно. В любом случае мы даем им имена в нижнем регистре, чтобы сделать код немного удобнее.

Нижеприведенное адаптировано из викибука C:
https://en.wikibooks.org/wiki/C_Programming/Strings

**Нативный результат:** `int`.

**Форма вызова [`mpack_memcmp`](../document.lm2#L2876):**

```lm2
document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-143)

Источник: [mpack-platform.c:139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.c#L139) · [mpack-platform.h:1744](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1744) · [mpack-platform.h:1750](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1750)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c28efe8fadb386c2"></a>
## `mpack_memcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `void_ptr_MPACK_RESTRICT` | Область байтов назначения. † |
| `s2` | `const_void_ptr_MPACK_RESTRICT` | Исходная область байтов. † |
| `n` | `size_t` | Число байтов для сравнения, копирования, перемещения или заполнения. † |

**Тип результата LMX:** `@`.

```c
void * mpack_memcpy ( void * MPACK_RESTRICT s1 , const void * MPACK_RESTRICT s2 , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_memcpy`](../document.lm2#L5524):**

```lm2
document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-157)

Источник: [mpack-platform.h:1756](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1756)

**По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2fcbb0bef9570f2f"></a>
## `mpack_memmove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@` | Область байтов назначения. † |
| `s2` | `const_void_ptr` | Исходная область байтов. † |
| `n` | `size_t` | Число байтов для сравнения, копирования, перемещения или заполнения. † |

**Тип результата LMX:** `@`.

```c
void * mpack_memmove ( void * s1 , const void * s2 , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_memmove`](../document.lm2#L3321):**

```lm2
document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-167)

Источник: [mpack-platform.h:1762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1762)

**По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_be280d428c24c804"></a>
## `mpack_memset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@` | Область байтов для заполнения. † |
| `c` | `int` | Значение, преобразуемое в байт и повторяемое во всей области. † |
| `n` | `size_t` | Число байтов для сравнения, копирования, перемещения или заполнения. † |

**Тип результата LMX:** `@`.

```c
void * mpack_memset ( void * s , int c , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_memset`](../document.lm2#L3335):**

```lm2
document\binary\mpack\mpack_memset(input_s input_c input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-183)

Источник: [mpack-platform.h:1768](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1768)

**По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9ba97b3760a75dc0"></a>
## `mpack_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `@mpack_node_data_t` | Данные разобранного узла: тип MessagePack и скалярное значение либо ссылки на дочерние узлы. † |

**Тип результата LMX:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_node ( mpack_tree_t * tree , mpack_node_data_t * data )
```

внутренние function

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node`](../document.lm2#L4894):**

```lm2
document\binary\mpack\mpack_node(input_tree input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277)

Источник: [mpack-node.h:275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L275) · [mpack-node.h:277](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L277)


<a id="method-capi_79df40cf6e596f3c"></a>
## `mpack_node_array_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `index` | `size_t` | Индекс элемента массива, начиная с нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_array_at ( mpack_node_t node , size_t index )
```

Возвращает узел данного array по заданному index. Если узел не является array, возникает `mpack_error_type` и возвращается нулевой узел. Если данный index выходит за пределы, возникает `mpack_error_data` и возвращается нулевой узел.

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node_array_at`](../document.lm2#L3168):**

```lm2
document\binary\mpack\mpack_node_array_at(input_node input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2347)

Источник: [mpack-node.h:1241](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1241) · [mpack-node.h:1247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_array_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1247)


<a id="method-capi_7dae45329ca425ed"></a>
## `mpack_node_array_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_array_length ( mpack_node_t node )
```

Возвращает длину данного узла array. Вызывает mpack_error_type и возвращает 0, если данный узел не является array.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_array_length`](../document.lm2#L5764):**

```lm2
document\binary\mpack\mpack_node_array_length(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2335)

Источник: [mpack-node.h:1235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1235) · [mpack-node.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_array_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1239)


<a id="method-capi_93f14c8e733b5d77"></a>
## `mpack_node_bin_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_node_bin_data ( mpack_node_t node )
```

Возвращает pointer на данные, содержащиеся в этом узле интервала.

pointer действителен, пока действительны данные, лежащие в основе дерева.

Если этот узел не является контейнером, возникает `mpack_error_type` и возвращается `NULL`.

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_node_bin_data`](../document.lm2#L5576):**

```lm2
document\binary\mpack\mpack_node_bin_data(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2313)

Источник: [mpack-node.h:1037](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1037) · [mpack-node.h:1045](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_bin_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1045)


<a id="method-capi_af3c39b2306fc97e"></a>
## `mpack_node_bin_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_bin_size ( mpack_node_t node )
```

Возвращает количество byte в данном узле интервала.

Это возвращает ноль, если дерево находится в состоянии ошибки.

Если этот узел не является интервалом, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_bin_size`](../document.lm2#L5770):**

```lm2
document\binary\mpack\mpack_node_bin_size(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2324)

Источник: [mpack-node.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L974) · [mpack-node.h:981](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_bin_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L981)


<a id="method-capi_ce02b7a2c86b3c41"></a>
## `mpack_node_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_bool ( mpack_node_t node )
```

Возвращает значение bool узла. Если этот узел имеет неправильный type, возвращается false и возникает mpack_error_type.

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_bool`](../document.lm2#L5741):**

```lm2
document\binary\mpack\mpack_node_bool(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1970)

Источник: [mpack-node.h:733](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L733) · [mpack-node.h:737](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L737)


<a id="method-capi_b2b9103f80b2e8fb"></a>
## `mpack_node_check_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел string для тестирования |

```c
void mpack_node_check_utf8 ( mpack_node_t node )
```

Проверяет, что данный узел содержит действительную string UTF-8 .

Если string недействительна, это сигнализирует об ошибке, которая приведет к тому, что последующие вызовы mpack_node_str() вернут NULL, а mpack_node_strlen() вернут ноль. Таким образом, вы можете проверить узел на наличие ошибок сразу после вызова этого или вы можете вызвать эти function, чтобы в любом случае использовать данные и проверить наличие ошибок позже.

mpack_error_type Если этот узел не является string или не содержит допустимых function данных UTF-8.

Node

**Нативный результат:** `void`.

см.: mpack_node_str()
см.: mpack_node_strlen()

**Форма вызова [`mpack_node_check_utf8`](../document.lm2#L5873):**

```lm2
document\binary\mpack\mpack_node_check_utf8(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1488)

Источник: [mpack-node.c:1484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1484) · [mpack-node.h:923](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L923) · [mpack-node.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L938)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_check_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L938)


<a id="method-capi_cb484e513fece29f"></a>
## `mpack_node_check_utf8_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел string для тестирования |

```c
void mpack_node_check_utf8_cstr ( mpack_node_t node )
```

Проверяет, что данный узел содержит действительную string UTF-8  без byte NUL.

При этом не проверяется наличие в string нулевого терминатора! Он только проверяет, может ли string быть безопасно представлена как C-string, путем добавления нулевого терминатора.
(Если string уже содержит нуль-терминатор, это будет сигнализировать об ошибке.)

Это выполняется автоматически другими вспомогательными function UTF-8 cstr. Вызовите это только в том случае, если вы собираетесь напрямую делать с данными что-то еще, но при этом хотите убедиться, что они будут действительными как string UTF-8 C.

mpack_error_type Если этот узел не является string, не содержит допустимого UTF-8,
 или содержит byte NUL.

**Нативный результат:** `void`.

см.: mpack_node_str()
см.: mpack_node_strlen()
см.: mpack_node_copy_utf8_cstr()
см.: mpack_node_utf8_cstr_alloc()

**Форма вызова [`mpack_node_check_utf8_cstr`](../document.lm2#L5879):**

```lm2
document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1496)

Источник: [mpack-node.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L940) · [mpack-node.h:961](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_check_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L961)


<a id="method-capi_00d8b877bd248087"></a>
## `mpack_node_child`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `child` | `size_t` | Смещение дочернего узла в данных потомков родительского узла. † |

**Тип результата LMX:** `@mpack_node_data_t`.

```c
MPACK_INLINE mpack_node_data_t * mpack_node_child ( mpack_node_t node , size_t child )
```

**Нативный результат:** `mpack_node_data_t *`.

**Форма вызова [`mpack_node_child`](../document.lm2#L3154):**

```lm2
document\binary\mpack\mpack_node_child(input_node input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284)

Источник: [mpack-node.h:284](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_child](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L284)


<a id="method-capi_ffdfde5972b41143"></a>
## `mpack_node_copy_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Строковый узел, из которого копируются данные |
| `buffer` | `@char` | buffer, в который можно скопировать string узла. |
| `size` | `size_t` | Размер данного buffer |

```c
void mpack_node_copy_cstr ( mpack_node_t node , char * buffer , size_t size )
```

Проверяет, что данный узел содержит string без byte NUL, копирует string в заданный buffer и добавляет нулевой признак завершения.

Если этот узел не имеет строкового type, возникает `mpack_error_type`. Если string не подходит, выдается `mpack_error_data`.

Если произойдет какая-либо ошибка, buffer будет содержать пустую string с нулевым завершением.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_copy_cstr`](../document.lm2#L3133):**

```lm2
document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1555)

Источник: [mpack-node.h:1077](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1077) · [mpack-node.h:1090](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_copy_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1090)


<a id="method-capi_c8a4f37271c30ed7"></a>
## `mpack_node_copy_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Строковый узел, из которого копируются данные |
| `buffer` | `@char` | buffer, в который копируются byte узла. |
| `bufsize` | `size_t` | Размер данного buffer |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_copy_data ( mpack_node_t node , char * buffer , size_t bufsize )
```

Копирует byte, содержащиеся в этом узле, в заданный buffer, возвращая количество byte в узле.

mpack_error_type Если этот узел не является type str, bin или ext mpack_error_too_big Если string не помещается в заданный buffer

**Результат:** Число byte в узле или ноль в случае возникновения ошибки.

**Форма вызова [`mpack_node_copy_data`](../document.lm2#L3109):**

```lm2
document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1504)

Источник: [mpack-node.h:1047](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1047) · [mpack-node.h:1060](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_copy_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1060)


<a id="method-capi_8f9c982eb98e40a3"></a>
## `mpack_node_copy_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Строковый узел, из которого копируются данные |
| `buffer` | `@char` | buffer, в который копируются byte узла. |
| `bufsize` | `size_t` | Размер данного buffer |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_copy_utf8 ( mpack_node_t node , char * buffer , size_t bufsize )
```

Проверяет, что данный узел содержит действительную string UTF-8 , и копирует string в заданный buffer, возвращая количество byte в string.

mpack_error_type Если этот узел не является string mpack_error_too_big Если string не помещается в заданный buffer

**Результат:** Число byte в узле или ноль в случае возникновения ошибки.

**Форма вызова [`mpack_node_copy_utf8`](../document.lm2#L3119):**

```lm2
document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1529)

Источник: [mpack-node.h:1062](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1062) · [mpack-node.h:1075](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_copy_utf8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1075)


<a id="method-capi_480aa80db5d7062f"></a>
## `mpack_node_copy_utf8_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Строковый узел, из которого копируются данные |
| `buffer` | `@char` | buffer, в который можно скопировать string узла. |
| `size` | `size_t` | Размер данного buffer |

```c
void mpack_node_copy_utf8_cstr ( mpack_node_t node , char * buffer , size_t size )
```

Проверяет, что данный узел содержит действительную string UTF-8  без byte NUL, копирует string в заданный buffer и добавляет нулевой признак завершения.

Если этот узел не имеет строкового type, возникает `mpack_error_type`. Если string не подходит, выдается `mpack_error_data`.

Если произойдет какая-либо ошибка, buffer будет содержать пустую string с нулевым завершением.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_copy_utf8_cstr`](../document.lm2#L3142):**

```lm2
document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1589)

Источник: [mpack-node.h:1092](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1092) · [mpack-node.h:1105](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_copy_utf8_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1105)


<a id="method-capi_8d0c2fe08085358d"></a>
## `mpack_node_cstr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел, из которого можно выделить и скопировать строковые данные. |
| `maxsize` | `size_t` | Максимальный размер для выделения, включая нулевой терминатор. |

**Тип результата LMX:** `@char`.

```c
char * mpack_node_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

Выделяет новую string с нулевым завершением с помощью MPACK_MALLOC() со string, содержащейся в этом узле.

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_type Если этот узел не является string или содержит byte NUL mpack_error_too_big Если размер string плюс нулевой знак-терминатор превышает заданный максимальный размер mpack_error_memory Если произошел сбой выделения

**Результат:** Выделенная string или NULL в случае возникновения ошибки.

**Форма вызова [`mpack_node_cstr_alloc`](../document.lm2#L3195):**

```lm2
document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1654)

Источник: [mpack-node.h:1127](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1127) · [mpack-node.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1144)


<a id="method-capi_f4196c915908a2a7"></a>
## `mpack_node_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_node_data ( mpack_node_t node )
```

Возвращает pointer на данные, содержащиеся в этом узле.

NULL возвращается.

**Нативный результат:** `const char *`.

Примечание. string не завершаются нулем! Используйте одну из function cstr для получения string, завершающейся нулем.

pointer действителен, пока действительны данные, лежащие в основе дерева.

Если этот узел не принадлежит к str, bin или ext, возникает `mpack_error_type`, и
см.: mpack_node_copy_cstr()
см.: mpack_node_cstr_alloc()
см.: mpack_node_utf8_cstr_alloc()

**Форма вызова [`mpack_node_data`](../document.lm2#L5582):**

```lm2
document\binary\mpack\mpack_node_data(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2297)

Источник: [mpack-node.h:1020](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1020) · [mpack-node.h:1035](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1035)


<a id="method-capi_ccd7288e2051b7f7"></a>
## `mpack_node_data_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел, из которого можно выделить и скопировать данные |
| `maxsize` | `size_t` | Максимальный размер для выделения |

**Тип результата LMX:** `@char`.

```c
char * mpack_node_data_alloc ( mpack_node_t node , size_t maxsize )
```

Выделяет новый фрагмент данных с помощью MPACK_MALLOC() с byte, содержащимися в этом узле.

Выделенные данные должны быть освобождены с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_type Если этот узел не имеет type str, bin или ext mpack_error_too_big Если размер данных превышает заданный максимальный размер mpack_error_memory Если происходит сбой выделения

**Результат:** Выделенные данные или NULL в случае возникновения ошибки.

**Форма вызова [`mpack_node_data_alloc`](../document.lm2#L3203):**

```lm2
document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1624)

Источник: [mpack-node.h:1108](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1108) · [mpack-node.h:1125](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_data_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1125)


<a id="method-capi_20f98a896add7a56"></a>
## `mpack_node_data_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_data_len ( mpack_node_t node )
```

Возвращает длину заданного узла str, bin или ext.

Это возвращает ноль, если дерево находится в состоянии ошибки.

Если этот узел не является строкой, bin или ext, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_node_data_len`](../document.lm2#L5814):**

```lm2
document\binary\mpack\mpack_node_data_len(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2258)

Источник: [mpack-node.h:983](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L983) · [mpack-node.h:991](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_data_len](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L991)


<a id="method-capi_6aac51c75d0f5278"></a>
## `mpack_node_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `double`.

```c
double mpack_node_double ( mpack_node_t node )
```

Возвращает значение double узла. Базовое значение может быть integer float или double; значение преобразуется в double.

mpack_error_type, если базовое значение не является integer float, double or.

**Нативный результат:** `double`.

Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

**Форма вызова [`mpack_node_double`](../document.lm2#L5599):**

```lm2
document\binary\mpack\mpack_node_double(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2173)

Источник: [mpack-node.h:831](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L831) · [mpack-node.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L840)


<a id="method-capi_6bb53feff265e377"></a>
## `mpack_node_double_strict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `double`.

```c
double mpack_node_double_strict ( mpack_node_t node )
```

Возвращает значение double узла. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

mpack_error_type, если базовое значение не является float или double.

**Нативный результат:** `double`.

**Форма вызова [`mpack_node_double_strict`](../document.lm2#L5606):**

```lm2
document\binary\mpack\mpack_node_double_strict(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2205)

Источник: [mpack-node.h:854](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L854) · [mpack-node.h:860](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_double_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L860)


<a id="method-capi_16ca5f6cda78d682"></a>
## `mpack_node_enum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел |
| `strings` | `const_char_ptr_array_parameter` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_enum ( mpack_node_t node , const char * strings [ ] , size_t count )
```

Ищет в заданном array string string, соответствующую данному узлу, и возвращает ее index.

Если узел не соответствует ни одной из заданных string, помечается mpack_error_type. Используйте mpack_node_enum_optional(), если вы хотите разрешить значения, отличные от заданных string.

Если возникает какая-либо ошибка или дерево находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

**Результат:** index совпавшей string или `count` в случае ошибки.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`mpack_node_enum`](../document.lm2#L2953):**

```lm2
document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1927)

Источник: [mpack-node.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1167) · [mpack-node.h:1195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_enum](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1195)


<a id="method-capi_6f94fe316114a355"></a>
## `mpack_node_enum_optional`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел |
| `strings` | `const_char_ptr_array_parameter` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_enum_optional ( mpack_node_t node , const char * strings [ ] , size_t count )
```

Ищет в заданном array string string, соответствующую данному узлу, возвращая его index или `count`, если ни одна string не соответствует.

Если значение не является string или не соответствует ни одной из заданных string, возвращается `count` и ошибка не помечается.

Если возникает какая-либо ошибка или дерево находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

**Результат:** index совпавшей string или `count` в случае ошибки.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`mpack_node_enum_optional`](../document.lm2#L2963):**

```lm2
document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1901)

Источник: [mpack-node.h:1197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1197) · [mpack-node.h:1224](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_enum_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1224)


<a id="method-capi_530e32f60811d25b"></a>
## `mpack_node_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_node_error ( mpack_node_t node )
```

Возвращает состояние ошибки дерева узла.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_node_error`](../document.lm2#L5700):**

```lm2
document\binary\mpack\mpack_node_error(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619)

Источник: [mpack-node.h:616](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L616) · [mpack-node.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L619)


<a id="method-capi_16da897cde454de5"></a>
## `mpack_node_exttype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_node_exttype ( mpack_node_t node )
```

Возвращает type расширения данного узла ext.

Это возвращает ноль, если дерево находится в состоянии ошибки.

**Нативный результат:** `int8_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_node_exttype`](../document.lm2#L5683):**

```lm2
document\binary\mpack\mpack_node_exttype(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2246)

Источник: [mpack-node.h:964](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L964) · [mpack-node.h:971](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_exttype](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L971)


<a id="method-capi_164f4814c9a716d7"></a>
## `mpack_node_false`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_false ( mpack_node_t node )
```

Проверяет, имеет ли данный узел type bool со значением false, в противном случае вызывает mpack_error_type.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_false`](../document.lm2#L5885):**

```lm2
document\binary\mpack\mpack_node_false(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1986)

Источник: [mpack-node.h:745](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L745) · [mpack-node.h:749](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L749)


<a id="method-capi_287311ae38ac5d6a"></a>
## `mpack_node_flag_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_node_flag_error ( mpack_node_t node , mpack_error_t error )
```

Помещает дерево узла в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если дерево уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

Различные function узла

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_flag_error`](../document.lm2#L3052):**

```lm2
document\binary\mpack\mpack_node_flag_error(input_node input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1249)

Источник: [mpack-node.c:1245](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1245) · [mpack-node.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L604) · [mpack-node.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_flag_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L614)


<a id="method-capi_af0b15b7790bbe91"></a>
## `mpack_node_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `float`.

```c
float mpack_node_float ( mpack_node_t node )
```

Возвращает значение float узла. Базовое значение может быть integer float или double; значение преобразуется в float.

mpack_error_type, если базовое значение не является integer float, double or.

**Нативный результат:** `float`.

Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

**Форма вызова [`mpack_node_float`](../document.lm2#L5617):**

```lm2
document\binary\mpack\mpack_node_float(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2148)

Источник: [mpack-node.h:818](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L818) · [mpack-node.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L827)


<a id="method-capi_4b04ad0b331df716"></a>
## `mpack_node_float_strict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `float`.

```c
float mpack_node_float_strict ( mpack_node_t node )
```

Возвращает значение float узла. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

mpack_error_type, если базовое значение не float.

**Нативный результат:** `float`.

**Форма вызова [`mpack_node_float_strict`](../document.lm2#L5624):**

```lm2
document\binary\mpack\mpack_node_float_strict(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2192)

Источник: [mpack-node.h:844](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L844) · [mpack-node.h:850](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_float_strict](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L850)


<a id="method-capi_a7ed9dadfaab1940"></a>
## `mpack_node_i16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int16_t`.

```c
int16_t mpack_node_i16 ( mpack_node_t node )
```

Возвращает значение узла со знаком 16-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_node_i16`](../document.lm2#L5645):**

```lm2
document\binary\mpack\mpack_node_i16(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2039)

Источник: [mpack-node.h:769](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L769) · [mpack-node.h:773](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L773)


<a id="method-capi_7630c3d72d5f80c0"></a>
## `mpack_node_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpack_node_i32 ( mpack_node_t node )
```

Возвращает значение узла со знаком 32-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_node_i32`](../document.lm2#L5656):**

```lm2
document\binary\mpack\mpack_node_i32(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2071)

Источник: [mpack-node.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L781) · [mpack-node.h:785](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L785)


<a id="method-capi_12a442d19496eb1d"></a>
## `mpack_node_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_node_i64 ( mpack_node_t node )
```

Возвращает значение узла со знаком 64-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_node_i64`](../document.lm2#L5667):**

```lm2
document\binary\mpack\mpack_node_i64(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2102)

Источник: [mpack-node.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L793) · [mpack-node.h:797](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L797)


<a id="method-capi_ae4c26f8b0f7656c"></a>
## `mpack_node_i8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_node_i8 ( mpack_node_t node )
```

Возвращает значение узла со знаком 8-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_node_i8`](../document.lm2#L5690):**

```lm2
document\binary\mpack\mpack_node_i8(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2007)

Источник: [mpack-node.h:757](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L757) · [mpack-node.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L761)


<a id="method-capi_cd7a806da6e72490"></a>
## `mpack_node_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int`.

```c
int mpack_node_int ( mpack_node_t node )
```

Возвращает значение int узла.

Возвращает ноль в случае возникновения ошибки.

mpack_error_type Если узел не является integer type или не входит в диапазон int

**Нативный результат:** `int`.

**Форма вызова [`mpack_node_int`](../document.lm2#L5634):**

```lm2
document\binary\mpack\mpack_node_int(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2132)

Источник: [mpack-node.h:808](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L808) · [mpack-node.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L815)


<a id="method-capi_80aa5a21cf072030"></a>
## `mpack_node_is_missing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_is_missing ( mpack_node_t node )
```

Возвращает true, если данный handle узла указывает на отсутствующий узел; ложь в противном случае.

Чтобы убедиться, что узел отсутствует, и в противном случае отметить ошибку, используйте mpack_node_missing().

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_is_missing`](../document.lm2#L5747):**

```lm2
document\binary\mpack\mpack_node_is_missing(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1948)

Источник: [mpack-node.h:709](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L709) · [mpack-node.h:715](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_is_missing](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L715)


<a id="method-capi_e215a315c702297c"></a>
## `mpack_node_is_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_is_nil ( mpack_node_t node )
```

Возвращает true, если данный узел является нулевым узлом; ложь в противном случае.

Чтобы гарантировать, что узел равен нулю, и в противном случае пометить ошибку, используйте mpack_node_nil().

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_is_nil`](../document.lm2#L5753):**

```lm2
document\binary\mpack\mpack_node_is_nil(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1940)

Источник: [mpack-node.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L701) · [mpack-node.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_is_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L707)


<a id="method-capi_7aee2ef055431f3a"></a>
## `mpack_node_map_contains_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_cstr ( mpack_node_t node , const char * cstr )
```

Возвращает true, если данная карта узлов содержит ровно одну запись с заданным строковым ключом, завершающимся нулем.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_cstr`](../document.lm2#L2937):**

```lm2
document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1896)

Источник: [mpack-node.h:1444](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1444) · [mpack-node.h:1454](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_contains_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1454)


<a id="method-capi_49d24221fa5ea29c"></a>
## `mpack_node_map_contains_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `int64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_int ( mpack_node_t node , int64_t num )
```

Возвращает true, если данная карта узла содержит ровно одну запись с заданным integer ключом.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_int`](../document.lm2#L3040):**

```lm2
document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1884)

Источник: [mpack-node.h:1408](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1408) · [mpack-node.h:1418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_contains_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1418)


<a id="method-capi_9b48f7ccf16fea57"></a>
## `mpack_node_map_contains_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина строкового ключа в байтах, без завершающего нуля. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_str ( mpack_node_t node , const char * str , size_t length )
```

Возвращает true, если данная карта узла содержит ровно одну запись с заданным строковым ключом.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_str`](../document.lm2#L3004):**

```lm2
document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1892)

Источник: [mpack-node.h:1432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1432) · [mpack-node.h:1442](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_contains_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1442)


<a id="method-capi_cc8771a224cf82b3"></a>
## `mpack_node_map_contains_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `uint64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_uint ( mpack_node_t node , uint64_t num )
```

Возвращает true, если данная карта узла содержит ровно одну запись с данным integer ключом без знака.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_uint`](../document.lm2#L3247):**

```lm2
document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1888)

Источник: [mpack-node.h:1420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1420) · [mpack-node.h:1430](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_contains_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1430)


<a id="method-capi_e1688af0beb96e2f"></a>
## `mpack_node_map_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_map_count ( mpack_node_t node )
```

Возвращает количество пар ключ/значение в данном узле карты. Вызывает mpack_error_type и возвращает 0, если данный узел не является картой.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_map_count`](../document.lm2#L5777):**

```lm2
document\binary\mpack\mpack_node_map_count(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2364)

Источник: [mpack-node.h:1249](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1249) · [mpack-node.h:1253](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1253)


<a id="method-capi_62e5d3015c2fde2a"></a>
## `mpack_node_map_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr ( mpack_node_t node , const char * cstr )
```

Возвращает узел значения в данной карте для заданного строкового ключа, завершающегося нулем.

Ключ должен существовать на карте. Используйте mpack_node_map_cstr_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_cstr`](../document.lm2#L2915):**

```lm2
document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1874)

Источник: [mpack-node.h:1374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1374) · [mpack-node.h:1389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1389)


<a id="method-capi_5dbf72629ba11efd"></a>
## `mpack_node_map_cstr_optional`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr_optional ( mpack_node_t node , const char * cstr )
```

Возвращает узел значения в данной карте для заданного строкового ключа, завершающегося нулем, или отсутствующий узел, если карта не содержит заданный ключ.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

см.: mpack_node_is_missing()

**Форма вызова [`mpack_node_map_cstr_optional`](../document.lm2#L2925):**

```lm2
document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1879)

Источник: [mpack-node.h:1391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1391) · [mpack-node.h:1406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_cstr_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1406)


<a id="method-capi_267a029e11ae0277"></a>
## `mpack_node_map_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `int64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int ( mpack_node_t node , int64_t num )
```

Возвращает узел значения в данной карте для данного integer ключа.

Ключ должен существовать на карте. Используйте mpack_node_map_int_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_int`](../document.lm2#L3018):**

```lm2
document\binary\mpack\mpack_node_map_int(input_node input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1850)

Источник: [mpack-node.h:1275](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1275) · [mpack-node.h:1289](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1289)


<a id="method-capi_14c75f56627f68b5"></a>
## `mpack_node_map_int_optional`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `int64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int_optional ( mpack_node_t node , int64_t num )
```

Возвращает узел значения в данной карте для данного integer ключа или отсутствующий узел, если карта не содержит заданный ключ.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

см.: mpack_node_is_missing()

**Форма вызова [`mpack_node_map_int_optional`](../document.lm2#L3028):**

```lm2
document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1854)

Источник: [mpack-node.h:1291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1291) · [mpack-node.h:1306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_int_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1306)


<a id="method-capi_50280feed42a49a1"></a>
## `mpack_node_map_key_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `index` | `size_t` | Индекс пары ключ–значение в карте, начиная с нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_key_at ( mpack_node_t node , size_t index )
```

Возвращает ключевой узел на данной карте по заданному index.

В случае ошибки возвращается нулевой узел.

mpack_error_type, если узел не является картой. mpack_error_data, если данный index выходит за пределы.

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node_map_key_at`](../document.lm2#L3175):**

```lm2
document\binary\mpack\mpack_node_map_key_at(input_node input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2394)

Источник: [mpack-node.h:1255](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1255) · [mpack-node.h:1263](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_key_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1263)


<a id="method-capi_be5967df3d5709d6"></a>
## `mpack_node_map_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина строкового ключа в байтах, без завершающего нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str ( mpack_node_t node , const char * str , size_t length )
```

Возвращает узел значения в данной карте для данного строкового ключа.

Ключ должен существовать на карте. Используйте mpack_node_map_str_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_str`](../document.lm2#L2979):**

```lm2
document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1866)

Источник: [mpack-node.h:1341](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1341) · [mpack-node.h:1355](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1355)


<a id="method-capi_3bc6b4d00a11c600"></a>
## `mpack_node_map_str_optional`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина строкового ключа в байтах, без завершающего нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str_optional ( mpack_node_t node , const char * str , size_t length )
```

Возвращает узел значения в данной карте для данного строкового ключа или отсутствующий узел, если карта не содержит заданный ключ.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

см.: mpack_node_is_missing()

**Форма вызова [`mpack_node_map_str_optional`](../document.lm2#L2990):**

```lm2
document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1870)

Источник: [mpack-node.h:1357](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1357) · [mpack-node.h:1372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_str_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1372)


<a id="method-capi_29dfc06e65708c01"></a>
## `mpack_node_map_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `uint64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint ( mpack_node_t node , uint64_t num )
```

Возвращает узел значения в данной карте для данного integer ключа без знака.

Ключ должен существовать на карте. Используйте mpack_node_map_uint_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_uint`](../document.lm2#L3225):**

```lm2
document\binary\mpack\mpack_node_map_uint(input_node input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1858)

Источник: [mpack-node.h:1308](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1308) · [mpack-node.h:1322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1322)


<a id="method-capi_52ed19c92f1e2d73"></a>
## `mpack_node_map_uint_optional`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `uint64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint_optional ( mpack_node_t node , uint64_t num )
```

Возвращает узел значения в данной карте для данного integer ключа без знака или отсутствующий узел, если карта не содержит заданный ключ.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

см.: mpack_node_is_missing()

**Форма вызова [`mpack_node_map_uint_optional`](../document.lm2#L3235):**

```lm2
document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1862)

Источник: [mpack-node.h:1324](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1324) · [mpack-node.h:1339](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_uint_optional](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1339)


<a id="method-capi_7e696fc0231a534e"></a>
## `mpack_node_map_value_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `index` | `size_t` | Индекс пары ключ–значение в карте, начиная с нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_value_at ( mpack_node_t node , size_t index )
```

Возвращает узел значения на данной карте по заданному index.

В случае ошибки возвращается нулевой узел.

mpack_error_type, если узел не является картой. mpack_error_data, если данный index выходит за пределы.

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node_map_value_at`](../document.lm2#L3182):**

```lm2
document\binary\mpack\mpack_node_map_value_at(input_node input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2398)

Источник: [mpack-node.h:1265](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1265) · [mpack-node.h:1273](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_map_value_at](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1273)


<a id="method-capi_2ac2e5d68a7d174d"></a>
## `mpack_node_missing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_missing ( mpack_node_t node )
```

Проверяет, что данный узел указывает на отсутствующий узел, в противном случае вызывает @ref mpack_error_type.

Используйте mpack_node_is_missing(), чтобы узнать, отсутствует ли узел.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_missing`](../document.lm2#L5891):**

```lm2
document\binary\mpack\mpack_node_missing(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1963)

Источник: [mpack-node.h:725](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L725) · [mpack-node.h:731](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_missing](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L731)


<a id="method-capi_33554f47e6c5a28f"></a>
## `mpack_node_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_nil ( mpack_node_t node )
```

Проверяет, что данный узел имеет нулевой type, в противном случае вызывает `mpack_error_type`.

Используйте mpack_node_is_nil(), чтобы узнать, равен ли узел нулю.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_nil`](../document.lm2#L5897):**

```lm2
document\binary\mpack\mpack_node_nil(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1956)

Источник: [mpack-node.h:717](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L717) · [mpack-node.h:723](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L723)


<a id="method-capi_e76dfc26f5fe8800"></a>
## `mpack_node_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
MPACK_INLINE void mpack_node_print ( mpack_node_t node )
```

Устарело.

**Нативный результат:** `void`.

устарел: переименован в mpack_node_print_to_stdout().

**Форма вызова [`mpack_node_print`](../document.lm2#L5903):**

```lm2
document\binary\mpack\mpack_node_print(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680)

Источник: [mpack-node.h:675](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L675) · [mpack-node.h:680](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_print](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L680)


<a id="method-capi_2851b6ad43af7e3c"></a>
## `mpack_node_print_to_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void mpack_node_print_to_buffer ( mpack_node_t node , char * buffer , size_t buffer_size )
```

Преобразует узел в псевдо-string JSON для целей отладки, помещая результат в заданный buffer с нулевым знаком завершения.

Если в buffer недостаточно места, результат будет усечен (но гарантированно будет иметь нулевое завершение).

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_buffer`](../document.lm2#L3094):**

```lm2
document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1370)

Источник: [mpack-node.h:632](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L632) · [mpack-node.h:642](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_print_to_buffer](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L642)


<a id="method-capi_3ba239ecef69a9a5"></a>
## `mpack_node_print_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `callback` | `mpack_print_callback_t` | Получает последовательные фрагменты сформированного диагностического текста. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику печати без изменений. † |

```c
void mpack_node_print_to_callback ( mpack_node_t node , mpack_print_callback_t callback , void * context )
```

Преобразует узел в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

Никакой нуль-терминатор или конечная новая строка не будут записаны.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_callback`](../document.lm2#L3067):**

```lm2
document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1389)

Источник: [mpack-node.h:644](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L644) · [mpack-node.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_print_to_callback](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L653)


<a id="method-capi_2acf1e6dcb89e3d6"></a>
## `mpack_node_print_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
void mpack_node_print_to_file ( mpack_node_t node , FILE * file )
```

Преобразует узел в псевдо-JSON для целей отладки и печатает его в заданный файл.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_file`](../document.lm2#L3079):**

```lm2
document\binary\mpack\mpack_node_print_to_file(input_node input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1401)

Источник: [mpack-node.h:655](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L655) · [mpack-node.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_print_to_file](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L662)


<a id="method-capi_70c1eb797761d023"></a>
## `mpack_node_print_to_stdout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
MPACK_INLINE void mpack_node_print_to_stdout ( mpack_node_t node )
```

Преобразует узел в псевдо-JSON для целей отладки и аккуратно выводит его на стандартный вывод.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_stdout`](../document.lm2#L5909):**

```lm2
document\binary\mpack\mpack_node_print_to_stdout(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671)

Источник: [mpack-node.h:664](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L664) · [mpack-node.h:671](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_print_to_stdout](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L671)


<a id="method-capi_a819f082658d0cf9"></a>
## `mpack_node_raw_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_node_raw_double ( mpack_node_t node )
```

Возвращает значение double узла в виде необработанного uint64_t. Базовое значение должно быть double, а не float или integer.

mpack_error_type, если базовое значение не является float или double.

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_node_raw_double`](../document.lm2#L5846):**

```lm2
document\binary\mpack\mpack_node_raw_double(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2233)

Источник: [mpack-node.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L874) · [mpack-node.h:880](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L880)


<a id="method-capi_20cdfb6b3cc0bdbd"></a>
## `mpack_node_raw_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_raw_float ( mpack_node_t node )
```

Возвращает значение float узла в виде необработанного uint32_t. Базовое значение должно быть float, а не double или integer.

mpack_error_type, если базовое значение не float.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_node_raw_float`](../document.lm2#L5821):**

```lm2
document\binary\mpack\mpack_node_raw_float(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2220)

Источник: [mpack-node.h:864](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L864) · [mpack-node.h:870](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L870)


<a id="method-capi_2a24971eefa6d957"></a>
## `mpack_node_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_node_str ( mpack_node_t node )
```

Возвращает pointer на данные, содержащиеся в этом узле, гарантируя, что узел является string.

**Нативный результат:** `const char *`.

предупреждение: string не завершаются нулем! Используйте одну из function cstr для получения string, завершающейся нулем.

pointer действителен, пока действительны данные, лежащие в основе дерева.

Если этот узел не является string, возникает `mpack_error_type` и возвращается `NULL`.

см.: mpack_node_copy_cstr()
см.: mpack_node_cstr_alloc()
см.: mpack_node_utf8_cstr_alloc()

**Форма вызова [`mpack_node_str`](../document.lm2#L5588):**

```lm2
document\binary\mpack\mpack_node_str(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2285)

Источник: [mpack-node.h:1003](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1003) · [mpack-node.h:1018](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1018)


<a id="method-capi_f0d4c2e1e347c765"></a>
## `mpack_node_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_strlen ( mpack_node_t node )
```

Возвращает длину в byte данного узла string. Это не включает нулевой терминатор.

Это возвращает ноль, если дерево находится в состоянии ошибки.

Если этот узел не является строкой, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_strlen`](../document.lm2#L5783):**

```lm2
document\binary\mpack\mpack_node_strlen(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2274)

Источник: [mpack-node.h:993](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L993) · [mpack-node.h:1001](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_strlen](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1001)


<a id="method-capi_7656a7bc88de37c1"></a>
## `mpack_node_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
mpack_tag_t mpack_node_tag ( mpack_node_t node )
```

Возвращает тег, описывающий данный узел, или нулевой тег, если дерево находится в состоянии ошибки.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_node_tag`](../document.lm2#L5710):**

```lm2
document\binary\mpack\mpack_node_tag(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1253)

Источник: [mpack-node.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L623) · [mpack-node.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_tag](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L627)


<a id="method-capi_f6d20468db03edfc"></a>
## `mpack_node_timestamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_node_timestamp ( mpack_node_t node )
```

Возвращает метку времени.

mpack_error_type, если базовое значение не является меткой времени.

function значений узла

**Нативный результат:** `mpack_timestamp_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_node_timestamp`](../document.lm2#L5720):**

```lm2
document\binary\mpack\mpack_node_timestamp(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1429)

Источник: [mpack-node.c:1424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L1424) · [mpack-node.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L885) · [mpack-node.h:892](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L892)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_timestamp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L892)


<a id="method-capi_0a65e8900c78fc0e"></a>
## `mpack_node_timestamp_nanoseconds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_timestamp_nanoseconds ( mpack_node_t node )
```

Возвращает дополнительные наносекунды метки времени.

mpack_error_type, если базовое значение не является меткой времени.

**Результат:** Отсчет наносекунд между 0 и 999,999,999  включительно.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_node_timestamp_nanoseconds`](../document.lm2#L5828):**

```lm2
document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1477)

Источник: [mpack-node.h:903](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L903) · [mpack-node.h:911](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_timestamp_nanoseconds](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L911)


<a id="method-capi_6aa02392b4941388"></a>
## `mpack_node_timestamp_seconds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_node_timestamp_seconds ( mpack_node_t node )
```

Возвращает (со знаком) секунды с момента 1970-01-01T00:00:00Z.

mpack_error_type, если базовое значение не является меткой времени.

**Нативный результат:** `int64_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_node_timestamp_seconds`](../document.lm2#L5673):**

```lm2
document\binary\mpack\mpack_node_timestamp_seconds(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1473)

Источник: [mpack-node.h:894](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L894) · [mpack-node.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_timestamp_seconds](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L901)


<a id="method-capi_1fb98c999c4a5648"></a>
## `mpack_node_true`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_true ( mpack_node_t node )
```

Проверяет, имеет ли данный узел type bool со значением true, в противном случае вызывает mpack_error_type.

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_true`](../document.lm2#L5915):**

```lm2
document\binary\mpack\mpack_node_true(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1981)

Источник: [mpack-node.h:739](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L739) · [mpack-node.h:743](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L743)


<a id="method-capi_7de0e2ff9825e9f5"></a>
## `mpack_node_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_type_t`.

```c
mpack_type_t mpack_node_type ( mpack_node_t node )
```

Возвращает type узла.

**Нативный результат:** `mpack_type_t`.

**Форма вызова [`mpack_node_type`](../document.lm2#L5730):**

```lm2
document\binary\mpack\mpack_node_type(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1934)

Источник: [mpack-node.h:696](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L696) · [mpack-node.h:699](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_type](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L699)


<a id="method-capi_73c41ffaea13c991"></a>
## `mpack_node_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t mpack_node_u16 ( mpack_node_t node )
```

Возвращает unsigned значение 16-bit узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_node_u16`](../document.lm2#L5804):**

```lm2
document\binary\mpack\mpack_node_u16(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2023)

Источник: [mpack-node.h:763](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L763) · [mpack-node.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L767)


<a id="method-capi_73cc9837de91176b"></a>
## `mpack_node_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_u32 ( mpack_node_t node )
```

Возвращает unsigned значение 32-bit узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_node_u32`](../document.lm2#L5835):**

```lm2
document\binary\mpack\mpack_node_u32(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2055)

Источник: [mpack-node.h:775](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L775) · [mpack-node.h:779](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L779)


<a id="method-capi_fa11fb96ebcf9c2c"></a>
## `mpack_node_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_node_u64 ( mpack_node_t node )
```

Возвращает 64-битное unsigned значение узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_node_u64`](../document.lm2#L5853):**

```lm2
document\binary\mpack\mpack_node_u64(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2087)

Источник: [mpack-node.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L787) · [mpack-node.h:791](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L791)


<a id="method-capi_5e5a3dff5f1d9352"></a>
## `mpack_node_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t mpack_node_u8 ( mpack_node_t node )
```

Возвращает 8-битное unsigned значение узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_node_u8`](../document.lm2#L5864):**

```lm2
document\binary\mpack\mpack_node_u8(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1991)

Источник: [mpack-node.h:751](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L751) · [mpack-node.h:755](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L755)


<a id="method-capi_9b568e7f7aa5d815"></a>
## `mpack_node_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint`.

```c
unsigned int mpack_node_uint ( mpack_node_t node )
```

Возвращает unsigned значение int узла.

Возвращает ноль в случае возникновения ошибки.

mpack_error_type Если узел не является integer type или не помещается в диапазон unsigned значений int

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_node_uint`](../document.lm2#L5793):**

```lm2
document\binary\mpack\mpack_node_uint(input_node)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:2117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2117)

Источник: [mpack-node.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L799) · [mpack-node.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L806)


<a id="method-capi_b23aef466c03bc40"></a>
## `mpack_node_utf8_cstr_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел, из которого можно выделить и скопировать строковые данные. |
| `maxsize` | `size_t` | Максимальный размер для выделения, включая нулевой терминатор. |

**Тип результата LMX:** `@char`.

```c
char * mpack_node_utf8_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

Выделяет новую string с нулевым завершением с помощью MPACK_MALLOC() со string UTF-8 , содержащейся в этом узле.

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_type Если этот узел не является string, он недействителен UTF-8,
или содержит byte NUL mpack_error_too_big Если размер string плюс нулевой знак-терминатор превышает заданный максимальный размер mpack_error_memory Если произошел сбой выделения

**Результат:** Выделенная string или NULL в случае возникновения ошибки.

**Форма вызова [`mpack_node_utf8_cstr_alloc`](../document.lm2#L3211):**

```lm2
document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1691)

Источник: [mpack-node.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1146) · [mpack-node.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_node_utf8_cstr_alloc](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L1164)


<a id="method-capi_863d677abecce32f"></a>
## `mpack_peek_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
mpack_tag_t mpack_peek_tag ( mpack_reader_t * reader )
```

Анализирует следующий заголовок object MessagePack (тег MPack), не перемещая средство чтения.

В случае возникновения ошибки считыватель переходит в состояние ошибки и возвращается нулевой тег. Если считыватель уже находится в состоянии ошибки, возвращается нулевой тег.

**Нативный результат:** `mpack_tag_t`.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

см.: mpack_read_tag()
см.: mpack_discard()

**Форма вызова [`mpack_peek_tag`](../document.lm2#L6345):**

```lm2
document\binary\mpack\mpack_peek_tag(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-976)

Источник: [mpack-reader.h:467](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L467) · [mpack-reader.h:482](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L482)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_5adc8578eaba33c6"></a>
## `mpack_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_char_ptr` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `len` | `size_t` | Длина входных данных MessagePack в байтах. † |

```c
MPACK_INLINE void mpack_print ( const char * data , size_t len )
```

Устарело.

**Нативный результат:** `void`.

устарел: переименован в mpack_print_data_to_stdout().

**Форма вызова [`mpack_print`](../document.lm2#L2779):**

```lm2
document\binary\mpack\mpack_print(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-879)

Источник: [mpack-reader.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L874) · [mpack-reader.h:879](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L879)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_09c5fbd06acc061d"></a>
## `mpack_print_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `print` | `@mpack_print_t` | Состояние диагностической печати: текстовый буфер, обработчик и его контекст. † |
| `data` | `const_char_ptr` | Байты диагностического текста для добавления или записи в файл. † |
| `count` | `size_t` | Число байтов диагностического текста. † |

```c
void mpack_print_append ( mpack_print_t * print , const char * data , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_append`](../document.lm2#L3483):**

```lm2
document\binary\mpack\mpack_print_append(input_print input_data input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-708)

Источник: [mpack-common.h:728](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_print_append](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L728)


<a id="method-capi_efe7902cc6c20e57"></a>
## `mpack_print_append_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `print` | `@mpack_print_t` | Состояние диагностической печати: текстовый буфер, обработчик и его контекст. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
MPACK_INLINE void mpack_print_append_cstr ( mpack_print_t * print , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_append_cstr`](../document.lm2#L3470):**

```lm2
document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730)

Источник: [mpack-common.h:730](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_print_append_cstr](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L730)


<a id="method-capi_0dfc6ec159c6765e"></a>
## `mpack_print_data_to_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_char_ptr` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void mpack_print_data_to_buffer ( const char * data , size_t data_size , char * buffer , size_t buffer_size )
```

Преобразует большой двоичный объект MessagePack в string псевдо-JSON для целей отладки, помещая результат в заданный buffer с нулевым завершающим элементом.

Если в buffer недостаточно места, результат будет усечен (но гарантированно будет иметь нулевое завершение).

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_buffer`](../document.lm2#L2860):**

```lm2
document\binary\mpack\mpack_print_data_to_buffer(input_data input_data_size input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1221)

Источник: [mpack-reader.h:830](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L830) · [mpack-reader.h:840](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L840)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4ff647658d9177c"></a>
## `mpack_print_data_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_char_ptr` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `size` | `size_t` | Длина входных данных MessagePack в байтах. † |
| `callback` | `mpack_print_callback_t` | Получает последовательные фрагменты сформированного диагностического текста. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику печати без изменений. † |

```c
void mpack_print_data_to_callback ( const char * data , size_t size , mpack_print_callback_t callback , void * context )
```

Преобразует узел в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

Никакой нуль-терминатор или конечная новая строка не будут записаны.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_callback`](../document.lm2#L2829):**

```lm2
document\binary\mpack\mpack_print_data_to_callback(input_data input_size input_callback input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1240)

Источник: [mpack-reader.h:842](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L842) · [mpack-reader.h:851](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L851)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ec8e994b6b825516"></a>
## `mpack_print_data_to_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_char_ptr` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `len` | `size_t` | Длина входных данных MessagePack в байтах. † |
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
void mpack_print_data_to_file ( const char * data , size_t len , FILE * file )
```

Преобразует большой объект MessagePack в псевдо-JSON для целей отладки и аккуратно печатает его в заданный файл.

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_file`](../document.lm2#L2843):**

```lm2
document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1252)

Источник: [mpack-reader.h:853](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L853) · [mpack-reader.h:857](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L857)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1f760cb728faa6ab"></a>
## `mpack_print_data_to_stdout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_char_ptr` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `len` | `size_t` | Длина входных данных MessagePack в байтах. † |

```c
MPACK_INLINE void mpack_print_data_to_stdout ( const char * data , size_t len )
```

Преобразует большой объект MessagePack в псевдо-JSON для целей отладки и аккуратно выводит его на стандартный вывод.

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_stdout`](../document.lm2#L2786):**

```lm2
document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-863)

Источник: [mpack-reader.h:859](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L859) · [mpack-reader.h:863](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L863)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb9c78e4683bccee"></a>
## `mpack_print_file_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@` | Поток FILE, в который записывается диагностический текст. † |
| `data` | `const_char_ptr` | Байты диагностического текста для добавления или записи в файл. † |
| `count` | `size_t` | Число байтов диагностического текста. † |

```c
void mpack_print_file_callback ( void * context , const char * data , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_file_callback`](../document.lm2#L3307):**

```lm2
document\binary\mpack\mpack_print_file_callback(input_context input_data input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-745)

Источник: [mpack-common.h:736](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L736)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_print_file_callback](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L736)


<a id="method-capi_fe2a7213dfc5307b"></a>
## `mpack_print_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `print` | `@mpack_print_t` | Состояние диагностической печати: текстовый буфер, обработчик и его контекст. † |

```c
void mpack_print_flush ( mpack_print_t * print )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_flush`](../document.lm2#L6215):**

```lm2
document\binary\mpack\mpack_print_flush(input_print)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-738)

Источник: [mpack-common.h:734](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L734)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_print_flush](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L734)


<a id="method-capi_de464fa28dbcde42"></a>
## `mpack_print_stdfile_to_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |
| `callback` | `mpack_print_callback_t` | Получает последовательные фрагменты сформированного диагностического текста. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику печати без изменений. † |

```c
void mpack_print_stdfile_to_callback ( FILE * file , mpack_print_callback_t callback , void * context )
```

Преобразует MessagePack, содержащийся в заданном `FILE*`, в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_stdfile_to_callback`](../document.lm2#L3294):**

```lm2
document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1269)

Источник: [mpack-reader.h:867](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L867) · [mpack-reader.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L872)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_675fd5820161b808"></a>
## `mpack_read_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack |
| `p` | `@char` | buffer, в который копируются byte |
| `count` | `size_t` | Количество byte для чтения |

```c
void mpack_read_bytes ( mpack_reader_t * reader , char * p , size_t count )
```

Считывает byte из string, двоичного object или object расширения, копируя их в заданный buffer.

Str, bin или ext должны быть открыты вызовом mpack_read_tag(), который дал один из этих type, или вызовом ожидаемой function, такой как mpack_expect_str() или mpack_expect_bin().

В случае возникновения ошибки содержимое buffer не определено.

Это можно вызывать несколько раз для одной строки, ячейки или расширения для чтения данных по частям. Общий объем прочитанных данных должен соответствовать размеру object.

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_bytes`](../document.lm2#L4016):**

```lm2
document\binary\mpack\mpack_read_bytes(input_reader input_p input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-441)

Источник: [mpack-reader.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L499) · [mpack-reader.h:517](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L517)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a1ec6f051041eb91"></a>
## `mpack_read_bytes_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `@char`.

```c
MPACK_INLINE char * mpack_read_bytes_alloc ( mpack_reader_t * reader , size_t count )
```

Считывает byte из string, двоичного object большого двоичного object или object расширения, выделяя для них память и возвращая выделенный pointer.

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

Возвращает NULL, если возникает какая-либо ошибка или счетчик равен нулю.

**Нативный результат:** `char *`.

**Форма вызова [`mpack_read_bytes_alloc`](../document.lm2#L4270):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-621)

Источник: [mpack-reader.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L612) · [mpack-reader.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L621)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a4699eac5684a223"></a>
## `mpack_read_bytes_alloc_impl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |
| `null_terminated` | `native_bool` | Нужно ли выделить место и дописать нулевой байт после запрошенных данных. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_read_bytes_alloc_impl ( mpack_reader_t * reader , size_t count , bool null_terminated )
```

При этом можно дополнительно добавить нулевой терминатор, но при этом не проверяется, содержат ли данные null terminator. Это необходимо сделать отдельно в function чтения cstring (возможно, как часть проверки UTF-8 ).

**Нативный результат:** `char *`.

**Форма вызова [`mpack_read_bytes_alloc_impl`](../document.lm2#L4333):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-508)

Источник: [mpack-reader.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L606) · [mpack-reader.h:609](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L609)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b39737ed81988f2d"></a>
## `mpack_read_bytes_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

Считывает byte из string, двоичного object или object расширения прямо в buffer. Это можно использовать, чтобы избежать копирования данных.

Str, bin или ext должны быть открыты вызовом mpack_read_tag(), который дал один из этих type, или вызовом ожидаемой function, такой как mpack_expect_str() или mpack_expect_bin().

Если byte взяты из string, string не завершается нулем! Используйте mpack_read_cstr(), чтобы скопировать string в buffer и добавить нулевой терминатор.

Возвращенный pointer становится недействительным при следующем чтении или при уничтожении buffer.

При необходимости средство чтения будет перемещать данные в buffer, чтобы гарантировать, что pointer всегда может быть возвращен, поэтому его следует использовать только в том случае, если счетчик очень мал по сравнению с размером buffer. Если вам нужно проверить, является ли небольшой размер разумным (например, вы хотите по-разному обрабатывать малые и большие размеры), вы можете вызвать mpack_should_read_bytes_inplace().

Это можно вызывать несколько раз для одной string, ячейки или расширения для чтения данных по частям. Общий объем прочитанных данных должен соответствовать размеру object.

NULL возвращается, если считыватель находится в состоянии ошибки.

mpack_error_too_big, если запрошенный размер больше размера buffer

**Нативный результат:** `const char *`.

см.: mpack_should_read_bytes_inplace()

**Форма вызова [`mpack_read_bytes_inplace`](../document.lm2#L4206):**

```lm2
document\binary\mpack\mpack_read_bytes_inplace(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-564)

Источник: [mpack-reader.h:626](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L626) · [mpack-reader.h:656](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L656)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9615a53f959fe922"></a>
## `mpack_read_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `buffer_size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |
| `byte_count` | `size_t` | Объём данных в байтах. † |

```c
void mpack_read_cstr ( mpack_reader_t * reader , char * buf , size_t buffer_size , size_t byte_count )
```

Считывает byte из string, проверяет, что string не содержит byte NUL, копирует byte в заданный buffer и добавляет нулевой терминатор.

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

Указанное количество byte должно соответствовать размеру string, возвращаемой тегом или function ожидания. string будет скопирована только в том случае, если buffer достаточно велик для ее хранения.

Если произойдет ошибка, buffer будет содержать пустую string.

mpack_error_too_big, если string плюс нулевой знак-терминатор превышает заданный размер buffer. mpack_error_type, если string содержит null terminator.

**Нативный результат:** `void`.

Примечание. Если вы знаете, что object будет string до его чтения, настоятельно рекомендуется вместо этого использовать mpack_expect_cstr().
В качестве альтернативы вы можете использовать mpack_peek_tag() и вызвать mpack_expect_cstr(), если это string.

см.: mpack_peek_tag()
см.: mpack_expect_cstr()
см.: mpack_expect_utf8_cstr()

**Форма вызова [`mpack_read_cstr`](../document.lm2#L4050):**

```lm2
document\binary\mpack\mpack_read_cstr(input_reader input_buf input_buffer_size input_byte_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-476)

Источник: [mpack-reader.h:544](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L544) · [mpack-reader.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L570)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f6cc7b7f97944949"></a>
## `mpack_read_native`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `p` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

```c
MPACK_INLINE void mpack_read_native ( mpack_reader_t * reader , char * p , size_t count )
```

Считывает счетчик byte в p, откладывая выполнение mpack_read_native_straddle(), если требуется больше byte, чем доступно в buffer.

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_native`](../document.lm2#L4025):**

```lm2
document\binary\mpack\mpack_read_native(input_reader input_p input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-918)

Источник: [mpack-reader.h:916](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L916) · [mpack-reader.h:918](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L918)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41edf4a40ada7cae"></a>
## `mpack_read_native_straddle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `p` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

```c
void mpack_read_native_straddle ( mpack_reader_t * reader , char * p , size_t count )
```

Считывает счетчик byte в p. Используется, когда в buffer осталось недостаточно byte для чтения.

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_native_straddle`](../document.lm2#L4033):**

```lm2
document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-294)

Источник: [mpack-reader.c:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.c#L292) · [mpack-reader.h:914](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_927f3a2034dcf784"></a>
## `mpack_read_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
mpack_tag_t mpack_read_tag ( mpack_reader_t * reader )
```

Считывает заголовок object MessagePack (тег MPack).

В случае возникновения ошибки считыватель переходит в состояние ошибки и возвращается нулевой тег. Если считыватель уже находится в состоянии ошибки, возвращается нулевой тег.

Если type является составным (т. е. является картой, array, string, двоичным type или type расширения), для получения содержащихся данных требуются дополнительные операции чтения, и после завершения должна быть вызвана соответствующая function Done.

**Нативный результат:** `mpack_tag_t`.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

см.: mpack_read_bytes()
см.: mpack_done_array()
см.: mpack_done_map()
см.: mpack_done_str()
см.: mpack_done_bin()
см.: mpack_done_ext()

**Форма вызова [`mpack_read_tag`](../document.lm2#L6351):**

```lm2
document\binary\mpack\mpack_read_tag(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-933)

Источник: [mpack-reader.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L443) · [mpack-reader.h:465](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L465)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fdf53eb3fd9766f4"></a>
## `mpack_read_timestamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `size` | `size_t` | Длина в байтах данных расширения timestamp, уже полученная из его тега. † |

**Тип результата LMX:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_read_timestamp ( mpack_reader_t * reader , size_t size )
```

Считывает метку времени, содержащуюся в object ext заданного размера, закрывая type ext.

object ext типа ext `MPACK_EXTTYPE_TIMESTAMP` должен быть открыт вызовом, например. mpack_read_tag() или mpack_expect_ext().

Вы не должны вызывать mpack_done_ext() после этого вызова. object ext timestamp может содержать только одно значение timestamp, поэтому он автоматически вызывает mpack_done_ext().

mpack_error_invalid, если размер не входит в число поддерживаемых размеров метки времени или если наносекунды выходят за пределы допустимого диапазона.

**Нативный результат:** `mpack_timestamp_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_read_timestamp`](../document.lm2#L4317):**

```lm2
document\binary\mpack\mpack_read_timestamp(input_reader input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1035)

Источник: [mpack-reader.h:713](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L713) · [mpack-reader.h:729](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L729)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cf8a083eca503f7d"></a>
## `mpack_read_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `p` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `byte_count` | `size_t` | Объём данных в байтах. † |

```c
void mpack_read_utf8 ( mpack_reader_t * reader , char * p , size_t byte_count )
```

Считывает byte из string, проверяет правильность string UTF-8,  и копирует byte в заданный buffer.

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

Указанное количество byte должно соответствовать полному размеру string, возвращаемой тегом или function ожидания. Вы должны убедиться, что buffer соответствует данным.

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

В случае возникновения ошибки содержимое buffer не определено.

В отличие от mpack_read_bytes(), его нельзя использовать для чтения данных частями (поскольку это может разделить byte UTF-8  символа, и программа чтения не отслеживает состояние декодирования UTF-8  между чтениями).

mpack_error_type, если string содержит недопустимый UTF-8..

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_utf8`](../document.lm2#L4003):**

```lm2
document\binary\mpack\mpack_read_utf8(input_reader input_p input_byte_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-447)

Источник: [mpack-reader.h:519](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L519) · [mpack-reader.h:542](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L542)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7bb9e3119a3a22ba"></a>
## `mpack_read_utf8_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `buffer_size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |
| `byte_count` | `size_t` | Объём данных в байтах. † |

```c
void mpack_read_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t buffer_size , size_t byte_count )
```

Считывает byte из string, проверяет, что string действительна UTF-8  без byte NUL, копирует byte в заданный buffer и добавляет нулевой терминатор.

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

Указанное количество byte должно соответствовать размеру string, возвращаемой тегом или function ожидания. string будет скопирована только в том случае, если buffer достаточно велик для ее хранения.

Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с null terminator.

Если произойдет ошибка, buffer будет содержать пустую string.

mpack_error_too_big, если string плюс нулевой знак-терминатор превышает заданный размер buffer. mpack_error_type, если string содержит недопустимый UTF-8  или null terminator.

**Нативный результат:** `void`.

Примечание. Если вы знаете, что object будет string, прежде чем читать его, настоятельно рекомендуется вместо этого использовать mpack_expect_utf8_cstr().
В качестве альтернативы вы можете использовать mpack_peek_tag() и вызвать mpack_expect_utf8_cstr(), если это string.

см.: mpack_peek_tag()
см.: mpack_expect_utf8_cstr()

**Форма вызова [`mpack_read_utf8_cstr`](../document.lm2#L4060):**

```lm2
document\binary\mpack\mpack_read_utf8_cstr(input_reader input_buf input_buffer_size input_byte_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-486)

Источник: [mpack-reader.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L572) · [mpack-reader.h:602](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L602)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ee785aa1eca1d1da"></a>
## `mpack_read_utf8_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_read_utf8_inplace ( mpack_reader_t * reader , size_t count )
```

Считывает byte из string в buffer и проверяет их корректность. UTF-8. Это можно использовать, чтобы избежать копирования данных.

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

string не заканчивается нулем! Используйте mpack_read_utf8_cstr(), чтобы скопировать string в buffer и добавить нулевой терминатор.

Возвращенный pointer становится недействительным при следующем чтении или при уничтожении buffer.

При необходимости средство чтения будет перемещать данные в buffer, чтобы гарантировать, что pointer всегда может быть возвращен, поэтому его следует использовать только в том случае, если счетчик очень мал по сравнению с размером buffer. Если вам нужно проверить, является ли малый размер разумным (например, вы хотите по-разному обрабатывать малые и большие размеры), вы можете вызвать mpack_should_read_bytes_inplace().

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

В отличие от mpack_read_bytes_inplace(), его нельзя использовать для чтения данных по частям (поскольку это может разделить byte UTF-8  символа, и средство чтения не отслеживает состояние декодирования UTF-8  между чтениями).

NULL возвращается, если считыватель находится в состоянии ошибки.

mpack_error_type, если string содержит недопустимый UTF-8
mpack_error_too_big , если запрошенный размер больше размера buffer

**Нативный результат:** `const char *`.

см.: mpack_should_read_bytes_inplace()

**Форма вызова [`mpack_read_utf8_inplace`](../document.lm2#L4214):**

```lm2
document\binary\mpack\mpack_read_utf8_inplace(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-569)

Источник: [mpack-reader.h:658](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L658) · [mpack-reader.h:692](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L692)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d54be581eb873cb0"></a>
## `mpack_reader_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `@`.

```c
MPACK_INLINE void * mpack_reader_context ( mpack_reader_t * reader )
```

Возвращает пользовательский context для callback чтения.

**Нативный результат:** `void *`.

см.: mpack_reader_set_context
см.: mpack_reader_set_fill
см.: mpack_reader_set_skip

**Форма вызова [`mpack_reader_context`](../document.lm2#L6381):**

```lm2
document\binary\mpack\mpack_reader_context(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-305)

Источник: [mpack-reader.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L298) · [mpack-reader.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L305)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f0a8fe877c8a9bdb"></a>
## `mpack_reader_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_reader_destroy ( mpack_reader_t * reader )
```

Очищает программу чтения MPack, гарантируя, что все составные элементы будут полностью прочитаны. Возвращает окончательное состояние ошибки считывателя.

Это будет подтверждено в режиме отслеживания, если считыватель не находится в состоянии ошибки и имеет какие-либо незавершенные чтения. Если вы хотите отменить чтение в середине документа, вам необходимо пометить ошибку в считывателе перед его уничтожением (например, mpack_error_data).

**Нативный результат:** `mpack_error_t`.

см.: mpack_read_tag()
см.: mpack_reader_flag_error()
см.: mpack_error_data

**Форма вызова [`mpack_reader_destroy`](../document.lm2#L6319):**

```lm2
document\binary\mpack\mpack_reader_destroy(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-185)

Источник: [mpack-reader.h:260](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L260) · [mpack-reader.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L274)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02d8d75f5a0de138"></a>
## `mpack_reader_ensure`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Минимальное число байтов, которое должно быть доступно в буфере чтения. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_reader_ensure ( mpack_reader_t * reader , size_t count )
```

Гарантирует, что в данных осталось не менее `count` byte, выдает ошибку и возвращает false, если дополнительные данные не могут быть доступны.

**Нативный результат:** `bool`.

**Форма вызова [`mpack_reader_ensure`](../document.lm2#L4244):**

```lm2
document\binary\mpack\mpack_reader_ensure(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-905)

Источник: [mpack-reader.h:900](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L900) · [mpack-reader.h:905](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L905)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_455c9ae42eac5e70"></a>
## `mpack_reader_ensure_straddle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Минимальное число байтов, которое должно быть доступно в буфере чтения. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_reader_ensure_straddle ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_reader_ensure_straddle`](../document.lm2#L4250):**

```lm2
document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpack-reader.h:898](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L898)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f54528396792673e"></a>
## `mpack_reader_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_error ( mpack_reader_t * reader )
```

Запрашивает состояние ошибки устройства чтения MPack.

Если считыватель находится в состоянии ошибки, вам следует удалить все данные с момента последней проверки flag ошибки. flag ошибки не может быть сброшен.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_error`](../document.lm2#L6325):**

```lm2
document\binary\mpack\mpack_reader_error(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-391)

Источник: [mpack-reader.h:385](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L385) · [mpack-reader.h:391](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L391)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a251d440ae43e8b5"></a>
## `mpack_reader_flag_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_reader_flag_error ( mpack_reader_t * reader , mpack_error_t error )
```

Переводит считыватель в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если считыватель уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_flag_error`](../document.lm2#L3807):**

```lm2
document\binary\mpack\mpack_reader_flag_error(input_reader input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-213)

Источник: [mpack-reader.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L395) · [mpack-reader.h:405](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L405)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c5c353a24a8ce9ee"></a>
## `mpack_reader_flag_if_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_flag_if_error ( mpack_reader_t * reader , mpack_error_t error )
```

Переводит устройство чтения в заданное состояние ошибки, если данная ошибка не mpack_ok, возвращая результирующее состояние ошибки устройства чтения.

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если задана ошибка mpack_ok или считыватель уже находится в состоянии ошибки, этот вызов игнорируется и возвращается фактическое состояние ошибки считывателя.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_flag_if_error`](../document.lm2#L3796):**

```lm2
document\binary\mpack\mpack_reader_flag_if_error(input_reader input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-417)

Источник: [mpack-reader.h:407](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L407) · [mpack-reader.h:417](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L417)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e6b4f7e3f7d3a65"></a>
## `mpack_reader_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `buffer` | `@char` | buffer, с помощью которого можно читать данные MessagePack. |
| `size` | `size_t` | Размер buffer. |
| `count` | `size_t` | Количество byte, уже находящихся в buffer. |

```c
void mpack_reader_init ( mpack_reader_t * reader , char * buffer , size_t size , size_t count )
```

Инициализирует программу чтения MPack с заданным buffer. Считыватель не принимает на себя владение buffer, но buffer должен быть доступен для записи, если для его пополнения будет использоваться function заполнения.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init`](../document.lm2#L4076):**

```lm2
document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-32)

Источник: [mpack-reader.h:176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L176) · [mpack-reader.h:186](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L186)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e21b7ebab4e06978"></a>
## `mpack_reader_init_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `data` | `const_char_ptr` | Данные для анализа. |
| `count` | `size_t` | Количество byte, на которые указывают данные. |

```c
void mpack_reader_init_data ( mpack_reader_t * reader , const char * data , size_t count )
```

Инициализирует средство чтения MPack для анализа предварительно загруженного непрерывного фрагмента данных. Читатель не берет на себя ответственность за данные.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_data`](../document.lm2#L3586):**

```lm2
document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-57)

Источник: [mpack-reader.h:194](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L194) · [mpack-reader.h:202](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L202)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1d1b2b0177d3cd17"></a>
## `mpack_reader_init_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_reader_init_error ( mpack_reader_t * reader , mpack_error_t error )
```

Инициализирует устройство чтения MPack непосредственно в состоянии ошибки. Используйте это, если вы пишете оболочку для mpack_reader_init(), которая может привести к сбою при настройке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_error`](../document.lm2#L3815):**

```lm2
document\binary\mpack\mpack_reader_init_error(input_reader input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-49)

Источник: [mpack-reader.h:188](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L188) · [mpack-reader.h:192](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L192)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ddea6cdbba07c56b"></a>
## `mpack_reader_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
MPACK_INLINE void mpack_reader_init_file ( mpack_reader_t * reader , const char * filename )
```

Устарело.

**Нативный результат:** `void`.

устарел: переименован в mpack_reader_init_filename().

**Форма вызова [`mpack_reader_init_file`](../document.lm2#L3506):**

```lm2
document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-217)

Источник: [mpack-reader.h:212](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L212) · [mpack-reader.h:217](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a09420e7a56f0e54"></a>
## `mpack_reader_init_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void mpack_reader_init_filename ( mpack_reader_t * reader , const char * filename )
```

Инициализирует программу чтения MPack, которая читает из файла.

Файл будет автоматически открыт и закрыт программой чтения.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_filename`](../document.lm2#L3513):**

```lm2
document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-172)

Источник: [mpack-reader.h:205](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L205) · [mpack-reader.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L210)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_eb42b1da50ca6f79"></a>
## `mpack_reader_init_stdfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `stdfile` | `@FILE` | FILE. |
| `close_when_done` | `native_bool` | Если это правда, fclose() будет вызываться для FILE, когда он больше не нужен. Если значение равно false, файл не будет закрыт после завершения чтения. |

```c
void mpack_reader_init_stdfile ( mpack_reader_t * reader , FILE * stdfile , bool close_when_done )
```

Инициализирует программу чтения MPack, которая читает из библиотеки libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

**Нативный результат:** `void`.

предупреждение: считыватель находится в буфере. Он будет считывать данные перед их анализом и может прочитать больше данных, чем было проанализировано. См. mpack_reader_remaining() для доступа к дополнительным данным.

**Форма вызова [`mpack_reader_init_stdfile`](../document.lm2#L3931):**

```lm2
document\binary\mpack\mpack_reader_init_stdfile(input_reader input_stdfile input_close_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-150)

Источник: [mpack-reader.h:221](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L221) · [mpack-reader.h:235](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L235)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2ecef6c77da38e70"></a>
## `mpack_reader_remaining`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Устройство чтения MPack, из которого можно запросить оставшиеся данные. |
| `data` | `const_char_ptr_ptr` | [out] pointer на оставшиеся данные или NULL. |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_reader_remaining ( mpack_reader_t * reader , const char * * data )
```

Возвращает byte, оставшиеся в buffer читателя.

Если вы закончили чтение данных MessagePack, но после них есть другие интересные данные, возможно, программа чтения буферизовала слишком много данных. Здесь можно запросить количество byte, оставшихся в buffer, и pointer на положение этих byte.

Если вы заранее знаете длину фрагмента MPack, лучше вместо этого использовать function заполнения, ограничивающую считываемые данные, чтобы у читателя не было лишних данных. В этом случае вы можете просто проверить, что это возвращает ноль.

Возвращает 0, если устройство чтения находится в состоянии ошибки.

**Результат:** Количество byte, оставшихся в buffer.

**Форма вызова [`mpack_reader_remaining`](../document.lm2#L3571):**

```lm2
document\binary\mpack\mpack_reader_remaining(input_reader input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-199)

Источник: [mpack-reader.h:423](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L423) · [mpack-reader.h:441](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L441)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8e4db64feb283ff9"></a>
## `mpack_reader_set_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `context` | `@` | Пользовательские данные для передачи в callback читателя. |

```c
MPACK_INLINE void mpack_reader_set_context ( mpack_reader_t * reader , void * context )
```

Устанавливает пользовательский pointer для передачи в callback средства чтения, такие как заполнение или удаление.

**Нативный результат:** `void`.

см.: mpack_reader_context()

**Форма вызова [`mpack_reader_set_context`](../document.lm2#L3915):**

```lm2
document\binary\mpack\mpack_reader_set_context(input_reader input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-294)

Источник: [mpack-reader.h:285](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L285) · [mpack-reader.h:294](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L294)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_87144ef21b8a653b"></a>
## `mpack_reader_set_error_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `error_fn` | `mpack_reader_error_t` | function, вызываемая при обнаружении ошибки на считывателе. |

```c
MPACK_INLINE void mpack_reader_set_error_handler ( mpack_reader_t * reader , mpack_reader_error_t error_fn )
```

Устанавливает function ошибки, которая будет вызываться при обнаружении ошибки на считывателе.

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи function ошибки.

См. определение mpack_reader_error_t для получения дополнительной информации о том, что вы можете сделать с помощью callback при ошибке.

**Нативный результат:** `void`.

см.: mpack_reader_error_t

**Форма вызова [`mpack_reader_set_error_handler`](../document.lm2#L3827):**

```lm2
document\binary\mpack\mpack_reader_set_error_handler(input_reader input_error_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-359)

Источник: [mpack-reader.h:346](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L346) · [mpack-reader.h:359](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L359)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_03394e2272c173ed"></a>
## `mpack_reader_set_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `fill` | `mpack_reader_fill_t` | function для извлечения дополнительных данных в buffer. |

```c
void mpack_reader_set_fill ( mpack_reader_t * reader , mpack_reader_fill_t fill )
```

Устанавливает function заполнения для пополнения buffer данных, когда в нем заканчиваются данные.

Если function заполнения не используется, усеченные данные MessagePack приводят к mpack_error_invalid (поскольку предполагается, что buffer содержит полный object MessagePack).

Если используется function заполнения, усеченные данные MessagePack обычно приводят к mpack_error_io (поскольку function заполнения не может получить недостающие данные).

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи в function заполнения.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_fill`](../document.lm2#L3839):**

```lm2
document\binary\mpack\mpack_reader_set_fill(input_reader input_fill)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-72)

Источник: [mpack-reader.h:309](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L309) · [mpack-reader.h:326](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L326)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c2ba0969be333332"></a>
## `mpack_reader_set_skip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `skip` | `mpack_reader_skip_t` | function для удаления byte из исходного stream. |

```c
void mpack_reader_set_skip ( mpack_reader_t * reader , mpack_reader_skip_t skip )
```

Устанавливает function пропуска для удаления byte из исходного stream.

Нет необходимости реализовывать эту function. Если stream недоступен для поиска, не устанавливайте callback пропуска. Вместо этого читатель вернется к использованию function заполнения.

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для перехода к function пропуска.

function пропуска игнорируется в сборках, оптимизированных по размеру, чтобы уменьшить размер кода. При необходимости данные будут пропущены с помощью function заполнения.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_skip`](../document.lm2#L3851):**

```lm2
document\binary\mpack\mpack_reader_set_skip(input_reader input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-92)

Источник: [mpack-reader.h:328](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L328) · [mpack-reader.h:344](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L344)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4809df38bfd0bd91"></a>
## `mpack_reader_set_teardown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `teardown` | `mpack_reader_teardown_t` | function, вызываемая при уничтожении средства чтения. |

```c
MPACK_INLINE void mpack_reader_set_teardown ( mpack_reader_t * reader , mpack_reader_teardown_t teardown )
```

Устанавливает function удаления, которая будет вызываться при уничтожении устройства чтения.

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи function удаления.

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_teardown`](../document.lm2#L3863):**

```lm2
document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-372)

Источник: [mpack-reader.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L363) · [mpack-reader.h:372](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L372)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4de283f9ad930ecc"></a>
## `mpack_reader_track_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных, прочитанных или записанных внутри открытого значения. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_bytes ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_track_bytes`](../document.lm2#L4225):**

```lm2
document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-944)

Источник: [mpack-reader.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ba9f4684e5afe6a4"></a>
## `mpack_reader_track_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_element ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_track_element`](../document.lm2#L6330):**

```lm2
document\binary\mpack\mpack_reader_track_element(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-936)

Источник: [mpack-reader.h:936](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L936)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_61a9de2112d48bf1"></a>
## `mpack_reader_track_peek_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_peek_element ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_track_peek_element`](../document.lm2#L6335):**

```lm2
document\binary\mpack\mpack_reader_track_peek_element(input_reader)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-940)

Источник: [mpack-reader.h:940](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L940)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c31a2eef012734fe"></a>
## `mpack_reader_track_str_bytes_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных, прочитанных или записанных внутри открытого значения. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_track_str_bytes_all ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_track_str_bytes_all`](../document.lm2#L4231):**

```lm2
document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-949)

Источник: [mpack-reader.h:949](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L949)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_64891af5a8ecc44f"></a>
## `mpack_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `old_ptr` | `@` | Существующий блок памяти, используемые байты которого сохраняются при изменении размера. † |
| `used_size` | `size_t` | Число значащих байтов, сохраняемых из старого блока. † |
| `new_size` | `size_t` | Требуемый новый размер блока памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * mpack_realloc ( void * old_ptr , size_t used_size , size_t new_size )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_realloc`](../document.lm2#L3349):**

```lm2
document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-204)

**Реализация в заголовке:** [mpack-platform.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1817)

Источник: [mpack-platform.h:1822](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1822)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_847b2dbd2ac695ee"></a>
## `mpack_shorten_raw_double_to_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `uint64_t` | Битовое представление binary64 для преобразования в binary32. † |

**Тип результата LMX:** `float`.

```c
MPACK_INLINE float mpack_shorten_raw_double_to_float ( uint64_t d )
```

Выполняет ручное преобразование сокращения необработанного битового представления 64 double. Это полезно для анализа двойных чисел на платформах, поддерживающих только числа с плавающей запятой (например, AVR).

Мантисса усекается, а не округляется, а субнормальные числа устанавливаются в 0, поэтому это может быть не так точно, как реальное преобразование double в float.

**Нативный результат:** `float`.

**Форма вызова [`mpack_shorten_raw_double_to_float`](../document.lm2#L6917):**

```lm2
document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007)

Источник: [mpack-common.h:998](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L998) · [mpack-common.h:1007](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_shorten_raw_double_to_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1007)


<a id="method-capi_c61408ee6c15329f"></a>
## `mpack_should_read_bytes_inplace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_should_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

Возвращает true, если прочитать заданное количество byte на месте — хорошая идея.

Если чтение будет больше, чем некоторая небольшая часть размера buffer, это вернет false, чтобы избежать перетасовки слишком большого количества данных туда и обратно в buffer.

Используйте это, если вы ожидаете данные произвольного размера и хотите, чтобы чтение на месте было максимально эффективным, когда это возможно, но вернетесь к обычному чтению, если данные слишком велики.

**Нативный результат:** `bool`.

см.: mpack_read_bytes_inplace()

**Форма вызова [`mpack_should_read_bytes_inplace`](../document.lm2#L4257):**

```lm2
document\binary\mpack\mpack_should_read_bytes_inplace(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-reader.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-708)

Источник: [mpack-reader.h:694](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L694) · [mpack-reader.h:708](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8a3379c356e9cefb"></a>
## `mpack_skip_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

```c
void mpack_skip_bytes ( mpack_reader_t * reader , size_t count )
```

Пропускает byte из базового stream. Используется только для пропуска содержимого string, двоичного object или object расширения.

**Нативный результат:** `void`.

**Форма вызова [`mpack_skip_bytes`](../document.lm2#L4282):**

```lm2
document\binary\mpack\mpack_skip_bytes(input_reader input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-reader.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-395)

Источник: [mpack-reader.h:493](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L493) · [mpack-reader.h:497](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-reader.h#L497)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb45552f692c8c72"></a>
## `mpack_start_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_start_array ( mpack_writer_t * writer , uint32_t count )
```

Открывает array.

После этого должны следовать элементы `count`, и после завершения необходимо вызвать mpack_finish_array().

Если вы не знаете заранее количество записываемых элементов, вместо этого вызовите mpack_build_array().

**Нативный результат:** `void`.

см.: mpack_finish_array()
см.: mpack_build_array() для автоматического подсчета количества элементов.

**Форма вызова [`mpack_start_array`](../document.lm2#L5423):**

```lm2
document\binary\mpack\mpack_start_array(input_writer input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1143)

Источник: [mpack-writer.h:676](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L676) · [mpack-writer.h:688](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L688)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ff07501cb1ac410a"></a>
## `mpack_start_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_start_bin ( mpack_writer_t * writer , uint32_t count )
```

Открывает двоичный объект. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_bin().

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_bin`](../document.lm2#L5431):**

```lm2
document\binary\mpack\mpack_start_bin(input_writer input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1202)

Источник: [mpack-writer.h:979](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L979) · [mpack-writer.h:984](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L984)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e3ccc3e330654e04"></a>
## `mpack_start_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_start_ext ( mpack_writer_t * writer , int8_t exttype , uint32_t count )
```

Открывает type расширения. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_ext().

type расширений [0, 127] a доступны для type, специфичных для приложения. type расширений [-128, -1] a зарезервированы для будущих расширений MessagePack.

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_start_ext`](../document.lm2#L5185):**

```lm2
document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1209)

Источник: [mpack-writer.h:987](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L987) · [mpack-writer.h:997](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L997)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bd2f290699c30e4c"></a>
## `mpack_start_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_start_map ( mpack_writer_t * writer , uint32_t count )
```

Открывает карту.

После этого должны следовать элементы `count * 2`, и после завершения необходимо вызвать mpack_finish_map().

Если вы не знаете заранее количество записываемых элементов, вызовите вместо этого mpack_build_map().

Помните, что хотя элементы карты в MessagePack упорядочены неявно, в JSON они не упорядочены. Если вам нужно, чтобы элементы считывались обратно в том порядке, в котором они записаны, рассмотрите возможность использования вместо этого array.

**Нативный результат:** `void`.

см.: mpack_finish_map()
см.: mpack_build_map() для автоматического подсчета количества пар ключ/значение.

**Форма вызова [`mpack_start_map`](../document.lm2#L5438):**

```lm2
document\binary\mpack\mpack_start_map(input_writer input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1150)

Источник: [mpack-writer.h:690](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L690) · [mpack-writer.h:706](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L706)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bb8280610c50e2db"></a>
## `mpack_start_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_start_str ( mpack_writer_t * writer , uint32_t count )
```

Открывает string. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_str().

Чтобы записать всю string сразу, используйте вместо этого mpack_write_str() или mpack_write_cstr().

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON.

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_str`](../document.lm2#L5446):**

```lm2
document\binary\mpack\mpack_start_str(input_writer input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1196)

Источник: [mpack-writer.h:966](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L966) · [mpack-writer.h:977](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_29274a4e3c6cc227"></a>
## `mpack_store_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `value` | `double` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_double ( char * p , double value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_double`](../document.lm2#L3360):**

```lm2
document\binary\mpack\mpack_store_double(input_p input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986)

Источник: [mpack-common.h:986](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L986)


<a id="method-capi_25aa60895af49d20"></a>
## `mpack_store_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `value` | `float` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_float ( char * p , float value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_float`](../document.lm2#L3371):**

```lm2
document\binary\mpack\mpack_store_float(input_p input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974)

Источник: [mpack-common.h:974](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L974)


<a id="method-capi_75dca7baaf3576b1"></a>
## `mpack_store_i16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `int16_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_i16 ( char * p , int16_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_i16`](../document.lm2#L3382):**

```lm2
document\binary\mpack\mpack_store_i16(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943)

Источник: [mpack-common.h:943](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_i16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L943)


<a id="method-capi_e721a25d72d990e1"></a>
## `mpack_store_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `int32_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_i32 ( char * p , int32_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_i32`](../document.lm2#L3393):**

```lm2
document\binary\mpack\mpack_store_i32(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944)

Источник: [mpack-common.h:944](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_i32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L944)


<a id="method-capi_f13c67308d97362f"></a>
## `mpack_store_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `int64_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_i64 ( char * p , int64_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_i64`](../document.lm2#L3404):**

```lm2
document\binary\mpack\mpack_store_i64(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945)

Источник: [mpack-common.h:945](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_i64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L945)


<a id="method-capi_2596d32edeebfe11"></a>
## `mpack_store_i8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `int8_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_i8 ( char * p , int8_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_i8`](../document.lm2#L3415):**

```lm2
document\binary\mpack\mpack_store_i8(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942)

Источник: [mpack-common.h:942](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_i8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L942)


<a id="method-capi_ba6a49ea38e2fdb1"></a>
## `mpack_store_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `uint16_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_u16 ( char * p , uint16_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_u16`](../document.lm2#L3426):**

```lm2
document\binary\mpack\mpack_store_u16(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897)

Источник: [mpack-common.h:897](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_u16](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L897)


<a id="method-capi_4a1f90953d74d6e5"></a>
## `mpack_store_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `uint32_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_u32 ( char * p , uint32_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_u32`](../document.lm2#L3437):**

```lm2
document\binary\mpack\mpack_store_u32(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908)

Источник: [mpack-common.h:908](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_u32](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L908)


<a id="method-capi_e1353552cf7bf3d9"></a>
## `mpack_store_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `uint64_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_u64 ( char * p , uint64_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_u64`](../document.lm2#L3448):**

```lm2
document\binary\mpack\mpack_store_u64(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921)

Источник: [mpack-common.h:921](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_u64](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L921)


<a id="method-capi_2020525d38ffc6af"></a>
## `mpack_store_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@char` | Буфер для кодируемого числового представления. † |
| `val` | `uint8_t` | Числовое значение для кодирования в выходные байты. † |

```c
MPACK_INLINE void mpack_store_u8 ( char * p , uint8_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_store_u8`](../document.lm2#L3459):**

```lm2
document\binary\mpack\mpack_store_u8(input_p input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892)

Источник: [mpack-common.h:892](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_store_u8](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L892)


<a id="method-capi_e929009c2c9d9af3"></a>
## `mpack_str_check_no_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_str_check_no_null ( const char * str , size_t bytes )
```

Возвращает true, если данная string не содержит нулевых byte.

**Нативный результат:** `bool`.

**Форма вызова [`mpack_str_check_no_null`](../document.lm2#L2798):**

```lm2
document\binary\mpack\mpack_str_check_no_null(input_str input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-699)

Источник: [mpack-common.h:1174](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1174) · [mpack-common.h:1177](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1177)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_str_check_no_null](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1177)


<a id="method-capi_7c2f294203b31359"></a>
## `mpack_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Строка с завершающим нулём, длина которой измеряется в байтах. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_strlen ( const char * s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_strlen`](../document.lm2#L2692):**

```lm2
document\binary\mpack\mpack_strlen(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-platform.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-193)

Источник: [mpack-platform.h:1774](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-platform.h#L1774)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ab0a9b87d158aeeb"></a>
## `mpack_tag_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `int32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_array ( int32_t count )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_array().

**Форма вызова [`mpack_tag_array`](../document.lm2#L2732):**

```lm2
document\binary\mpack\mpack_tag_array(input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806)

Источник: [mpack-common.h:805](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L805) · [mpack-common.h:806](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L806)


<a id="method-capi_16462462601c975c"></a>
## `mpack_tag_array_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_array_count ( mpack_tag_t * tag )
```

Получает количество элементов в теге array.

Это утверждает, что type тега — `mpack_type_array`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint32_t`.

см.: mpack_type_array

**Форма вызова [`mpack_tag_array_count`](../document.lm2#L6576):**

```lm2
document\binary\mpack\mpack_tag_array_count(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536)

Источник: [mpack-common.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L528) · [mpack-common.h:536](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_array_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L536)


<a id="method-capi_45a6f9a1a3683af5"></a>
## `mpack_tag_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `int32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_bin ( int32_t length )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_bin().

**Форма вызова [`mpack_tag_bin`](../document.lm2#L2746):**

```lm2
document\binary\mpack\mpack_tag_bin(input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821)

Источник: [mpack-common.h:820](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L820) · [mpack-common.h:821](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L821)


<a id="method-capi_ddda060de90c8e35"></a>
## `mpack_tag_bin_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bin_length ( mpack_tag_t * tag )
```

Получает длину в byte тега type bin.

Это утверждает, что type тега — `mpack_type_bin`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint32_t`.

см.: mpack_type_bin

**Форма вызова [`mpack_tag_bin_length`](../document.lm2#L6582):**

```lm2
document\binary\mpack\mpack_tag_bin_length(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575)

Источник: [mpack-common.h:567](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L567) · [mpack-common.h:575](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_bin_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L575)


<a id="method-capi_caf86b5385a99251"></a>
## `mpack_tag_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `native_bool` | Скалярное значение, помещаемое в новый тег MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_bool ( bool value )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_bool().

**Форма вызова [`mpack_tag_bool`](../document.lm2#L6163):**

```lm2
document\binary\mpack\mpack_tag_bool(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767)

Источник: [mpack-common.h:766](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L766) · [mpack-common.h:767](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L767)


<a id="method-capi_5d1fbdd6b9a35e90"></a>
## `mpack_tag_bool_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_bool_value ( mpack_tag_t * tag )
```

Получает boolean значение тега type bool. Тег должен иметь type @ref mpack_type_bool.

Это утверждает, что type тега — `mpack_type_bool`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `bool`.

**Форма вызова [`mpack_tag_bool_value`](../document.lm2#L6566):**

```lm2
document\binary\mpack\mpack_tag_bool_value(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443)

Источник: [mpack-common.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L436) · [mpack-common.h:443](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_bool_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L443)


<a id="method-capi_11dc1d7811d71460"></a>
## `mpack_tag_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bytes ( mpack_tag_t * tag )
```

Получает длину в byte тега type str, bin или ext.

Это утверждает, что type тега — `mpack_type_str`, @ref mpack_type_bin или `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint32_t`.

см.: mpack_type_str
см.: mpack_type_bin
см.: mpack_type_ext

**Форма вызова [`mpack_tag_bytes`](../document.lm2#L6588):**

```lm2
document\binary\mpack\mpack_tag_bytes(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623)

Источник: [mpack-common.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L612) · [mpack-common.h:623](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_bytes](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L623)


<a id="method-capi_bbc083addf5f7e75"></a>
## `mpack_tag_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `right` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `int`.

```c
int mpack_tag_cmp ( mpack_tag_t left , mpack_tag_t right )
```

Сравнивает два тега с произвольным фиксированным порядком. Возвращает 0, если теги равны, отрицательное integer, если левое идет раньше правого, или положительное integer в противном случае.

**Нативный результат:** `int`.

предупреждение: сохранение порядка в разных версиях MPack не гарантируется; не полагайтесь на него в постоянных данных.

предупреждение: числа с плавающей запятой сравниваются побитово, без использования operator языка ==. Это означает, что NaN с совпадающим представлением будут сравниваться равными.
Такое поведение подлежит обсуждению; см. комментарии в определении mpack_tag_cmp().

См. mpack_tag_equal() для получения дополнительной информации о том, когда теги считаются равными.

**Форма вызова [`mpack_tag_cmp`](../document.lm2#L6009):**

```lm2
document\binary\mpack\mpack_tag_cmp(input_left input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-80)

Источник: [mpack-common.h:652](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L652) · [mpack-common.h:666](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_cmp](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L666)


<a id="method-capi_a667dfe9e86dceb4"></a>
## `mpack_tag_debug_describe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void mpack_tag_debug_describe ( mpack_tag_t tag , char * buffer , size_t buffer_size )
```

Генерирует описание string отладки данного тега в указанный buffer.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tag_debug_describe`](../document.lm2#L3261):**

```lm2
document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-345)

Источник: [mpack-common.h:701](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L701) · [mpack-common.h:707](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_debug_describe](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L707)


<a id="method-capi_cf9a7b54e64b30b9"></a>
## `mpack_tag_debug_pseudo_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |
| `prefix` | `const_char_ptr` | Начальные байты двоичных данных или расширения для диагностического представления. † |
| `prefix_size` | `size_t` | Длина или размер данных, на которые ссылается `prefix`. † |

```c
void mpack_tag_debug_pseudo_json ( mpack_tag_t tag , char * buffer , size_t buffer_size , const char * prefix , size_t prefix_size )
```

Генерирует JSON-описание отладки данного тега в заданный buffer.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

Префикс используется для печати первых нескольких шестнадцатеричных byte type bin или ext. Передайте NULL, если не бин или доб.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tag_debug_pseudo_json`](../document.lm2#L3279):**

```lm2
document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-278)

Источник: [mpack-common.h:689](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L689) · [mpack-common.h:698](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_debug_pseudo_json](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L698)


<a id="method-capi_62a311f8283fbbd0"></a>
## `mpack_tag_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `double` | Скалярное значение, помещаемое в новый тег MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_double ( double value )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_double().

**Форма вызова [`mpack_tag_double`](../document.lm2#L2712):**

```lm2
document\binary\mpack\mpack_tag_double(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800)

Источник: [mpack-common.h:799](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L799) · [mpack-common.h:800](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L800)


<a id="method-capi_8496173febf5ce3e"></a>
## `mpack_tag_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `right` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_equal ( mpack_tag_t left , mpack_tag_t right )
```

Сравнивает два тега на равенство. Теги считаются равными, если type совместимы и значения (для несоставных type) равны.

Ширина field переменной ширины игнорируется (и фактически не сохраняется в теге), а положительные числа в integer со знаком считаются равными своим unsigned аналогам. Так, например, значение 1, сохраненное как положительный фиксинт, равно значению 1, сохраненному в 64-битном integer field без знака.

"extension type" object расширения считается частью значения и должен точно совпадать.

**Нативный результат:** `bool`.

предупреждение: числа с плавающей запятой сравниваются побитово, без использования operator языка ==. Это означает, что NaN с совпадающим представлением будут сравниваться равными.
Такое поведение подлежит обсуждению; см. комментарии в определении mpack_tag_cmp().

**Форма вызова [`mpack_tag_equal`](../document.lm2#L6022):**

```lm2
document\binary\mpack\mpack_tag_equal(input_left input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684)

Источник: [mpack-common.h:668](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L668) · [mpack-common.h:684](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_equal](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L684)


<a id="method-capi_cc52c2d0211f2529"></a>
## `mpack_tag_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `length` | `int32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_ext ( int8_t exttype , int32_t length )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_ext().

**Форма вызова [`mpack_tag_ext`](../document.lm2#L2888):**

```lm2
document\binary\mpack\mpack_tag_ext(input_exttype input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827)

Источник: [mpack-common.h:826](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L826) · [mpack-common.h:827](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L827)


<a id="method-capi_45c40b305d178bf6"></a>
## `mpack_tag_ext_exttype`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_tag_ext_exttype ( mpack_tag_t * tag )
```

Получает type расширения (exttype) тега ext-type.

Это утверждает, что type тега — `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `int8_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_type_ext

**Форма вызова [`mpack_tag_ext_exttype`](../document.lm2#L6546):**

```lm2
document\binary\mpack\mpack_tag_ext_exttype(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606)

Источник: [mpack-common.h:596](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L596) · [mpack-common.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_ext_exttype](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L606)


<a id="method-capi_b413c11326296a00"></a>
## `mpack_tag_ext_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_ext_length ( mpack_tag_t * tag )
```

Получает длину в byte тега type ext.

Это утверждает, что type тега — `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint32_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_type_ext

**Форма вызова [`mpack_tag_ext_length`](../document.lm2#L6594):**

```lm2
document\binary\mpack\mpack_tag_ext_length(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591)

Источник: [mpack-common.h:581](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L581) · [mpack-common.h:591](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_ext_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L591)


<a id="method-capi_3e3b359fa1ff6edb"></a>
## `mpack_tag_false`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_false ( void )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_false().

**Форма вызова [`mpack_tag_false`](../document.lm2#L6178):**

```lm2
document\binary\mpack\mpack_tag_false()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [mpack-common.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777)

Источник: [mpack-common.h:776](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L776) · [mpack-common.h:777](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L777)


<a id="method-capi_f2a08b00038e367b"></a>
## `mpack_tag_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `float` | Скалярное значение, помещаемое в новый тег MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_float ( float value )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_float().

**Форма вызова [`mpack_tag_float`](../document.lm2#L2722):**

```lm2
document\binary\mpack\mpack_tag_float(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793)

Источник: [mpack-common.h:792](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L792) · [mpack-common.h:793](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L793)


<a id="method-capi_4e55c5905d5c51a7"></a>
## `mpack_tag_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int64_t` | Скалярное значение, помещаемое в новый тег MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_int ( int64_t value )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_int().

**Форма вызова [`mpack_tag_int`](../document.lm2#L2761):**

```lm2
document\binary\mpack\mpack_tag_int(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782)

Источник: [mpack-common.h:781](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L781) · [mpack-common.h:782](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L782)


<a id="method-capi_3ba1f55bc3aebff7"></a>
## `mpack_tag_int_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_tag_int_value ( mpack_tag_t * tag )
```

Получает integer значение со знаком тега type int.

Это утверждает, что type тега — `mpack_type_int`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `int64_t`.

предупреждение: это не преобразует подписанные и неподписанные теги! Положительное integer может храниться в теге как `mpack_type_int` или @ref mpack_type_uint. Сначала вы должны проверить type; это можно использовать только в том случае, если type `mpack_type_int`.

см.: mpack_type_int

**Форма вызова [`mpack_tag_int_value`](../document.lm2#L6536):**

```lm2
document\binary\mpack\mpack_tag_int_value(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461)

Источник: [mpack-common.h:448](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L448) · [mpack-common.h:461](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_int_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L461)


<a id="method-capi_25667c6f7a638ca4"></a>
## `mpack_tag_make_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `uint32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_array ( uint32_t count )
```

Создает тег array.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_array`](../document.lm2#L6883):**

```lm2
document\binary\mpack\mpack_tag_make_array(input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374)

Источник: [mpack-common.h:373](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L373) · [mpack-common.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_array](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L374)


<a id="method-capi_6fa76d440c8a4648"></a>
## `mpack_tag_make_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bin ( uint32_t length )
```

Генерирует тег bin.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_bin`](../document.lm2#L6899):**

```lm2
document\binary\mpack\mpack_tag_make_bin(input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398)

Источник: [mpack-common.h:397](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L397) · [mpack-common.h:398](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_bin](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L398)


<a id="method-capi_dc4fb3e1a2c63181"></a>
## `mpack_tag_make_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `native_bool` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bool ( bool value )
```

Создает тег bool.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_bool`](../document.lm2#L6169):**

```lm2
document\binary\mpack\mpack_tag_make_bool(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306)

Источник: [mpack-common.h:305](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L305) · [mpack-common.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_bool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L306)


<a id="method-capi_e42ccc50ac8d0c5c"></a>
## `mpack_tag_make_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_ext ( int8_t exttype , uint32_t length )
```

Создает тег ext.

**Нативный результат:** `mpack_tag_t`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_tag_make_ext`](../document.lm2#L2901):**

```lm2
document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411)

Источник: [mpack-common.h:406](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L406) · [mpack-common.h:411](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_ext](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L411)


<a id="method-capi_37ccd14beaa52601"></a>
## `mpack_tag_make_false`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_false ( void )
```

Создает тег bool со значением false.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_false`](../document.lm2#L6184):**

```lm2
document\binary\mpack\mpack_tag_make_false()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [mpack-common.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322)

Источник: [mpack-common.h:321](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L321) · [mpack-common.h:322](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_false](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L322)


<a id="method-capi_debd1056f7a2c2dc"></a>
## `mpack_tag_make_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_int ( int64_t value )
```

Создает подписанный тег int.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_int`](../document.lm2#L2767):**

```lm2
document\binary\mpack\mpack_tag_make_int(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330)

Источник: [mpack-common.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L329) · [mpack-common.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_int](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L330)


<a id="method-capi_fa7175142e48da1b"></a>
## `mpack_tag_make_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `uint32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_map ( uint32_t count )
```

Создает тег карты.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_map`](../document.lm2#L6889):**

```lm2
document\binary\mpack\mpack_tag_make_map(input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382)

Источник: [mpack-common.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L381) · [mpack-common.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L382)


<a id="method-capi_c9bee7f0232b73dc"></a>
## `mpack_tag_make_nil`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_nil ( void )
```

Генерирует нулевой тег.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_nil`](../document.lm2#L6190):**

```lm2
document\binary\mpack\mpack_tag_make_nil()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [mpack-common.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299)

Источник: [mpack-common.h:298](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L298) · [mpack-common.h:299](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L299)


<a id="method-capi_0c7a5455d2d7880a"></a>
## `mpack_tag_make_raw_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_double ( double value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_double ( uint64_t value )
```

Генерирует тег double из необработанного uint64_t.

**Нативный результат:** `mpack_tag_t mpack_tag_make_double ( double value ) mpack_tag_t`.

**Форма вызова `mpack_tag_make_raw_double`:** Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [mpack-common.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364)

Источник: [mpack-common.h:363](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L363) · [mpack-common.h:364](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_raw_double](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L364)


<a id="method-capi_d228c55915d190b9"></a>
## `mpack_tag_make_raw_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint32_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_float ( float value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_float ( uint32_t value )
```

Генерирует тег float из необработанного uint32_t.

**Нативный результат:** `mpack_tag_t mpack_tag_make_float ( float value ) mpack_tag_t`.

**Форма вызова `mpack_tag_make_raw_float`:** Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [mpack-common.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350)

Источник: [mpack-common.h:349](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L349) · [mpack-common.h:350](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_raw_float](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L350)


<a id="method-capi_9e5a20e66dc63617"></a>
## `mpack_tag_make_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_str ( uint32_t length )
```

Создает тег str.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_str`](../document.lm2#L6905):**

```lm2
document\binary\mpack\mpack_tag_make_str(input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390)

Источник: [mpack-common.h:389](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L389) · [mpack-common.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L390)


<a id="method-capi_7dff2d38203a9da4"></a>
## `mpack_tag_make_true`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_true ( void )
```

Создает тег bool со значением true.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_true`](../document.lm2#L6196):**

```lm2
document\binary\mpack\mpack_tag_make_true()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [mpack-common.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314)

Источник: [mpack-common.h:313](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L313) · [mpack-common.h:314](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L314)


<a id="method-capi_0ad0428cfda1f04f"></a>
## `mpack_tag_make_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_uint ( uint64_t value )
```

Создает unsigned тег int.

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_uint`](../document.lm2#L6927):**

```lm2
document\binary\mpack\mpack_tag_make_uint(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338)

Источник: [mpack-common.h:337](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L337) · [mpack-common.h:338](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_make_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L338)


<a id="method-capi_d8276d3be225a146"></a>
## `mpack_tag_map`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `int32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_map ( int32_t count )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_map().

**Форма вызова [`mpack_tag_map`](../document.lm2#L2737):**

```lm2
document\binary\mpack\mpack_tag_map(input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811)

Источник: [mpack-common.h:810](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L810) · [mpack-common.h:811](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_map](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L811)


<a id="method-capi_20d93423fcb376bb"></a>
## `mpack_tag_map_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_map_count ( mpack_tag_t * tag )
```

Получает количество пар ключ-значение в теге карты.

Это утверждает, что type тега — `mpack_type_map`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint32_t`.

см.: mpack_type_map

**Форма вызова [`mpack_tag_map_count`](../document.lm2#L6600):**

```lm2
document\binary\mpack\mpack_tag_map_count(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549)

Источник: [mpack-common.h:541](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L541) · [mpack-common.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_map_count](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L549)


<a id="method-capi_697b1e7ee1fb1eb2"></a>
## `mpack_tag_nil`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_nil ( void )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_nil().

**Форма вызова [`mpack_tag_nil`](../document.lm2#L6201):**

```lm2
document\binary\mpack\mpack_tag_nil()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [mpack-common.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762)

Источник: [mpack-common.h:761](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L761) · [mpack-common.h:762](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_nil](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L762)


<a id="method-capi_69d5efcc0ccbab75"></a>
## `mpack_tag_raw_double_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

```c
MPACK_INLINE double mpack_tag_double_value ( mpack_tag_t * tag ) uint64_t mpack_tag_raw_double_value ( mpack_tag_t * tag )
```

**Нативный результат:** `double mpack_tag_double_value ( mpack_tag_t * tag ) uint64_t`.

**Форма вызова `mpack_tag_raw_double_value`:** Результат: для объявления в скобках не определена цель

**Реализация в заголовке:** [mpack-common.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521)

Источник: [mpack-common.h:521](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_raw_double_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L521)


<a id="method-capi_035698215d372cec"></a>
## `mpack_tag_raw_float_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

```c
MPACK_INLINE float mpack_tag_float_value ( mpack_tag_t * tag ) uint32_t mpack_tag_raw_float_value ( mpack_tag_t * tag )
```

**Нативный результат:** `float mpack_tag_float_value ( mpack_tag_t * tag ) uint32_t`.

**Форма вызова `mpack_tag_raw_float_value`:** Результат: для объявления в скобках не определена цель

**Реализация в заголовке:** [mpack-common.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499)

Источник: [mpack-common.h:499](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_raw_float_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L499)


<a id="method-capi_28f0124a4cd12f88"></a>
## `mpack_tag_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `int32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_str ( int32_t length )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_str().

**Форма вызова [`mpack_tag_str`](../document.lm2#L2751):**

```lm2
document\binary\mpack\mpack_tag_str(input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816)

Источник: [mpack-common.h:815](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L815) · [mpack-common.h:816](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_str](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L816)


<a id="method-capi_525e780db4f15c6a"></a>
## `mpack_tag_str_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_str_length ( mpack_tag_t * tag )
```

Получает длину в byte тега type str.

Это утверждает, что type тега — `mpack_type_str`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint32_t`.

см.: mpack_type_str

**Форма вызова [`mpack_tag_str_length`](../document.lm2#L6606):**

```lm2
document\binary\mpack\mpack_tag_str_length(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562)

Источник: [mpack-common.h:554](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L554) · [mpack-common.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_str_length](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L562)


<a id="method-capi_644e65908d26219e"></a>
## `mpack_tag_true`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_true ( void )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_true().

**Форма вызова [`mpack_tag_true`](../document.lm2#L6206):**

```lm2
document\binary\mpack\mpack_tag_true()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация в заголовке:** [mpack-common.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772)

Источник: [mpack-common.h:771](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L771) · [mpack-common.h:772](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_true](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L772)


<a id="method-capi_36bb2744bc542fe2"></a>
## `mpack_tag_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `mpack_type_t`.

```c
MPACK_INLINE mpack_type_t mpack_tag_type ( mpack_tag_t * tag )
```

Получает type тега.

**Нативный результат:** `mpack_type_t`.

**Форма вызова [`mpack_tag_type`](../document.lm2#L6556):**

```lm2
document\binary\mpack\mpack_tag_type(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432)

Источник: [mpack-common.h:429](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L429) · [mpack-common.h:432](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_type](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L432)


<a id="method-capi_0e5fb588f15ceb00"></a>
## `mpack_tag_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint64_t` | Скалярное значение, помещаемое в новый тег MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_uint ( uint64_t value )
```

**Нативный результат:** `mpack_tag_t`.

устарел: переименован в mpack_tag_make_uint().

**Форма вызова [`mpack_tag_uint`](../document.lm2#L6932):**

```lm2
document\binary\mpack\mpack_tag_uint(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787)

Источник: [mpack-common.h:786](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L786) · [mpack-common.h:787](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_uint](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L787)


<a id="method-capi_7f439a9d3cd40603"></a>
## `mpack_tag_uint_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_tag_uint_value ( mpack_tag_t * tag )
```

Получает unsigned целое значение тега type uint.

Это утверждает, что type тега — `mpack_type_uint`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

**Нативный результат:** `uint64_t`.

предупреждение: это не преобразует подписанные и неподписанные теги! Положительное integer может храниться в теге как `mpack_type_int` или @ref mpack_type_uint. Сначала вы должны проверить type; это можно использовать только в том случае, если type `mpack_type_uint`.

см.: mpack_type_uint

**Форма вызова [`mpack_tag_uint_value`](../document.lm2#L6616):**

```lm2
document\binary\mpack\mpack_tag_uint_value(input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-common.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479)

Источник: [mpack-common.h:466](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L466) · [mpack-common.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tag_uint_value](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L479)


<a id="method-capi_d0cb2a3da6325197"></a>
## `mpack_track_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `read` | `native_bool` | True выбирает проверку чтения, false — проверку записи. † |
| `count` | `size_t` | Число байтов данных, прочитанных или записанных внутри открытого значения. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_bytes ( mpack_track_t * track , bool read , size_t count )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_bytes`](../document.lm2#L4720):**

```lm2
document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-528)

Источник: [mpack-common.h:1146](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_bytes](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1146)


<a id="method-capi_ef1a84815bd8789d"></a>
## `mpack_track_check_empty`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_check_empty ( mpack_track_t * track )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_check_empty`](../document.lm2#L6626):**

```lm2
document\binary\mpack\mpack_track_check_empty(input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-581)

Источник: [mpack-common.h:1148](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_check_empty](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1148)


<a id="method-capi_b59c1ad5c7ee956e"></a>
## `mpack_track_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `cancel` | `native_bool` | Пропустить проверку незакрытых контейнеров при удалении состояния после отмены или предыдущей ошибки. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_destroy ( mpack_track_t * track , bool cancel )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_destroy`](../document.lm2#L4689):**

```lm2
document\binary\mpack\mpack_track_destroy(input_track input_cancel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-589)

Источник: [mpack-common.h:1149](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_destroy](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1149)


<a id="method-capi_6cbd3aa6c8fd97ca"></a>
## `mpack_track_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `read` | `native_bool` | True выбирает проверку чтения, false — проверку записи. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_element ( mpack_track_t * track , bool read )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_element`](../document.lm2#L4700):**

```lm2
document\binary\mpack\mpack_track_element(input_track input_read)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-508)

Источник: [mpack-common.h:1144](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_element](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1144)


<a id="method-capi_366c92f569ac4c7e"></a>
## `mpack_track_grow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_grow ( mpack_track_t * track )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_grow`](../document.lm2#L6631):**

```lm2
document\binary\mpack\mpack_track_grow(input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-376)

Источник: [mpack-common.h:1139](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_grow](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1139)


<a id="method-capi_08a69a416692ac63"></a>
## `mpack_track_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_init ( mpack_track_t * track )
```

кажется разумным числом. мы растем за счет удвоения, и его длина должна быть равна максимальной глубине сообщения.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_init`](../document.lm2#L6638):**

```lm2
document\binary\mpack\mpack_track_init(input_track)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-367)

Источник: [mpack-common.c:362](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L362) · [mpack-common.h:1138](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_init](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1138)


<a id="method-capi_85e623e5fbcb75d3"></a>
## `mpack_track_peek_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `read` | `native_bool` | True выбирает проверку чтения, false — проверку записи. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_peek_element ( mpack_track_t * track , bool read )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_peek_element`](../document.lm2#L4706):**

```lm2
document\binary\mpack\mpack_track_peek_element(input_track input_read)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-483)

Источник: [mpack-common.h:1145](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_peek_element](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1145)


<a id="method-capi_459b045256e82eab"></a>
## `mpack_track_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_pop ( mpack_track_t * track , mpack_type_t type )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_pop`](../document.lm2#L4650):**

```lm2
document\binary\mpack\mpack_track_pop(input_track input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-475)

Источник: [mpack-common.h:1142](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_pop](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1142)


<a id="method-capi_6bccdaa52911a72f"></a>
## `mpack_track_pop_builder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_pop_builder ( mpack_track_t * track , mpack_type_t type )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_pop_builder`](../document.lm2#L4656):**

```lm2
document\binary\mpack\mpack_track_pop_builder(input_track input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-479)

Источник: [mpack-common.h:1143](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_pop_builder](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1143)


<a id="method-capi_d6ad49a0c43b82f4"></a>
## `mpack_track_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |
| `count` | `uint32_t` | Объявленное число элементов массива, пар карты или байтов данных в зависимости от type. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_push ( mpack_track_t * track , mpack_type_t type , uint32_t count )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_push`](../document.lm2#L4677):**

```lm2
document\binary\mpack\mpack_track_push(input_track input_type input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-392)

Источник: [mpack-common.h:1140](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_push](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1140)


<a id="method-capi_d5d14000b42250bf"></a>
## `mpack_track_push_builder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_push_builder ( mpack_track_t * track , mpack_type_t type )
```

TODO дедупликация этого

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_push_builder`](../document.lm2#L4663):**

```lm2
document\binary\mpack\mpack_track_push_builder(input_track input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-413)

Источник: [mpack-common.c:412](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.c#L412) · [mpack-common.h:1141](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_push_builder](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1141)


<a id="method-capi_dae94e1509d9dc7f"></a>
## `mpack_track_str_bytes_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `read` | `native_bool` | True выбирает проверку чтения, false — проверку записи. † |
| `count` | `size_t` | Число байтов данных, прочитанных или записанных внутри открытого значения. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_str_bytes_all ( mpack_track_t * track , bool read , size_t count )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_str_bytes_all`](../document.lm2#L4727):**

```lm2
document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-561)

Источник: [mpack-common.h:1147](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_track_str_bytes_all](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1147)


<a id="method-capi_ea234ce4878c7653"></a>
## `mpack_tree_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `@`.

```c
MPACK_INLINE void * mpack_tree_context ( mpack_tree_t * tree )
```

Возвращает пользовательский context для callback дерева.

**Нативный результат:** `void *`.

см.: mpack_tree_set_context
см.: mpack_tree_init_stream

**Форма вызова [`mpack_tree_context`](../document.lm2#L6695):**

```lm2
document\binary\mpack\mpack_tree_context(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549)

Источник: [mpack-node.h:543](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L543) · [mpack-node.h:549](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L549)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_context](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L549)


<a id="method-capi_d82bd3f9b9389285"></a>
## `mpack_tree_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_tree_destroy ( mpack_tree_t * tree )
```

Уничтожает дерево.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_tree_destroy`](../document.lm2#L6649):**

```lm2
document\binary\mpack\mpack_tree_destroy(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1218)

Источник: [mpack-node.h:526](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L526) · [mpack-node.h:529](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L529)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_destroy](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L529)


<a id="method-capi_4ff9db1471756334"></a>
## `mpack_tree_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_tree_error ( mpack_tree_t * tree )
```

Возвращает состояние ошибки дерева.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_tree_error`](../document.lm2#L6655):**

```lm2
document\binary\mpack\mpack_tree_error(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508)

Источник: [mpack-node.h:505](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L505) · [mpack-node.h:508](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L508)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L508)


<a id="method-capi_8e68a095e8fb8e30"></a>
## `mpack_tree_flag_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_tree_flag_error ( mpack_tree_t * tree , mpack_error_t error )
```

Помещает дерево в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если дерево уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_flag_error`](../document.lm2#L4801):**

```lm2
document\binary\mpack\mpack_tree_flag_error(input_tree input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1233)

Источник: [mpack-node.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L583) · [mpack-node.h:593](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L593)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_flag_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L593)


<a id="method-capi_b5f4785bd744c09f"></a>
## `mpack_tree_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `const_char_ptr` | Байты MessagePack, из которых будет разобрано дерево. † |
| `length` | `size_t` | Длина входных данных дерева в байтах. † |

```c
MPACK_INLINE void mpack_tree_init ( mpack_tree_t * tree , const char * data , size_t length )
```

Устарело.

**Нативный результат:** `void`.

устарел: переименован в mpack_tree_init_data().

**Форма вызова [`mpack_tree_init`](../document.lm2#L4741):**

```lm2
document\binary\mpack\mpack_tree_init(input_tree input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325)

Источник: [mpack-node.h:320](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L320) · [mpack-node.h:325](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L325)


<a id="method-capi_b9db04ab02eec767"></a>
## `mpack_tree_init_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `const_char_ptr` | Байты MessagePack, из которых будет разобрано дерево. † |
| `length` | `size_t` | Длина входных данных дерева в байтах. † |

```c
void mpack_tree_init_data ( mpack_tree_t * tree , const char * data , size_t length )
```

Инициализирует анализатор дерева с заданными данными.

При необходимости настройте дерево, затем вызовите mpack_tree_parse() для его анализа. Дерево будет выделять страницы узлов по мере необходимости и освобождать их при уничтожении.

Дерево необходимо уничтожить с помощью mpack_tree_destroy().

Любые datatype string или blob ссылаются на исходные данные, поэтому данный pointer данных должен оставаться действительным до тех пор, пока дерево не будет уничтожено.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_data`](../document.lm2#L4749):**

```lm2
document\binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1019)

Источник: [mpack-node.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L306) · [mpack-node.h:318](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L318)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_data](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L318)


<a id="method-capi_ed9fb60c06aea73e"></a>
## `mpack_tree_init_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_tree_init_error ( mpack_tree_t * tree , mpack_error_t error )
```

Инициализирует дерево MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для другой function <tt>mpack_tree_init*()</tt> , установка которой может привести к сбою.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_error`](../document.lm2#L4809):**

```lm2
document\binary\mpack\mpack_tree_init_error(input_tree input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1063)

Источник: [mpack-node.h:374](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L374) · [mpack-node.h:379](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L379)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_error](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L379)


<a id="method-capi_89b5ec8723c3ebc8"></a>
## `mpack_tree_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево для инициализации |
| `filename` | `const_char_ptr` | Имя файла, переданное в fopen() для чтения файла. |
| `max_bytes` | `size_t` | Максимальный размер загружаемого файла или 0 для неограниченного размера. |

```c
MPACK_INLINE void mpack_tree_init_file ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

Устарело.

**Нативный результат:** `void`.

устарел: переименован в mpack_tree_init_filename().

**Форма вызова [`mpack_tree_init_file`](../document.lm2#L4762):**

```lm2
document\binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400)

Источник: [mpack-node.h:395](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L395) · [mpack-node.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L400) · [mpack-node.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-node.h#L400) · [mpack-node.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpack/src/mpack/mpack-node.h#L382)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_file](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L400)


<a id="method-capi_e000073b4aad11ac"></a>
## `mpack_tree_init_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево для инициализации |
| `filename` | `const_char_ptr` | Имя файла, переданное в fopen() для чтения файла. |
| `max_bytes` | `size_t` | Максимальный размер загружаемого файла или 0 для неограниченного размера. |

```c
void mpack_tree_init_filename ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

Инициализирует дерево для анализа данного файла. Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

Файл открывается, полностью загружается в memory и закрывается до возврата этого вызова.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_filename`](../document.lm2#L4771):**

```lm2
document\binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1203)

Источник: [mpack-node.h:382](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L382) · [mpack-node.h:393](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L393)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_filename](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L393)


<a id="method-capi_93e2e3aadc3dcf0d"></a>
## `mpack_tree_init_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `const_char_ptr` | Байты MessagePack, из которых будет разобрано дерево. † |
| `length` | `size_t` | Длина входных данных дерева в байтах. † |
| `node_pool` | `@mpack_node_data_t` | Предоставленный вызывающей стороной массив записей узлов для хранения разобранного дерева. † |
| `node_pool_count` | `size_t` | Количество элементов `node_pool`. † |

```c
void mpack_tree_init_pool ( mpack_tree_t * tree , const char * data , size_t length , mpack_node_data_t * node_pool , size_t node_pool_count )
```

Инициализирует анализатор дерева с заданными данными, используя заданный пул данных узла для хранения результатов.

При необходимости настройте дерево, затем вызовите mpack_tree_parse() для его анализа.

Если данные не помещаются в пул, в дереве будет помечен флаг `mpack_error_too_big`.

Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_pool`](../document.lm2#L4789):**

```lm2
document\binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1039)

Источник: [mpack-node.h:360](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L360) · [mpack-node.h:371](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L371)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_pool](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L371)


<a id="method-capi_4e18b47ce8fa9e08"></a>
## `mpack_tree_init_stdfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево для инициализации. |
| `stdfile` | `@FILE` | FILE. |
| `max_bytes` | `size_t` | Максимальный размер загружаемого файла или 0 для неограниченного размера. |
| `close_when_done` | `native_bool` | Если это правда, fclose() будет вызываться для FILE, когда он больше не нужен. Если значение равно false, файл не будет закрыт после завершения чтения. |

```c
void mpack_tree_init_stdfile ( mpack_tree_t * tree , FILE * stdfile , size_t max_bytes , bool close_when_done )
```

Инициализирует дерево для анализа данного libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

FILE полностью загружается в memory (и закрывается, если требуется) до возврата этого вызова.

**Нативный результат:** `void`.

предупреждение: дерево прочитает все данные в FILE перед их анализом. Если это используется на стандартном вводе, parser будет блокироваться до тех пор, пока не закроется, даже если в него было записано полное сообщение!

**Форма вызова [`mpack_tree_init_stdfile`](../document.lm2#L4881):**

```lm2
document\binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1193)

Источник: [mpack-node.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L404) · [mpack-node.h:424](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_stdfile](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L424)


<a id="method-capi_2428ea94225aa229"></a>
## `mpack_tree_init_stream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | parser дерева |
| `read_fn` | `mpack_tree_read_t` | function чтения |
| `context` | `@` | context для function чтения |
| `max_message_size` | `size_t` | Максимальный размер сообщения в byte |
| `max_message_nodes` | `size_t` | Максимальное количество узлов в сообщении. См. |

```c
void mpack_tree_init_stream ( mpack_tree_t * tree , mpack_tree_read_t read_fn , void * context , size_t max_message_size , size_t max_message_nodes )
```

Инициализирует анализатор дерева из неограниченного stream или stream неизвестной длины.

Анализатор можно использовать для чтения одного сообщения из stream неизвестной длины или нескольких сообщений из неограниченного stream, что позволяет использовать его для связи RPC. Вызовите `mpack_tree_parse`() для анализа сообщения из блокирующего stream или `mpack_tree_try_parse`() для неблокирующего stream.

stream будет использовать расширяемый внутренний buffer для хранения самого последнего сообщения, а также выделенные страницы узлов для дерева синтаксического анализа.

В этой function должны быть указаны максимальные допуски на размер сообщения и количество узлов (поскольку stream не ограничен). Их можно изменить позже с помощью mpack_tree_set_limits().

mpack_node_data_t  для размера узлов.

**Нативный результат:** `void`.

см.: mpack_tree_read_t
см.: mpack_reader_context()

**Форма вызова [`mpack_tree_init_stream`](../document.lm2#L4839):**

```lm2
document\binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1072)

Источник: [mpack-node.h:329](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L329) · [mpack-node.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L356)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_init_stream](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L356)


<a id="method-capi_40a8a008a7b13620"></a>
## `mpack_tree_missing_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_tree_missing_node ( mpack_tree_t * tree )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_tree_missing_node`](../document.lm2#L6664):**

```lm2
document\binary\mpack\mpack_tree_missing_node(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292)

Источник: [mpack-node.h:292](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_missing_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L292)


<a id="method-capi_101e00d5a988acb0"></a>
## `mpack_tree_nil_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_tree_nil_node ( mpack_tree_t * tree )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_tree_nil_node`](../document.lm2#L6669):**

```lm2
document\binary\mpack\mpack_tree_nil_node(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288)

Источник: [mpack-node.h:288](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_nil_node](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L288)


<a id="method-capi_eef4ec5a7dc3f07d"></a>
## `mpack_tree_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

```c
void mpack_tree_parse ( mpack_tree_t * tree )
```

Анализирует сообщение MessagePack в дереве immutable узлов.

В случае успеха корневой узел будет доступен под именем `mpack_tree_root`().
В противном случае будет отмечена соответствующая ошибка.

Его можно вызывать повторно для анализа серии сообщений из источника данных. При этом все предыдущие узлы этого дерева и их содержимое (включая корневой узел) становятся недействительными.

Если это вызывается с stream (см. `mpack_tree_init_stream`()), stream должен блокироваться до тех пор, пока данные не станут доступны. (В противном случае, если это вызывается в неблокирующем stream, синтаксический анализ завершится с ошибкой `mpack_error_io`, когда function заполнения вернет 0.)

Невозможно восстановить дерево в состоянии ошибки. Его необходимо уничтожить.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_parse`](../document.lm2#L6714):**

```lm2
document\binary\mpack\mpack_tree_parse(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-939)

Источник: [mpack-node.h:453](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L453) · [mpack-node.h:470](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L470)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_parse](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L470)


<a id="method-capi_f8e99d1f938a5226"></a>
## `mpack_tree_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_tree_root ( mpack_tree_t * tree )
```

Возвращает корневой узел дерева, если дерево не находится в состоянии ошибки. В противном случае возвращает нулевой узел.

mpack_tree_parse() никогда не вызывался, дерево подтвердит.

Древовидные function

**Нативный результат:** `mpack_node_t`.

предупреждение: перед вызовом этого метода необходимо вызвать mpack_tree_parse(). Если

**Форма вызова [`mpack_tree_root`](../document.lm2#L6675):**

```lm2
document\binary\mpack\mpack_tree_root(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-993)

Источник: [mpack-node.c:989](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.c#L989) · [mpack-node.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L496) · [mpack-node.h:503](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L503)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_root](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L503)


<a id="method-capi_c805ded352b63f2f"></a>
## `mpack_tree_set_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево MPack. |
| `context` | `@` | Пользовательские данные для передачи в callback дерева. |

```c
MPACK_INLINE void mpack_tree_set_context ( mpack_tree_t * tree , void * context )
```

Устанавливает пользовательский pointer для передачи в callback дерева, такие как демонтаж.

**Нативный результат:** `void`.

см.: mpack_reader_context()

**Форма вызова [`mpack_tree_set_context`](../document.lm2#L4863):**

```lm2
document\binary\mpack\mpack_tree_set_context(input_tree input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539)

Источник: [mpack-node.h:531](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L531) · [mpack-node.h:539](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L539)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_set_context](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L539)


<a id="method-capi_7c545f350576b7e9"></a>
## `mpack_tree_set_error_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево MPack. |
| `error_fn` | `mpack_tree_error_t` | function, вызываемая при обнаружении ошибки в дереве. |

```c
MPACK_INLINE void mpack_tree_set_error_handler ( mpack_tree_t * tree , mpack_tree_error_t error_fn )
```

Устанавливает function ошибки, которая будет вызываться, когда в дереве отмечена ошибка.

Обычно это следует использовать с mpack_tree_set_context() для регистрации пользовательского pointer для передачи function ошибки.

См. определение mpack_tree_error_t для получения дополнительной информации о том, что вы можете сделать с помощью callback при ошибке.

**Нативный результат:** `void`.

см.: mpack_tree_error_t

**Форма вызова [`mpack_tree_set_error_handler`](../document.lm2#L4821):**

```lm2
document\binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566)

Источник: [mpack-node.h:553](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L553) · [mpack-node.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_set_error_handler](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L566)


<a id="method-capi_cffb990a5e1d2993"></a>
## `mpack_tree_set_limits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | parser дерева |
| `max_message_size` | `size_t` | Максимальный размер сообщения в byte |
| `max_message_nodes` | `size_t` | Максимальное количество узлов в сообщении. См. |

```c
void mpack_tree_set_limits ( mpack_tree_t * tree , size_t max_message_size , size_t max_message_nodes )
```

Устанавливает максимальный размер byte и максимальное количество узлов, разрешенных для одного сообщения.

По умолчанию используется SIZE_MAX (без ограничений), если не вызывается `mpack_tree_init_stream`() (где требуются максимальные значения).

Если используется пул узлов, предел узлов равен меньшему из этого предела и размера пула.

mpack_node_data_t для размера узлов.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_set_limits`](../document.lm2#L4908):**

```lm2
document\binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1089)

Источник: [mpack-node.h:436](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L436) · [mpack-node.h:450](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L450)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_set_limits](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L450)


<a id="method-capi_c2bc267336e27c1a"></a>
## `mpack_tree_set_teardown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево MPack. |
| `teardown` | `mpack_tree_teardown_t` | function, вызываемая при уничтожении дерева. |

```c
MPACK_INLINE void mpack_tree_set_teardown ( mpack_tree_t * tree , mpack_tree_teardown_t teardown )
```

Устанавливает function удаления, которая будет вызываться при уничтожении дерева.

Обычно это следует использовать с mpack_tree_set_context() для регистрации пользовательского pointer для передачи function удаления.

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_set_teardown`](../document.lm2#L4851):**

```lm2
document\binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579)

Источник: [mpack-node.h:570](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L570) · [mpack-node.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L579)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_set_teardown](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L579)


<a id="method-capi_a5ac14d4475c244a"></a>
## `mpack_tree_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_tree_size ( mpack_tree_t * tree )
```

Возвращает размер текущего проанализированного сообщения в byte.

Если в buffer есть что-то после object MessagePack, это можно использовать для его поиска.

Это значение равно нулю, если во время анализа дерева произошла ошибка (поскольку часть данных, которую занимает первый полный object, не может быть определена, если данные недействительны или повреждены).

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_tree_size`](../document.lm2#L6705):**

```lm2
document\binary\mpack\mpack_tree_size(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-node.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522)

Источник: [mpack-node.h:512](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L512) · [mpack-node.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L522)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_size](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L522)


<a id="method-capi_b06c3d134583060c"></a>
## `mpack_tree_try_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_tree_try_parse ( mpack_tree_t * tree )
```

Пытается проанализировать сообщение MessagePack из неблокирующего stream в дерево immutable узлов.

В дерево в mpack_tree_init_stream() должна быть передана неблокирующая function чтения.

Если это возвращает true, сообщение доступно в mpack_tree_root(). Узлы дерева и данные будут действительны до следующего запуска анализа.

Если это возвращает false, сообщение недоступно, поскольку либо еще недостаточно данных, либо произошла ошибка. Вы должны проверять дерево на наличие ошибок всякий раз, когда это возвращает false. Если ошибки нет, попробуйте еще раз позже, когда будет доступно больше данных. (Вам потребуется выбрать()/poll() для базового socket или использовать какой-либо другой асинхронный механизм, чтобы определить, когда у него есть данные.)

Невозможно восстановить дерево в состоянии ошибки. Его необходимо уничтожить.

**Нативный результат:** `bool`.

см.: mpack_tree_init_stream()

**Форма вызова [`mpack_tree_try_parse`](../document.lm2#L6685):**

```lm2
document\binary\mpack\mpack_tree_try_parse(input_tree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-node.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-970)

Источник: [mpack-node.h:472](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L472) · [mpack-node.h:494](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_tree_try_parse](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-node.h#L494)


<a id="method-capi_fc0210441f572c98"></a>
## `mpack_type_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `mpack_type_t` | Категория значения MessagePack, для которой требуется текстовое имя. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mpack_type_to_string ( mpack_type_t type )
```

Преобразует type MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_type_to_string`](../document.lm2#L6103):**

```lm2
document\binary\mpack\mpack_type_to_string(input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-52)

Источник: [mpack-common.h:210](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L210) · [mpack-common.h:214](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_type_to_string](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L214)


<a id="method-capi_bbbb000d8d92d23f"></a>
## `mpack_utf8_check`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_utf8_check ( const char * str , size_t bytes )
```

Возвращает true, если заданная string UTF-8  действительна.

**Нативный результат:** `bool`.

**Форма вызова [`mpack_utf8_check`](../document.lm2#L2805):**

```lm2
document\binary\mpack\mpack_utf8_check(input_str input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-691)

Источник: [mpack-common.h:1164](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1164) · [mpack-common.h:1167](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1167)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_utf8_check](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1167)


<a id="method-capi_cb79da0415c2c689"></a>
## `mpack_utf8_check_no_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_utf8_check_no_null ( const char * str , size_t bytes )
```

Возвращает true, если заданная string UTF-8  действительна и не содержит нулевых символов.

**Нативный результат:** `bool`.

**Форма вызова [`mpack_utf8_check_no_null`](../document.lm2#L2812):**

```lm2
document\binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-common.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-695)

Источник: [mpack-common.h:1169](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1169) · [mpack-common.h:1172](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1172)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack: mpack_utf8_check_no_null](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-common.h#L1172)


<a id="method-capi_f0839668df1a57fa"></a>
## `mpack_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `MPACK_EXTERN_C_END_void`.

```c
MPACK_EXTERN_C_END MPACK_INLINE void mpack_write ( mpack_writer_t * writer , int8_t value )
```

Универсальные средства записи C++ для примитивных значений

**Нативный результат:** `MPACK_EXTERN_C_END void`.

**Форма вызова [`mpack_write`](../document.lm2#L5143):**

```lm2
document\binary\mpack\mpack_write(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [mpack-writer.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1185) · [mpack-writer.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1189) · [mpack-writer.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1193) · [mpack-writer.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1197) · [mpack-writer.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1201) · [mpack-writer.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1205) · [mpack-writer.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1209) · [mpack-writer.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1213) · [mpack-writer.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1217) · [mpack-writer.h:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1221) · [mpack-writer.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1225) · [mpack-writer.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1229) · [mpack-writer.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1233)

Источник: [mpack-writer.h:1176](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1176) · [mpack-writer.h:1185](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1185)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41bdf82b81018ad8"></a>
## `mpack_write_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `data` | `const_char_ptr` | Байты данных для записи через writer MessagePack. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_bin ( mpack_writer_t * writer , const char * data , uint32_t count )
```

Записывает двоичный объект.

Для потоковой передачи двоичного объекта по частям используйте вместо этого mpack_start_bin().

Вам не следует вызывать mpack_finish_bin() после этого вызова; это выполняет как старт, так и финиш.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_bin`](../document.lm2#L5017):**

```lm2
document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1303)

Источник: [mpack-writer.h:930](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L930) · [mpack-writer.h:938](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L938)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_835683f852b2a7d8"></a>
## `mpack_write_bool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `native_bool` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_bool ( mpack_writer_t * writer , bool value )
```

Записывает boolean значение.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_bool`](../document.lm2#L5332):**

```lm2
document\binary\mpack\mpack_write_bool(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-648)

Источник: [mpack-writer.h:618](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L618) · [mpack-writer.h:619](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L619)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_82bdb2ab5af035be"></a>
## `mpack_write_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `data` | `const_char_ptr` | Байты данных для записи через writer MessagePack. † |
| `count` | `size_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_bytes ( mpack_writer_t * writer , const char * data , size_t count )
```

Записывает часть byte для string, двоичного объекта или type расширения, который был открыт mpack_write_tag() или одной из function mpack_start_*().

Его можно вызывать несколько раз для записи данных порциями, если общее количество записанных byte соответствует счетчику, указанному при запуске составного type.

По завершении необходимо вызвать соответствующую function mpack_finish_*().

Чтобы сразу записать целую string, двоичный объект или type расширения, используйте вместо этого одну из function mpack_write_*().

**Нативный результат:** `void`.

см.: mpack_write_tag()
см.: mpack_start_str()
см.: mpack_start_bin()
см.: mpack_start_ext()
см.: mpack_finish_str()
см.: mpack_finish_bin()
см.: mpack_finish_ext()
см.: mpack_finish_type()

**Форма вызова [`mpack_write_bytes`](../document.lm2#L5003):**

```lm2
document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1319)

Источник: [mpack-writer.h:1000](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1000) · [mpack-writer.h:1022](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1022)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b07f3659922b6d07"></a>
## `mpack_write_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_cstr ( mpack_writer_t * writer , const char * cstr )
```

Записывает string, завершающуюся нулем. (Нулевой терминатор не записывается.)

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8_cstr(), особенно если вы будете читать его как UTF-8.

. Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_cstr`](../document.lm2#L4920):**

```lm2
document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1325)

Источник: [mpack-writer.h:874](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L874) · [mpack-writer.h:885](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L885)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7fa961f4f87b4eae"></a>
## `mpack_write_cstr_or_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

Записывает string с нулевым завершением или нулевой узел, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8_cstr_or_nil(), особенно если вы будете читать его как UTF-8.

. Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_cstr_or_nil`](../document.lm2#L4928):**

```lm2
document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1333)

Источник: [mpack-writer.h:887](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L887) · [mpack-writer.h:899](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L899)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7442950fa35fd528"></a>
## `mpack_write_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `double` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_double ( mpack_writer_t * writer , double value )
```

Пишет double.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_double`](../document.lm2#L5050):**

```lm2
document\binary\mpack\mpack_write_double(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1084)

Источник: [mpack-writer.h:611](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L611) · [mpack-writer.h:612](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L612)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2229d4f1c281bfe2"></a>
## `mpack_write_ext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `data` | `const_char_ptr` | Байты данных для записи через writer MessagePack. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_ext ( mpack_writer_t * writer , int8_t exttype , const char * data , uint32_t count )
```

Записывает type расширения.

Для потоковой передачи BLOB-объекта расширения частями используйте вместо этого mpack_start_ext().

type расширений [0, 127] a доступны для type, специфичных для приложения. type расширений [-128, -1] a зарезервированы для будущих расширений MessagePack.

Вам не следует вызывать mpack_finish_ext() после этого вызова; это выполняет как старт, так и финиш.

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_write_ext`](../document.lm2#L5170):**

```lm2
document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1311)

Источник: [mpack-writer.h:941](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L941) · [mpack-writer.h:954](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f67947729fefdee6"></a>
## `mpack_write_false`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_write_false ( mpack_writer_t * writer )
```

Записывает boolean значение со значением false.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_false`](../document.lm2#L6816):**

```lm2
document\binary\mpack\mpack_write_false(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-656)

Источник: [mpack-writer.h:624](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L624) · [mpack-writer.h:625](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L625)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_3e6baab94dd58df6"></a>
## `mpack_write_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `float` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_float ( mpack_writer_t * writer , float value )
```

Пишет float.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_float`](../document.lm2#L5062):**

```lm2
document\binary\mpack\mpack_write_float(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1072)

Источник: [mpack-writer.h:603](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L603) · [mpack-writer.h:604](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L604)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e47410e655b94d05"></a>
## `mpack_write_i16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int16_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i16 ( mpack_writer_t * writer , int16_t value )
```

Записывает 16-битное integer в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i16`](../document.lm2#L5074):**

```lm2
document\binary\mpack\mpack_write_i16(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-986)

Источник: [mpack-writer.h:562](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L562) · [mpack-writer.h:563](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L563)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c1eafd5678fd8bab"></a>
## `mpack_write_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int32_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i32 ( mpack_writer_t * writer , int32_t value )
```

Записывает 32-битное integer в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i32`](../document.lm2#L5086):**

```lm2
document\binary\mpack\mpack_write_i32(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1008)

Источник: [mpack-writer.h:565](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L565) · [mpack-writer.h:566](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a9a9b202f7e51c5b"></a>
## `mpack_write_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i64 ( mpack_writer_t * writer , int64_t value )
```

Записывает 64-битное integer в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i64`](../document.lm2#L5109):**

```lm2
document\binary\mpack\mpack_write_i64(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1034)

Источник: [mpack-writer.h:568](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L568) · [mpack-writer.h:569](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L569)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0fce32f512f6b486"></a>
## `mpack_write_i8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i8 ( mpack_writer_t * writer , int8_t value )
```

Записывает 8-битное integer в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i8`](../document.lm2#L5154):**

```lm2
document\binary\mpack\mpack_write_i8(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-972)

Источник: [mpack-writer.h:559](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L559) · [mpack-writer.h:560](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L560)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0bd2ec2bd48cd56d"></a>
## `mpack_write_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE void mpack_write_int ( mpack_writer_t * writer , int64_t value )
```

Записывает integer в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_int`](../document.lm2#L5116):**

```lm2
document\binary\mpack\mpack_write_int(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-572)

Источник: [mpack-writer.h:571](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L571) · [mpack-writer.h:572](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L572)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b53f1222a57a609b"></a>
## `mpack_write_kv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `key` | `const_char_ptr` | Строковый ключ с завершающим нулём, записываемый перед соответствующим значением. † |
| `value` | `int8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE void mpack_write_kv ( mpack_writer_t * writer , const char * key , int8_t value )
```

Универсальная запись C++ для пар ключ-значение

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_kv`](../document.lm2#L4975):**

```lm2
document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [mpack-writer.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1239) · [mpack-writer.h:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1244) · [mpack-writer.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1249) · [mpack-writer.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1254) · [mpack-writer.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1259) · [mpack-writer.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1264) · [mpack-writer.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1269) · [mpack-writer.h:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1274) · [mpack-writer.h:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1279) · [mpack-writer.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1284) · [mpack-writer.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1289) · [mpack-writer.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1294) · [mpack-writer.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1299)

Источник: [mpack-writer.h:1237](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1237) · [mpack-writer.h:1239](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L1239)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cefc3dba276d9ec8"></a>
## `mpack_write_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_write_nil ( mpack_writer_t * writer )
```

Пишет ноль.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_nil`](../document.lm2#L6822):**

```lm2
document\binary\mpack\mpack_write_nil(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-644)

Источник: [mpack-writer.h:627](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L627) · [mpack-writer.h:628](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L628)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_23fd96a6c4aba9f1"></a>
## `mpack_write_object_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `data` | `const_char_ptr` | Готовый объект в кодировке MessagePack для прямого копирования в выходной поток. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

```c
void mpack_write_object_bytes ( mpack_writer_t * writer , const char * data , size_t bytes )
```

Напишите предварительно закодированный object пакета сообщений.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_object_bytes`](../document.lm2#L4989):**

```lm2
document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-660)

Источник: [mpack-writer.h:630](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L630) · [mpack-writer.h:631](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L631)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c7f5cd4217023529"></a>
## `mpack_write_raw_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `raw_value` | `uint64_t` | Битовое представление числа IEEE для записи без преобразования через C-число с плавающей точкой. † |

```c
void mpack_write_raw_double ( mpack_writer_t * writer , uint64_t raw_value )
```

Записывает double из необработанного uint64_t.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_raw_double`](../document.lm2#L5480):**

```lm2
document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1089)

Источник: [mpack-writer.h:614](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L614) · [mpack-writer.h:615](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L615)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cfb729cd54ec5cb6"></a>
## `mpack_write_raw_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `raw_value` | `uint32_t` | Битовое представление числа IEEE для записи без преобразования через C-число с плавающей точкой. † |

```c
void mpack_write_raw_float ( mpack_writer_t * writer , uint32_t raw_value )
```

Записывает float из необработанного uint32_t.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_raw_float`](../document.lm2#L5457):**

```lm2
document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1077)

Источник: [mpack-writer.h:606](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L606) · [mpack-writer.h:607](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L607)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1fa06c4dd09eba00"></a>
## `mpack_write_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_str ( mpack_writer_t * writer , const char * str , uint32_t length )
```

Пишет string.

Для потоковой передачи string частями используйте вместо этого mpack_start_str().

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8(), особенно если вы будете читать его обратно как UTF-8.

. Вам не следует вызывать mpack_finish_str() после вызова этого; это выполняет как старт, так и финиш.

Составные помощники и другие function

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_str`](../document.lm2#L5030):**

```lm2
document\binary\mpack\mpack_write_str(input_writer input_str input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1248)

Источник: [mpack-writer.c:1244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.c#L1244) · [mpack-writer.h:846](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L846) · [mpack-writer.h:859](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L859)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41db42b324b84b29"></a>
## `mpack_write_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

```c
void mpack_write_tag ( mpack_writer_t * writer , mpack_tag_t tag )
```

Записывает заголовок object MessagePack (тег MPack).

Если значение представляет собой карту, array, string, двоичный type или type расширения, содержащиеся в нем элементы или byte должны быть записаны отдельно и должна быть вызвана соответствующая function завершения (как если бы была вызвана одна из function mpack_start_*().)

**Нативный результат:** `void`.

см.: mpack_write_bytes()
см.: mpack_finish_map()
см.: mpack_finish_array()
см.: mpack_finish_str()
см.: mpack_finish_bin()
см.: mpack_finish_ext()
см.: mpack_finish_type()

**Форма вызова [`mpack_write_tag`](../document.lm2#L5217):**

```lm2
document\binary\mpack\mpack_write_tag(input_writer input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-592)

Источник: [mpack-writer.h:532](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L532) · [mpack-writer.h:548](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L548)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7b216b4948881c38"></a>
## `mpack_write_timestamp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Писатель |
| `seconds` | `int64_t` | Число секунд (со знаком) с момента 1970-01-01T00:00:00Z. |
| `nanoseconds` | `uint32_t` | Дополнительное количество наносекунд от 0 до 999,999,999  включительно. |

```c
void mpack_write_timestamp ( mpack_writer_t * writer , int64_t seconds , uint32_t nanoseconds )
```

Записывает timestamp.

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_write_timestamp`](../document.lm2#L5130):**

```lm2
document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1096)

Источник: [mpack-writer.h:634](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L634) · [mpack-writer.h:643](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L643)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9365c7522e4c4420"></a>
## `mpack_write_timestamp_seconds`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Писатель |
| `seconds` | `int64_t` | Число секунд (со знаком) с момента 1970-01-01T00:00:00Z. |

```c
MPACK_INLINE void mpack_write_timestamp_seconds ( mpack_writer_t * writer , int64_t seconds )
```

Записывает метку времени с заданным количеством секунд (и нулевыми наносекундами).

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_write_timestamp_seconds`](../document.lm2#L5098):**

```lm2
document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-653)

Источник: [mpack-writer.h:645](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L645) · [mpack-writer.h:653](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c315c6bcdba2c294"></a>
## `mpack_write_timestamp_struct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `timestamp` | `mpack_timestamp_t` | Временная отметка с секундами и наносекундами для кодирования. † |

```c
MPACK_INLINE void mpack_write_timestamp_struct ( mpack_writer_t * writer , mpack_timestamp_t timestamp )
```

Записывает timestamp.

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_EXTENSIONS`.

**Форма вызова [`mpack_write_timestamp_struct`](../document.lm2#L5229):**

```lm2
document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-662)

Источник: [mpack-writer.h:657](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L657) · [mpack-writer.h:662](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L662)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02f008906efffc20"></a>
## `mpack_write_true`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_write_true ( mpack_writer_t * writer )
```

Записывает boolean значение со значением true.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_true`](../document.lm2#L6828):**

```lm2
document\binary\mpack\mpack_write_true(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-652)

Источник: [mpack-writer.h:621](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L621) · [mpack-writer.h:622](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L622)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d89ddcc75333315a"></a>
## `mpack_write_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint16_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u16 ( mpack_writer_t * writer , uint16_t value )
```

Записывает 16-битное integer без знака в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u16`](../document.lm2#L5411):**

```lm2
document\binary\mpack\mpack_write_u16(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-924)

Источник: [mpack-writer.h:579](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L579) · [mpack-writer.h:580](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L580)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b697484f272de59"></a>
## `mpack_write_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint32_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u32 ( mpack_writer_t * writer , uint32_t value )
```

Записывает 32-битное integer без знака в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u32`](../document.lm2#L5468):**

```lm2
document\binary\mpack\mpack_write_u32(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-939)

Источник: [mpack-writer.h:582](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L582) · [mpack-writer.h:583](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b40115b7786d8fa"></a>
## `mpack_write_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u64 ( mpack_writer_t * writer , uint64_t value )
```

Записывает 64-битное integer без знака в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u64`](../document.lm2#L5491):**

```lm2
document\binary\mpack\mpack_write_u64(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-956)

Источник: [mpack-writer.h:585](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L585) · [mpack-writer.h:586](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L586)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b442bbd42e269639"></a>
## `mpack_write_u8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u8 ( mpack_writer_t * writer , uint8_t value )
```

Записывает 8-битное integer без знака в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u8`](../document.lm2#L5510):**

```lm2
document\binary\mpack\mpack_write_u8(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-911)

Источник: [mpack-writer.h:576](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L576) · [mpack-writer.h:577](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L577)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_93efe0fac0270d80"></a>
## `mpack_write_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE void mpack_write_uint ( mpack_writer_t * writer , uint64_t value )
```

Записывает integer без знака в наиболее эффективной доступной упаковке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_uint`](../document.lm2#L5498):**

```lm2
document\binary\mpack\mpack_write_uint(input_writer input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-589)

Источник: [mpack-writer.h:588](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L588) · [mpack-writer.h:589](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L589)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6ae4f0263848e039"></a>
## `mpack_write_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_utf8 ( mpack_writer_t * writer , const char * str , uint32_t length )
```

Записывает string, проверяя ее корректность UTF-8..

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

mpack_error_invalid, если string недействительна UTF-8

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_utf8`](../document.lm2#L5038):**

```lm2
document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1340)

Источник: [mpack-writer.h:861](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L861) · [mpack-writer.h:872](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L872)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4dad4c2af4a596f6"></a>
## `mpack_write_utf8_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_utf8_cstr ( mpack_writer_t * writer , const char * cstr )
```

Записывает string с нулевым завершением, гарантируя, что она действительна. UTF-8. (Нулевой терминатор не записывается.)

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

mpack_error_invalid, если string недействительна UTF-8

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_utf8_cstr`](../document.lm2#L4935):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1349)

Источник: [mpack-writer.h:901](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L901) · [mpack-writer.h:913](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L913)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f3f8c85f230e598b"></a>
## `mpack_write_utf8_cstr_or_nil`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_utf8_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

Записывает string с нулевым завершением, гарантируя, что она действительна UTF-8, или записывает ноль, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

mpack_error_invalid, если string недействительна UTF-8

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_utf8_cstr_or_nil`](../document.lm2#L4943):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1359)

Источник: [mpack-writer.h:915](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L915) · [mpack-writer.h:928](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L928)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b8976a67a745d6f"></a>
## `mpack_writer_buffer_left`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_left ( mpack_writer_t * writer )
```

Возвращает объем оставшегося места в buffer. Это значение может быть сброшено после записи, если byte сбрасываются в базовый stream.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_writer_buffer_left`](../document.lm2#L6753):**

```lm2
document\binary\mpack\mpack_writer_buffer_left(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-492)

Источник: [mpack-writer.h:488](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L488) · [mpack-writer.h:492](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L492)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c65c200fe1e86757"></a>
## `mpack_writer_buffer_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_size ( mpack_writer_t * writer )
```

Возвращает (текущий) размер buffer. Это может измениться после записи, если callback сброса изменит buffer.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_writer_buffer_size`](../document.lm2#L6760):**

```lm2
document\binary\mpack\mpack_writer_buffer_size(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-500)

Источник: [mpack-writer.h:496](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L496) · [mpack-writer.h:500](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4bdcb9ebc7c45162"></a>
## `mpack_writer_buffer_used`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_used ( mpack_writer_t * writer )
```

Возвращает количество byte, хранящихся в данный момент в buffer. Это может быть меньше общего количества записанных byte, если byte были сброшены в базовый stream.

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_writer_buffer_used`](../document.lm2#L6767):**

```lm2
document\binary\mpack\mpack_writer_buffer_used(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-484)

Источник: [mpack-writer.h:479](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L479) · [mpack-writer.h:484](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L484)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ab9d21f22d7f79c3"></a>
## `mpack_writer_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `@`.

```c
MPACK_INLINE void * mpack_writer_context ( mpack_writer_t * writer )
```

Возвращает пользовательский context для callback записи.

**Нативный результат:** `void *`.

см.: mpack_writer_set_context
см.: mpack_writer_set_flush

**Форма вызова [`mpack_writer_context`](../document.lm2#L6742):**

```lm2
document\binary\mpack\mpack_writer_context(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-400)

Источник: [mpack-writer.h:394](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L394) · [mpack-writer.h:400](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1feed7fdf766ac83"></a>
## `mpack_writer_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_writer_destroy ( mpack_writer_t * writer )
```

Очищает модуль записи MPack, очищая и закрывая базовый stream, если таковой имеется. Возвращает окончательное состояние ошибки средства записи.

Сброс не выполняется, если устройство записи находится в состоянии ошибки. Присоединенная function удаления вызывается независимо от того, находится ли записывающее устройство в состоянии ошибки.

Это будет подтверждено в режиме отслеживания, если средство записи не находится в состоянии ошибки и имеет какие-либо незакрытые составные type. Если вы хотите отменить запись в середине документа, вам необходимо пометить ошибку в записывающем устройстве перед его уничтожением (например, mpack_error_data).

Обратите внимание, что программа записи может вызвать ошибку и вызвать обработчик ошибок во время финальной очистки. Выполнять longjmp или выбрасывать этот обработчик ошибок безопасно, но если вы это сделаете, модуль записи не будет уничтожен и function удаления не будет вызвана. Вы по-прежнему можете получить состояние ошибки записи, и вам придется снова вызвать `mpack_writer_destroy`(). (Второй вызов гарантированно не приведет к повторному вызову вашего обработчика ошибок, поскольку модуль записи уже находится в состоянии ошибки.)

**Нативный результат:** `mpack_error_t`.

см.: mpack_writer_set_error_handler
см.: mpack_writer_set_flush
см.: mpack_writer_set_teardown
см.: mpack_writer_flag_error
см.: mpack_error_data

**Форма вызова [`mpack_writer_destroy`](../document.lm2#L6726):**

```lm2
document\binary\mpack\mpack_writer_destroy(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-531)

Источник: [mpack-writer.h:330](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L330) · [mpack-writer.h:356](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L356)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_031ac310a99cd714"></a>
## `mpack_writer_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_writer_error ( mpack_writer_t * writer )
```

Запрашивает состояние ошибки средства записи MPack.

Если модуль записи находится в состоянии ошибки, вам следует удалить все данные с момента последней проверки flag ошибки. flag ошибки не может быть сброшен.

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_writer_error`](../document.lm2#L6732):**

```lm2
document\binary\mpack\mpack_writer_error(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-528)

Источник: [mpack-writer.h:522](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L522) · [mpack-writer.h:528](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L528)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4faaa64440a4d631"></a>
## `mpack_writer_flag_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_writer_flag_error ( mpack_writer_t * writer , mpack_error_t error )
```

Помещает средство записи в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные во время их записи или если вы хотите отменить запись в середине документа. (Автор записи подтвердит, если вы попытаетесь уничтожить его без ошибок и с незамкнутыми составными type. В этом случае вам следует пометить mpack_error_data перед его уничтожением.)

Если средство записи уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

**Нативный результат:** `void`.

см.: mpack_writer_destroy
см.: mpack_error_data

**Форма вызова [`mpack_writer_flag_error`](../document.lm2#L5197):**

```lm2
document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-363)

Источник: [mpack-writer.h:504](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L504) · [mpack-writer.h:520](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4028be0111232b5d"></a>
## `mpack_writer_flush_message`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_writer_flush_message ( mpack_writer_t * writer )
```

Сбрасывает любые буферизованные данные в базовый stream.

Если средство записи подключено к socket и вы держите его открытым, вам нужно будет вызвать его после написания сообщения (или набора сообщений), чтобы данные действительно были отправлены.

Нет необходимости вызывать это, если впоследствии вы не оставите средство записи открытым. Вы можете просто вызвать `mpack_writer_destroy()`, и он будет очищен перед очисткой.

Это будет подтверждено, если записывающему устройству не назначена function очистки.

Если отслеживание записи включено, это приведет к прерыванию и пометке @ref mpack_error_bug, если у средства записи есть какие-либо открытые составные type, гарантируя, что ни один составной type еще не открыт. Это предотвращает появление бесконечного сообщения из-за ошибки «отсутствует завершение».

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_flush_message`](../document.lm2#L6834):**

```lm2
document\binary\mpack\mpack_writer_flush_message(input_writer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-382)

Источник: [mpack-writer.h:459](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L459) · [mpack-writer.h:477](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_07873768560b69d6"></a>
## `mpack_writer_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `buffer` | `@char` | buffer, в который записываются данные MessagePack. |
| `size` | `size_t` | Размер buffer. |

```c
void mpack_writer_init ( mpack_writer_t * writer , char * buffer , size_t size )
```

Инициализирует модуль записи MPack с заданным buffer. Средство записи не принимает на себя владение buffer.

Попытка записи за пределы buffer приведет к ошибке mpack_error_too_big, если только с помощью mpack_writer_set_flush() не установлена function очистки. Чтобы использовать данные без очистки, вызовите mpack_writer_buffer_used(), чтобы определить количество записанных byte.

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init`](../document.lm2#L5374):**

```lm2
document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-124)

Источник: [mpack-writer.h:231](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L231) · [mpack-writer.h:244](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L244)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_673b615344c00b20"></a>
## `mpack_writer_init_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_writer_init_error ( mpack_writer_t * writer , mpack_error_t error )
```

Инициализирует модуль записи MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для mpack_writer_init(), которая может привести к сбою при настройке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_error`](../document.lm2#L5205):**

```lm2
document\binary\mpack\mpack_writer_init_error(input_writer input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-139)

Источник: [mpack-writer.h:267](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L267) · [mpack-writer.h:271](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L271)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cbff09b5417446b4"></a>
## `mpack_writer_init_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
MPACK_INLINE void mpack_writer_init_file ( mpack_writer_t * writer , const char * filename )
```

Устарело.

**Нативный результат:** `void`.

устарел: переименован в mpack_writer_init_filename().

**Форма вызова [`mpack_writer_init_file`](../document.lm2#L4954):**

```lm2
document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-287)

Источник: [mpack-writer.h:282](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L282) · [mpack-writer.h:287](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L287)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_13c0e4297473490b"></a>
## `mpack_writer_init_filename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void mpack_writer_init_filename ( mpack_writer_t * writer , const char * filename )
```

Инициализирует модуль записи MPack, который записывает в файл.

mpack_error_memory, если выделение не удалось. mpack_error_io, если файл невозможно открыть.

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_filename`](../document.lm2#L4961):**

```lm2
document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-350)

Источник: [mpack-writer.h:274](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L274) · [mpack-writer.h:280](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L280)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_076a676cd78471eb"></a>
## `mpack_writer_init_growable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `data` | `@@char` | Где разместить выделенные данные. |
| `size` | `@size_t` | Где писать размер данных. |

```c
void mpack_writer_init_growable ( mpack_writer_t * writer , char * * data , size_t * size )
```

Инициализирует модуль записи MPack, используя расширяемый buffer.

Данные помещаются в данный pointer данных, если и когда средство записи уничтожается без ошибок. pointer данных имеет вид NULL во время записи и останется NULL в случае возникновения ошибки.

Выделенные данные должны быть освобождены с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_memory, если buffer не увеличивается при очистке.

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_growable`](../document.lm2#L5388):**

```lm2
document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-276)

Источник: [mpack-writer.h:247](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L247) · [mpack-writer.h:264](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L264)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6c37617af322963d"></a>
## `mpack_writer_init_stdfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `stdfile` | `@FILE` | FILE. |
| `close_when_done` | `native_bool` | Если это правда, fclose() будет вызываться для FILE, когда он больше не нужен. Если значение равно false, файл не будет сброшен или закрыт после завершения записи. |

```c
void mpack_writer_init_stdfile ( mpack_writer_t * writer , FILE * stdfile , bool close_when_done )
```

Инициализирует модуль записи MPack, который записывает в libc FILE. Это можно использовать для записи в стандартный вывод или стандартный поток ошибок или в файл, открытый отдельно.

**Нативный результат:** `void`.

примечание: запись находится в буфере. Если вы хотите записать другие данные в FILE между сообщениями, вы должны сначала очистить его.

см.: mpack_writer_flush_message

**Форма вызова [`mpack_writer_init_stdfile`](../document.lm2#L5360):**

```lm2
document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-329)

Источник: [mpack-writer.h:291](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L291) · [mpack-writer.h:306](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L306)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8bf1978dceba90f3"></a>
## `mpack_writer_set_context`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `context` | `@` | Пользовательские данные для передачи в callback средства записи. |

```c
MPACK_INLINE void mpack_writer_set_context ( mpack_writer_t * writer , void * context )
```

Устанавливает пользовательский pointer для передачи в callback средства записи, такие как сброс или удаление.

**Нативный результат:** `void`.

см.: mpack_writer_context()

**Форма вызова [`mpack_writer_set_context`](../document.lm2#L5344):**

```lm2
document\binary\mpack\mpack_writer_set_context(input_writer input_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-390)

Источник: [mpack-writer.h:381](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L381) · [mpack-writer.h:390](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L390)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fbe555075402e1db"></a>
## `mpack_writer_set_error_handler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `error_fn` | `mpack_writer_error_t` | function, вызываемая при обнаружении ошибки в записывающем устройстве. |

```c
MPACK_INLINE void mpack_writer_set_error_handler ( mpack_writer_t * writer , mpack_writer_error_t error_fn )
```

Устанавливает function ошибки, которая будет вызываться, когда на записывающем устройстве отмечена ошибка.

Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи function ошибки.

См. определение mpack_writer_error_t для получения дополнительной информации о том, что можно сделать с помощью callback при ошибке.

**Нативный результат:** `void`.

см.: mpack_writer_error_t

**Форма вызова [`mpack_writer_set_error_handler`](../document.lm2#L5296):**

```lm2
document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-433)

Источник: [mpack-writer.h:420](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L420) · [mpack-writer.h:433](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L433)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_97db13325372ab5e"></a>
## `mpack_writer_set_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `flush` | `mpack_writer_flush_t` | function записи данных из buffer. |

```c
void mpack_writer_set_flush ( mpack_writer_t * writer , mpack_writer_flush_t flush )
```

Устанавливает function сброса для записи данных, когда buffer заполнен.

Если function очистки не используется, попытка записи за пределы buffer приведет к результату mpack_error_too_big.

Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи в function сброса.

**Нативный результат:** `void`.

см.: mpack_writer_context()

**Форма вызова [`mpack_writer_set_flush`](../document.lm2#L5308):**

```lm2
document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-147)

Источник: [mpack-writer.h:404](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L404) · [mpack-writer.h:418](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_165b885842a63868"></a>
## `mpack_writer_set_teardown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `teardown` | `mpack_writer_teardown_t` | function, вызываемая при уничтожении средства записи. |

```c
MPACK_INLINE void mpack_writer_set_teardown ( mpack_writer_t * writer , mpack_writer_teardown_t teardown )
```

Устанавливает function удаления, которая будет вызываться при уничтожении средства записи.

Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи function удаления.

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_set_teardown`](../document.lm2#L5320):**

```lm2
document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-446)

Источник: [mpack-writer.h:437](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L437) · [mpack-writer.h:446](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L446)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4fb99da4091d31b"></a>
## `mpack_writer_set_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `version` | `mpack_version_t` | Версия формата MessagePack, определяющая способы кодирования при записи. † |

```c
MPACK_INLINE void mpack_writer_set_version ( mpack_writer_t * writer , mpack_version_t version )
```

Устанавливает версию спецификации MessagePack, которая будет создана.

Это можно использовать для взаимодействия со старыми библиотеками, которые не поддерживают новейшие функции MessagePack (например, type `str8`).

**Нативный результат:** `void`.

примечание: для этого требуется `MPACK_COMPATIBILITY`.

**Форма вызова [`mpack_writer_set_version`](../document.lm2#L5284):**

```lm2
document\binary\mpack\mpack_writer_set_version(input_writer input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [mpack-writer.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-376)

Источник: [mpack-writer.h:368](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L368) · [mpack-writer.h:376](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L376)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_93abca2121690913"></a>
## `mpack_writer_track_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `size_t` | Число байтов данных, прочитанных или записанных внутри открытого значения. † |

```c
void mpack_writer_track_bytes ( mpack_writer_t * writer , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_track_bytes`](../document.lm2#L5399):**

```lm2
document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-60)

**Реализация в заголовке:** [mpack-writer.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-218)

Источник: [mpack-writer.h:199](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_317809427e13ad07"></a>
## `mpack_writer_track_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
void mpack_writer_track_pop ( mpack_writer_t * writer , mpack_type_t type )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_track_pop`](../document.lm2#L5247):**

```lm2
document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-50)

**Реализация в заголовке:** [mpack-writer.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-210)

Источник: [mpack-writer.h:197](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f66dcbc1716a3c2c"></a>
## `mpack_writer_track_pop_builder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
void mpack_writer_track_pop_builder ( mpack_writer_t * writer , mpack_type_t type )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_track_pop_builder`](../document.lm2#L5253):**

```lm2
document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-55)

**Реализация в заголовке:** [mpack-writer.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-214)

Источник: [mpack-writer.h:198](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L198)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8b2b1b22443529e5"></a>
## `mpack_writer_track_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |
| `count` | `uint32_t` | Объявленное число элементов массива, пар карты или байтов данных в зависимости от type. † |

```c
void mpack_writer_track_push ( mpack_writer_t * writer , mpack_type_t type , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_track_push`](../document.lm2#L5272):**

```lm2
document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-40)

**Реализация в заголовке:** [mpack-writer.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-201)

Источник: [mpack-writer.h:195](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L195)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9b4691253f72c131"></a>
## `mpack_writer_track_push_builder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
void mpack_writer_track_push_builder ( mpack_writer_t * writer , mpack_type_t type )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_track_push_builder`](../document.lm2#L5259):**

```lm2
document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mpack-writer.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-45)

**Реализация в заголовке:** [mpack-writer.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-206)

Источник: [mpack-writer.h:196](https://github.com/ludocode/mpack/blob/79d3fcd3e04338b06e82d01a62f4aa98c7bad5f7/src/mpack/mpack-writer.h#L196)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)
