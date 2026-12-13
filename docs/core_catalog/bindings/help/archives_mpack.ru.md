# archives:mpack — справка по методам

Закреплённая версия исходников: `v1.1.1`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mpack_tag_array_count`

Прочитаем из MessagePack заголовок массива. Когда тип уже известен, по заголовку можно узнать число элементов до чтения их значений.

```lm2
HasThreeItems:
    @document\binary\mpack\mpack_tag_t: arrayTag
    return: int
    run:
        uint32_t: count := document\binary\mpack\mpack_tag_array_count(arrayTag)
        return: count = 3
```

Для массива из трёх значений проверка пройдёт независимо от размера каждого. Для заголовка строки нужен другой метод.

[`mpack_tag_array_count`](#method-capi_16462462601c975c)

## Практические примеры

- [Сохранить нулевой байт в бинарном значении](#scenario-data_mpack_binary)
- [Записать и прочитать запись MessagePack](#scenario-data_mpack_record)

## Примеры вызовов

[`mpack_expect_array_or_nil`](#worked-capi_1e82a50ef8dea3e4) · [`mpack_expect_bool`](#worked-capi_f7b8a7cc8e78cdb5) · [`mpack_expect_map_or_nil`](#worked-capi_e6daeed1dae0a129) · [`mpack_node_bin_size`](#worked-capi_af3c39b2306fc97e)

[`mpack_read_bytes_alloc`](#worked-capi_a1ec6f051041eb91) · [`mpack_tag_bytes`](#worked-capi_11dc1d7811d71460) · [`mpack_tree_size`](#worked-capi_a5ac14d4475c244a) · [`mpack_writer_buffer_size`](#worked-capi_c65c200fe1e86757)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_fc6b05a21c9a44cf"></a>
## `mpack_assert_fail`

Реализуйте это и определите `MPACK_CUSTOM_ASSERT` для использования пользовательской function утверждения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `message` | `const: @char` | Диагностическое сообщение о неудачной проверке или остановке отладки. † |

```c
void mpack_assert_fail ( const char * message )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_assert_fail`](../document.lm2#L2771):**

```lm2
document\binary\mpack\mpack_assert_fail(input_message)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function не должна возвращать значение. Если это так, MPack выполнит `abort`().

Если вы используете C++, обязательно включите `mpack.h` туда, где вы определяете это, чтобы получить правильную связь (или определите его extern "C" .)

Утверждения используются только тогда, когда включен `MPACK_DEBUG`, и могут быть вызваны ошибками в MPack или ошибками из-за неправильного использования MPack.

</details>

**Реализация C:** [mpack-platform.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-59)

Источник: [mpack-platform.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-891) · [Адаптер LMX: document.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2766) · [mpack-platform.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-903) · [Адаптер LMX: document.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2766)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_259c0718e55d36e3"></a>
## `mpack_break_hit`

Если у нас есть собственный обработчик утверждений, по умолчанию он оборачивается функцией разрыва. Это позволяет пользователям MPack реализовывать только mpack_assert_fail(), не беспокоясь о разнице между утверждением и прерыванием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `message` | `const: @char` | Диагностическое сообщение о неудачной проверке или остановке отладки. † |

```c
void mpack_break_hit ( const char * message )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_break_hit`](../document.lm2#L2778):**

```lm2
document\binary\mpack\mpack_break_hit(input_message)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MPACK_CUSTOM_BREAK доступен для определения отдельного обработчика прерывания (который необходим для набора модульных тестов), но для простоты он не предлагается в mpack-config.h.

</details>

**Реализация C — варианты исходников:** [mpack-platform.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-112) · [mpack-platform.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-116)

Источник: [mpack-platform.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-103) · [mpack-platform.h:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1699) · [Адаптер LMX: document.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2766)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_dd858b6825ec94b2"></a>
## `mpack_break_hit_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void mpack_break_hit_format ( const char * format , ... )
```

**Нативный результат:** `void`.

**Форма вызова `mpack_break_hit_format`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mpack-platform.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-47)

Источник: [mpack-platform.h:1701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1701) · [Описание LMX: archives_mpack.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-100)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7f5fd06cbe309516"></a>
## `mpack_build_array`

Начинает создавать array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_build_array ( struct mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_build_array`](../document.lm2#L7052):**

```lm2
document\binary\mpack\mpack_build_array(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После этого должны следовать элементы, и после завершения необходимо вызвать mpack_complete_array(). Количество элементов определяется автоматически.

Если вы заранее знаете количество элементов в array, более эффективно вместо этого вызвать mpack_start_array(), даже если вы уже находитесь в другой открытой сборке.

Контейнеры Builder могут быть вложены в обычные контейнеры (известного размера) и наоборот. Вы можете вызвать mpack_build_array(), затем внутри него mpack_start_array(), затем внутри него mpack_build_array() и так далее.

см.: mpack_complete_array() для завершения этого array.
см.: mpack_start_array(), если вы уже знаете размер array.
подробности реализации см. в mpack_build_map().

</details>

**Реализация C:** [mpack-writer.c:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1815)

Источник: [mpack-writer.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-763) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047) · [mpack-writer.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-781) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_67770a2733cdbc24"></a>
## `mpack_build_map`

Начинает строить карту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_build_map ( struct mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_build_map`](../document.lm2#L7058):**

```lm2
document\binary\mpack\mpack_build_map(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Должно следовать четное количество элементов, и по завершении необходимо вызвать mpack_complete_map(). Количество элементов определяется автоматически.

Если вы заранее знаете количество элементов на карте, более эффективно вместо этого вызвать mpack_start_map(), даже если вы уже находитесь в другой открытой сборке.

Контейнеры Builder могут быть вложены в обычные контейнеры (известного размера) и наоборот. Вы можете вызвать mpack_build_map(), затем внутри него mpack_start_map(), затем внутри него mpack_build_map() и так далее.

Модуль записи в режиме сборки перенаправляет запись в buffer компоновщика, который распределяет память по мере необходимости. После завершения построения последней карты или array отложенное сообщение включает в себя вычисленные размеры array и карты в записывающее устройство.
Карты и array Builder кодируются точно так же, как и обычные карты и array в итоговом сообщении.

Такое косвенное кодирование является дорогостоящим, поскольку требует как минимум дополнительной копии всех данных, записанных в построителе (но не дополнительных копий для вложенных построителей). Ожидайте снижения скорости вдвое или более.

Хорошая стратегия — использовать это на ранних этапах разработки, когда ваши сообщения постоянно меняются, а затем ближе к выпуску, когда format сообщений стабилизируются, заменить все вызовы сборки вызовами запуска с заранее вычисленными размерами. Или не делайте этого, если обнаружите, что сборщик мало влияет на производительность, потому что даже со сборщиками MPack работает чрезвычайно быстро.

Примечание. Когда array или карта начинает создаваться, ничего не будет сброшено до завершения. Если вы создаете большое сообщение, которое не помещается в output stream, вы не получите сообщение об ошибке, пока все не будет записано.

см.: mpack_complete_map(), чтобы завершить эту карту.
см.: mpack_start_map(), если вы уже знаете размер карты.

</details>

**Реализация C:** [mpack-writer.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1811)

Источник: [mpack-writer.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047) · [mpack-writer.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047)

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

**Форма вызова [`mpack_builder_compound_pop`](../document.lm2#L6983):**

```lm2
document\binary\mpack\mpack_builder_compound_pop(input_writer)
```

**Реализация в заголовке:** [mpack-writer.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-719) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-719) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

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

**Форма вызова [`mpack_builder_compound_push`](../document.lm2#L6988):**

```lm2
document\binary\mpack\mpack_builder_compound_push(input_writer)
```

**Реализация в заголовке:** [mpack-writer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2f54a3195e816cc1"></a>
## `mpack_complete_array`

Завершает строящийся array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_complete_array ( struct mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_complete_array`](../document.lm2#L7064):**

```lm2
document\binary\mpack\mpack_complete_array(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_build_array()

</details>

**Реализация C:** [mpack-writer.c:1823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1823)

Источник: [mpack-writer.h:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-823) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047) · [mpack-writer.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-828) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e869dc675c38adb"></a>
## `mpack_complete_map`

Завершает построение карты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@struct_mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_complete_map ( struct mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_complete_map`](../document.lm2#L7070):**

```lm2
document\binary\mpack\mpack_complete_map(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_build_map()

</details>

**Реализация C:** [mpack-writer.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1819)

Источник: [mpack-writer.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-830) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047) · [mpack-writer.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-835) · [Адаптер LMX: document.lm2:7047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_46747a9af8028c51"></a>
## `mpack_discard`

Считывает и отбрасывает следующий object. Это также прочитает и отбросит все содержащиеся данные, если это составной type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_discard ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_discard`](../document.lm2#L6685):**

```lm2
document\binary\mpack\mpack_discard(input_reader)
```

**Реализация C:** [mpack-reader.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-991)

Источник: [mpack-reader.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-813) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-817) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b5547c56cca24bd5"></a>
## `mpack_done_array`

Завершает чтение array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_array ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_array`](../document.lm2#L6691):**

```lm2
document\binary\mpack\mpack_done_array(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

</details>

**Реализация в заголовке:** [mpack-reader.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

Источник: [mpack-reader.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_76e486aef97526b1"></a>
## `mpack_done_bin`

mpack_done_bin(mpack_reader_t* читатель)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_bin ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_bin`](../document.lm2#L6697):**

```lm2
document\binary\mpack\mpack_done_bin(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Завершает чтение двоичного объекта данных.

Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

</details>

**Реализация в заголовке:** [mpack-reader.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

Источник: [mpack-reader.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-794) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d9269ae8662241ac"></a>
## `mpack_done_ext`

mpack_done_ext(mpack_reader_t* читатель)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_ext ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_ext`](../document.lm2#L6703):**

```lm2
document\binary\mpack\mpack_done_ext(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Завершает чтение двоичного объекта расширенного type.

Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация в заголовке:** [mpack-reader.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

Источник: [mpack-reader.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_aa81a29cab74ad25"></a>
## `mpack_done_map`

mpack_done_map(mpack_reader_t* читатель)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_map ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_map`](../document.lm2#L6709):**

```lm2
document\binary\mpack\mpack_done_map(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заканчивает чтение карты.

Это будет отслеживать чтения, чтобы гарантировать, что будет прочитано правильное количество элементов.

</details>

**Реализация в заголовке:** [mpack-reader.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

Источник: [mpack-reader.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-765) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8d5c5547070ece5b"></a>
## `mpack_done_str`

mpack_done_str(mpack_reader_t* читатель)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
MPACK_INLINE void mpack_done_str ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_str`](../document.lm2#L6715):**

```lm2
document\binary\mpack\mpack_done_str(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Завершает чтение string.

Это будет отслеживать чтение, чтобы гарантировать, что прочитано правильное количество byte.

</details>

**Реализация в заголовке:** [mpack-reader.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

Источник: [mpack-reader.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-776) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-reader.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_90826e0023519bcc"></a>
## `mpack_done_type`

Завершает чтение данного type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
void mpack_done_type ( mpack_reader_t * reader , mpack_type_t type )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_done_type`](../document.lm2#L4074):**

```lm2
document\binary\mpack\mpack_done_type(input_reader input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это будет отслеживать операции чтения, чтобы гарантировать, что будет прочитано правильное количество элементов или byte.

</details>

**Реализация C:** [mpack-reader.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1082)

**Реализация в заголовке:** [mpack-reader.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-750) · [Адаптер LMX: document.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4067)

Источник: [mpack-reader.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4067) · [mpack-reader.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-748) · [Адаптер LMX: document.lm2:4067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4067)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f23c0e829806d130"></a>
## `mpack_error_to_string`

Преобразует ошибку MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_error_to_string ( mpack_error_t error )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_error_to_string`](../document.lm2#L5753):**

```lm2
document\binary\mpack\mpack_error_to_string(input_error)
```

**Реализация C:** [mpack-common.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-28)

Источник: [mpack-common.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5747) · [mpack-common.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5747)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:178 (mpack: mpack_error_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5747)


<a id="method-capi_9f6760b4349cb649"></a>
## `mpack_expect_array`

Считывает начало array, возвращая количество его элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_array ( mpack_reader_t * reader )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_array`](../document.lm2#L6619):**

```lm2
document\binary\mpack\mpack_expect_array(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого array вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее array из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_array_max() с безопасным максимальным размером.

</details>

**Реализация C:** [mpack-expect.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-411)

Источник: [mpack-expect.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:773 (mpack: mpack_expect_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)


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

**Форма вызова [`mpack_expect_array_alloc_impl`](../document.lm2#L4568):**

```lm2
document\binary\mpack\mpack_expect_array_alloc_impl(input_reader input_element_size input_max_count input_out_count input_allow_nil)
```

**Реализация C:** [mpack-expect.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-454)

Источник: [mpack-expect.h:912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-912) · [Адаптер LMX: document.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4554) · [mpack-expect.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-914) · [Адаптер LMX: document.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4554)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:914 (mpack: mpack_expect_array_alloc_impl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-914) · [Адаптер LMX: document.lm2:4554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4554)


<a id="method-capi_d2dfe3f11d0f4cc4"></a>
## `mpack_expect_array_match`

Считывает начало array заданного точного размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_expect_array_match ( mpack_reader_t * reader , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_array_match`](../document.lm2#L4621):**

```lm2
document\binary\mpack\mpack_expect_array_match(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является array или его размер не соответствует заданному счетчику.

</details>

**Реализация C:** [mpack-expect.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-419)

Источник: [mpack-expect.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-805) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-814) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:814 (mpack: mpack_expect_array_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-814) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)


<a id="method-capi_6da1293e72cb83a7"></a>
## `mpack_expect_array_max`

Считывает начало array с числом элементов не более `max_count`, возвращая количество его элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_count` | `uint32_t` | Максимальное допустимое число элементов массива. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_array_max ( mpack_reader_t * reader , uint32_t max_count )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_array_max`](../document.lm2#L4655):**

```lm2
document\binary\mpack\mpack_expect_array_max(input_reader input_max_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

Ноль возвращается в случае возникновения ошибки.

mpack_error_type, если значение не является array или его размер больше max_count.

</details>

**Реализация в заголовке:** [mpack-expect.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

Источник: [mpack-expect.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-789) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647) · [mpack-expect.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:801 (mpack: mpack_expect_array_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)


<a id="method-capi_fb47e23f4183e06d"></a>
## `mpack_expect_array_max_or_nil`

Считывает нулевой узел или начало array с числом элементов не более max_count, возвращает информацию о том, был ли array прочитан, и подсчитывает количество пар ключ/значение.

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

**Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

**Форма вызова [`mpack_expect_array_max_or_nil`](../document.lm2#L4714):**

```lm2
document\binary\mpack\mpack_expect_array_max_or_nil(input_reader input_max_count input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

mpack_error_type, если значение не равно нулю или array.

</details>

**Реализация C:** [mpack-expect.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-441)

Источник: [mpack-expect.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-839) · [Адаптер LMX: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701) · [mpack-expect.h:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-852) · [Адаптер LMX: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:852 (mpack: mpack_expect_array_max_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-852) · [Адаптер LMX: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701)


<a id="method-capi_1e82a50ef8dea3e4"></a>
## `mpack_expect_array_or_nil`

Считывает нулевой узел или начало array, возвращает информацию о том, был ли array прочитан, и подсчитывает количество его элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `@uint32_t` | Принимает прочитанное число элементов массива; вариант с nil не содержит элементов контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_array_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

**Результат:** `true`, если array прочитан успешно; `false`, если было прочитано ноль или произошла ошибка.

**Форма вызова [`mpack_expect_array_or_nil`](../document.lm2#L4380):**

```lm2
document\binary\mpack\mpack_expect_array_or_nil(input_reader input_count)
```

<a id="worked-capi_1e82a50ef8dea3e4"></a>
**Пример на LMX · `mpack_expect_array_or_nil`**

Сохраним ответ `mpack_expect_array_or_nil` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\mpack\mpack_expect_array_or_nil(reader count)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

Если array был прочитан, за ним следует количество значений, равное количеству элементов array. `mpack_done_array`() также следует вызывать после прочтения всех элементов (только если был прочитан array).

mpack_error_type, если значение не равно нулю или array.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого array вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее array из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_array_max_or_nil() с безопасным максимальным размером.

</details>

**Реализация C:** [mpack-expect.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-424)

Источник: [mpack-expect.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369) · [mpack-expect.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-837) · [Адаптер LMX: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:837 (mpack: mpack_expect_array_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-837) · [Адаптер LMX: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369)


<a id="method-capi_5c3868ed453f38fb"></a>
## `mpack_expect_array_range`

Считывает начало array с количеством элементов в заданном диапазоне, возвращая количество элементов.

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

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_array_range`](../document.lm2#L4740):**

```lm2
document\binary\mpack\mpack_expect_array_range(input_reader input_min_count input_max_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное количеству элементов array.
mpack_done_array() должен быть вызван после того, как все элементы будут прочитаны.

min_count возвращается в случае возникновения ошибки.

mpack_error_type, если значение не является array или его размер не попадает в заданный диапазон.

</details>

**Реализация C:** [mpack-expect.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-304)

Источник: [mpack-expect.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-775) · [Адаптер LMX: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730) · [mpack-expect.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:787 (mpack: mpack_expect_array_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730)


<a id="method-capi_61ba915b28277fbb"></a>
## `mpack_expect_bin`

Считывает начало двоичного объекта, возвращая его размер в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_bin ( mpack_reader_t * reader )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_bin`](../document.lm2#L6625):**

```lm2
document\binary\mpack\mpack_expect_bin(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является двоичным двоичным объектом.

</details>

**Реализация C:** [mpack-expect.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-555)

Источник: [mpack-expect.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1093) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1102) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1102 (mpack: mpack_expect_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1102) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)


<a id="method-capi_4bec8d8708d6a29a"></a>
## `mpack_expect_bin_alloc`

Считывает двоичный объект с заданным общим максимальным размером, выделяя для него storage.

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

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_bin_alloc`](../document.lm2#L4549):**

```lm2
document\binary\mpack\mpack_expect_bin_alloc(input_reader input_maxsize input_size)
```

**Реализация C:** [mpack-expect.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-717)

Источник: [mpack-expect.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1161) · [Адаптер LMX: document.lm2:4538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4538) · [mpack-expect.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:4538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4538)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1164 (mpack: mpack_expect_bin_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:4538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4538)


<a id="method-capi_80f6b11f7740e8a4"></a>
## `mpack_expect_bin_buf`

Считывает двоичный объект в заданный buffer, возвращая его размер в byte.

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

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_bin_buf`](../document.lm2#L4156):**

```lm2
document\binary\mpack\mpack_expect_bin_buf(input_reader input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для совместимости будет принято, является ли базовый type строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1).

</details>

**Реализация C:** [mpack-expect.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-563)

Источник: [mpack-expect.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:4145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145) · [mpack-expect.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1147 (mpack: mpack_expect_bin_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4145)


<a id="method-capi_9df0f8b5a44253a4"></a>
## `mpack_expect_bin_max`

Считывает начало двоичного объекта, вызывая ошибку, если его длина не превышает заданного количества byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `uint32_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_bin_max ( mpack_reader_t * reader , uint32_t maxsize )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_bin_max`](../document.lm2#L4687):**

```lm2
document\binary\mpack\mpack_expect_bin_max(input_reader input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является двоичным объектом или его длина не совпадает.

</details>

**Реализация в заголовке:** [mpack-expect.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

Источник: [mpack-expect.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1104) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678) · [mpack-expect.h:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1115 (mpack: mpack_expect_bin_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)


<a id="method-capi_cda85440eb3820c2"></a>
## `mpack_expect_bin_size`

Считывает начало двоичного объекта, вызывая ошибку, если его длина не соответствует заданному количеству byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Требуемая точная длина данных в байтах. † |

```c
MPACK_INLINE void mpack_expect_bin_size ( mpack_reader_t * reader , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_bin_size`](../document.lm2#L4628):**

```lm2
document\binary\mpack\mpack_expect_bin_size(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_bin`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type, если значение не является двоичным объектом или его размер не соответствует.

</details>

**Реализация в заголовке:** [mpack-expect.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

Источник: [mpack-expect.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1124) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1135 (mpack: mpack_expect_bin_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)


<a id="method-capi_0d3fce4a8d03949e"></a>
## `mpack_expect_bin_size_buf`

Считывает двоичный объект с точным заданным размером в заданный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `uint32_t` | Требуемая точная длина двоичных данных в байтах; столько байтов записывается в buf. † |

```c
void mpack_expect_bin_size_buf ( mpack_reader_t * reader , char * buf , uint32_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_bin_size_buf`](../document.lm2#L4283):**

```lm2
document\binary\mpack\mpack_expect_bin_size_buf(input_reader input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В целях совместимости принимается, если базовый type является строковым или двоичным (поскольку в MessagePack 1.0 string и двоичные данные были объединены в type "raw", который стал string в 1.1.)

mpack_error_type , если значение не является двоичным объектом или его размер не совпадает.

</details>

**Реализация C:** [mpack-expect.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-580)

Источник: [mpack-expect.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:4273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4273) · [mpack-expect.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1159) · [Адаптер LMX: document.lm2:4273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4273)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1159 (mpack: mpack_expect_bin_size_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1159) · [Адаптер LMX: document.lm2:4273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4273)


<a id="method-capi_f7b8a7cc8e78cdb5"></a>
## `mpack_expect_bool`

Считывает boolean значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_bool ( mpack_reader_t * reader )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_expect_bool`](../document.lm2#L6579):**

```lm2
document\binary\mpack\mpack_expect_bool(input_reader)
```

<a id="worked-capi_f7b8a7cc8e78cdb5"></a>
**Пример на LMX · `mpack_expect_bool`**

Сохраним ответ `mpack_expect_bool` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\mpack\mpack_expect_bool(reader)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: integer повышают mpack_error_type; значение должно быть строго boolean.

</details>

**Реализация C:** [mpack-expect.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-327)

Источник: [mpack-expect.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:6573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6573) · [mpack-expect.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:6573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6573)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:585 (mpack: mpack_expect_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:6573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6573)


<a id="method-capi_091135d7919d9047"></a>
## `mpack_expect_cstr`

Считывает string в заданный buffer, проверяет, что она не содержит null terminator, и добавляет в конец нулевой признак.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |

```c
void mpack_expect_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_cstr`](../document.lm2#L4170):**

```lm2
document\binary\mpack\mpack_expect_cstr(input_reader input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
Вызывает mpack_error_type, если значение не является string или содержит null terminator.

</details>

**Реализация C:** [mpack-expect.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-620)

Источник: [mpack-expect.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1010) · [Адаптер LMX: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160) · [mpack-expect.h:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1017 (mpack: mpack_expect_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160)


<a id="method-capi_41830da222113804"></a>
## `mpack_expect_cstr_alloc`

Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет, что в ней нет null terminator, и добавляет в конец нулевой терминатор. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `size_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_expect_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_cstr_alloc`](../document.lm2#L4495):**

```lm2
document\binary\mpack\mpack_expect_cstr_alloc(input_reader input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_too_big Если string плюс нулевой знак-терминатор превышает заданный максимальный размер.
mpack_error_type Если значение не является string или содержит null terminator.

</details>

**Реализация C:** [mpack-expect.c:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-661)

Источник: [mpack-expect.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1033) · [Адаптер LMX: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484) · [mpack-expect.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1045 (mpack: mpack_expect_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484)


<a id="method-capi_0bd03dc4b30e7eec"></a>
## `mpack_expect_cstr_match`

Считывает string, гарантируя, что она точно соответствует заданной string, завершающейся нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
MPACK_INLINE void mpack_expect_cstr_match ( mpack_reader_t * reader , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_cstr_match`](../document.lm2#L3682):**

```lm2
document\binary\mpack\mpack_expect_cstr_match(input_reader input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

</details>

**Реализация в заголовке:** [mpack-expect.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675)

Источник: [mpack-expect.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1072) · [Адаптер LMX: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675) · [mpack-expect.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1079 (mpack: mpack_expect_cstr_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1079) · [Адаптер LMX: document.lm2:3675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3675)


<a id="method-capi_0c1f15de022dd6ca"></a>
## `mpack_expect_double`

Считывает число, возвращая значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `double`.

```c
double mpack_expect_double ( mpack_reader_t * reader )
```

**Нативный результат:** `double`.

**Форма вызова [`mpack_expect_double`](../document.lm2#L6435):**

```lm2
document\binary\mpack\mpack_expect_double(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является integer float, double or.

Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

</details>

**Реализация C:** [mpack-expect.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-202)

Источник: [mpack-expect.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428) · [mpack-expect.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:172 (mpack: mpack_expect_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)


<a id="method-capi_014fbbff67a8ec84"></a>
## `mpack_expect_double_range`

Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде double. Базовое значение может быть integer float или double; значение преобразуется в double.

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

**Нативный результат:** `double`.

**Форма вызова [`mpack_expect_double_range`](../document.lm2#L3802):**

```lm2
document\binary\mpack\mpack_expect_double_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является integer float, double or.

Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

</details>

**Реализация C:** [mpack-expect.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-300)

Источник: [mpack-expect.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-475) · [Адаптер LMX: document.lm2:3791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3791) · [mpack-expect.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:3791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3791)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:485 (mpack: mpack_expect_double_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-485) · [Адаптер LMX: document.lm2:3791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3791)


<a id="method-capi_3d75b5d0d87914cc"></a>
## `mpack_expect_double_strict`

Читает double. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `double`.

```c
double mpack_expect_double_strict ( mpack_reader_t * reader )
```

**Нативный результат:** `double`.

**Форма вызова [`mpack_expect_double_strict`](../document.lm2#L6442):**

```lm2
document\binary\mpack\mpack_expect_double_strict(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является float или double.

</details>

**Реализация C:** [mpack-expect.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-228)

Источник: [mpack-expect.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428) · [mpack-expect.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:192 (mpack: mpack_expect_double_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6428)


<a id="method-capi_a7aff0bee924c185"></a>
## `mpack_expect_enum`

Ожидает string, соответствующую одной из string в данном array, и возвращает index array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `strings` | `const: @[]@char` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_enum ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

**Результат:** index совпавшей string или `count` в случае ошибки.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum(reader, fruits, COUNT);
```

**Форма вызова [`mpack_expect_enum`](../document.lm2#L3734):**

```lm2
document\binary\mpack\mpack_expect_enum(input_reader input_strings input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если значение не соответствует ни одной из заданных string, помечается mpack_error_type. Используйте mpack_expect_enum_optional(), если вы хотите разрешить другие значения, кроме заданных string.

Если возникает какая-либо ошибка или считыватель находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

Дополнительные примеры см. в `docs`/expect.md.

Максимальная длина string равна размеру buffer (string читаются на месте).

</details>

**Реализация C:** [mpack-expect.c:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-771)

Источник: [mpack-expect.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1349) · [Адаптер LMX: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723) · [mpack-expect.h:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1381) · [Адаптер LMX: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1381 (mpack: mpack_expect_enum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1381) · [Адаптер LMX: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)


<a id="method-capi_d666452d7ad60b87"></a>
## `mpack_expect_enum_optional`

Ожидает string, соответствующую одной из string в данном array, возвращая index array или `count`, если ни одна string не соответствует.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `strings` | `const: @[]@char` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_enum_optional ( mpack_reader_t * reader , const char * strings [ ] , size_t count )
```

**Результат:** index совпавшей string или `count`, если он не совпадает или возникла ошибка.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_expect_enum_optional(reader, fruits, COUNT);
```

**Форма вызова [`mpack_expect_enum_optional`](../document.lm2#L3744):**

```lm2
document\binary\mpack\mpack_expect_enum_optional(input_reader input_strings input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если значение не является string или не соответствует ни одной из заданных string, возвращается `count` и ошибка не помечается.

Если возникает какая-либо ошибка или считыватель находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

Дополнительные примеры см. в `docs`/expect.md.

Максимальная длина string равна размеру buffer (string читаются на месте).

</details>

**Реализация C:** [mpack-expect.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-794)

Источник: [mpack-expect.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1383) · [Адаптер LMX: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723) · [mpack-expect.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1416) · [Адаптер LMX: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1416 (mpack: mpack_expect_enum_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1416) · [Адаптер LMX: document.lm2:3723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3723)


<a id="method-capi_a8726fbcbe222ffa"></a>
## `mpack_expect_ext`

Считывает начало BLOB-объекта расширения, возвращая его размер в byte и помещая type в `type.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_ext ( mpack_reader_t * reader , int8_t * type )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_ext`](../document.lm2#L4296):**

```lm2
document\binary\mpack\mpack_expect_ext(input_reader input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

type будет определяемым пользователем type в диапазоне [0,127] или зарезервированным type в диапазоне [-128,-2].

mpack_error_type ). Возникает, если значение не является большим двоичным объектом расширения. Значение type @p равно нулю, если возникает ошибка.

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

примечание: для этого требуется `MPACK_EXTENSIONS`.

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

</details>

**Реализация C:** [mpack-expect.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-588)

Источник: [mpack-expect.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1176) · [Адаптер LMX: document.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4288) · [mpack-expect.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4288)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1200 (mpack: mpack_expect_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1200) · [Адаптер LMX: document.lm2:4288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4288)


<a id="method-capi_4361cac24b2e205b"></a>
## `mpack_expect_ext_alloc`

Считывает BLOB-объект расширения с заданным общим максимальным размером, выделяя для него storage и помещая type в `type.`.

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

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_ext_alloc`](../document.lm2#L4333):**

```lm2
document\binary\mpack\mpack_expect_ext_alloc(input_reader input_type input_maxsize input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

примечание: для этого требуются `MPACK_EXTENSIONS` и `MPACK_MALLOC`.

см.: mpack_expect_ext()

</details>

**Реализация C:** [mpack-expect.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-743)

Источник: [mpack-expect.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:4319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4319) · [mpack-expect.h:1318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1318) · [Адаптер LMX: document.lm2:4319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4319)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1318 (mpack: mpack_expect_ext_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1318) · [Адаптер LMX: document.lm2:4319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4319)


<a id="method-capi_fc65c45bc0a16276"></a>
## `mpack_expect_ext_buf`

Считывает большой двоичный объект расширения в заданный buffer, возвращая его размер в byte и помещая type в `type.`.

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

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_ext_buf`](../document.lm2#L4314):**

```lm2
document\binary\mpack\mpack_expect_ext_buf(input_reader input_type input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_expect_ext()

</details>

**Реализация C:** [mpack-expect.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-599)

Источник: [mpack-expect.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1270) · [Адаптер LMX: document.lm2:4301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4301) · [mpack-expect.h:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1292) · [Адаптер LMX: document.lm2:4301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4301)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1292 (mpack: mpack_expect_ext_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1292) · [Адаптер LMX: document.lm2:4301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4301)


<a id="method-capi_48979184e1fc201f"></a>
## `mpack_expect_ext_max`

Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не превышает заданного количества byte, и помещает type в `type.`.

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

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_ext_max`](../document.lm2#L4364):**

```lm2
document\binary\mpack\mpack_expect_ext_max(input_reader input_type input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

примечание: для этого требуется `MPACK_EXTENSIONS`.

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

см.: mpack_expect_ext()

</details>

**Реализация в заголовке:** [mpack-expect.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [Адаптер LMX: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)

Источник: [mpack-expect.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1202) · [Адаптер LMX: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352) · [mpack-expect.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [Адаптер LMX: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1228 (mpack: mpack_expect_ext_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1228) · [Адаптер LMX: document.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4352)


<a id="method-capi_35c52940cbb864c7"></a>
## `mpack_expect_ext_size`

Считывает начало BLOB-объекта расширения, выдает ошибку, если его длина не соответствует заданному количеству byte, и помещает type в `type.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `type` | `@int8_t` | Принимает знаковый идентификатор типа расширения MessagePack. † |
| `count` | `uint32_t` | Требуемая точная длина данных в байтах. † |

```c
MPACK_INLINE void mpack_expect_ext_size ( mpack_reader_t * reader , int8_t * type , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_ext_size`](../document.lm2#L4348):**

```lm2
document\binary\mpack\mpack_expect_ext_size(input_reader input_type input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_ext`() , который должен быть вызван после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является BLOB-объектом расширения или если его длина не совпадает. Значение `type` равно нулю, если возникает ошибка.

type будет определяемым пользователем type в диапазоне [0,127]  или зарезервированным type в диапазоне [-128,-2].

Примечание. Это нельзя использовать для сопоставления метки времени. `mpack_error_type` будет помечен, если значение является меткой времени. Вместо этого используйте mpack_expect_timestamp() или mpack_expect_timestamp_truncate().

примечание: для этого требуется `MPACK_EXTENSIONS`.

предупреждение: будьте осторожны при использовании зарезервированных type. В будущем они могут перестать быть type ext, а ранее допустимые данные, содержащие зарезервированные type, могут стать недействительными в будущем.

см.: mpack_expect_ext()

</details>

**Реализация в заголовке:** [mpack-expect.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338)

Источник: [mpack-expect.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1237) · [Адаптер LMX: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338) · [mpack-expect.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1263 (mpack: mpack_expect_ext_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:4338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4338)


<a id="method-capi_1463c23e7fbfb69b"></a>
## `mpack_expect_false`

Считывает boolean значение, повышая `mpack_error_type`, если его значение не `false.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_expect_false ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_false`](../document.lm2#L6721):**

```lm2
document\binary\mpack\mpack_expect_false(input_reader)
```

**Реализация C:** [mpack-expect.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-339)

Источник: [mpack-expect.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-592) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-expect.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-595) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:595 (mpack: mpack_expect_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-595) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)


<a id="method-capi_5c7c5c8dc24cefdd"></a>
## `mpack_expect_float`

Считывает число, возвращая значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `float`.

```c
float mpack_expect_float ( mpack_reader_t * reader )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_expect_float`](../document.lm2#L6453):**

```lm2
document\binary\mpack\mpack_expect_float(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является integer float, double or.

Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

</details>

**Реализация C:** [mpack-expect.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-179)

Источник: [mpack-expect.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-150) · [Адаптер LMX: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446) · [mpack-expect.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:159 (mpack: mpack_expect_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)


<a id="method-capi_037a3434d1c147ad"></a>
## `mpack_expect_float_range`

Считывает число, проверяя, попадает ли оно в заданный диапазон, и возвращает значение в виде float. Базовое значение может быть integer float или double; значение преобразуется в float.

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

**Нативный результат:** `float`.

**Форма вызова [`mpack_expect_float_range`](../document.lm2#L3818):**

```lm2
document\binary\mpack\mpack_expect_float_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является integer float, double or.

Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

</details>

**Реализация C:** [mpack-expect.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-297)

Источник: [mpack-expect.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3807) · [mpack-expect.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3807)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:471 (mpack: mpack_expect_float_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-471) · [Адаптер LMX: document.lm2:3807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3807)


<a id="method-capi_d4af8c0353aa4bdd"></a>
## `mpack_expect_float_strict`

Читает float. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `float`.

```c
float mpack_expect_float_strict ( mpack_reader_t * reader )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_expect_float_strict`](../document.lm2#L6460):**

```lm2
document\binary\mpack\mpack_expect_float_strict(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не float.

</details>

**Реализация C:** [mpack-expect.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-218)

Источник: [mpack-expect.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446) · [mpack-expect.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:182 (mpack: mpack_expect_float_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6446)


<a id="method-capi_a3a6feee3452cf2c"></a>
## `mpack_expect_i16`

Считывает 16-битное integer со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int16_t`.

```c
int16_t mpack_expect_i16 ( mpack_reader_t * reader )
```

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_expect_i16`](../document.lm2#L6480):**

```lm2
document\binary\mpack\mpack_expect_i16(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-140)

Источник: [mpack-expect.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-119) · [Адаптер LMX: document.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6474) · [mpack-expect.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6474)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:127 (mpack: mpack_expect_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6474)


<a id="method-capi_87e689fb634e9887"></a>
## `mpack_expect_i16_max`

Считывает 16-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int16_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_expect_i16_max ( mpack_reader_t * reader , int16_t max_value )
```

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_expect_i16_max`](../document.lm2#L3844):**

```lm2
document\binary\mpack\mpack_expect_i16_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836)

Источник: [mpack-expect.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836) · [mpack-expect.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:418 (mpack: mpack_expect_i16_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:3836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3836)


<a id="method-capi_6047ed46ee3f45d2"></a>
## `mpack_expect_i16_range`

Считывает 16-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_expect_i16_range`](../document.lm2#L3859):**

```lm2
document\binary\mpack\mpack_expect_i16_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 16 со знаком int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-292)

Источник: [mpack-expect.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:3849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3849) · [mpack-expect.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:3849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3849)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:358 (mpack: mpack_expect_i16_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:3849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3849)


<a id="method-capi_bb4ab89d1895a207"></a>
## `mpack_expect_i32`

Считывает 32-битное integer со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpack_expect_i32 ( mpack_reader_t * reader )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_expect_i32`](../document.lm2#L6490):**

```lm2
document\binary\mpack\mpack_expect_i32(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-153)

Источник: [mpack-expect.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:6484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6484) · [mpack-expect.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:6484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6484)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:137 (mpack: mpack_expect_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:6484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6484)


<a id="method-capi_9d4a18b8308423c7"></a>
## `mpack_expect_i32_max`

Считывает 32-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int32_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_expect_i32_max ( mpack_reader_t * reader , int32_t max_value )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_expect_i32_max`](../document.lm2#L3872):**

```lm2
document\binary\mpack\mpack_expect_i32_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864)

Источник: [mpack-expect.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-422) · [Адаптер LMX: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864) · [mpack-expect.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:431 (mpack: mpack_expect_i32_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-431) · [Адаптер LMX: document.lm2:3864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3864)


<a id="method-capi_667c1e9bbb335a78"></a>
## `mpack_expect_i32_range`

Считывает 32-битное integer со знаком, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_expect_i32_range`](../document.lm2#L3887):**

```lm2
document\binary\mpack\mpack_expect_i32_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 32 со знаком int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-293)

Источник: [mpack-expect.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:3877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3877) · [mpack-expect.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:3877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3877)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:368 (mpack: mpack_expect_i32_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:3877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3877)


<a id="method-capi_20876c501cd88a1d"></a>
## `mpack_expect_i64`

Считывает 64-битное integer со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_expect_i64 ( mpack_reader_t * reader )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_i64`](../document.lm2#L6500):**

```lm2
document\binary\mpack\mpack_expect_i64(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-166)

Источник: [mpack-expect.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494) · [mpack-expect.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:147 (mpack: mpack_expect_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494)


<a id="method-capi_1570642d089f3d89"></a>
## `mpack_expect_i64_max`

Считывает 64-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int64_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_expect_i64_max ( mpack_reader_t * reader , int64_t max_value )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_i64_max`](../document.lm2#L3900):**

```lm2
document\binary\mpack\mpack_expect_i64_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892)

Источник: [mpack-expect.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892) · [mpack-expect.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:444 (mpack: mpack_expect_i64_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:3892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3892)


<a id="method-capi_cb257899bf67ab6f"></a>
## `mpack_expect_i64_range`

Считывает integer со знаком 64, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_i64_range`](../document.lm2#L3926):**

```lm2
document\binary\mpack\mpack_expect_i64_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 64 со знаком int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-294)

Источник: [mpack-expect.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3916) · [mpack-expect.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3916)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:378 (mpack: mpack_expect_i64_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3916)


<a id="method-capi_506a0204980a8777"></a>
## `mpack_expect_i8`

Считывает 8-битное integer со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_expect_i8 ( mpack_reader_t * reader )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_expect_i8`](../document.lm2#L6516):**

```lm2
document\binary\mpack\mpack_expect_i8(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-127)

Источник: [mpack-expect.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6510) · [mpack-expect.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6510)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:117 (mpack: mpack_expect_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6510)


<a id="method-capi_314b963af18503c1"></a>
## `mpack_expect_i8_max`

Считывает 8-битное integer со знаком, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int8_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_expect_i8_max ( mpack_reader_t * reader , int8_t max_value )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_expect_i8_max`](../document.lm2#L3939):**

```lm2
document\binary\mpack\mpack_expect_i8_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)

Источник: [mpack-expect.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931) · [mpack-expect.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:405 (mpack: mpack_expect_i8_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3931)


<a id="method-capi_5a3e8af6a0752132"></a>
## `mpack_expect_i8_range`

Считывает integer со знаком 8, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_expect_i8_range`](../document.lm2#L3954):**

```lm2
document\binary\mpack\mpack_expect_i8_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в bit 8 со знаком int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-291)

Источник: [mpack-expect.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-340) · [Адаптер LMX: document.lm2:3944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3944) · [mpack-expect.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:3944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:348 (mpack: mpack_expect_i8_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-348) · [Адаптер LMX: document.lm2:3944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3944)


<a id="method-capi_f2bf8284f9403728"></a>
## `mpack_expect_int`

Читает подписанный int.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int`.

```c
MPACK_INLINE int mpack_expect_int ( mpack_reader_t * reader )
```

**Нативный результат:** `int`.

**Форма вызова [`mpack_expect_int`](../document.lm2#L6470):**

```lm2
document\binary\mpack\mpack_expect_int(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6464)

Источник: [mpack-expect.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6464) · [mpack-expect.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6464)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:528 (mpack: mpack_expect_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6464)


<a id="method-capi_a081dd9a25a06bbd"></a>
## `mpack_expect_int_match`

Считывает integer со знаком, гарантируя, что оно точно соответствует заданному значению.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_expect_int_match ( mpack_reader_t * reader , int64_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_int_match`](../document.lm2#L3911):**

```lm2
document\binary\mpack\mpack_expect_int_match(input_reader input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type возникает, если значение не может быть представлено как integer со знаком или если оно не совсем соответствует заданному значению.

</details>

**Реализация C:** [mpack-expect.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-314)

Источник: [mpack-expect.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-558) · [Адаптер LMX: document.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3904) · [mpack-expect.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-564) · [Адаптер LMX: document.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3904)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:564 (mpack: mpack_expect_int_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-564) · [Адаптер LMX: document.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3904)


<a id="method-capi_25ec711bdab9964b"></a>
## `mpack_expect_int_max`

Считывает int, гарантируя, что оно равно как минимум нулю и максимум `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `int` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `int`.

```c
MPACK_INLINE int mpack_expect_int_max ( mpack_reader_t * reader , int max_value )
```

**Нативный результат:** `int`.

**Форма вызова [`mpack_expect_int_max`](../document.lm2#L3831):**

```lm2
document\binary\mpack\mpack_expect_int_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3823)

Источник: [mpack-expect.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3823) · [mpack-expect.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3823)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:456 (mpack: mpack_expect_int_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:3823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3823)


<a id="method-capi_00ca852fbe767f76"></a>
## `mpack_expect_int_range`

Считывает integer со знаком, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `int`.

**Форма вызова [`mpack_expect_int_range`](../document.lm2#L3969):**

```lm2
document\binary\mpack\mpack_expect_int_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в формате int со знаком.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3959)

Источник: [mpack-expect.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3959) · [mpack-expect.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3959)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:388 (mpack: mpack_expect_int_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3959)


<a id="method-capi_728bef234dd6cd2e"></a>
## `mpack_expect_key_cstr`

Ожидает ключ сопоставления string, соответствующий одной из string в заданном списке ключей, помечая его как найденный в заданном array bool и возвращая его index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `keys` | `const: @[]@char` | array ожидаемых строковых ключей определенной длины. |
| `found` | `@[]native_bool` | array flag подсчета длины bool. |
| `count` | `size_t` | Количество значений в ключах и найденных array |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_key_cstr ( mpack_reader_t * reader , const char * keys [ ] , bool found [ ] , size_t count )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_key_cstr`](../document.lm2#L3718):**

```lm2
document\binary\mpack\mpack_expect_key_cstr(input_reader input_keys input_found input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это помощник для переключения между строковыми ключами на карте. Обычно он используется с перечислением, имена которого соответствуют string в array, для определения ключевых index. Его следует вызывать в выражении оператора switch(). См. пример `docs`/expect.md.

Найденный array должен быть очищен перед ожиданием первого ключа. Если flag для данного ключа уже установлен при его обнаружении (т. е. карта содержит дубликат ключа), помечается mpack_error_invalid.

Если ключ не распознан, возвращается счетчик и ошибка не отмечается. Если вам нужна ошибка для нераспознанных ключей, отметьте ошибку в случае по умолчанию в вашем коммутаторе; в противном случае вам придется вызвать mpack_discard(), чтобы удалить его содержимое.

Максимальная длина ключа равна размеру buffer (ключи считываются на месте).

см.: `docs`/expect.md

</details>

**Реализация C:** [mpack-expect.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-863)

Источник: [mpack-expect.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1445) · [Адаптер LMX: document.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3705) · [mpack-expect.h:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1471) · [Адаптер LMX: document.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3705)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1471 (mpack: mpack_expect_key_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1471) · [Адаптер LMX: document.lm2:3705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3705)


<a id="method-capi_ffe428eb0d09b6d3"></a>
## `mpack_expect_key_uint`

Ожидает unsigned integer ключ сопоставления между 0 и count-1, помечая его как найденный в заданном array bool и возвращая его.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель |
| `found` | `@[]native_bool` | array flag подсчета длины bool. |
| `count` | `size_t` | Количество значений в найденном array и на одно больше, чем максимально допустимый ключ. |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_expect_key_uint ( mpack_reader_t * reader , bool found [ ] , size_t count )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_key_uint`](../document.lm2#L4090):**

```lm2
document\binary\mpack\mpack_expect_key_uint(input_reader input_found input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это помощник для переключения между ключами int на карте. Обычно он используется с перечислением для определения значений ключей. Его следует вызывать в выражении оператора switch(). Пример см. в @ref docs/expect.md.

Найденный array должен быть очищен перед ожиданием первого ключа. Если flag для данного ключа уже установлен при его обнаружении (т. е. карта содержит дубликат ключа), помечается mpack_error_invalid.

Если ключ не является неотрицательным integer или ключ имеет значение `count` или больше, возвращается `count` и ошибка не помечается. Если вам нужна ошибка для нераспознанных ключей, отметьте ошибку в случае по умолчанию в вашем коммутаторе; в противном случае вам придется вызвать mpack_discard(), чтобы удалить его содержимое.

см.: `docs`/expect.md

</details>

**Реализация C:** [mpack-expect.c:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-827)

Источник: [mpack-expect.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1418) · [Адаптер LMX: document.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4079) · [mpack-expect.h:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1443) · [Адаптер LMX: document.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4079)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1443 (mpack: mpack_expect_key_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1443) · [Адаптер LMX: document.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4079)


<a id="method-capi_2695176d71d17b37"></a>
## `mpack_expect_map`

Считывает начало карты, возвращая количество ее элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_map ( mpack_reader_t * reader )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_map`](../document.lm2#L6631):**

```lm2
document\binary\mpack\mpack_expect_map(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой.

type соединений

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого карты вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее карту из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_map_max() с безопасным максимальным размером.

</details>

**Реализация C:** [mpack-expect.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-369)

Источник: [mpack-expect.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-367) · [mpack-expect.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-631) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:653 (mpack: mpack_expect_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)


<a id="method-capi_ebcda0a4de06fc59"></a>
## `mpack_expect_map_match`

Считывает начало карты точного заданного размера.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_expect_map_match ( mpack_reader_t * reader , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_map_match`](../document.lm2#L4635):**

```lm2
document\binary\mpack\mpack_expect_map_match(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой или его размер не соответствует заданному счетчику.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

</details>

**Реализация C:** [mpack-expect.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-377)

Источник: [mpack-expect.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-695) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-709) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:709 (mpack: mpack_expect_map_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-709) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)


<a id="method-capi_a9c8835183203dd0"></a>
## `mpack_expect_map_max`

Считывает начало карты с количеством элементов не более `max_count`, возвращая количество элементов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_count` | `uint32_t` | Максимальное допустимое число пар ключ–значение. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_map_max ( mpack_reader_t * reader , uint32_t max_count )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_map_max`](../document.lm2#L4662):**

```lm2
document\binary\mpack\mpack_expect_map_max(input_reader input_max_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой или его размер превышает max_count.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

Ноль возвращается в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

Источник: [mpack-expect.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-674) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647) · [mpack-expect.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:691 (mpack: mpack_expect_map_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-691) · [Адаптер LMX: document.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4647)


<a id="method-capi_83f1122d9b0e9f9f"></a>
## `mpack_expect_map_max_or_nil`

Считывает нулевой узел или начало карты с числом элементов не более max_count, возвращая информацию о том, была ли карта прочитана, и подсчитывает количество пар ключ/значение.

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

**Результат:** `true`, если карта была прочитана успешно; `false`, если было прочитано ноль или произошла ошибка.

**Форма вызова [`mpack_expect_map_max_or_nil`](../document.lm2#L4725):**

```lm2
document\binary\mpack\mpack_expect_map_max_or_nil(input_reader input_max_count input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если карта была прочитана, за ней следует количество значений, равное удвоенному количеству элементов карты, чередуясь между ключами и значениями. `mpack_done_map`() также следует вызывать после прочтения всех элементов (только если была прочитана карта).

mpack_error_type, если значение не равно нулю или карте.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него. Рассмотрите возможность использования mpack_expect_key_cstr() или mpack_expect_key_uint() для включения ключа; примеры см. в `docs`/expect.md.

</details>

**Реализация C:** [mpack-expect.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-399)

Источник: [mpack-expect.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-738) · [Адаптер LMX: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701) · [mpack-expect.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:756 (mpack: mpack_expect_map_max_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-756) · [Адаптер LMX: document.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4701)


<a id="method-capi_e6daeed1dae0a129"></a>
## `mpack_expect_map_or_nil`

Считывает нулевой узел или начало карты, возвращая информацию о том, была ли карта прочитана, и подсчитывает количество пар ключ/значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `@uint32_t` | Принимает прочитанное число пар ключ–значение; вариант с nil не содержит элементов контейнера. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_expect_map_or_nil ( mpack_reader_t * reader , uint32_t * count )
```

**Результат:** `true`, если карта была прочитана успешно; `false`, если было прочитано ноль или произошла ошибка.

**Форма вызова [`mpack_expect_map_or_nil`](../document.lm2#L4390):**

```lm2
document\binary\mpack\mpack_expect_map_or_nil(input_reader input_count)
```

<a id="worked-capi_e6daeed1dae0a129"></a>
**Пример на LMX · `mpack_expect_map_or_nil`**

Сохраним ответ `mpack_expect_map_or_nil` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := document\binary\mpack\mpack_expect_map_or_nil(reader count)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

Если карта была прочитана, за ней следует количество значений, равное удвоенному количеству элементов карты, чередуясь между ключами и значениями. `mpack_done_map`() также следует вызывать после прочтения всех элементов (только если была прочитана карта).

mpack_error_type, если значение не равно нулю или карте.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

предупреждение: этот вызов опасен! У него нет ограничения на размер и нет способа проверить, достаточно ли данных в сообщении (поскольку данные могут поступать из stream). При циклическом просмотре содержимого карты вы должны проверять наличие ошибок на каждой итерации цикла. В противном случае злоумышленник может создать сообщение, объявляющее карту из миллиарда элементов, что превратит ваш код синтаксического анализа в бесконечный цикл! Вместо этого вам следует рассмотреть возможность использования mpack_expect_map_max_or_nil() с безопасным максимальным размером.

</details>

**Реализация C:** [mpack-expect.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-382)

Источник: [mpack-expect.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369) · [mpack-expect.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:736 (mpack: mpack_expect_map_or_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:4369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4369)


<a id="method-capi_fe34f26774ae497e"></a>
## `mpack_expect_map_range`

Считывает начало карты с количеством элементов в заданном диапазоне, возвращая количество элементов.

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

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_map_range`](../document.lm2#L4748):**

```lm2
document\binary\mpack\mpack_expect_map_range(input_reader input_min_count input_max_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следует количество значений, равное удвоенному количеству элементов карты, чередующиеся между ключами и значениями. `mpack_done_map`() должен быть вызван после того, как все элементы будут прочитаны.

mpack_error_type, если значение не является картой или ее размер не попадает в заданный диапазон.

примечание: Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в/из JSON.

min_count  возвращается в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-303)

Источник: [mpack-expect.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730) · [mpack-expect.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:672 (mpack: mpack_expect_map_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-672) · [Адаптер LMX: document.lm2:4730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4730)


<a id="method-capi_8e8b572be8ba15ca"></a>
## `mpack_expect_nil`

Считывает ноль, повышая `mpack_error_type`, если значение не равно нулю.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_expect_nil ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_nil`](../document.lm2#L6727):**

```lm2
document\binary\mpack\mpack_expect_nil(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Другие основные type

</details>

**Реализация C:** [mpack-expect.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-322)

Источник: [mpack-expect.c:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-320) · [mpack-expect.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-expect.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-578) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:578 (mpack: mpack_expect_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-578) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)


<a id="method-capi_2d6645d0c452875a"></a>
## `mpack_expect_raw_double`

Считывает double как необработанный uint64_t. Базовое значение должно быть double, а не float или integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_expect_raw_double ( mpack_reader_t * reader )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_raw_double`](../document.lm2#L6659):**

```lm2
document\binary\mpack\mpack_expect_raw_double(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не double.

</details>

**Реализация C:** [mpack-expect.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-250)

Источник: [mpack-expect.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6653) · [mpack-expect.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:212 (mpack: mpack_expect_raw_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6653)


<a id="method-capi_a4c9af48cacde3dd"></a>
## `mpack_expect_raw_float`

Считывает float как необработанный uint32_t. Базовое значение должно быть float, а не double или integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_raw_float ( mpack_reader_t * reader )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_raw_float`](../document.lm2#L6637):**

```lm2
document\binary\mpack\mpack_expect_raw_float(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не float.

</details>

**Реализация C:** [mpack-expect.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-240)

Источник: [mpack-expect.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:202 (mpack: mpack_expect_raw_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)


<a id="method-capi_53a88264dfa354b5"></a>
## `mpack_expect_str`

Считывает начало string, возвращая ее размер в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_str ( mpack_reader_t * reader )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_str`](../document.lm2#L6643):**

```lm2
document\binary\mpack\mpack_expect_str(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). mpack_done_str() , который должен вызываться после того, как все byte будут прочитаны.

В string разрешены byte NUL, проверки кодировки не выполняются.

mpack_error_type возникает, если значение не является string.

function Str, Bin и Ext

</details>

**Реализация C:** [mpack-expect.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-491)

Источник: [mpack-expect.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-489) · [mpack-expect.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:936 (mpack: mpack_expect_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)


<a id="method-capi_af21388162d283a7"></a>
## `mpack_expect_str_buf`

Считывает string не более заданного размера, записывает ее в заданный buffer и возвращает ее размер в byte.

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

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_str_buf`](../document.lm2#L4133):**

```lm2
document\binary\mpack\mpack_expect_str_buf(input_reader input_buf input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это не добавляет нулевой терминатор! Используйте mpack_expect_cstr(), чтобы добавить нулевой терминатор.

В string разрешены byte NUL, проверки кодировки не выполняются.

</details>

**Реализация C:** [mpack-expect.c:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-522)

Источник: [mpack-expect.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4123) · [mpack-expect.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-947) · [Адаптер LMX: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4123)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:947 (mpack: mpack_expect_str_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-947) · [Адаптер LMX: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4123)


<a id="method-capi_b74af754eae42b81"></a>
## `mpack_expect_str_length`

Считывает начало string, вызывая ошибку, если ее длина не равна точно заданному количеству byte (без учета null terminator-терминатора).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `uint32_t` | Требуемая точная длина данных в байтах. † |

```c
MPACK_INLINE void mpack_expect_str_length ( mpack_reader_t * reader , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_str_length`](../document.lm2#L4643):**

```lm2
document\binary\mpack\mpack_expect_str_length(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_str`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type возникает, если значение не является string или если его длина не совпадает.

</details>

**Реализация в заголовке:** [mpack-expect.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

Источник: [mpack-expect.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614) · [mpack-expect.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:997 (mpack: mpack_expect_str_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:4614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4614)


<a id="method-capi_bae4a17def543ac5"></a>
## `mpack_expect_str_match`

Считывает string, гарантируя, что она точно соответствует заданной string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_expect_str_match ( mpack_reader_t * reader , const char * str , size_t length )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_str_match`](../document.lm2#L3786):**

```lm2
document\binary\mpack\mpack_expect_str_match(input_reader input_str input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Помните, что в JSON карты не упорядочены. Не используйте это для ключей карты, если на карте нет только одного ключа!

</details>

**Реализация C:** [mpack-expect.c:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-688)

Источник: [mpack-expect.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1002) · [Адаптер LMX: document.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3777) · [mpack-expect.h:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1008) · [Адаптер LMX: document.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3777)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1008 (mpack: mpack_expect_str_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1008) · [Адаптер LMX: document.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3777)


<a id="method-capi_566153917c9bf9ac"></a>
## `mpack_expect_str_max`

Считывает начало string, вызывая ошибку, если ее длина не превышает заданного количества byte (не включая нуль-терминатор).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `uint32_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_str_max ( mpack_reader_t * reader , uint32_t maxsize )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_str_max`](../document.lm2#L4696):**

```lm2
document\binary\mpack\mpack_expect_str_max(input_reader input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Далее следуют byte, которые необходимо читать отдельно с помощью mpack_read_bytes() или mpack_read_bytes_inplace(). `mpack_done_str`() , который должен вызываться после того, как все byte будут прочитаны.

mpack_error_type Если значение не является string.
mpack_error_too_big Если длина string в byte превышает заданный максимальный размер.

</details>

**Реализация в заголовке:** [mpack-expect.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

Источник: [mpack-expect.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-966) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678) · [mpack-expect.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:977 (mpack: mpack_expect_str_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:4678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4678)


<a id="method-capi_5fa7a2d8d2b5f434"></a>
## `mpack_expect_tag`

Считывает заголовок object MessagePack (тег MPack), ожидая, что он точно соответствует данному тегу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

```c
void mpack_expect_tag ( mpack_reader_t * reader , mpack_tag_t tag )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_tag`](../document.lm2#L4062):**

```lm2
document\binary\mpack\mpack_expect_tag(input_reader input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если type является составным (т. е. является картой, array, string, двоичным type или type расширения), для получения содержащихся данных требуются дополнительные операции чтения, и после завершения должна быть вызвана соответствующая function Done.

mpack_error_type, если тег не соответствует

см.: mpack_read_bytes()
см.: mpack_done_array()
см.: mpack_done_map()
см.: mpack_done_str()
см.: mpack_done_bin()
см.: mpack_done_ext()

</details>

**Реализация C:** [mpack-expect.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-710)

Источник: [mpack-expect.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1330) · [Адаптер LMX: document.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4055) · [mpack-expect.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4055)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1347 (mpack: mpack_expect_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:4055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4055)


<a id="method-capi_e1b2d28b4599b0a6"></a>
## `mpack_expect_timestamp`

Считывает метку времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_expect_timestamp ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_timestamp_t`.

**Форма вызова [`mpack_expect_timestamp`](../document.lm2#L6569):**

```lm2
document\binary\mpack\mpack_expect_timestamp(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-expect.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-345)

Источник: [mpack-expect.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-607) · [Адаптер LMX: document.lm2:6563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6563) · [mpack-expect.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:6563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6563)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:612 (mpack: mpack_expect_timestamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:6563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6563)


<a id="method-capi_3fc710510143c7a5"></a>
## `mpack_expect_timestamp_truncate`

Считывает метку времени в секундах, усекая наносекунды (если есть).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_expect_timestamp_truncate ( mpack_reader_t * reader )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_expect_timestamp_truncate`](../document.lm2#L6506):**

```lm2
document\binary\mpack\mpack_expect_timestamp_truncate(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-expect.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-361)

Источник: [mpack-expect.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494) · [mpack-expect.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:619 (mpack: mpack_expect_timestamp_truncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:6494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6494)


<a id="method-capi_79f2e7587c7af157"></a>
## `mpack_expect_true`

Считывает boolean значение, повышая `mpack_error_type`, если его значение не `true.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

```c
void mpack_expect_true ( mpack_reader_t * reader )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_true`](../document.lm2#L6733):**

```lm2
document\binary\mpack\mpack_expect_true(input_reader)
```

**Реализация C:** [mpack-expect.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-334)

Источник: [mpack-expect.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-587) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679) · [mpack-expect.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:590 (mpack: mpack_expect_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-590) · [Адаптер LMX: document.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6679)


<a id="method-capi_09bab1f53ec43ac3"></a>
## `mpack_expect_u16`

Считывает 16-битное integer без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t mpack_expect_u16 ( mpack_reader_t * reader )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_expect_u16`](../document.lm2#L6609):**

```lm2
document\binary\mpack\mpack_expect_u16(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-89)

Источник: [mpack-expect.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6603) · [mpack-expect.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6603)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:87 (mpack: mpack_expect_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6603)


<a id="method-capi_47fd46011a639476"></a>
## `mpack_expect_u16_max`

Считывает 16-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint16_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_expect_u16_max ( mpack_reader_t * reader , uint16_t max_value )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_expect_u16_max`](../document.lm2#L4594):**

```lm2
document\binary\mpack\mpack_expect_u16_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4586)

Источник: [mpack-expect.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4586) · [mpack-expect.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4586)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:300 (mpack: mpack_expect_u16_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:4586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4586)


<a id="method-capi_4bac13dc6229960b"></a>
## `mpack_expect_u16_range`

Считывает 16-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_expect_u16_range`](../document.lm2#L4609):**

```lm2
document\binary\mpack\mpack_expect_u16_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 16-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-287)

Источник: [mpack-expect.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:4599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4599) · [mpack-expect.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:4599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4599)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:242 (mpack: mpack_expect_u16_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:4599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4599)


<a id="method-capi_75d3b006576e23e5"></a>
## `mpack_expect_u32`

Считывает 32-битное integer без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_expect_u32 ( mpack_reader_t * reader )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_u32`](../document.lm2#L6649):**

```lm2
document\binary\mpack\mpack_expect_u32(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-102)

Источник: [mpack-expect.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613) · [mpack-expect.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:97 (mpack: mpack_expect_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:6613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6613)


<a id="method-capi_84737ce81f332b69"></a>
## `mpack_expect_u32_max`

Считывает 32-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint32_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_expect_u32_max ( mpack_reader_t * reader , uint32_t max_value )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_u32_max`](../document.lm2#L4674):**

```lm2
document\binary\mpack\mpack_expect_u32_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4666)

Источник: [mpack-expect.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4666) · [mpack-expect.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4666)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:312 (mpack: mpack_expect_u32_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:4666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4666)


<a id="method-capi_f72275830625a29c"></a>
## `mpack_expect_u32_range`

Считывает 32-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_expect_u32_range`](../document.lm2#L4762):**

```lm2
document\binary\mpack\mpack_expect_u32_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 32-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-288)

Источник: [mpack-expect.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:4752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4752) · [mpack-expect.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:4752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4752)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:252 (mpack: mpack_expect_u32_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:4752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4752)


<a id="method-capi_a84ea7f7ebec7c62"></a>
## `mpack_expect_u64`

Считывает 64-битное integer без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_expect_u64 ( mpack_reader_t * reader )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_u64`](../document.lm2#L6665):**

```lm2
document\binary\mpack\mpack_expect_u64(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-115)

Источник: [mpack-expect.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6653) · [mpack-expect.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6653)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:107 (mpack: mpack_expect_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:6653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6653)


<a id="method-capi_b750c55b3350c29e"></a>
## `mpack_expect_u64_max`

Считывает 64-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint64_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_expect_u64_max ( mpack_reader_t * reader , uint64_t max_value )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_u64_max`](../document.lm2#L4775):**

```lm2
document\binary\mpack\mpack_expect_u64_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4767)

Источник: [mpack-expect.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4767) · [mpack-expect.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4767)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:324 (mpack: mpack_expect_u64_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4767)


<a id="method-capi_f7491fc550158fc5"></a>
## `mpack_expect_u64_range`

Считывает 64-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_expect_u64_range`](../document.lm2#L4801):**

```lm2
document\binary\mpack\mpack_expect_u64_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 64-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-289)

Источник: [mpack-expect.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:4791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4791) · [mpack-expect.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:4791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4791)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:262 (mpack: mpack_expect_u64_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:4791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4791)


<a id="method-capi_d570d5884efe3c5d"></a>
## `mpack_expect_u8`

Считывает 8-битное unsigned integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint8_t`.

```c
MPACK_SILENCE_WARNINGS_BEGIN MPACK_EXTERN_C_BEGIN uint8_t mpack_expect_u8 ( mpack_reader_t * reader )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_expect_u8`](../document.lm2#L6675):**

```lm2
document\binary\mpack\mpack_expect_u8(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

Возвращает ноль в случае возникновения ошибки.

Основные числовые function

</details>

**Реализация C:** [mpack-expect.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-76)

Источник: [mpack-expect.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-74) · [mpack-expect.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6669) · [mpack-expect.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6669)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:77 (mpack: mpack_expect_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6669)


<a id="method-capi_6403a3d0fc9843b4"></a>
## `mpack_expect_u8_max`

Считывает 8-битное unsigned integer, гарантируя, что оно не превышает `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint8_t` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_expect_u8_max ( mpack_reader_t * reader , uint8_t max_value )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_expect_u8_max`](../document.lm2#L4814):**

```lm2
document\binary\mpack\mpack_expect_u8_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4806)

Источник: [mpack-expect.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4806) · [mpack-expect.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4806)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:288 (mpack: mpack_expect_u8_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:4806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4806)


<a id="method-capi_9054a6c98d5921b6"></a>
## `mpack_expect_u8_range`

Считывает 8-битное unsigned integer, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_expect_u8_range`](../document.lm2#L4829):**

```lm2
document\binary\mpack\mpack_expect_u8_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде 8-bit без знака int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация C:** [mpack-expect.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-286)

Источник: [mpack-expect.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4819) · [mpack-expect.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4819)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:232 (mpack: mpack_expect_u8_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4819)


<a id="method-capi_fc299a26c547ba2b"></a>
## `mpack_expect_uint`

Считывает unsigned int.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint ( mpack_reader_t * reader )
```

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_expect_uint`](../document.lm2#L6599):**

```lm2
document\binary\mpack\mpack_expect_uint(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

Возвращает ноль в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6593)

Источник: [mpack-expect.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6593) · [mpack-expect.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6593)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:509 (mpack: mpack_expect_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6593)


<a id="method-capi_628b53b4d678f805"></a>
## `mpack_expect_uint_match`

Считывает integer без знака, гарантируя, что оно точно соответствует заданному значению.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_expect_uint_match ( mpack_reader_t * reader , uint64_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_uint_match`](../document.lm2#L4786):**

```lm2
document\binary\mpack\mpack_expect_uint_match(input_reader input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type возникает, если значение не может быть представлено как integer без знака или если оно не совсем соответствует заданному значению.

function сопоставления чисел

</details>

**Реализация C:** [mpack-expect.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-309)

Источник: [mpack-expect.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-307) · [mpack-expect.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-550) · [Адаптер LMX: document.lm2:4779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4779) · [mpack-expect.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-556) · [Адаптер LMX: document.lm2:4779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4779)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:556 (mpack: mpack_expect_uint_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-556) · [Адаптер LMX: document.lm2:4779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4779)


<a id="method-capi_02a4967853584783"></a>
## `mpack_expect_uint_max`

Считывает unsigned integer, гарантируя, что оно не превышает `max_value.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `max_value` | `uint` | Верхняя допустимая граница числового значения MessagePack. † |

**Тип результата LMX:** `uint`.

```c
MPACK_INLINE unsigned int mpack_expect_uint_max ( mpack_reader_t * reader , unsigned int max_value )
```

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_expect_uint_max`](../document.lm2#L4581):**

```lm2
document\binary\mpack\mpack_expect_uint_max(input_reader input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

Возвращает 0 в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4573)

Источник: [mpack-expect.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4573) · [mpack-expect.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4573)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:336 (mpack: mpack_expect_uint_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4573)


<a id="method-capi_9304db0c9d430523"></a>
## `mpack_expect_uint_range`

Считывает integer без знака, гарантируя, что оно попадает в заданный диапазон.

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

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_expect_uint_range`](../document.lm2#L4844):**

```lm2
document\binary\mpack\mpack_expect_uint_range(input_reader input_min_value input_max_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Базовый type может быть integer type любого размера и знака, если значение может быть представлено в виде unsigned int.

Возвращает min_value в случае возникновения ошибки.

</details>

**Реализация в заголовке:** [mpack-expect.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4834)

Источник: [mpack-expect.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4834) · [mpack-expect.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4834)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:272 (mpack: mpack_expect_uint_range)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:4834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4834)


<a id="method-capi_d6ca39c32a2b0212"></a>
## `mpack_expect_utf8`

Считывает string в заданный buffer, проверяя, что она является допустимой string UTF-8 , и возвращает ее размер в byte.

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

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_expect_utf8`](../document.lm2#L4141):**

```lm2
document\binary\mpack\mpack_expect_utf8(input_reader input_buf input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это не добавляет нулевой терминатор! Используйте mpack_expect_utf8_cstr(), чтобы добавить нулевой терминатор.

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

В string разрешены byte NUL (как и в UTF-8.)

. Поднимает mpack_error_too_big, если для string недостаточно места.
Вызывает mpack_error_type, если значение не является string или не является допустимой string UTF-8 .

</details>

**Реализация C:** [mpack-expect.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-542)

Источник: [mpack-expect.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4123) · [mpack-expect.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-964) · [Адаптер LMX: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4123)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:964 (mpack: mpack_expect_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-964) · [Адаптер LMX: document.lm2:4123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4123)


<a id="method-capi_fe8a49510e768682"></a>
## `mpack_expect_utf8_cstr`

Считывает string в заданный buffer, проверяет, является ли она допустимой string UTF-8  без символов NUL, и добавляет в конец нулевой знак завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `buf` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `size` | `size_t` | Вместимость выходного буфера в байтах; варианты C-строк учитывают место для завершающего нуля. † |

```c
void mpack_expect_utf8_cstr ( mpack_reader_t * reader , char * buf , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_expect_utf8_cstr`](../document.lm2#L4180):**

```lm2
document\binary\mpack\mpack_expect_utf8_cstr(input_reader input_buf input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с нулевым завершением.

Вызывает mpack_error_too_big, если недостаточно места для string и нулевого терминатора.
Вызывает mpack_error_type, если значение не является string или не является допустимой string UTF-8 .

</details>

**Реализация C:** [mpack-expect.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-626)

Источник: [mpack-expect.h:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1019) · [Адаптер LMX: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160) · [mpack-expect.h:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1030) · [Адаптер LMX: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1030 (mpack: mpack_expect_utf8_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1030) · [Адаптер LMX: document.lm2:4160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4160)


<a id="method-capi_56d5a1ef07d611bb"></a>
## `mpack_expect_utf8_cstr_alloc`

Считывает string с заданным общим максимальным размером (включая место для нулевого терминатора), выделяет для нее память, проверяет ее правильность UTF-8  без null terminator и добавляет нулевой терминатор в конец. Вы принимаете на себя владение возвращенным pointer, если чтение прошло успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `maxsize` | `size_t` | Предельный размер данных или выделяемой строки в байтах; для C-строки учитывается завершающий ноль. † |

**Тип результата LMX:** `@char`.

```c
char * mpack_expect_utf8_cstr_alloc ( mpack_reader_t * reader , size_t maxsize )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpack_expect_utf8_cstr_alloc`](../document.lm2#L4505):**

```lm2
document\binary\mpack\mpack_expect_utf8_cstr_alloc(input_reader input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Длина string в byte, не включая нулевой знак-терминатор, будет записана в размер.

Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с нулевым завершением.

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен). Если вам нужен нулевой терминатор.

mpack_error_too_big Если string плюс нулевой знак-терминатор превышает заданный максимальный размер.
mpack_error_type Если значение не является string или содержит недопустимый UTF-8  или null terminator.

</details>

**Реализация C:** [mpack-expect.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.c&lang=ru#line-674)

Источник: [mpack-expect.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1047) · [Адаптер LMX: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484) · [mpack-expect.h:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1069) · [Адаптер LMX: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-expect.h:1069 (mpack: mpack_expect_utf8_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-expect.h&lang=ru#line-1069) · [Адаптер LMX: document.lm2:4484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4484)


<a id="method-capi_d71cbb29de71125c"></a>
## `mpack_finish_array`

Завершает запись array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_array ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_array`](../document.lm2#L6994):**

```lm2
document\binary\mpack\mpack_finish_array(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать только после соответствующего вызова mpack_start_array() и после записи содержимого array.

В режиме отладки (или если MPACK_WRITE_TRACKING не 0) будет отслеживаться запись, чтобы гарантировать запись правильного количества элементов.

см.: mpack_start_array()

</details>

**Реализация в заголовке:** [mpack-writer.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-742) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7ccd7367ff5cd067"></a>
## `mpack_finish_bin`

Завершает запись двоичного объекта.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_bin ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_bin`](../document.lm2#L7000):**

```lm2
document\binary\mpack\mpack_finish_bin(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать только после соответствующего вызова mpack_start_bin() и после записи двоичных byte с помощью mpack_write_bytes().

Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество byte.

см.: mpack_start_bin()
см.: mpack_write_bytes()

</details>

**Реализация в заголовке:** [mpack-writer.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1050) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1039) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1050) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2a8809877d0dec24"></a>
## `mpack_finish_ext`

Завершает запись двоичного объекта расширенного type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_ext ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_ext`](../document.lm2#L7006):**

```lm2
document\binary\mpack\mpack_finish_ext(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать только после соответствующего вызова mpack_start_bin() и после записи двоичных byte с помощью mpack_write_bytes().

Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество byte.

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_start_ext()
см.: mpack_write_bytes()

</details>

**Реализация в заголовке:** [mpack-writer.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1068) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1055) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1068) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9e61dcedef2fc997"></a>
## `mpack_finish_map`

Заканчивает писать карту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_map ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_map`](../document.lm2#L7012):**

```lm2
document\binary\mpack\mpack_finish_map(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать только после соответствующего вызова mpack_start_map() и после записи содержимого карты.

В режиме отладки (или если MPACK_WRITE_TRACKING не 0) будет отслеживаться запись, чтобы гарантировать запись правильного количества элементов.

см.: mpack_start_map()

</details>

**Реализация в заголовке:** [mpack-writer.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-747) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-758) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9b51951e7af6ef4c"></a>
## `mpack_finish_str`

Завершает запись string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
MPACK_INLINE void mpack_finish_str ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_str`](../document.lm2#L7018):**

```lm2
document\binary\mpack\mpack_finish_str(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его следует вызывать только после соответствующего вызова mpack_start_str() и после записи byte string с помощью mpack_write_bytes().

Это будет отслеживать записи, чтобы гарантировать запись правильного количества элементов.

см.: mpack_start_str()
см.: mpack_write_bytes()

</details>

**Реализация в заголовке:** [mpack-writer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

Источник: [mpack-writer.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1024) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_614d576dd6da1bd1"></a>
## `mpack_finish_type`

Завершает запись данного составного type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

```c
MPACK_INLINE void mpack_finish_type ( mpack_writer_t * writer , mpack_type_t type )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_finish_type`](../document.lm2#L5449):**

```lm2
document\binary\mpack\mpack_finish_type(input_writer input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это будет отслеживать записи, чтобы гарантировать, что записано правильное количество элементов или byte.

Ее можно вызвать с соответствующим type вместо соответствующей function mpack_finish_*(), если вы хотите завершить динамический type.

</details>

**Реализация в заголовке:** [mpack-writer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1082) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

Источник: [mpack-writer.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1073) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442) · [mpack-writer.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1082) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ac084f2e86f8c33d"></a>
## `mpack_load_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `double`.

```c
MPACK_INLINE double mpack_load_double ( const char * p )
```

**Нативный результат:** `double`.

**Форма вызова [`mpack_load_double`](../document.lm2#L2787):**

```lm2
document\binary\mpack\mpack_load_double(input_p)
```

**Реализация в заголовке:** [mpack-common.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2782)

Источник: [mpack-common.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2782)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:961 (mpack: mpack_load_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2782)


<a id="method-capi_d6ad5b8b18ae7ae7"></a>
## `mpack_load_float`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `float`.

```c
MPACK_INLINE float mpack_load_float ( const char * p )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_load_float`](../document.lm2#L2796):**

```lm2
document\binary\mpack\mpack_load_float(input_p)
```

**Реализация в заголовке:** [mpack-common.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:2791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2791)

Источник: [mpack-common.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:2791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2791)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:948 (mpack: mpack_load_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-948) · [Адаптер LMX: document.lm2:2791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2791)


<a id="method-capi_ea1d35da5185199d"></a>
## `mpack_load_i16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int16_t`.

```c
MPACK_INLINE int16_t mpack_load_i16 ( const char * p )
```

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_load_i16`](../document.lm2#L2805):**

```lm2
document\binary\mpack\mpack_load_i16(input_p)
```

**Реализация в заголовке:** [mpack-common.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2800)

Источник: [mpack-common.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2800)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:939 (mpack: mpack_load_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-939) · [Адаптер LMX: document.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2800)


<a id="method-capi_81dc0dbe66d1c079"></a>
## `mpack_load_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int32_t`.

```c
MPACK_INLINE int32_t mpack_load_i32 ( const char * p )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_load_i32`](../document.lm2#L2814):**

```lm2
document\binary\mpack\mpack_load_i32(input_p)
```

**Реализация в заголовке:** [mpack-common.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2809)

Источник: [mpack-common.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2809)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:940 (mpack: mpack_load_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:2809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2809)


<a id="method-capi_807438a07dbf2212"></a>
## `mpack_load_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_load_i64 ( const char * p )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_load_i64`](../document.lm2#L2823):**

```lm2
document\binary\mpack\mpack_load_i64(input_p)
```

**Реализация в заголовке:** [mpack-common.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2818)

Источник: [mpack-common.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:941 (mpack: mpack_load_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2818)


<a id="method-capi_596d455ce88dd80c"></a>
## `mpack_load_i8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_load_i8 ( const char * p )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_load_i8`](../document.lm2#L2832):**

```lm2
document\binary\mpack\mpack_load_i8(input_p)
```

**Реализация в заголовке:** [mpack-common.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:2827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2827)

Источник: [mpack-common.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:2827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2827)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:938 (mpack: mpack_load_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:2827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2827)


<a id="method-capi_ee5b3617036a9f8a"></a>
## `mpack_load_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint16_t`.

```c
MPACK_INLINE uint16_t mpack_load_u16 ( const char * p )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_load_u16`](../document.lm2#L2841):**

```lm2
document\binary\mpack\mpack_load_u16(input_p)
```

**Реализация в заголовке:** [mpack-common.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2836)

Источник: [mpack-common.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2836)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:851 (mpack: mpack_load_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2836)


<a id="method-capi_fabc9d138d370636"></a>
## `mpack_load_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_load_u32 ( const char * p )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_load_u32`](../document.lm2#L2850):**

```lm2
document\binary\mpack\mpack_load_u32(input_p)
```

**Реализация в заголовке:** [mpack-common.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2845)

Источник: [mpack-common.h:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2845)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:862 (mpack: mpack_load_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-862) · [Адаптер LMX: document.lm2:2845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2845)


<a id="method-capi_ea2de03725d4048e"></a>
## `mpack_load_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_load_u64 ( const char * p )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_load_u64`](../document.lm2#L2859):**

```lm2
document\binary\mpack\mpack_load_u64(input_p)
```

**Реализация в заголовке:** [mpack-common.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2854)

Источник: [mpack-common.h:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2854)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:875 (mpack: mpack_load_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-875) · [Адаптер LMX: document.lm2:2854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2854)


<a id="method-capi_64e6d84257f9a2fe"></a>
## `mpack_load_u8`

Помощники для выполнения невыровненных сетевых загрузок и сохранений по произвольным address. Встроенные функции подкачки byte используются, если они доступны и повышают производительность.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @char` | Байты числового представления MessagePack для чтения. † |

**Тип результата LMX:** `uint8_t`.

```c
MPACK_INLINE uint8_t mpack_load_u8 ( const char * p )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_load_u8`](../document.lm2#L2870):**

```lm2
document\binary\mpack\mpack_load_u8(input_p)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Они останутся общедоступными в API, поэтому не стесняйтесь использовать их для других целей, но они недокументированы.

</details>

**Реализация в заголовке:** [mpack-common.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2863)

Источник: [mpack-common.h:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-838) · [Адаптер LMX: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2863) · [mpack-common.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2863)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:847 (mpack: mpack_load_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-847) · [Адаптер LMX: document.lm2:2863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2863)


<a id="method-capi_7f3c487420302135"></a>
## `mpack_memcmp`

Если у нас нет этих function stdlib, нам нужно определить их самостоятельно. В любом случае мы даем им имена в нижнем регистре, чтобы сделать код немного удобнее.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `const: @` | Одна из двух областей байтов для лексикографического сравнения. † |
| `s2` | `const: @` | Одна из двух областей байтов для лексикографического сравнения. † |
| `n` | `size_t` | Число байтов для сравнения, копирования, перемещения или заполнения. † |

**Тип результата LMX:** `int`.

```c
int mpack_memcmp ( const void * s1 , const void * s2 , size_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`mpack_memcmp`](../document.lm2#L3063):**

```lm2
document\binary\mpack\mpack_memcmp(input_s1 input_s2 input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Нижеприведенное адаптировано из викибука C:
https://en.wikibooks.org/wiki/C_Programming/Strings

</details>

**Реализация C:** [mpack-platform.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-143)

Источник: [mpack-platform.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-139) · [mpack-platform.h:1744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1744) · [Адаптер LMX: document.lm2:3052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3052) · [mpack-platform.h:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1750) · [Адаптер LMX: document.lm2:3052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3052)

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

**Форма вызова [`mpack_memcpy`](../document.lm2#L5732):**

```lm2
document\binary\mpack\mpack_memcpy(input_s1 input_s2 input_n)
```

**Реализация C:** [mpack-platform.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-157)

Источник: [mpack-platform.h:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1756) · [Адаптер LMX: document.lm2:5723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5723)

**По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2fcbb0bef9570f2f"></a>
## `mpack_memmove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@` | Область байтов назначения. † |
| `s2` | `const: @` | Исходная область байтов. † |
| `n` | `size_t` | Число байтов для сравнения, копирования, перемещения или заполнения. † |

**Тип результата LMX:** `@`.

```c
void * mpack_memmove ( void * s1 , const void * s2 , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_memmove`](../document.lm2#L3508):**

```lm2
document\binary\mpack\mpack_memmove(input_s1 input_s2 input_n)
```

**Реализация C:** [mpack-platform.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-167)

Источник: [mpack-platform.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1762) · [Адаптер LMX: document.lm2:3499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3499)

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

**Форма вызова [`mpack_memset`](../document.lm2#L3522):**

```lm2
document\binary\mpack\mpack_memset(input_s input_c input_n)
```

**Реализация C:** [mpack-platform.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-183)

Источник: [mpack-platform.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1768) · [Адаптер LMX: document.lm2:3513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3513)

**По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9ba97b3760a75dc0"></a>
## `mpack_node`

внутренние function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `@mpack_node_data_t` | Данные разобранного узла: тип MessagePack и скалярное значение либо ссылки на дочерние узлы. † |

**Тип результата LMX:** `mpack_node_t`.

```c
MPACK_INLINE mpack_node_t mpack_node ( mpack_tree_t * tree , mpack_node_data_t * data )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node`](../document.lm2#L5102):**

```lm2
document\binary\mpack\mpack_node(input_tree input_data)
```

**Реализация в заголовке:** [mpack-node.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093)

Источник: [mpack-node.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093) · [mpack-node.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:277 (mpack: mpack_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:5093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093)


<a id="method-capi_79df40cf6e596f3c"></a>
## `mpack_node_array_at`

Возвращает узел данного array по заданному index. Если узел не является array, возникает `mpack_error_type` и возвращается нулевой узел. Если данный index выходит за пределы, возникает `mpack_error_data` и возвращается нулевой узел.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `index` | `size_t` | Индекс элемента массива, начиная с нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_array_at ( mpack_node_t node , size_t index )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node_array_at`](../document.lm2#L3355):**

```lm2
document\binary\mpack\mpack_node_array_at(input_node input_index)
```

**Реализация C:** [mpack-node.c:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2347)

Источник: [mpack-node.h:1241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1241) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345) · [mpack-node.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1247) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1247 (mpack: mpack_node_array_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1247) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)


<a id="method-capi_7dae45329ca425ed"></a>
## `mpack_node_array_length`

Возвращает длину данного узла array. Вызывает mpack_error_type и возвращает 0, если данный узел не является array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_array_length ( mpack_node_t node )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_array_length`](../document.lm2#L5972):**

```lm2
document\binary\mpack\mpack_node_array_length(input_node)
```

**Реализация C:** [mpack-node.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2335)

Источник: [mpack-node.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1235) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1239 (mpack: mpack_node_array_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)


<a id="method-capi_93f14c8e733b5d77"></a>
## `mpack_node_bin_data`

Возвращает pointer на данные, содержащиеся в этом узле интервала.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_node_bin_data ( mpack_node_t node )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_node_bin_data`](../document.lm2#L5784):**

```lm2
document\binary\mpack\mpack_node_bin_data(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pointer действителен, пока действительны данные, лежащие в основе дерева.

Если этот узел не является контейнером, возникает `mpack_error_type` и возвращается `NULL`.

</details>

**Реализация C:** [mpack-node.c:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2313)

Источник: [mpack-node.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1037) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778) · [mpack-node.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1045 (mpack: mpack_node_bin_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)


<a id="method-capi_af3c39b2306fc97e"></a>
## `mpack_node_bin_size`

Возвращает количество byte в данном узле интервала.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_bin_size ( mpack_node_t node )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_bin_size`](../document.lm2#L5978):**

```lm2
document\binary\mpack\mpack_node_bin_size(input_node)
```

<a id="worked-capi_af3c39b2306fc97e"></a>
**Пример на LMX · `mpack_node_bin_size`**

Сравним результат `mpack_node_bin_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\binary\mpack\mpack_node_bin_size(givenNode)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Это возвращает ноль, если дерево находится в состоянии ошибки.

Если этот узел не является интервалом, возникает `mpack_error_type` и возвращается ноль.

</details>

**Реализация C:** [mpack-node.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2324)

Источник: [mpack-node.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:981 (mpack: mpack_node_bin_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)


<a id="method-capi_ce02b7a2c86b3c41"></a>
## `mpack_node_bool`

Возвращает значение bool узла. Если этот узел имеет неправильный type, возвращается false и возникает mpack_error_type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_bool ( mpack_node_t node )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_bool`](../document.lm2#L5949):**

```lm2
document\binary\mpack\mpack_node_bool(input_node)
```

**Реализация C:** [mpack-node.c:1970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1970)

Источник: [mpack-node.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-733) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942) · [mpack-node.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-737) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:737 (mpack: mpack_node_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-737) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)


<a id="method-capi_b2b9103f80b2e8fb"></a>
## `mpack_node_check_utf8`

Проверяет, что данный узел содержит действительную string UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел string для тестирования |

```c
void mpack_node_check_utf8 ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_check_utf8`](../document.lm2#L6081):**

```lm2
document\binary\mpack\mpack_node_check_utf8(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если string недействительна, это сигнализирует об ошибке, которая приведет к тому, что последующие вызовы mpack_node_str() вернут NULL, а mpack_node_strlen() вернут ноль. Таким образом, вы можете проверить узел на наличие ошибок сразу после вызова этого или вы можете вызвать эти function, чтобы в любом случае использовать данные и проверить наличие ошибок позже.

mpack_error_type Если этот узел не является string или не содержит допустимых function данных UTF-8.

Node

см.: mpack_node_str()
см.: mpack_node_strlen()

</details>

**Реализация C:** [mpack-node.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1488)

Источник: [mpack-node.c:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1484) · [mpack-node.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-923) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:938 (mpack: mpack_node_check_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_cb484e513fece29f"></a>
## `mpack_node_check_utf8_cstr`

Проверяет, что данный узел содержит действительную string UTF-8  без byte NUL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел string для тестирования |

```c
void mpack_node_check_utf8_cstr ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_check_utf8_cstr`](../document.lm2#L6087):**

```lm2
document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При этом не проверяется наличие в string нулевого терминатора! Он только проверяет, может ли string быть безопасно представлена как C-string, путем добавления нулевого терминатора.
(Если string уже содержит нуль-терминатор, это будет сигнализировать об ошибке.)

Это выполняется автоматически другими вспомогательными function UTF-8 cstr. Вызовите это только в том случае, если вы собираетесь напрямую делать с данными что-то еще, но при этом хотите убедиться, что они будут действительными как string UTF-8 C.

mpack_error_type Если этот узел не является string, не содержит допустимого UTF-8,
 или содержит byte NUL.

см.: mpack_node_str()
см.: mpack_node_strlen()
см.: mpack_node_copy_utf8_cstr()
см.: mpack_node_utf8_cstr_alloc()

</details>

**Реализация C:** [mpack-node.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1496)

Источник: [mpack-node.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:961 (mpack: mpack_node_check_utf8_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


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

**Форма вызова [`mpack_node_child`](../document.lm2#L3341):**

```lm2
document\binary\mpack\mpack_node_child(input_node input_child)
```

**Реализация в заголовке:** [mpack-node.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3334)

Источник: [mpack-node.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3334)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:284 (mpack: mpack_node_child)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3334)


<a id="method-capi_ffdfde5972b41143"></a>
## `mpack_node_copy_cstr`

Проверяет, что данный узел содержит string без byte NUL, копирует string в заданный buffer и добавляет нулевой признак завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Строковый узел, из которого копируются данные |
| `buffer` | `@char` | buffer, в который можно скопировать string узла. |
| `size` | `size_t` | Размер данного buffer |

```c
void mpack_node_copy_cstr ( mpack_node_t node , char * buffer , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_copy_cstr`](../document.lm2#L3320):**

```lm2
document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если этот узел не имеет строкового type, возникает `mpack_error_type`. Если string не подходит, выдается `mpack_error_data`.

Если произойдет какая-либо ошибка, buffer будет содержать пустую string с нулевым завершением.

</details>

**Реализация C:** [mpack-node.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1555)

Источник: [mpack-node.h:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1077) · [Адаптер LMX: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310) · [mpack-node.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1090) · [Адаптер LMX: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1090 (mpack: mpack_node_copy_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1090) · [Адаптер LMX: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)


<a id="method-capi_c8a4f37271c30ed7"></a>
## `mpack_node_copy_data`

Копирует byte, содержащиеся в этом узле, в заданный buffer, возвращая количество byte в узле.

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

**Результат:** Число byte в узле или ноль в случае возникновения ошибки.

**Форма вызова [`mpack_node_copy_data`](../document.lm2#L3296):**

```lm2
document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type Если этот узел не является type str, bin или ext mpack_error_too_big Если string не помещается в заданный buffer

</details>

**Реализация C:** [mpack-node.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1504)

Источник: [mpack-node.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1047) · [Адаптер LMX: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285) · [mpack-node.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1060 (mpack: mpack_node_copy_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)


<a id="method-capi_8f9c982eb98e40a3"></a>
## `mpack_node_copy_utf8`

Проверяет, что данный узел содержит действительную string UTF-8 , и копирует string в заданный buffer, возвращая количество byte в string.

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

**Результат:** Число byte в узле или ноль в случае возникновения ошибки.

**Форма вызова [`mpack_node_copy_utf8`](../document.lm2#L3306):**

```lm2
document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type Если этот узел не является string mpack_error_too_big Если string не помещается в заданный buffer

</details>

**Реализация C:** [mpack-node.c:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1529)

Источник: [mpack-node.h:1062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1062) · [Адаптер LMX: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285) · [mpack-node.h:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1075) · [Адаптер LMX: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1075 (mpack: mpack_node_copy_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1075) · [Адаптер LMX: document.lm2:3285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)


<a id="method-capi_480aa80db5d7062f"></a>
## `mpack_node_copy_utf8_cstr`

Проверяет, что данный узел содержит действительную string UTF-8  без byte NUL, копирует string в заданный buffer и добавляет нулевой признак завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Строковый узел, из которого копируются данные |
| `buffer` | `@char` | buffer, в который можно скопировать string узла. |
| `size` | `size_t` | Размер данного buffer |

```c
void mpack_node_copy_utf8_cstr ( mpack_node_t node , char * buffer , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_copy_utf8_cstr`](../document.lm2#L3329):**

```lm2
document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если этот узел не имеет строкового type, возникает `mpack_error_type`. Если string не подходит, выдается `mpack_error_data`.

Если произойдет какая-либо ошибка, buffer будет содержать пустую string с нулевым завершением.

</details>

**Реализация C:** [mpack-node.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1589)

Источник: [mpack-node.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1092) · [Адаптер LMX: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310) · [mpack-node.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1105) · [Адаптер LMX: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1105 (mpack: mpack_node_copy_utf8_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1105) · [Адаптер LMX: document.lm2:3310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)


<a id="method-capi_8d0c2fe08085358d"></a>
## `mpack_node_cstr_alloc`

Выделяет новую string с нулевым завершением с помощью MPACK_MALLOC() со string, содержащейся в этом узле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел, из которого можно выделить и скопировать строковые данные. |
| `maxsize` | `size_t` | Максимальный размер для выделения, включая нулевой терминатор. |

**Тип результата LMX:** `@char`.

```c
char * mpack_node_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

**Результат:** Выделенная string или NULL в случае возникновения ошибки.

**Форма вызова [`mpack_node_cstr_alloc`](../document.lm2#L3382):**

```lm2
document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_type Если этот узел не является string или содержит byte NUL mpack_error_too_big Если размер string плюс нулевой знак-терминатор превышает заданный максимальный размер mpack_error_memory Если произошел сбой выделения

</details>

**Реализация C:** [mpack-node.c:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1654)

Источник: [mpack-node.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1127) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373) · [mpack-node.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1144 (mpack: mpack_node_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)


<a id="method-capi_f4196c915908a2a7"></a>
## `mpack_node_data`

Возвращает pointer на данные, содержащиеся в этом узле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_node_data ( mpack_node_t node )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_node_data`](../document.lm2#L5790):**

```lm2
document\binary\mpack\mpack_node_data(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NULL возвращается.

Примечание. string не завершаются нулем! Используйте одну из function cstr для получения string, завершающейся нулем.

pointer действителен, пока действительны данные, лежащие в основе дерева.

Если этот узел не принадлежит к str, bin или ext, возникает `mpack_error_type`, и
см.: mpack_node_copy_cstr()
см.: mpack_node_cstr_alloc()
см.: mpack_node_utf8_cstr_alloc()

</details>

**Реализация C:** [mpack-node.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2297)

Источник: [mpack-node.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1020) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778) · [mpack-node.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1035 (mpack: mpack_node_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)


<a id="method-capi_ccd7288e2051b7f7"></a>
## `mpack_node_data_alloc`

Выделяет новый фрагмент данных с помощью MPACK_MALLOC() с byte, содержащимися в этом узле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел, из которого можно выделить и скопировать данные |
| `maxsize` | `size_t` | Максимальный размер для выделения |

**Тип результата LMX:** `@char`.

```c
char * mpack_node_data_alloc ( mpack_node_t node , size_t maxsize )
```

**Результат:** Выделенные данные или NULL в случае возникновения ошибки.

**Форма вызова [`mpack_node_data_alloc`](../document.lm2#L3390):**

```lm2
document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделенные данные должны быть освобождены с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_type Если этот узел не имеет type str, bin или ext mpack_error_too_big Если размер данных превышает заданный максимальный размер mpack_error_memory Если происходит сбой выделения

</details>

**Реализация C:** [mpack-node.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1624)

Источник: [mpack-node.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1108) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373) · [mpack-node.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1125 (mpack: mpack_node_data_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)


<a id="method-capi_20f98a896add7a56"></a>
## `mpack_node_data_len`

Возвращает длину заданного узла str, bin или ext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_data_len ( mpack_node_t node )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_node_data_len`](../document.lm2#L6022):**

```lm2
document\binary\mpack\mpack_node_data_len(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это возвращает ноль, если дерево находится в состоянии ошибки.

Если этот узел не является строкой, bin или ext, возникает `mpack_error_type` и возвращается ноль.

</details>

**Реализация C:** [mpack-node.c:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2258)

Источник: [mpack-node.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-983) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-991) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:991 (mpack: mpack_node_data_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-991) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)


<a id="method-capi_6aac51c75d0f5278"></a>
## `mpack_node_double`

Возвращает значение double узла. Базовое значение может быть integer float или double; значение преобразуется в double.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `double`.

```c
double mpack_node_double ( mpack_node_t node )
```

**Нативный результат:** `double`.

**Форма вызова [`mpack_node_double`](../document.lm2#L5807):**

```lm2
document\binary\mpack\mpack_node_double(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является integer float, double or.

Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

</details>

**Реализация C:** [mpack-node.c:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2173)

Источник: [mpack-node.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-831) · [Адаптер LMX: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800) · [mpack-node.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-840) · [Адаптер LMX: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:840 (mpack: mpack_node_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-840) · [Адаптер LMX: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)


<a id="method-capi_6bb53feff265e377"></a>
## `mpack_node_double_strict`

Возвращает значение double узла. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `double`.

```c
double mpack_node_double_strict ( mpack_node_t node )
```

**Нативный результат:** `double`.

**Форма вызова [`mpack_node_double_strict`](../document.lm2#L5814):**

```lm2
document\binary\mpack\mpack_node_double_strict(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является float или double.

</details>

**Реализация C:** [mpack-node.c:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2205)

Источник: [mpack-node.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800) · [mpack-node.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:860 (mpack: mpack_node_double_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:5800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)


<a id="method-capi_16ca5f6cda78d682"></a>
## `mpack_node_enum`

Ищет в заданном array string string, соответствующую данному узлу, и возвращает ее index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел |
| `strings` | `const: @[]@char` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_enum ( mpack_node_t node , const char * strings [ ] , size_t count )
```

**Результат:** index совпавшей string или `count` в случае ошибки.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
```

**Форма вызова [`mpack_node_enum`](../document.lm2#L3140):**

```lm2
document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если узел не соответствует ни одной из заданных string, помечается mpack_error_type. Используйте mpack_node_enum_optional(), если вы хотите разрешить значения, отличные от заданных string.

Если возникает какая-либо ошибка или дерево находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

</details>

**Реализация C:** [mpack-node.c:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1927)

Источник: [mpack-node.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129) · [mpack-node.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1195 (mpack: mpack_node_enum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)


<a id="method-capi_6f94fe316114a355"></a>
## `mpack_node_enum_optional`

Ищет в заданном array string string, соответствующую данному узлу, возвращая его index или `count`, если ни одна string не соответствует.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел |
| `strings` | `const: @[]@char` | array ожидаемых string длины |
| `count` | `size_t` | Количество string |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_enum_optional ( mpack_node_t node , const char * strings [ ] , size_t count )
```

**Результат:** index совпавшей string или `count` в случае ошибки.

**Пример из документации:**

```c
typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
const char* fruits[] = {"apple", "banana", "orange"};

fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
```

**Форма вызова [`mpack_node_enum_optional`](../document.lm2#L3150):**

```lm2
document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если значение не является string или не соответствует ни одной из заданных string, возвращается `count` и ошибка не помечается.

Если возникает какая-либо ошибка или дерево находится в состоянии ошибки, возвращается `count`.

Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

</details>

**Реализация C:** [mpack-node.c:1901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1901)

Источник: [mpack-node.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1197) · [Адаптер LMX: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129) · [mpack-node.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1224) · [Адаптер LMX: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1224 (mpack: mpack_node_enum_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1224) · [Адаптер LMX: document.lm2:3129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)


<a id="method-capi_530e32f60811d25b"></a>
## `mpack_node_error`

Возвращает состояние ошибки дерева узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_node_error ( mpack_node_t node )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_node_error`](../document.lm2#L5908):**

```lm2
document\binary\mpack\mpack_node_error(input_node)
```

**Реализация в заголовке:** [mpack-node.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902)

Источник: [mpack-node.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902) · [mpack-node.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:619 (mpack: mpack_node_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902)


<a id="method-capi_16da897cde454de5"></a>
## `mpack_node_exttype`

Возвращает type расширения данного узла ext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_node_exttype ( mpack_node_t node )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_node_exttype`](../document.lm2#L5891):**

```lm2
document\binary\mpack\mpack_node_exttype(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это возвращает ноль, если дерево находится в состоянии ошибки.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-node.c:2246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2246)

Источник: [mpack-node.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-964) · [Адаптер LMX: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885) · [mpack-node.h:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-971) · [Адаптер LMX: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:971 (mpack: mpack_node_exttype)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-971) · [Адаптер LMX: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)


<a id="method-capi_164f4814c9a716d7"></a>
## `mpack_node_false`

Проверяет, имеет ли данный узел type bool со значением false, в противном случае вызывает mpack_error_type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_false ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_false`](../document.lm2#L6093):**

```lm2
document\binary\mpack\mpack_node_false(input_node)
```

**Реализация C:** [mpack-node.c:1986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1986)

Источник: [mpack-node.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-745) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-749) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:749 (mpack: mpack_node_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-749) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_287311ae38ac5d6a"></a>
## `mpack_node_flag_error`

Помещает дерево узла в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_node_flag_error ( mpack_node_t node , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_flag_error`](../document.lm2#L3239):**

```lm2
document\binary\mpack\mpack_node_flag_error(input_node input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если дерево уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

Различные function узла

</details>

**Реализация C:** [mpack-node.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1249)

Источник: [mpack-node.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1245) · [mpack-node.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-604) · [Адаптер LMX: document.lm2:3232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3232) · [mpack-node.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:3232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3232)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:614 (mpack: mpack_node_flag_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:3232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3232)


<a id="method-capi_af0b15b7790bbe91"></a>
## `mpack_node_float`

Возвращает значение float узла. Базовое значение может быть integer float или double; значение преобразуется в float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `float`.

```c
float mpack_node_float ( mpack_node_t node )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_node_float`](../document.lm2#L5825):**

```lm2
document\binary\mpack\mpack_node_float(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является integer float, double or.

Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

</details>

**Реализация C:** [mpack-node.c:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2148)

Источник: [mpack-node.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-818) · [Адаптер LMX: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818) · [mpack-node.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:827 (mpack: mpack_node_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)


<a id="method-capi_4b04ad0b331df716"></a>
## `mpack_node_float_strict`

Возвращает значение float узла. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `float`.

```c
float mpack_node_float_strict ( mpack_node_t node )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_node_float_strict`](../document.lm2#L5832):**

```lm2
document\binary\mpack\mpack_node_float_strict(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не float.

</details>

**Реализация C:** [mpack-node.c:2192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2192)

Источник: [mpack-node.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-844) · [Адаптер LMX: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818) · [mpack-node.h:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-850) · [Адаптер LMX: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:850 (mpack: mpack_node_float_strict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-850) · [Адаптер LMX: document.lm2:5818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)


<a id="method-capi_a7ed9dadfaab1940"></a>
## `mpack_node_i16`

Возвращает значение узла со знаком 16-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int16_t`.

```c
int16_t mpack_node_i16 ( mpack_node_t node )
```

**Нативный результат:** `int16_t`.

**Форма вызова [`mpack_node_i16`](../document.lm2#L5853):**

```lm2
document\binary\mpack\mpack_node_i16(input_node)
```

**Реализация C:** [mpack-node.c:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2039)

Источник: [mpack-node.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-769) · [Адаптер LMX: document.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5846) · [mpack-node.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5846)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:773 (mpack: mpack_node_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5846)


<a id="method-capi_7630c3d72d5f80c0"></a>
## `mpack_node_i32`

Возвращает значение узла со знаком 32-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mpack_node_i32 ( mpack_node_t node )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mpack_node_i32`](../document.lm2#L5864):**

```lm2
document\binary\mpack\mpack_node_i32(input_node)
```

**Реализация C:** [mpack-node.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2071)

Источник: [mpack-node.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-781) · [Адаптер LMX: document.lm2:5857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5857) · [mpack-node.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-785) · [Адаптер LMX: document.lm2:5857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5857)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:785 (mpack: mpack_node_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-785) · [Адаптер LMX: document.lm2:5857](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5857)


<a id="method-capi_12a442d19496eb1d"></a>
## `mpack_node_i64`

Возвращает значение узла со знаком 64-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_node_i64 ( mpack_node_t node )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_node_i64`](../document.lm2#L5875):**

```lm2
document\binary\mpack\mpack_node_i64(input_node)
```

**Реализация C:** [mpack-node.c:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2102)

Источник: [mpack-node.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868) · [mpack-node.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:797 (mpack: mpack_node_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)


<a id="method-capi_ae4c26f8b0f7656c"></a>
## `mpack_node_i8`

Возвращает значение узла со знаком 8-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int8_t`.

```c
int8_t mpack_node_i8 ( mpack_node_t node )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_node_i8`](../document.lm2#L5898):**

```lm2
document\binary\mpack\mpack_node_i8(input_node)
```

**Реализация C:** [mpack-node.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2007)

Источник: [mpack-node.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-757) · [Адаптер LMX: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885) · [mpack-node.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:761 (mpack: mpack_node_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:5885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)


<a id="method-capi_cd7a806da6e72490"></a>
## `mpack_node_int`

Возвращает значение int узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int`.

```c
int mpack_node_int ( mpack_node_t node )
```

**Нативный результат:** `int`.

**Форма вызова [`mpack_node_int`](../document.lm2#L5842):**

```lm2
document\binary\mpack\mpack_node_int(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает ноль в случае возникновения ошибки.

mpack_error_type Если узел не является integer type или не входит в диапазон int

</details>

**Реализация C:** [mpack-node.c:2132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2132)

Источник: [mpack-node.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5836) · [mpack-node.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5836)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:815 (mpack: mpack_node_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:5836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5836)


<a id="method-capi_80aa5a21cf072030"></a>
## `mpack_node_is_missing`

Возвращает true, если данный handle узла указывает на отсутствующий узел; ложь в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_is_missing ( mpack_node_t node )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_is_missing`](../document.lm2#L5955):**

```lm2
document\binary\mpack\mpack_node_is_missing(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Чтобы убедиться, что узел отсутствует, и в противном случае отметить ошибку, используйте mpack_node_missing().

</details>

**Реализация C:** [mpack-node.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1948)

Источник: [mpack-node.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-709) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942) · [mpack-node.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-715) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:715 (mpack: mpack_node_is_missing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-715) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)


<a id="method-capi_e215a315c702297c"></a>
## `mpack_node_is_nil`

Возвращает true, если данный узел является нулевым узлом; ложь в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_is_nil ( mpack_node_t node )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_is_nil`](../document.lm2#L5961):**

```lm2
document\binary\mpack\mpack_node_is_nil(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Чтобы гарантировать, что узел равен нулю, и в противном случае пометить ошибку, используйте mpack_node_nil().

</details>

**Реализация C:** [mpack-node.c:1940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1940)

Источник: [mpack-node.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-701) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942) · [mpack-node.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:707 (mpack: mpack_node_is_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)


<a id="method-capi_7aee2ef055431f3a"></a>
## `mpack_node_map_contains_cstr`

Возвращает true, если данная карта узлов содержит ровно одну запись с заданным строковым ключом, завершающимся нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_cstr ( mpack_node_t node , const char * cstr )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_cstr`](../document.lm2#L3124):**

```lm2
document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

</details>

**Реализация C:** [mpack-node.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1896)

Источник: [mpack-node.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1444) · [Адаптер LMX: document.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3116) · [mpack-node.h:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1454) · [Адаптер LMX: document.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3116)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1454 (mpack: mpack_node_map_contains_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1454) · [Адаптер LMX: document.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3116)


<a id="method-capi_49d24221fa5ea29c"></a>
## `mpack_node_map_contains_int`

Возвращает true, если данная карта узла содержит ровно одну запись с заданным integer ключом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `int64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_int ( mpack_node_t node , int64_t num )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_int`](../document.lm2#L3227):**

```lm2
document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

</details>

**Реализация C:** [mpack-node.c:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1884)

Источник: [mpack-node.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1408) · [Адаптер LMX: document.lm2:3219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3219) · [mpack-node.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1418) · [Адаптер LMX: document.lm2:3219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3219)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1418 (mpack: mpack_node_map_contains_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1418) · [Адаптер LMX: document.lm2:3219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3219)


<a id="method-capi_9b48f7ccf16fea57"></a>
## `mpack_node_map_contains_str`

Возвращает true, если данная карта узла содержит ровно одну запись с заданным строковым ключом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина строкового ключа в байтах, без завершающего нуля. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_str ( mpack_node_t node , const char * str , size_t length )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_str`](../document.lm2#L3191):**

```lm2
document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

</details>

**Реализация C:** [mpack-node.c:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1892)

Источник: [mpack-node.h:1432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1432) · [Адаптер LMX: document.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3181) · [mpack-node.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1442) · [Адаптер LMX: document.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3181)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1442 (mpack: mpack_node_map_contains_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1442) · [Адаптер LMX: document.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3181)


<a id="method-capi_cc8771a224cf82b3"></a>
## `mpack_node_map_contains_uint`

Возвращает true, если данная карта узла содержит ровно одну запись с данным integer ключом без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `uint64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_node_map_contains_uint ( mpack_node_t node , uint64_t num )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_node_map_contains_uint`](../document.lm2#L3434):**

```lm2
document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

</details>

**Реализация C:** [mpack-node.c:1888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1888)

Источник: [mpack-node.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1420) · [Адаптер LMX: document.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3426) · [mpack-node.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1430) · [Адаптер LMX: document.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3426)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1430 (mpack: mpack_node_map_contains_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1430) · [Адаптер LMX: document.lm2:3426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3426)


<a id="method-capi_e1688af0beb96e2f"></a>
## `mpack_node_map_count`

Возвращает количество пар ключ/значение в данном узле карты. Вызывает mpack_error_type и возвращает 0, если данный узел не является картой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_map_count ( mpack_node_t node )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_map_count`](../document.lm2#L5985):**

```lm2
document\binary\mpack\mpack_node_map_count(input_node)
```

**Реализация C:** [mpack-node.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2364)

Источник: [mpack-node.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1249) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1253) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1253 (mpack: mpack_node_map_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1253) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)


<a id="method-capi_62e5d3015c2fde2a"></a>
## `mpack_node_map_cstr`

Возвращает узел значения в данной карте для заданного строкового ключа, завершающегося нулем.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr ( mpack_node_t node , const char * cstr )
```

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_cstr`](../document.lm2#L3102):**

```lm2
document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен существовать на карте. Используйте mpack_node_map_cstr_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

</details>

**Реализация C:** [mpack-node.c:1874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1874)

Источник: [mpack-node.h:1374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1374) · [Адаптер LMX: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093) · [mpack-node.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1389) · [Адаптер LMX: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1389 (mpack: mpack_node_map_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1389) · [Адаптер LMX: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

<a id="scenario-data_mpack_record"></a>
**Записать и прочитать запись MessagePack**

Запишем имя и число попыток как бинарную таблицу MessagePack. После завершения записи построим дерево чтения и найдём значения по тем же строковым ключам.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/mpack.lm2"

MpackRecord:
    return: int
    run:
        []char: nameKey := "name\0"
        []char: personName := "Ada\0"
        []char: retriesKey := "retries\0"
        document\binary\mpack\mpack_writer_t: writer
        document\binary\mpack\mpack_tree_t: tree
        @char: data := 0
        size_t: bytes := 0
        document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
        document\binary\mpack_start_map(@writer, 2)
        document\binary\mpack_write_cstr(@writer, @nameKey[0])
        document\binary\mpack_write_cstr(@writer, @personName[0])
        document\binary\mpack_write_cstr(@writer, @retriesKey[0])
        document\binary\mpack_write_u32(@writer, 4)
        document\binary\mpack_finish_map(@writer)
        Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
        Standard\assert(data != 0 && bytes > 0)
        document\binary\mpack_tree_init_data(@tree, data, bytes)
        document\binary\mpack_tree_parse(@tree)
        Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
        document\binary\mpack\mpack_node_t: root := document\binary\mpack_tree_root(@tree)
        document\binary\mpack\mpack_node_t: name := document\binary\mpack_node_map_cstr(root, @nameKey[0])
        Standard\assert(document\binary\mpack_node_strlen(name) = 3)
        Standard\assert(Standard\memcmp(document\binary\mpack_node_str(name), "Ada", 3) = 0)
        Standard\assert(document\binary\mpack_node_u32(document\binary\mpack_node_map_cstr(root, @retriesKey[0])) = 4)
        Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
        Standard\free(data)
        Standard\puts("record: Ada, retries: 4")
        return: 0
```

Из восстановленной записи получаем имя Ada и число попыток 4. Сначала удаляем дерево, использующее исходный бинарный буфер, затем освобождаем сам буфер.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_5dbf72629ba11efd"></a>
## `mpack_node_map_cstr_optional`

Возвращает узел значения в данной карте для заданного строкового ключа, завершающегося нулем, или отсутствующий узел, если карта не содержит заданный ключ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_cstr_optional ( mpack_node_t node , const char * cstr )
```

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_cstr_optional`](../document.lm2#L3112):**

```lm2
document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

см.: mpack_node_is_missing()

</details>

**Реализация C:** [mpack-node.c:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1879)

Источник: [mpack-node.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1391) · [Адаптер LMX: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093) · [mpack-node.h:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1406) · [Адаптер LMX: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1406 (mpack: mpack_node_map_cstr_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1406) · [Адаптер LMX: document.lm2:3093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)


<a id="method-capi_267a029e11ae0277"></a>
## `mpack_node_map_int`

Возвращает узел значения в данной карте для данного integer ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `int64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int ( mpack_node_t node , int64_t num )
```

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_int`](../document.lm2#L3205):**

```lm2
document\binary\mpack\mpack_node_map_int(input_node input_num)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен существовать на карте. Используйте mpack_node_map_int_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

</details>

**Реализация C:** [mpack-node.c:1850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1850)

Источник: [mpack-node.h:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1275) · [Адаптер LMX: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196) · [mpack-node.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1289) · [Адаптер LMX: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1289 (mpack: mpack_node_map_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1289) · [Адаптер LMX: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)


<a id="method-capi_14c75f56627f68b5"></a>
## `mpack_node_map_int_optional`

Возвращает узел значения в данной карте для данного integer ключа или отсутствующий узел, если карта не содержит заданный ключ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `int64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_int_optional ( mpack_node_t node , int64_t num )
```

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_int_optional`](../document.lm2#L3215):**

```lm2
document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

см.: mpack_node_is_missing()

</details>

**Реализация C:** [mpack-node.c:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1854)

Источник: [mpack-node.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1291) · [Адаптер LMX: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196) · [mpack-node.h:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1306) · [Адаптер LMX: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1306 (mpack: mpack_node_map_int_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1306) · [Адаптер LMX: document.lm2:3196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)


<a id="method-capi_50280feed42a49a1"></a>
## `mpack_node_map_key_at`

Возвращает ключевой узел на данной карте по заданному index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `index` | `size_t` | Индекс пары ключ–значение в карте, начиная с нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_key_at ( mpack_node_t node , size_t index )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node_map_key_at`](../document.lm2#L3362):**

```lm2
document\binary\mpack\mpack_node_map_key_at(input_node input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае ошибки возвращается нулевой узел.

mpack_error_type, если узел не является картой. mpack_error_data, если данный index выходит за пределы.

</details>

**Реализация C:** [mpack-node.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2394)

Источник: [mpack-node.h:1255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1255) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345) · [mpack-node.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1263 (mpack: mpack_node_map_key_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)


<a id="method-capi_be5967df3d5709d6"></a>
## `mpack_node_map_str`

Возвращает узел значения в данной карте для данного строкового ключа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина строкового ключа в байтах, без завершающего нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str ( mpack_node_t node , const char * str , size_t length )
```

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_str`](../document.lm2#L3166):**

```lm2
document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен существовать на карте. Используйте mpack_node_map_str_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

</details>

**Реализация C:** [mpack-node.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1866)

Источник: [mpack-node.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1341) · [Адаптер LMX: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155) · [mpack-node.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1355) · [Адаптер LMX: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1355 (mpack: mpack_node_map_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1355) · [Адаптер LMX: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)


<a id="method-capi_3bc6b4d00a11c600"></a>
## `mpack_node_map_str_optional`

Возвращает узел значения в данной карте для данного строкового ключа или отсутствующий узел, если карта не содержит заданный ключ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `size_t` | Длина строкового ключа в байтах, без завершающего нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_str_optional ( mpack_node_t node , const char * str , size_t length )
```

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_str_optional`](../document.lm2#L3177):**

```lm2
document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

см.: mpack_node_is_missing()

</details>

**Реализация C:** [mpack-node.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1870)

Источник: [mpack-node.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1357) · [Адаптер LMX: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155) · [mpack-node.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1372 (mpack: mpack_node_map_str_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:3155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)


<a id="method-capi_29dfc06e65708c01"></a>
## `mpack_node_map_uint`

Возвращает узел значения в данной карте для данного integer ключа без знака.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `uint64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint ( mpack_node_t node , uint64_t num )
```

**Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_uint`](../document.lm2#L3412):**

```lm2
document\binary\mpack\mpack_node_map_uint(input_node input_num)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен существовать на карте. Используйте mpack_node_map_uint_optional() для проверки дополнительных ключей.

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

</details>

**Реализация C:** [mpack-node.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1858)

Источник: [mpack-node.h:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1308) · [Адаптер LMX: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403) · [mpack-node.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1322) · [Адаптер LMX: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1322 (mpack: mpack_node_map_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1322) · [Адаптер LMX: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)


<a id="method-capi_52ed19c92f1e2d73"></a>
## `mpack_node_map_uint_optional`

Возвращает узел значения в данной карте для данного integer ключа без знака или отсутствующий узел, если карта не содержит заданный ключ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `num` | `uint64_t` | Целочисленный ключ для поиска в карте. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_uint_optional ( mpack_node_t node , uint64_t num )
```

**Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

**Форма вызова [`mpack_node_map_uint_optional`](../document.lm2#L3422):**

```lm2
document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

см.: mpack_node_is_missing()

</details>

**Реализация C:** [mpack-node.c:1862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1862)

Источник: [mpack-node.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1324) · [Адаптер LMX: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403) · [mpack-node.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1339 (mpack: mpack_node_map_uint_optional)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:3403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)


<a id="method-capi_7e696fc0231a534e"></a>
## `mpack_node_map_value_at`

Возвращает узел значения на данной карте по заданному index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `index` | `size_t` | Индекс пары ключ–значение в карте, начиная с нуля. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_node_map_value_at ( mpack_node_t node , size_t index )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_node_map_value_at`](../document.lm2#L3369):**

```lm2
document\binary\mpack\mpack_node_map_value_at(input_node input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае ошибки возвращается нулевой узел.

mpack_error_type, если узел не является картой. mpack_error_data, если данный index выходит за пределы.

</details>

**Реализация C:** [mpack-node.c:2398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2398)

Источник: [mpack-node.h:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1265) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345) · [mpack-node.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1273) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1273 (mpack: mpack_node_map_value_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1273) · [Адаптер LMX: document.lm2:3345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)


<a id="method-capi_2ac2e5d68a7d174d"></a>
## `mpack_node_missing`

Проверяет, что данный узел указывает на отсутствующий узел, в противном случае вызывает @ref mpack_error_type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_missing ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_missing`](../document.lm2#L6099):**

```lm2
document\binary\mpack\mpack_node_missing(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используйте mpack_node_is_missing(), чтобы узнать, отсутствует ли узел.

</details>

**Реализация C:** [mpack-node.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1963)

Источник: [mpack-node.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-725) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:731 (mpack: mpack_node_missing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_33554f47e6c5a28f"></a>
## `mpack_node_nil`

Проверяет, что данный узел имеет нулевой type, в противном случае вызывает `mpack_error_type`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_nil ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_nil`](../document.lm2#L6105):**

```lm2
document\binary\mpack\mpack_node_nil(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используйте mpack_node_is_nil(), чтобы узнать, равен ли узел нулю.

</details>

**Реализация C:** [mpack-node.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1956)

Источник: [mpack-node.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:723 (mpack: mpack_node_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_e76dfc26f5fe8800"></a>
## `mpack_node_print`

Устарело.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
MPACK_INLINE void mpack_node_print ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print`](../document.lm2#L6111):**

```lm2
document\binary\mpack\mpack_node_print(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_node_print_to_stdout().

</details>

**Реализация в заголовке:** [mpack-node.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

Источник: [mpack-node.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-675) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:680 (mpack: mpack_node_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_2851b6ad43af7e3c"></a>
## `mpack_node_print_to_buffer`

Преобразует узел в псевдо-string JSON для целей отладки, помещая результат в заданный buffer с нулевым знаком завершения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void mpack_node_print_to_buffer ( mpack_node_t node , char * buffer , size_t buffer_size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_buffer`](../document.lm2#L3281):**

```lm2
document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если в buffer недостаточно места, результат будет усечен (но гарантированно будет иметь нулевое завершение).

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация C:** [mpack-node.c:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1370)

Источник: [mpack-node.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-632) · [Адаптер LMX: document.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3271) · [mpack-node.h:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3271)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:642 (mpack: mpack_node_print_to_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3271)


<a id="method-capi_3ba239ecef69a9a5"></a>
## `mpack_node_print_to_callback`

Преобразует узел в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `callback` | `mpack_print_callback_t` | Получает последовательные фрагменты сформированного диагностического текста. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику печати без изменений. † |

```c
void mpack_node_print_to_callback ( mpack_node_t node , mpack_print_callback_t callback , void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_callback`](../document.lm2#L3254):**

```lm2
document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Никакой нуль-терминатор или конечная новая строка не будут записаны.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация C:** [mpack-node.c:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1389)

Источник: [mpack-node.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-644) · [Адаптер LMX: document.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3244) · [mpack-node.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3244)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:653 (mpack: mpack_node_print_to_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3244)


<a id="method-capi_2acf1e6dcb89e3d6"></a>
## `mpack_node_print_to_file`

Преобразует узел в псевдо-JSON для целей отладки и печатает его в заданный файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
void mpack_node_print_to_file ( mpack_node_t node , FILE * file )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_file`](../document.lm2#L3266):**

```lm2
document\binary\mpack\mpack_node_print_to_file(input_node input_file)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация C:** [mpack-node.c:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1401)

Источник: [mpack-node.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3259) · [mpack-node.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3259)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:662 (mpack: mpack_node_print_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3259)


<a id="method-capi_70c1eb797761d023"></a>
## `mpack_node_print_to_stdout`

Преобразует узел в псевдо-JSON для целей отладки и аккуратно выводит его на стандартный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
MPACK_INLINE void mpack_node_print_to_stdout ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_print_to_stdout`](../document.lm2#L6117):**

```lm2
document\binary\mpack\mpack_node_print_to_stdout(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация в заголовке:** [mpack-node.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

Источник: [mpack-node.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-664) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:671 (mpack: mpack_node_print_to_stdout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_a819f082658d0cf9"></a>
## `mpack_node_raw_double`

Возвращает значение double узла в виде необработанного uint64_t. Базовое значение должно быть double, а не float или integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_node_raw_double ( mpack_node_t node )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_node_raw_double`](../document.lm2#L6054):**

```lm2
document\binary\mpack\mpack_node_raw_double(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является float или double.

</details>

**Реализация C:** [mpack-node.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2233)

Источник: [mpack-node.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-874) · [Адаптер LMX: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047) · [mpack-node.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:880 (mpack: mpack_node_raw_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)


<a id="method-capi_20cdfb6b3cc0bdbd"></a>
## `mpack_node_raw_float`

Возвращает значение float узла в виде необработанного uint32_t. Базовое значение должно быть float, а не double или integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_raw_float ( mpack_node_t node )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_node_raw_float`](../document.lm2#L6029):**

```lm2
document\binary\mpack\mpack_node_raw_float(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не float.

</details>

**Реализация C:** [mpack-node.c:2220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2220)

Источник: [mpack-node.h:864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-864) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-870) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:870 (mpack: mpack_node_raw_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-870) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)


<a id="method-capi_2a24971eefa6d957"></a>
## `mpack_node_str`

Возвращает pointer на данные, содержащиеся в этом узле, гарантируя, что узел является string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_node_str ( mpack_node_t node )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_node_str`](../document.lm2#L5796):**

```lm2
document\binary\mpack\mpack_node_str(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: string не завершаются нулем! Используйте одну из function cstr для получения string, завершающейся нулем.

pointer действителен, пока действительны данные, лежащие в основе дерева.

Если этот узел не является string, возникает `mpack_error_type` и возвращается `NULL`.

см.: mpack_node_copy_cstr()
см.: mpack_node_cstr_alloc()
см.: mpack_node_utf8_cstr_alloc()

</details>

**Реализация C:** [mpack-node.c:2285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2285)

Источник: [mpack-node.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1003) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778) · [mpack-node.h:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1018) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1018 (mpack: mpack_node_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1018) · [Адаптер LMX: document.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)


<a id="method-capi_f0d4c2e1e347c765"></a>
## `mpack_node_strlen`

Возвращает длину в byte данного узла string. Это не включает нулевой терминатор.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_node_strlen ( mpack_node_t node )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_node_strlen`](../document.lm2#L5991):**

```lm2
document\binary\mpack\mpack_node_strlen(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это возвращает ноль, если дерево находится в состоянии ошибки.

Если этот узел не является строкой, возникает `mpack_error_type` и возвращается ноль.

</details>

**Реализация C:** [mpack-node.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2274)

Источник: [mpack-node.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-993) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1001 (mpack: mpack_node_strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:5965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)


<a id="method-capi_7656a7bc88de37c1"></a>
## `mpack_node_tag`

Возвращает тег, описывающий данный узел, или нулевой тег, если дерево находится в состоянии ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
mpack_tag_t mpack_node_tag ( mpack_node_t node )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_node_tag`](../document.lm2#L5918):**

```lm2
document\binary\mpack\mpack_node_tag(input_node)
```

**Реализация C:** [mpack-node.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1253)

Источник: [mpack-node.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:5912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5912) · [mpack-node.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:5912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5912)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:627 (mpack: mpack_node_tag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:5912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5912)


<a id="method-capi_f6d20468db03edfc"></a>
## `mpack_node_timestamp`

Возвращает метку времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_node_timestamp ( mpack_node_t node )
```

**Нативный результат:** `mpack_timestamp_t`.

**Форма вызова [`mpack_node_timestamp`](../document.lm2#L5928):**

```lm2
document\binary\mpack\mpack_node_timestamp(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является меткой времени.

function значений узла

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-node.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1429)

Источник: [mpack-node.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1424) · [mpack-node.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:5922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5922) · [mpack-node.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:5922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5922)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:892 (mpack: mpack_node_timestamp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:5922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5922)


<a id="method-capi_0a65e8900c78fc0e"></a>
## `mpack_node_timestamp_nanoseconds`

Возвращает дополнительные наносекунды метки времени.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_timestamp_nanoseconds ( mpack_node_t node )
```

**Результат:** Отсчет наносекунд между 0 и 999,999,999  включительно.

**Форма вызова [`mpack_node_timestamp_nanoseconds`](../document.lm2#L6036):**

```lm2
document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является меткой времени.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-node.c:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1477)

Источник: [mpack-node.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-903) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-911) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:911 (mpack: mpack_node_timestamp_nanoseconds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-911) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)


<a id="method-capi_6aa02392b4941388"></a>
## `mpack_node_timestamp_seconds`

Возвращает (со знаком) секунды с момента 1970-01-01T00:00:00Z.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mpack_node_timestamp_seconds ( mpack_node_t node )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_node_timestamp_seconds`](../document.lm2#L5881):**

```lm2
document\binary\mpack\mpack_node_timestamp_seconds(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_type, если базовое значение не является меткой времени.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-node.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1473)

Источник: [mpack-node.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-894) · [Адаптер LMX: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868) · [mpack-node.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-901) · [Адаптер LMX: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:901 (mpack: mpack_node_timestamp_seconds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-901) · [Адаптер LMX: document.lm2:5868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)


<a id="method-capi_1fb98c999c4a5648"></a>
## `mpack_node_true`

Проверяет, имеет ли данный узел type bool со значением true, в противном случае вызывает mpack_error_type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

```c
void mpack_node_true ( mpack_node_t node )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_node_true`](../document.lm2#L6123):**

```lm2
document\binary\mpack\mpack_node_true(input_node)
```

**Реализация C:** [mpack-node.c:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1981)

Источник: [mpack-node.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-739) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-743) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:743 (mpack: mpack_node_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-743) · [Адаптер LMX: document.lm2:6076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)


<a id="method-capi_7de0e2ff9825e9f5"></a>
## `mpack_node_type`

Возвращает type узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `mpack_type_t`.

```c
mpack_type_t mpack_node_type ( mpack_node_t node )
```

**Нативный результат:** `mpack_type_t`.

**Форма вызова [`mpack_node_type`](../document.lm2#L5938):**

```lm2
document\binary\mpack\mpack_node_type(input_node)
```

**Реализация C:** [mpack-node.c:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1934)

Источник: [mpack-node.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-696) · [Адаптер LMX: document.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5932) · [mpack-node.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-699) · [Адаптер LMX: document.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5932)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:699 (mpack: mpack_node_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-699) · [Адаптер LMX: document.lm2:5932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5932)


<a id="method-capi_73c41ffaea13c991"></a>
## `mpack_node_u16`

Возвращает unsigned значение 16-bit узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t mpack_node_u16 ( mpack_node_t node )
```

**Нативный результат:** `uint16_t`.

**Форма вызова [`mpack_node_u16`](../document.lm2#L6012):**

```lm2
document\binary\mpack\mpack_node_u16(input_node)
```

**Реализация C:** [mpack-node.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2023)

Источник: [mpack-node.h:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-763) · [Адаптер LMX: document.lm2:6005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6005) · [mpack-node.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6005)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:767 (mpack: mpack_node_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6005)


<a id="method-capi_73cc9837de91176b"></a>
## `mpack_node_u32`

Возвращает unsigned значение 32-bit узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mpack_node_u32 ( mpack_node_t node )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_node_u32`](../document.lm2#L6043):**

```lm2
document\binary\mpack\mpack_node_u32(input_node)
```

**Реализация C:** [mpack-node.c:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2055)

Источник: [mpack-node.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-775) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:779 (mpack: mpack_node_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:6016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)


<a id="method-capi_fa11fb96ebcf9c2c"></a>
## `mpack_node_u64`

Возвращает 64-битное unsigned значение узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mpack_node_u64 ( mpack_node_t node )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_node_u64`](../document.lm2#L6061):**

```lm2
document\binary\mpack\mpack_node_u64(input_node)
```

**Реализация C:** [mpack-node.c:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2087)

Источник: [mpack-node.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047) · [mpack-node.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-791) · [Адаптер LMX: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:791 (mpack: mpack_node_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-791) · [Адаптер LMX: document.lm2:6047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)


<a id="method-capi_5e5a3dff5f1d9352"></a>
## `mpack_node_u8`

Возвращает 8-битное unsigned значение узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint8_t`.

```c
uint8_t mpack_node_u8 ( mpack_node_t node )
```

**Нативный результат:** `uint8_t`.

**Форма вызова [`mpack_node_u8`](../document.lm2#L6072):**

```lm2
document\binary\mpack\mpack_node_u8(input_node)
```

**Реализация C:** [mpack-node.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1991)

Источник: [mpack-node.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-751) · [Адаптер LMX: document.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6065) · [mpack-node.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-755) · [Адаптер LMX: document.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6065)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:755 (mpack: mpack_node_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-755) · [Адаптер LMX: document.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6065)


<a id="method-capi_9b568e7f7aa5d815"></a>
## `mpack_node_uint`

Возвращает unsigned значение int узла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел дерева разобранных значений MessagePack. † |

**Тип результата LMX:** `uint`.

```c
unsigned int mpack_node_uint ( mpack_node_t node )
```

**Нативный результат:** `unsigned int`.

**Форма вызова [`mpack_node_uint`](../document.lm2#L6001):**

```lm2
document\binary\mpack\mpack_node_uint(input_node)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает ноль в случае возникновения ошибки.

mpack_error_type Если узел не является integer type или не помещается в диапазон unsigned значений int

</details>

**Реализация C:** [mpack-node.c:2117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2117)

Источник: [mpack-node.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:5995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5995) · [mpack-node.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:5995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5995)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:806 (mpack: mpack_node_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:5995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5995)


<a id="method-capi_b23aef466c03bc40"></a>
## `mpack_node_utf8_cstr_alloc`

Выделяет новую string с нулевым завершением с помощью MPACK_MALLOC() со string UTF-8 , содержащейся в этом узле.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `mpack_node_t` | Узел, из которого можно выделить и скопировать строковые данные. |
| `maxsize` | `size_t` | Максимальный размер для выделения, включая нулевой терминатор. |

**Тип результата LMX:** `@char`.

```c
char * mpack_node_utf8_cstr_alloc ( mpack_node_t node , size_t maxsize )
```

**Результат:** Выделенная string или NULL в случае возникновения ошибки.

**Форма вызова [`mpack_node_utf8_cstr_alloc`](../document.lm2#L3398):**

```lm2
document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_type Если этот узел не является string, он недействителен UTF-8,
или содержит byte NUL mpack_error_too_big Если размер string плюс нулевой знак-терминатор превышает заданный максимальный размер mpack_error_memory Если произошел сбой выделения

</details>

**Реализация C:** [mpack-node.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1691)

Источник: [mpack-node.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373) · [mpack-node.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1164 (mpack: mpack_node_utf8_cstr_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:3373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)


<a id="method-capi_863d677abecce32f"></a>
## `mpack_peek_tag`

Анализирует следующий заголовок object MessagePack (тег MPack), не перемещая средство чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
mpack_tag_t mpack_peek_tag ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_peek_tag`](../document.lm2#L6553):**

```lm2
document\binary\mpack\mpack_peek_tag(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае возникновения ошибки считыватель переходит в состояние ошибки и возвращается нулевой тег. Если считыватель уже находится в состоянии ошибки, возвращается нулевой тег.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

см.: mpack_read_tag()
см.: mpack_discard()

</details>

**Реализация C:** [mpack-reader.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-976)

Источник: [mpack-reader.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6547) · [mpack-reader.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-482) · [Адаптер LMX: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_5adc8578eaba33c6"></a>
## `mpack_print`

Устарело.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @char` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `len` | `size_t` | Длина входных данных MessagePack в байтах. † |

```c
MPACK_INLINE void mpack_print ( const char * data , size_t len )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print`](../document.lm2#L2966):**

```lm2
document\binary\mpack\mpack_print(input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_print_data_to_stdout().

</details>

**Реализация в заголовке:** [mpack-reader.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-879) · [Адаптер LMX: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2959)

Источник: [mpack-reader.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-874) · [Адаптер LMX: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2959) · [mpack-reader.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-879) · [Адаптер LMX: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2959)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_09c5fbd06acc061d"></a>
## `mpack_print_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `print` | `@mpack_print_t` | Состояние диагностической печати: текстовый буфер, обработчик и его контекст. † |
| `data` | `const: @char` | Байты диагностического текста для добавления или записи в файл. † |
| `count` | `size_t` | Число байтов диагностического текста. † |

```c
void mpack_print_append ( mpack_print_t * print , const char * data , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_append`](../document.lm2#L3670):**

```lm2
document\binary\mpack\mpack_print_append(input_print input_data input_count)
```

**Реализация C:** [mpack-common.c:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-708)

Источник: [mpack-common.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-728) · [Адаптер LMX: document.lm2:3662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3662)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:728 (mpack: mpack_print_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-728) · [Адаптер LMX: document.lm2:3662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3662)


<a id="method-capi_efe7902cc6c20e57"></a>
## `mpack_print_append_cstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `print` | `@mpack_print_t` | Состояние диагностической печати: текстовый буфер, обработчик и его контекст. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
MPACK_INLINE void mpack_print_append_cstr ( mpack_print_t * print , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_append_cstr`](../document.lm2#L3657):**

```lm2
document\binary\mpack\mpack_print_append_cstr(input_print input_cstr)
```

**Реализация в заголовке:** [mpack-common.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730) · [Адаптер LMX: document.lm2:3651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3651)

Источник: [mpack-common.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730) · [Адаптер LMX: document.lm2:3651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3651)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:730 (mpack: mpack_print_append_cstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-730) · [Адаптер LMX: document.lm2:3651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3651)


<a id="method-capi_0dfc6ec159c6765e"></a>
## `mpack_print_data_to_buffer`

Преобразует большой двоичный объект MessagePack в string псевдо-JSON для целей отладки, помещая результат в заданный buffer с нулевым завершающим элементом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @char` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `data_size` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void mpack_print_data_to_buffer ( const char * data , size_t data_size , char * buffer , size_t buffer_size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_buffer`](../document.lm2#L3047):**

```lm2
document\binary\mpack\mpack_print_data_to_buffer(input_data input_data_size input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если в buffer недостаточно места, результат будет усечен (но гарантированно будет иметь нулевое завершение).

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация C:** [mpack-reader.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1221)

Источник: [mpack-reader.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-830) · [Адаптер LMX: document.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3035) · [mpack-reader.h:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-840) · [Адаптер LMX: document.lm2:3035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3035)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4ff647658d9177c"></a>
## `mpack_print_data_to_callback`

Преобразует узел в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @char` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `size` | `size_t` | Длина входных данных MessagePack в байтах. † |
| `callback` | `mpack_print_callback_t` | Получает последовательные фрагменты сформированного диагностического текста. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику печати без изменений. † |

```c
void mpack_print_data_to_callback ( const char * data , size_t size , mpack_print_callback_t callback , void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_callback`](../document.lm2#L3016):**

```lm2
document\binary\mpack\mpack_print_data_to_callback(input_data input_size input_callback input_context)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Никакой нуль-терминатор или конечная новая строка не будут записаны.

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация C:** [mpack-reader.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1240)

Источник: [mpack-reader.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-842) · [Адаптер LMX: document.lm2:3004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3004) · [mpack-reader.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:3004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3004)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ec8e994b6b825516"></a>
## `mpack_print_data_to_file`

Преобразует большой объект MessagePack в псевдо-JSON для целей отладки и аккуратно печатает его в заданный файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @char` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `len` | `size_t` | Длина входных данных MessagePack в байтах. † |
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
void mpack_print_data_to_file ( const char * data , size_t len , FILE * file )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_file`](../document.lm2#L3030):**

```lm2
document\binary\mpack\mpack_print_data_to_file(input_data input_len input_file)
```

**Реализация C:** [mpack-reader.c:1252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1252)

Источник: [mpack-reader.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-853) · [Адаптер LMX: document.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3021) · [mpack-reader.h:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-857) · [Адаптер LMX: document.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3021)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1f760cb728faa6ab"></a>
## `mpack_print_data_to_stdout`

Преобразует большой объект MessagePack в псевдо-JSON для целей отладки и аккуратно выводит его на стандартный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @char` | Данные MessagePack для разбора и вывода в диагностическом текстовом виде. † |
| `len` | `size_t` | Длина входных данных MessagePack в байтах. † |

```c
MPACK_INLINE void mpack_print_data_to_stdout ( const char * data , size_t len )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_data_to_stdout`](../document.lm2#L2973):**

```lm2
document\binary\mpack\mpack_print_data_to_stdout(input_data input_len)
```

**Реализация в заголовке:** [mpack-reader.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-863) · [Адаптер LMX: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2959)

Источник: [mpack-reader.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-859) · [Адаптер LMX: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2959) · [mpack-reader.h:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-863) · [Адаптер LMX: document.lm2:2959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2959)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb9c78e4683bccee"></a>
## `mpack_print_file_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `context` | `@` | Поток FILE, в который записывается диагностический текст. † |
| `data` | `const: @char` | Байты диагностического текста для добавления или записи в файл. † |
| `count` | `size_t` | Число байтов диагностического текста. † |

```c
void mpack_print_file_callback ( void * context , const char * data , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_file_callback`](../document.lm2#L3494):**

```lm2
document\binary\mpack\mpack_print_file_callback(input_context input_data input_count)
```

**Реализация C:** [mpack-common.c:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-745)

Источник: [mpack-common.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:3486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3486)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:736 (mpack: mpack_print_file_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-736) · [Адаптер LMX: document.lm2:3486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3486)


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

**Форма вызова [`mpack_print_flush`](../document.lm2#L6423):**

```lm2
document\binary\mpack\mpack_print_flush(input_print)
```

**Реализация C:** [mpack-common.c:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-738)

Источник: [mpack-common.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-734) · [Адаптер LMX: document.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6419)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:734 (mpack: mpack_print_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-734) · [Адаптер LMX: document.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6419)


<a id="method-capi_de464fa28dbcde42"></a>
## `mpack_print_stdfile_to_callback`

Преобразует MessagePack, содержащийся в заданном `FILE*`, в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@FILE` | Файловый поток C, используемый операцией. † |
| `callback` | `mpack_print_callback_t` | Получает последовательные фрагменты сформированного диагностического текста. † |
| `context` | `@` | Контекст приложения, передаваемый обработчику печати без изменений. † |

```c
void mpack_print_stdfile_to_callback ( FILE * file , mpack_print_callback_t callback , void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_print_stdfile_to_callback`](../document.lm2#L3481):**

```lm2
document\binary\mpack\mpack_print_stdfile_to_callback(input_file input_callback input_context)
```

**Реализация C:** [mpack-reader.c:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1269)

Источник: [mpack-reader.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-867) · [Адаптер LMX: document.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3471) · [mpack-reader.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-872) · [Адаптер LMX: document.lm2:3471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3471)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_675fd5820161b808"></a>
## `mpack_read_bytes`

Считывает byte из string, двоичного object или object расширения, копируя их в заданный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack |
| `p` | `@char` | buffer, в который копируются byte |
| `count` | `size_t` | Количество byte для чтения |

```c
void mpack_read_bytes ( mpack_reader_t * reader , char * p , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_bytes`](../document.lm2#L4206):**

```lm2
document\binary\mpack\mpack_read_bytes(input_reader input_p input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Str, bin или ext должны быть открыты вызовом mpack_read_tag(), который дал один из этих type, или вызовом ожидаемой function, такой как mpack_expect_str() или mpack_expect_bin().

В случае возникновения ошибки содержимое buffer не определено.

Это можно вызывать несколько раз для одной строки, ячейки или расширения для чтения данных по частям. Общий объем прочитанных данных должен соответствовать размеру object.

</details>

**Реализация C:** [mpack-reader.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-441)

Источник: [mpack-reader.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4197) · [mpack-reader.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a1ec6f051041eb91"></a>
## `mpack_read_bytes_alloc`

Считывает byte из string, двоичного object большого двоичного object или object расширения, выделяя для них память и возвращая выделенный pointer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `@char`.

```c
MPACK_INLINE char * mpack_read_bytes_alloc ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `char *`.

**Форма вызова [`mpack_read_bytes_alloc`](../document.lm2#L4468):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc(input_reader input_count)
```

<a id="worked-capi_a1ec6f051041eb91"></a>
**Пример на LMX · `mpack_read_bytes_alloc`**

Сохраним адрес, возвращённый `mpack_read_bytes_alloc`, и проверим его перед обращением к данным.

```lm2
@char: address := document\binary\mpack\mpack_read_bytes_alloc(reader count)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

Возвращает NULL, если возникает какая-либо ошибка или счетчик равен нулю.

</details>

**Реализация в заголовке:** [mpack-reader.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-621) · [Адаптер LMX: document.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4459)

Источник: [mpack-reader.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4459) · [mpack-reader.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-621) · [Адаптер LMX: document.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4459)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a4699eac5684a223"></a>
## `mpack_read_bytes_alloc_impl`

При этом можно дополнительно добавить нулевой терминатор, но при этом не проверяется, содержат ли данные null terminator. Это необходимо сделать отдельно в function чтения cstring (возможно, как часть проверки UTF-8 ).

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

**Нативный результат:** `char *`.

**Форма вызова [`mpack_read_bytes_alloc_impl`](../document.lm2#L4533):**

```lm2
document\binary\mpack\mpack_read_bytes_alloc_impl(input_reader input_count input_null_terminated)
```

**Реализация C:** [mpack-reader.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-508)

Источник: [mpack-reader.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:4522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4522) · [mpack-reader.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-609) · [Адаптер LMX: document.lm2:4522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4522)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b39737ed81988f2d"></a>
## `mpack_read_bytes_inplace`

Считывает byte из string, двоичного object или object расширения прямо в buffer. Это можно использовать, чтобы избежать копирования данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_read_bytes_inplace`](../document.lm2#L4404):**

```lm2
document\binary\mpack\mpack_read_bytes_inplace(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Str, bin или ext должны быть открыты вызовом mpack_read_tag(), который дал один из этих type, или вызовом ожидаемой function, такой как mpack_expect_str() или mpack_expect_bin().

Если byte взяты из string, string не завершается нулем! Используйте mpack_read_cstr(), чтобы скопировать string в buffer и добавить нулевой терминатор.

Возвращенный pointer становится недействительным при следующем чтении или при уничтожении buffer.

При необходимости средство чтения будет перемещать данные в buffer, чтобы гарантировать, что pointer всегда может быть возвращен, поэтому его следует использовать только в том случае, если счетчик очень мал по сравнению с размером buffer. Если вам нужно проверить, является ли небольшой размер разумным (например, вы хотите по-разному обрабатывать малые и большие размеры), вы можете вызвать mpack_should_read_bytes_inplace().

Это можно вызывать несколько раз для одной string, ячейки или расширения для чтения данных по частям. Общий объем прочитанных данных должен соответствовать размеру object.

NULL возвращается, если считыватель находится в состоянии ошибки.

mpack_error_too_big, если запрошенный размер больше размера buffer

см.: mpack_should_read_bytes_inplace()

</details>

**Реализация C:** [mpack-reader.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-564)

Источник: [mpack-reader.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-626) · [Адаптер LMX: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4395) · [mpack-reader.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-656) · [Адаптер LMX: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4395)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9615a53f959fe922"></a>
## `mpack_read_cstr`

Считывает byte из string, проверяет, что string не содержит byte NUL, копирует byte в заданный buffer и добавляет нулевой терминатор.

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

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_cstr`](../document.lm2#L4241):**

```lm2
document\binary\mpack\mpack_read_cstr(input_reader input_buf input_buffer_size input_byte_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

Указанное количество byte должно соответствовать размеру string, возвращаемой тегом или function ожидания. string будет скопирована только в том случае, если buffer достаточно велик для ее хранения.

Если произойдет ошибка, buffer будет содержать пустую string.

mpack_error_too_big, если string плюс нулевой знак-терминатор превышает заданный размер buffer. mpack_error_type, если string содержит null terminator.

Примечание. Если вы знаете, что object будет string до его чтения, настоятельно рекомендуется вместо этого использовать mpack_expect_cstr().
В качестве альтернативы вы можете использовать mpack_peek_tag() и вызвать mpack_expect_cstr(), если это string.

см.: mpack_peek_tag()
см.: mpack_expect_cstr()
см.: mpack_expect_utf8_cstr()

</details>

**Реализация C:** [mpack-reader.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-476)

Источник: [mpack-reader.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-544) · [Адаптер LMX: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4228) · [mpack-reader.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4228)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f6cc7b7f97944949"></a>
## `mpack_read_native`

Считывает счетчик byte в p, откладывая выполнение mpack_read_native_straddle(), если требуется больше byte, чем доступно в buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `p` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

```c
MPACK_INLINE void mpack_read_native ( mpack_reader_t * reader , char * p , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_native`](../document.lm2#L4215):**

```lm2
document\binary\mpack\mpack_read_native(input_reader input_p input_count)
```

**Реализация в заголовке:** [mpack-reader.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-918) · [Адаптер LMX: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4197)

Источник: [mpack-reader.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-916) · [Адаптер LMX: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4197) · [mpack-reader.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-918) · [Адаптер LMX: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41edf4a40ada7cae"></a>
## `mpack_read_native_straddle`

Считывает счетчик byte в p. Используется, когда в buffer осталось недостаточно byte для чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `p` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

```c
void mpack_read_native_straddle ( mpack_reader_t * reader , char * p , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_native_straddle`](../document.lm2#L4223):**

```lm2
document\binary\mpack\mpack_read_native_straddle(input_reader input_p input_count)
```

**Реализация C:** [mpack-reader.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-294)

Источник: [mpack-reader.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-292) · [mpack-reader.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-914) · [Адаптер LMX: document.lm2:4197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_927f3a2034dcf784"></a>
## `mpack_read_tag`

Считывает заголовок object MessagePack (тег MPack).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
mpack_tag_t mpack_read_tag ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_read_tag`](../document.lm2#L6559):**

```lm2
document\binary\mpack\mpack_read_tag(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае возникновения ошибки считыватель переходит в состояние ошибки и возвращается нулевой тег. Если считыватель уже находится в состоянии ошибки, возвращается нулевой тег.

Если type является составным (т. е. является картой, array, string, двоичным type или type расширения), для получения содержащихся данных требуются дополнительные операции чтения, и после завершения должна быть вызвана соответствующая function Done.

Примечание. Карты в JSON неупорядочены, поэтому не рекомендуется ожидать определенного порядка значений вашей карты в случае, если ваши данные конвертируются в JSON или из него.

см.: mpack_read_bytes()
см.: mpack_done_array()
см.: mpack_done_map()
см.: mpack_done_str()
см.: mpack_done_bin()
см.: mpack_done_ext()

</details>

**Реализация C:** [mpack-reader.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-933)

Источник: [mpack-reader.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6547) · [mpack-reader.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-465) · [Адаптер LMX: document.lm2:6547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6547)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fdf53eb3fd9766f4"></a>
## `mpack_read_timestamp`

Считывает метку времени, содержащуюся в object ext заданного размера, закрывая type ext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `size` | `size_t` | Длина в байтах данных расширения timestamp, уже полученная из его тега. † |

**Тип результата LMX:** `mpack_timestamp_t`.

```c
mpack_timestamp_t mpack_read_timestamp ( mpack_reader_t * reader , size_t size )
```

**Нативный результат:** `mpack_timestamp_t`.

**Форма вызова [`mpack_read_timestamp`](../document.lm2#L4517):**

```lm2
document\binary\mpack\mpack_read_timestamp(input_reader input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

object ext типа ext `MPACK_EXTTYPE_TIMESTAMP` должен быть открыт вызовом, например. mpack_read_tag() или mpack_expect_ext().

Вы не должны вызывать mpack_done_ext() после этого вызова. object ext timestamp может содержать только одно значение timestamp, поэтому он автоматически вызывает mpack_done_ext().

mpack_error_invalid, если размер не входит в число поддерживаемых размеров метки времени или если наносекунды выходят за пределы допустимого диапазона.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-reader.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-1035)

Источник: [mpack-reader.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-713) · [Адаптер LMX: document.lm2:4509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4509) · [mpack-reader.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-729) · [Адаптер LMX: document.lm2:4509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4509)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cf8a083eca503f7d"></a>
## `mpack_read_utf8`

Считывает byte из string, проверяет правильность string UTF-8,  и копирует byte в заданный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `p` | `@char` | Буфер для прочитанных данных; варианты C-строк добавляют завершающий ноль. † |
| `byte_count` | `size_t` | Объём данных в байтах. † |

```c
void mpack_read_utf8 ( mpack_reader_t * reader , char * p , size_t byte_count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_utf8`](../document.lm2#L4193):**

```lm2
document\binary\mpack\mpack_read_utf8(input_reader input_p input_byte_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

Указанное количество byte должно соответствовать полному размеру string, возвращаемой тегом или function ожидания. Вы должны убедиться, что buffer соответствует данным.

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

В случае возникновения ошибки содержимое buffer не определено.

В отличие от mpack_read_bytes(), его нельзя использовать для чтения данных частями (поскольку это может разделить byte UTF-8  символа, и программа чтения не отслеживает состояние декодирования UTF-8  между чтениями).

mpack_error_type, если string содержит недопустимый UTF-8..

</details>

**Реализация C:** [mpack-reader.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-447)

Источник: [mpack-reader.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:4184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4184) · [mpack-reader.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:4184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4184)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7bb9e3119a3a22ba"></a>
## `mpack_read_utf8_cstr`

Считывает byte из string, проверяет, что string действительна UTF-8  без byte NUL, копирует byte в заданный buffer и добавляет нулевой терминатор.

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

**Нативный результат:** `void`.

**Форма вызова [`mpack_read_utf8_cstr`](../document.lm2#L4252):**

```lm2
document\binary\mpack\mpack_read_utf8_cstr(input_reader input_buf input_buffer_size input_byte_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

Указанное количество byte должно соответствовать размеру string, возвращаемой тегом или function ожидания. string будет скопирована только в том случае, если buffer достаточно велик для ее хранения.

Здесь не принимаются никакие варианты UTF-8 , такие как Modified UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 , но без символа NUL, поскольку он не может быть представлен в виде string с null terminator.

Если произойдет ошибка, buffer будет содержать пустую string.

mpack_error_too_big, если string плюс нулевой знак-терминатор превышает заданный размер buffer. mpack_error_type, если string содержит недопустимый UTF-8  или null terminator.

Примечание. Если вы знаете, что object будет string, прежде чем читать его, настоятельно рекомендуется вместо этого использовать mpack_expect_utf8_cstr().
В качестве альтернативы вы можете использовать mpack_peek_tag() и вызвать mpack_expect_utf8_cstr(), если это string.

см.: mpack_peek_tag()
см.: mpack_expect_utf8_cstr()

</details>

**Реализация C:** [mpack-reader.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-486)

Источник: [mpack-reader.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4228) · [mpack-reader.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-602) · [Адаптер LMX: document.lm2:4228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4228)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ee785aa1eca1d1da"></a>
## `mpack_read_utf8_inplace`

Считывает byte из string в buffer и проверяет их корректность. UTF-8. Это можно использовать, чтобы избежать копирования данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_read_utf8_inplace ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_read_utf8_inplace`](../document.lm2#L4412):**

```lm2
document\binary\mpack\mpack_read_utf8_inplace(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

string должна быть открыта вызовом mpack_read_tag(), который дал string, или вызовом ожидаемой function, такой как mpack_expect_str().

string не заканчивается нулем! Используйте mpack_read_utf8_cstr(), чтобы скопировать string в buffer и добавить нулевой терминатор.

Возвращенный pointer становится недействительным при следующем чтении или при уничтожении buffer.

При необходимости средство чтения будет перемещать данные в buffer, чтобы гарантировать, что pointer всегда может быть возвращен, поэтому его следует использовать только в том случае, если счетчик очень мал по сравнению с размером buffer. Если вам нужно проверить, является ли малый размер разумным (например, вы хотите по-разному обрабатывать малые и большие размеры), вы можете вызвать mpack_should_read_bytes_inplace().

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

В отличие от mpack_read_bytes_inplace(), его нельзя использовать для чтения данных по частям (поскольку это может разделить byte UTF-8  символа, и средство чтения не отслеживает состояние декодирования UTF-8  между чтениями).

NULL возвращается, если считыватель находится в состоянии ошибки.

mpack_error_type, если string содержит недопустимый UTF-8
mpack_error_too_big , если запрошенный размер больше размера buffer

см.: mpack_should_read_bytes_inplace()

</details>

**Реализация C:** [mpack-reader.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-569)

Источник: [mpack-reader.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-658) · [Адаптер LMX: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4395) · [mpack-reader.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-692) · [Адаптер LMX: document.lm2:4395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4395)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d54be581eb873cb0"></a>
## `mpack_reader_context`

Возвращает пользовательский context для callback чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `@`.

```c
MPACK_INLINE void * mpack_reader_context ( mpack_reader_t * reader )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_reader_context`](../document.lm2#L6589):**

```lm2
document\binary\mpack\mpack_reader_context(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_reader_set_context
см.: mpack_reader_set_fill
см.: mpack_reader_set_skip

</details>

**Реализация в заголовке:** [mpack-reader.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6583)

Источник: [mpack-reader.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6583) · [mpack-reader.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6583)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f0a8fe877c8a9bdb"></a>
## `mpack_reader_destroy`

Очищает программу чтения MPack, гарантируя, что все составные элементы будут полностью прочитаны. Возвращает окончательное состояние ошибки считывателя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_reader_destroy ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_destroy`](../document.lm2#L6527):**

```lm2
document\binary\mpack\mpack_reader_destroy(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это будет подтверждено в режиме отслеживания, если считыватель не находится в состоянии ошибки и имеет какие-либо незавершенные чтения. Если вы хотите отменить чтение в середине документа, вам необходимо пометить ошибку в считывателе перед его уничтожением (например, mpack_error_data).

см.: mpack_read_tag()
см.: mpack_reader_flag_error()
см.: mpack_error_data

</details>

**Реализация C:** [mpack-reader.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-185)

Источник: [mpack-reader.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520) · [mpack-reader.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02d8d75f5a0de138"></a>
## `mpack_reader_ensure`

Гарантирует, что в данных осталось не менее `count` byte, выдает ошибку и возвращает false, если дополнительные данные не могут быть доступны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Минимальное число байтов, которое должно быть доступно в буфере чтения. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_reader_ensure ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_reader_ensure`](../document.lm2#L4442):**

```lm2
document\binary\mpack\mpack_reader_ensure(input_reader input_count)
```

**Реализация в заголовке:** [mpack-reader.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-905) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433)

Источник: [mpack-reader.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-900) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433) · [mpack-reader.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-905) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433)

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

**Форма вызова [`mpack_reader_ensure_straddle`](../document.lm2#L4448):**

```lm2
document\binary\mpack\mpack_reader_ensure_straddle(input_reader input_count)
```

Источник: [mpack-reader.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f54528396792673e"></a>
## `mpack_reader_error`

Запрашивает состояние ошибки устройства чтения MPack.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_error ( mpack_reader_t * reader )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_error`](../document.lm2#L6533):**

```lm2
document\binary\mpack\mpack_reader_error(input_reader)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если считыватель находится в состоянии ошибки, вам следует удалить все данные с момента последней проверки flag ошибки. flag ошибки не может быть сброшен.

</details>

**Реализация в заголовке:** [mpack-reader.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

Источник: [mpack-reader.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520) · [mpack-reader.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a251d440ae43e8b5"></a>
## `mpack_reader_flag_error`

Переводит считыватель в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_reader_flag_error ( mpack_reader_t * reader , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_flag_error`](../document.lm2#L3994):**

```lm2
document\binary\mpack\mpack_reader_flag_error(input_reader input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если считыватель уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

</details>

**Реализация C:** [mpack-reader.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-213)

Источник: [mpack-reader.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3987) · [mpack-reader.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3987)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c5c353a24a8ce9ee"></a>
## `mpack_reader_flag_if_error`

Переводит устройство чтения в заданное состояние ошибки, если данная ошибка не mpack_ok, возвращая результирующее состояние ошибки устройства чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_reader_flag_if_error ( mpack_reader_t * reader , mpack_error_t error )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_reader_flag_if_error`](../document.lm2#L3983):**

```lm2
document\binary\mpack\mpack_reader_flag_if_error(input_reader input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если задана ошибка mpack_ok или считыватель уже находится в состоянии ошибки, этот вызов игнорируется и возвращается фактическое состояние ошибки считывателя.

</details>

**Реализация в заголовке:** [mpack-reader.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3974)

Источник: [mpack-reader.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3974) · [mpack-reader.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3974)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2e6b4f7e3f7d3a65"></a>
## `mpack_reader_init`

Инициализирует программу чтения MPack с заданным buffer. Считыватель не принимает на себя владение buffer, но buffer должен быть доступен для записи, если для его пополнения будет использоваться function заполнения.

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

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init`](../document.lm2#L4268):**

```lm2
document\binary\mpack\mpack_reader_init(input_reader input_buffer input_size input_count)
```

**Реализация C:** [mpack-reader.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-32)

Источник: [mpack-reader.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:4256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4256) · [mpack-reader.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-186) · [Адаптер LMX: document.lm2:4256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4256)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e21b7ebab4e06978"></a>
## `mpack_reader_init_data`

Инициализирует средство чтения MPack для анализа предварительно загруженного непрерывного фрагмента данных. Читатель не берет на себя ответственность за данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `data` | `const: @char` | Данные для анализа. |
| `count` | `size_t` | Количество byte, на которые указывают данные. |

```c
void mpack_reader_init_data ( mpack_reader_t * reader , const char * data , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_data`](../document.lm2#L3773):**

```lm2
document\binary\mpack\mpack_reader_init_data(input_reader input_data input_count)
```

**Реализация C:** [mpack-reader.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-57)

Источник: [mpack-reader.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:3763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3763) · [mpack-reader.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:3763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3763)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1d1b2b0177d3cd17"></a>
## `mpack_reader_init_error`

Инициализирует устройство чтения MPack непосредственно в состоянии ошибки. Используйте это, если вы пишете оболочку для mpack_reader_init(), которая может привести к сбою при настройке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_reader_init_error ( mpack_reader_t * reader , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_error`](../document.lm2#L4002):**

```lm2
document\binary\mpack\mpack_reader_init_error(input_reader input_error)
```

**Реализация C:** [mpack-reader.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-49)

Источник: [mpack-reader.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3987) · [mpack-reader.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:3987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3987)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ddea6cdbba07c56b"></a>
## `mpack_reader_init_file`

Устарело.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
MPACK_INLINE void mpack_reader_init_file ( mpack_reader_t * reader , const char * filename )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_file`](../document.lm2#L3693):**

```lm2
document\binary\mpack\mpack_reader_init_file(input_reader input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_reader_init_filename().

</details>

**Реализация в заголовке:** [mpack-reader.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3686)

Источник: [mpack-reader.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-212) · [Адаптер LMX: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3686) · [mpack-reader.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3686)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a09420e7a56f0e54"></a>
## `mpack_reader_init_filename`

Инициализирует программу чтения MPack, которая читает из файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void mpack_reader_init_filename ( mpack_reader_t * reader , const char * filename )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_filename`](../document.lm2#L3700):**

```lm2
document\binary\mpack\mpack_reader_init_filename(input_reader input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Файл будет автоматически открыт и закрыт программой чтения.

</details>

**Реализация C:** [mpack-reader.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-172)

Источник: [mpack-reader.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3686) · [mpack-reader.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:3686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3686)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_eb42b1da50ca6f79"></a>
## `mpack_reader_init_stdfile`

Инициализирует программу чтения MPack, которая читает из библиотеки libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `stdfile` | `@FILE` | FILE. |
| `close_when_done` | `native_bool` | Если это правда, fclose() будет вызываться для FILE, когда он больше не нужен. Если значение равно false, файл не будет закрыт после завершения чтения. |

```c
void mpack_reader_init_stdfile ( mpack_reader_t * reader , FILE * stdfile , bool close_when_done )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_init_stdfile`](../document.lm2#L4118):**

```lm2
document\binary\mpack\mpack_reader_init_stdfile(input_reader input_stdfile input_close_when_done)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: считыватель находится в буфере. Он будет считывать данные перед их анализом и может прочитать больше данных, чем было проанализировано. См. mpack_reader_remaining() для доступа к дополнительным данным.

</details>

**Реализация C:** [mpack-reader.c:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-150)

Источник: [mpack-reader.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4107) · [mpack-reader.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2ecef6c77da38e70"></a>
## `mpack_reader_remaining`

Возвращает byte, оставшиеся в buffer читателя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Устройство чтения MPack, из которого можно запросить оставшиеся данные. |
| `data` | `const: @@char` | [out] pointer на оставшиеся данные или NULL. |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_reader_remaining ( mpack_reader_t * reader , const char * * data )
```

**Результат:** Количество byte, оставшихся в buffer.

**Форма вызова [`mpack_reader_remaining`](../document.lm2#L3758):**

```lm2
document\binary\mpack\mpack_reader_remaining(input_reader input_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если вы закончили чтение данных MessagePack, но после них есть другие интересные данные, возможно, программа чтения буферизовала слишком много данных. Здесь можно запросить количество byte, оставшихся в buffer, и pointer на положение этих byte.

Если вы заранее знаете длину фрагмента MPack, лучше вместо этого использовать function заполнения, ограничивающую считываемые данные, чтобы у читателя не было лишних данных. В этом случае вы можете просто проверить, что это возвращает ноль.

Возвращает 0, если устройство чтения находится в состоянии ошибки.

</details>

**Реализация C:** [mpack-reader.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-199)

Источник: [mpack-reader.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:3749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3749) · [mpack-reader.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:3749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3749)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8e4db64feb283ff9"></a>
## `mpack_reader_set_context`

Устанавливает пользовательский pointer для передачи в callback средства чтения, такие как заполнение или удаление.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `context` | `@` | Пользовательские данные для передачи в callback читателя. |

```c
MPACK_INLINE void mpack_reader_set_context ( mpack_reader_t * reader , void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_context`](../document.lm2#L4102):**

```lm2
document\binary\mpack\mpack_reader_set_context(input_reader input_context)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_reader_context()

</details>

**Реализация в заголовке:** [mpack-reader.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4095)

Источник: [mpack-reader.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4095) · [mpack-reader.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4095)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_87144ef21b8a653b"></a>
## `mpack_reader_set_error_handler`

Устанавливает function ошибки, которая будет вызываться при обнаружении ошибки на считывателе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `error_fn` | `mpack_reader_error_t` | function, вызываемая при обнаружении ошибки на считывателе. |

```c
MPACK_INLINE void mpack_reader_set_error_handler ( mpack_reader_t * reader , mpack_reader_error_t error_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_error_handler`](../document.lm2#L4014):**

```lm2
document\binary\mpack\mpack_reader_set_error_handler(input_reader input_error_fn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи function ошибки.

См. определение mpack_reader_error_t для получения дополнительной информации о том, что вы можете сделать с помощью callback при ошибке.

см.: mpack_reader_error_t

</details>

**Реализация в заголовке:** [mpack-reader.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:4007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4007)

Источник: [mpack-reader.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-346) · [Адаптер LMX: document.lm2:4007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4007) · [mpack-reader.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:4007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4007)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_03394e2272c173ed"></a>
## `mpack_reader_set_fill`

Устанавливает function заполнения для пополнения buffer данных, когда в нем заканчиваются данные.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `fill` | `mpack_reader_fill_t` | function для извлечения дополнительных данных в buffer. |

```c
void mpack_reader_set_fill ( mpack_reader_t * reader , mpack_reader_fill_t fill )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_fill`](../document.lm2#L4026):**

```lm2
document\binary\mpack\mpack_reader_set_fill(input_reader input_fill)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если function заполнения не используется, усеченные данные MessagePack приводят к mpack_error_invalid (поскольку предполагается, что buffer содержит полный object MessagePack).

Если используется function заполнения, усеченные данные MessagePack обычно приводят к mpack_error_io (поскольку function заполнения не может получить недостающие данные).

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи в function заполнения.

</details>

**Реализация C:** [mpack-reader.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-72)

Источник: [mpack-reader.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-309) · [Адаптер LMX: document.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4019) · [mpack-reader.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-326) · [Адаптер LMX: document.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4019)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c2ba0969be333332"></a>
## `mpack_reader_set_skip`

Устанавливает function пропуска для удаления byte из исходного stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `skip` | `mpack_reader_skip_t` | function для удаления byte из исходного stream. |

```c
void mpack_reader_set_skip ( mpack_reader_t * reader , mpack_reader_skip_t skip )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_skip`](../document.lm2#L4038):**

```lm2
document\binary\mpack\mpack_reader_set_skip(input_reader input_skip)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Нет необходимости реализовывать эту function. Если stream недоступен для поиска, не устанавливайте callback пропуска. Вместо этого читатель вернется к использованию function заполнения.

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для перехода к function пропуска.

function пропуска игнорируется в сборках, оптимизированных по размеру, чтобы уменьшить размер кода. При необходимости данные будут пропущены с помощью function заполнения.

</details>

**Реализация C:** [mpack-reader.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-92)

Источник: [mpack-reader.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4031) · [mpack-reader.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:4031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4031)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4809df38bfd0bd91"></a>
## `mpack_reader_set_teardown`

Устанавливает function удаления, которая будет вызываться при уничтожении устройства чтения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Читатель MPack. |
| `teardown` | `mpack_reader_teardown_t` | function, вызываемая при уничтожении средства чтения. |

```c
MPACK_INLINE void mpack_reader_set_teardown ( mpack_reader_t * reader , mpack_reader_teardown_t teardown )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_reader_set_teardown`](../document.lm2#L4050):**

```lm2
document\binary\mpack\mpack_reader_set_teardown(input_reader input_teardown)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно это следует использовать с mpack_reader_set_context() для регистрации пользовательского pointer для передачи function удаления.

</details>

**Реализация в заголовке:** [mpack-reader.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4043)

Источник: [mpack-reader.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4043) · [mpack-reader.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:4043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4043)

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

**Форма вызова [`mpack_reader_track_bytes`](../document.lm2#L4423):**

```lm2
document\binary\mpack\mpack_reader_track_bytes(input_reader input_count)
```

**Реализация в заголовке:** [mpack-reader.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4416)

Источник: [mpack-reader.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4416)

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

**Форма вызова [`mpack_reader_track_element`](../document.lm2#L6538):**

```lm2
document\binary\mpack\mpack_reader_track_element(input_reader)
```

**Реализация в заголовке:** [mpack-reader.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

Источник: [mpack-reader.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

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

**Форма вызова [`mpack_reader_track_peek_element`](../document.lm2#L6543):**

```lm2
document\binary\mpack\mpack_reader_track_peek_element(input_reader)
```

**Реализация в заголовке:** [mpack-reader.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

Источник: [mpack-reader.h:940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6520)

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

**Форма вызова [`mpack_reader_track_str_bytes_all`](../document.lm2#L4429):**

```lm2
document\binary\mpack\mpack_reader_track_str_bytes_all(input_reader input_count)
```

**Реализация в заголовке:** [mpack-reader.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4416)

Источник: [mpack-reader.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-949) · [Адаптер LMX: document.lm2:4416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4416)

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

**Форма вызова [`mpack_realloc`](../document.lm2#L3536):**

```lm2
document\binary\mpack\mpack_realloc(input_old_ptr input_used_size input_new_size)
```

**Реализация C:** [mpack-platform.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-204)

**Реализация в заголовке:** [mpack-platform.h:1817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1817) · [Адаптер LMX: document.lm2:3527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3527)

Источник: [mpack-platform.h:1822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1822) · [Адаптер LMX: document.lm2:3527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3527)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_847b2dbd2ac695ee"></a>
## `mpack_shorten_raw_double_to_float`

Выполняет ручное преобразование сокращения необработанного битового представления 64 double. Это полезно для анализа двойных чисел на платформах, поддерживающих только числа с плавающей запятой (например, AVR).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `uint64_t` | Битовое представление binary64 для преобразования в binary32. † |

**Тип результата LMX:** `float`.

```c
MPACK_INLINE float mpack_shorten_raw_double_to_float ( uint64_t d )
```

**Нативный результат:** `float`.

**Форма вызова [`mpack_shorten_raw_double_to_float`](../document.lm2#L7125):**

```lm2
document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Мантисса усекается, а не округляется, а субнормальные числа устанавливаются в 0, поэтому это может быть не так точно, как реальное преобразование double в float.

</details>

**Реализация в заголовке:** [mpack-common.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118)

Источник: [mpack-common.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-998) · [Адаптер LMX: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118) · [mpack-common.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1007 (mpack: mpack_shorten_raw_double_to_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:7118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118)


<a id="method-capi_c61408ee6c15329f"></a>
## `mpack_should_read_bytes_inplace`

Возвращает true, если прочитать заданное количество byte на месте — хорошая идея.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_should_read_bytes_inplace ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_should_read_bytes_inplace`](../document.lm2#L4455):**

```lm2
document\binary\mpack\mpack_should_read_bytes_inplace(input_reader input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если чтение будет больше, чем некоторая небольшая часть размера buffer, это вернет false, чтобы избежать перетасовки слишком большого количества данных туда и обратно в buffer.

Используйте это, если вы ожидаете данные произвольного размера и хотите, чтобы чтение на месте было максимально эффективным, когда это возможно, но вернетесь к обычному чтению, если данные слишком велики.

см.: mpack_read_bytes_inplace()

</details>

**Реализация в заголовке:** [mpack-reader.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433)

Источник: [mpack-reader.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-694) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433) · [mpack-reader.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:4433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4433)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8a3379c356e9cefb"></a>
## `mpack_skip_bytes`

Пропускает byte из базового stream. Используется только для пропуска содержимого string, двоичного object или object расширения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reader` | `@mpack_reader_t` | Считыватель MessagePack и его состояние декодирования. † |
| `count` | `size_t` | Число байтов данных для чтения, пропуска или проверки возможности чтения без копирования. † |

```c
void mpack_skip_bytes ( mpack_reader_t * reader , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_skip_bytes`](../document.lm2#L4480):**

```lm2
document\binary\mpack\mpack_skip_bytes(input_reader input_count)
```

**Реализация C:** [mpack-reader.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.c&lang=ru#line-395)

Источник: [mpack-reader.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:4472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4472) · [mpack-reader.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-reader.h&lang=ru#line-497) · [Адаптер LMX: document.lm2:4472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4472)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fb45552f692c8c72"></a>
## `mpack_start_array`

Открывает array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_start_array ( mpack_writer_t * writer , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_array`](../document.lm2#L5631):**

```lm2
document\binary\mpack\mpack_start_array(input_writer input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После этого должны следовать элементы `count`, и после завершения необходимо вызвать mpack_finish_array().

Если вы не знаете заранее количество записываемых элементов, вместо этого вызовите mpack_build_array().

см.: mpack_finish_array()
см.: mpack_build_array() для автоматического подсчета количества элементов.

</details>

**Реализация C:** [mpack-writer.c:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1143)

Источник: [mpack-writer.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624) · [mpack-writer.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-688) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ff07501cb1ac410a"></a>
## `mpack_start_bin`

Открывает двоичный объект. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_bin().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_start_bin ( mpack_writer_t * writer , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_bin`](../document.lm2#L5639):**

```lm2
document\binary\mpack\mpack_start_bin(input_writer input_count)
```

**Реализация C:** [mpack-writer.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1202)

Источник: [mpack-writer.h:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-979) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624) · [mpack-writer.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-984) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e3ccc3e330654e04"></a>
## `mpack_start_ext`

Открывает type расширения. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_ext().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_start_ext ( mpack_writer_t * writer , int8_t exttype , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_ext`](../document.lm2#L5393):**

```lm2
document\binary\mpack\mpack_start_ext(input_writer input_exttype input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

type расширений [0, 127] a доступны для type, специфичных для приложения. type расширений [-128, -1] a зарезервированы для будущих расширений MessagePack.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-writer.c:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1209)

Источник: [mpack-writer.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-987) · [Адаптер LMX: document.lm2:5383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5383) · [mpack-writer.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-997) · [Адаптер LMX: document.lm2:5383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5383)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bd2f290699c30e4c"></a>
## `mpack_start_map`

Открывает карту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

```c
void mpack_start_map ( mpack_writer_t * writer , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_map`](../document.lm2#L5646):**

```lm2
document\binary\mpack\mpack_start_map(input_writer input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

После этого должны следовать элементы `count * 2`, и после завершения необходимо вызвать mpack_finish_map().

Если вы не знаете заранее количество записываемых элементов, вызовите вместо этого mpack_build_map().

Помните, что хотя элементы карты в MessagePack упорядочены неявно, в JSON они не упорядочены. Если вам нужно, чтобы элементы считывались обратно в том порядке, в котором они записаны, рассмотрите возможность использования вместо этого array.

см.: mpack_finish_map()
см.: mpack_build_map() для автоматического подсчета количества пар ключ/значение.

</details>

**Реализация C:** [mpack-writer.c:1150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1150)

Источник: [mpack-writer.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-690) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624) · [mpack-writer.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_bb8280610c50e2db"></a>
## `mpack_start_str`

Открывает string. byte `count` следует записывать с помощью вызовов mpack_write_bytes(), а после завершения следует вызывать mpack_finish_str().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_start_str ( mpack_writer_t * writer , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_start_str`](../document.lm2#L5654):**

```lm2
document\binary\mpack\mpack_start_str(input_writer input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Чтобы записать всю string сразу, используйте вместо этого mpack_write_str() или mpack_write_cstr().

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON.

</details>

**Реализация C:** [mpack-writer.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1196)

Источник: [mpack-writer.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-966) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624) · [mpack-writer.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:5624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5624)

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

**Форма вызова [`mpack_store_double`](../document.lm2#L3547):**

```lm2
document\binary\mpack\mpack_store_double(input_p input_value)
```

**Реализация в заголовке:** [mpack-common.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3541)

Источник: [mpack-common.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:986 (mpack: mpack_store_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-986) · [Адаптер LMX: document.lm2:3541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3541)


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

**Форма вызова [`mpack_store_float`](../document.lm2#L3558):**

```lm2
document\binary\mpack\mpack_store_float(input_p input_value)
```

**Реализация в заголовке:** [mpack-common.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:3552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3552)

Источник: [mpack-common.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:3552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3552)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:974 (mpack: mpack_store_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:3552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3552)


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

**Форма вызова [`mpack_store_i16`](../document.lm2#L3569):**

```lm2
document\binary\mpack\mpack_store_i16(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:3563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3563)

Источник: [mpack-common.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:3563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3563)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:943 (mpack: mpack_store_i16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:3563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3563)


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

**Форма вызова [`mpack_store_i32`](../document.lm2#L3580):**

```lm2
document\binary\mpack\mpack_store_i32(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3574)

Источник: [mpack-common.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3574)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:944 (mpack: mpack_store_i32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-944) · [Адаптер LMX: document.lm2:3574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3574)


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

**Форма вызова [`mpack_store_i64`](../document.lm2#L3591):**

```lm2
document\binary\mpack\mpack_store_i64(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:3585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3585)

Источник: [mpack-common.h:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:3585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3585)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:945 (mpack: mpack_store_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:3585](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3585)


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

**Форма вызова [`mpack_store_i8`](../document.lm2#L3602):**

```lm2
document\binary\mpack\mpack_store_i8(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:3596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3596)

Источник: [mpack-common.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:3596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3596)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:942 (mpack: mpack_store_i8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-942) · [Адаптер LMX: document.lm2:3596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3596)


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

**Форма вызова [`mpack_store_u16`](../document.lm2#L3613):**

```lm2
document\binary\mpack\mpack_store_u16(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3607)

Источник: [mpack-common.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3607)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:897 (mpack: mpack_store_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3607)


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

**Форма вызова [`mpack_store_u32`](../document.lm2#L3624):**

```lm2
document\binary\mpack\mpack_store_u32(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:3618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3618)

Источник: [mpack-common.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:3618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3618)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:908 (mpack: mpack_store_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-908) · [Адаптер LMX: document.lm2:3618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3618)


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

**Форма вызова [`mpack_store_u64`](../document.lm2#L3635):**

```lm2
document\binary\mpack\mpack_store_u64(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:3629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3629)

Источник: [mpack-common.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:3629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3629)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:921 (mpack: mpack_store_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:3629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3629)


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

**Форма вызова [`mpack_store_u8`](../document.lm2#L3646):**

```lm2
document\binary\mpack\mpack_store_u8(input_p input_val)
```

**Реализация в заголовке:** [mpack-common.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3640)

Источник: [mpack-common.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3640)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:892 (mpack: mpack_store_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3640)


<a id="method-capi_e929009c2c9d9af3"></a>
## `mpack_str_check_no_null`

Возвращает true, если данная string не содержит нулевых byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_str_check_no_null ( const char * str , size_t bytes )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_str_check_no_null`](../document.lm2#L2985):**

```lm2
document\binary\mpack\mpack_str_check_no_null(input_str input_bytes)
```

**Реализация C:** [mpack-common.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-699)

Источник: [mpack-common.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1174) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977) · [mpack-common.h:1177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1177) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1177 (mpack: mpack_str_check_no_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1177) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977)


<a id="method-capi_7c2f294203b31359"></a>
## `mpack_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Строка с завершающим нулём, длина которой измеряется в байтах. † |

**Тип результата LMX:** `size_t`.

```c
size_t mpack_strlen ( const char * s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_strlen`](../document.lm2#L2879):**

```lm2
document\binary\mpack\mpack_strlen(input_s)
```

**Реализация C:** [mpack-platform.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.c&lang=ru#line-193)

Источник: [mpack-platform.h:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-platform.h&lang=ru#line-1774) · [Адаптер LMX: document.lm2:2874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2874)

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

**Форма вызова [`mpack_tag_array`](../document.lm2#L2919):**

```lm2
document\binary\mpack\mpack_tag_array(input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_array().

</details>

**Реализация в заголовке:** [mpack-common.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

Источник: [mpack-common.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-805) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914) · [mpack-common.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:806 (mpack: mpack_tag_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)


<a id="method-capi_16462462601c975c"></a>
## `mpack_tag_array_count`

Получает количество элементов в теге array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_array_count ( mpack_tag_t * tag )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_tag_array_count`](../document.lm2#L6784):**

```lm2
document\binary\mpack\mpack_tag_array_count(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_array`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

см.: mpack_type_array

</details>

**Реализация в заголовке:** [mpack-common.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

Источник: [mpack-common.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:536 (mpack: mpack_tag_array_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)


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

**Форма вызова [`mpack_tag_bin`](../document.lm2#L2933):**

```lm2
document\binary\mpack\mpack_tag_bin(input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_bin().

</details>

**Реализация в заголовке:** [mpack-common.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

Источник: [mpack-common.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-820) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928) · [mpack-common.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:821 (mpack: mpack_tag_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)


<a id="method-capi_ddda060de90c8e35"></a>
## `mpack_tag_bin_length`

Получает длину в byte тега type bin.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bin_length ( mpack_tag_t * tag )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_tag_bin_length`](../document.lm2#L6790):**

```lm2
document\binary\mpack\mpack_tag_bin_length(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_bin`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

см.: mpack_type_bin

</details>

**Реализация в заголовке:** [mpack-common.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

Источник: [mpack-common.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:575 (mpack: mpack_tag_bin_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)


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

**Форма вызова [`mpack_tag_bool`](../document.lm2#L6371):**

```lm2
document\binary\mpack\mpack_tag_bool(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_bool().

</details>

**Реализация в заголовке:** [mpack-common.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

Источник: [mpack-common.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-766) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366) · [mpack-common.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:767 (mpack: mpack_tag_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)


<a id="method-capi_5d1fbdd6b9a35e90"></a>
## `mpack_tag_bool_value`

Получает boolean значение тега type bool. Тег должен иметь type @ref mpack_type_bool.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_bool_value ( mpack_tag_t * tag )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_tag_bool_value`](../document.lm2#L6774):**

```lm2
document\binary\mpack\mpack_tag_bool_value(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_bool`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

</details>

**Реализация в заголовке:** [mpack-common.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768)

Источник: [mpack-common.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768) · [mpack-common.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:443 (mpack: mpack_tag_bool_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768)


<a id="method-capi_11dc1d7811d71460"></a>
## `mpack_tag_bytes`

Получает длину в byte тега type str, bin или ext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_bytes ( mpack_tag_t * tag )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_tag_bytes`](../document.lm2#L6796):**

```lm2
document\binary\mpack\mpack_tag_bytes(input_tag)
```

<a id="worked-capi_11dc1d7811d71460"></a>
**Пример на LMX · `mpack_tag_bytes`**

Сравним результат `mpack_tag_bytes` с порогом 16, включая саму границу.

```lm2
uint32_t: measured := document\binary\mpack\mpack_tag_bytes(tag)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_str`, @ref mpack_type_bin или `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

см.: mpack_type_str
см.: mpack_type_bin
см.: mpack_type_ext

</details>

**Реализация в заголовке:** [mpack-common.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

Источник: [mpack-common.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:623 (mpack: mpack_tag_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)


<a id="method-capi_bbc083addf5f7e75"></a>
## `mpack_tag_cmp`

Сравнивает два тега с произвольным фиксированным порядком. Возвращает 0, если теги равны, отрицательное integer, если левое идет раньше правого, или положительное integer в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `right` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `int`.

```c
int mpack_tag_cmp ( mpack_tag_t left , mpack_tag_t right )
```

**Нативный результат:** `int`.

**Форма вызова [`mpack_tag_cmp`](../document.lm2#L6217):**

```lm2
document\binary\mpack\mpack_tag_cmp(input_left input_right)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предупреждение: сохранение порядка в разных версиях MPack не гарантируется; не полагайтесь на него в постоянных данных.

предупреждение: числа с плавающей запятой сравниваются побитово, без использования operator языка ==. Это означает, что NaN с совпадающим представлением будут сравниваться равными.
Такое поведение подлежит обсуждению; см. комментарии в определении mpack_tag_cmp().

См. mpack_tag_equal() для получения дополнительной информации о том, когда теги считаются равными.

</details>

**Реализация C:** [mpack-common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-80)

Источник: [mpack-common.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-652) · [Адаптер LMX: document.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6208) · [mpack-common.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-666) · [Адаптер LMX: document.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6208)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:666 (mpack: mpack_tag_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-666) · [Адаптер LMX: document.lm2:6208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6208)


<a id="method-capi_a667dfe9e86dceb4"></a>
## `mpack_tag_debug_describe`

Генерирует описание string отладки данного тега в указанный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |

```c
void mpack_tag_debug_describe ( mpack_tag_t tag , char * buffer , size_t buffer_size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tag_debug_describe`](../document.lm2#L3448):**

```lm2
document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

</details>

**Реализация C:** [mpack-common.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-345)

Источник: [mpack-common.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-701) · [Адаптер LMX: document.lm2:3439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3439) · [mpack-common.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:3439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3439)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:707 (mpack: mpack_tag_debug_describe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:3439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3439)


<a id="method-capi_cf9a7b54e64b30b9"></a>
## `mpack_tag_debug_pseudo_json`

Генерирует JSON-описание отладки данного тега в заданный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `buffer` | `@char` | Буфер для сформированного диагностического текста. † |
| `buffer_size` | `size_t` | Длина или размер данных, на которые ссылается `buffer`. † |
| `prefix` | `const: @char` | Начальные байты двоичных данных или расширения для диагностического представления. † |
| `prefix_size` | `size_t` | Длина или размер данных, на которые ссылается `prefix`. † |

```c
void mpack_tag_debug_pseudo_json ( mpack_tag_t tag , char * buffer , size_t buffer_size , const char * prefix , size_t prefix_size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tag_debug_pseudo_json`](../document.lm2#L3466):**

```lm2
document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

Префикс используется для печати первых нескольких шестнадцатеричных byte type bin или ext. Передайте NULL, если не бин или доб.

</details>

**Реализация C:** [mpack-common.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-278)

Источник: [mpack-common.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-689) · [Адаптер LMX: document.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3453) · [mpack-common.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-698) · [Адаптер LMX: document.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3453)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:698 (mpack: mpack_tag_debug_pseudo_json)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-698) · [Адаптер LMX: document.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3453)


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

**Форма вызова [`mpack_tag_double`](../document.lm2#L2899):**

```lm2
document\binary\mpack\mpack_tag_double(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_double().

</details>

**Реализация в заголовке:** [mpack-common.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894)

Источник: [mpack-common.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894) · [mpack-common.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:800 (mpack: mpack_tag_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:2894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894)


<a id="method-capi_8496173febf5ce3e"></a>
## `mpack_tag_equal`

Сравнивает два тега на равенство. Теги считаются равными, если type совместимы и значения (для несоставных type) равны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |
| `right` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `native_bool`.

```c
MPACK_INLINE bool mpack_tag_equal ( mpack_tag_t left , mpack_tag_t right )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_tag_equal`](../document.lm2#L6230):**

```lm2
document\binary\mpack\mpack_tag_equal(input_left input_right)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ширина field переменной ширины игнорируется (и фактически не сохраняется в теге), а положительные числа в integer со знаком считаются равными своим unsigned аналогам. Так, например, значение 1, сохраненное как положительный фиксинт, равно значению 1, сохраненному в 64-битном integer field без знака.

"extension type" object расширения считается частью значения и должен точно совпадать.

предупреждение: числа с плавающей запятой сравниваются побитово, без использования operator языка ==. Это означает, что NaN с совпадающим представлением будут сравниваться равными.
Такое поведение подлежит обсуждению; см. комментарии в определении mpack_tag_cmp().

</details>

**Реализация в заголовке:** [mpack-common.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684) · [Адаптер LMX: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221)

Источник: [mpack-common.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-668) · [Адаптер LMX: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221) · [mpack-common.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684) · [Адаптер LMX: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:684 (mpack: mpack_tag_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684) · [Адаптер LMX: document.lm2:6221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221)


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

**Форма вызова [`mpack_tag_ext`](../document.lm2#L3075):**

```lm2
document\binary\mpack\mpack_tag_ext(input_exttype input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_ext().

</details>

**Реализация в заголовке:** [mpack-common.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068)

Источник: [mpack-common.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-826) · [Адаптер LMX: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068) · [mpack-common.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:827 (mpack: mpack_tag_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068)


<a id="method-capi_45c40b305d178bf6"></a>
## `mpack_tag_ext_exttype`

Получает type расширения (exttype) тега ext-type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `int8_t`.

```c
MPACK_INLINE int8_t mpack_tag_ext_exttype ( mpack_tag_t * tag )
```

**Нативный результат:** `int8_t`.

**Форма вызова [`mpack_tag_ext_exttype`](../document.lm2#L6754):**

```lm2
document\binary\mpack\mpack_tag_ext_exttype(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_type_ext

</details>

**Реализация в заголовке:** [mpack-common.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748)

Источник: [mpack-common.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748) · [mpack-common.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:606 (mpack: mpack_tag_ext_exttype)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748)


<a id="method-capi_b413c11326296a00"></a>
## `mpack_tag_ext_length`

Получает длину в byte тега type ext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_ext_length ( mpack_tag_t * tag )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_tag_ext_length`](../document.lm2#L6802):**

```lm2
document\binary\mpack\mpack_tag_ext_length(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

примечание: для этого требуется `MPACK_EXTENSIONS`.

см.: mpack_type_ext

</details>

**Реализация в заголовке:** [mpack-common.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

Источник: [mpack-common.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-581) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:591 (mpack: mpack_tag_ext_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)


<a id="method-capi_3e3b359fa1ff6edb"></a>
## `mpack_tag_false`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_false ( void )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_false`](../document.lm2#L6386):**

```lm2
document\binary\mpack\mpack_tag_false()
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_false().

</details>

**Реализация в заголовке:** [mpack-common.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

Источник: [mpack-common.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-776) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:777 (mpack: mpack_tag_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)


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

**Форма вызова [`mpack_tag_float`](../document.lm2#L2909):**

```lm2
document\binary\mpack\mpack_tag_float(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_float().

</details>

**Реализация в заголовке:** [mpack-common.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904)

Источник: [mpack-common.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-792) · [Адаптер LMX: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904) · [mpack-common.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:793 (mpack: mpack_tag_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:2904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904)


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

**Форма вызова [`mpack_tag_int`](../document.lm2#L2948):**

```lm2
document\binary\mpack\mpack_tag_int(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_int().

</details>

**Реализация в заголовке:** [mpack-common.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

Источник: [mpack-common.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-781) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943) · [mpack-common.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:782 (mpack: mpack_tag_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)


<a id="method-capi_3ba1f55bc3aebff7"></a>
## `mpack_tag_int_value`

Получает integer значение со знаком тега type int.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `int64_t`.

```c
MPACK_INLINE int64_t mpack_tag_int_value ( mpack_tag_t * tag )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mpack_tag_int_value`](../document.lm2#L6744):**

```lm2
document\binary\mpack\mpack_tag_int_value(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_int`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

предупреждение: это не преобразует подписанные и неподписанные теги! Положительное integer может храниться в теге как `mpack_type_int` или @ref mpack_type_uint. Сначала вы должны проверить type; это можно использовать только в том случае, если type `mpack_type_int`.

см.: mpack_type_int

</details>

**Реализация в заголовке:** [mpack-common.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738)

Источник: [mpack-common.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738) · [mpack-common.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:461 (mpack: mpack_tag_int_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:6738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738)


<a id="method-capi_25667c6f7a638ca4"></a>
## `mpack_tag_make_array`

Создает тег array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `uint32_t` | Число элементов массива, объявленное или требуемое для этого контейнера MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_array ( uint32_t count )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_array`](../document.lm2#L7091):**

```lm2
document\binary\mpack\mpack_tag_make_array(input_count)
```

**Реализация в заголовке:** [mpack-common.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

Источник: [mpack-common.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085) · [mpack-common.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:374 (mpack: mpack_tag_make_array)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)


<a id="method-capi_6fa76d440c8a4648"></a>
## `mpack_tag_make_bin`

Генерирует тег bin.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bin ( uint32_t length )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_bin`](../document.lm2#L7107):**

```lm2
document\binary\mpack\mpack_tag_make_bin(input_length)
```

**Реализация в заголовке:** [mpack-common.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

Источник: [mpack-common.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101) · [mpack-common.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:398 (mpack: mpack_tag_make_bin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)


<a id="method-capi_dc4fb3e1a2c63181"></a>
## `mpack_tag_make_bool`

Создает тег bool.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `native_bool` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_bool ( bool value )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_bool`](../document.lm2#L6377):**

```lm2
document\binary\mpack\mpack_tag_make_bool(input_value)
```

**Реализация в заголовке:** [mpack-common.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

Источник: [mpack-common.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366) · [mpack-common.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:306 (mpack: mpack_tag_make_bool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:6366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)


<a id="method-capi_e42ccc50ac8d0c5c"></a>
## `mpack_tag_make_ext`

Создает тег ext.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_ext ( int8_t exttype , uint32_t length )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_ext`](../document.lm2#L3088):**

```lm2
document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация в заголовке:** [mpack-common.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080)

Источник: [mpack-common.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080) · [mpack-common.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:411 (mpack: mpack_tag_make_ext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080)


<a id="method-capi_37ccd14beaa52601"></a>
## `mpack_tag_make_false`

Создает тег bool со значением false.

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_false ( void )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_false`](../document.lm2#L6392):**

```lm2
document\binary\mpack\mpack_tag_make_false()
```

**Реализация в заголовке:** [mpack-common.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

Источник: [mpack-common.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:322 (mpack: mpack_tag_make_false)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)


<a id="method-capi_debd1056f7a2c2dc"></a>
## `mpack_tag_make_int`

Создает подписанный тег int.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_int ( int64_t value )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_int`](../document.lm2#L2954):**

```lm2
document\binary\mpack\mpack_tag_make_int(input_value)
```

**Реализация в заголовке:** [mpack-common.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

Источник: [mpack-common.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943) · [mpack-common.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:330 (mpack: mpack_tag_make_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:2943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)


<a id="method-capi_fa7175142e48da1b"></a>
## `mpack_tag_make_map`

Создает тег карты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `uint32_t` | Число пар ключ–значение, объявленное или требуемое для этого контейнера MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_map ( uint32_t count )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_map`](../document.lm2#L7097):**

```lm2
document\binary\mpack\mpack_tag_make_map(input_count)
```

**Реализация в заголовке:** [mpack-common.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

Источник: [mpack-common.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085) · [mpack-common.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:382 (mpack: mpack_tag_make_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:7085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)


<a id="method-capi_c9bee7f0232b73dc"></a>
## `mpack_tag_make_nil`

Генерирует нулевой тег.

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_nil ( void )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_nil`](../document.lm2#L6398):**

```lm2
document\binary\mpack\mpack_tag_make_nil()
```

**Реализация в заголовке:** [mpack-common.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

Источник: [mpack-common.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:299 (mpack: mpack_tag_make_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)


<a id="method-capi_0c7a5455d2d7880a"></a>
## `mpack_tag_make_raw_double`

Генерирует тег double из необработанного uint64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_double ( double value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_double ( uint64_t value )
```

**Нативный результат:** `mpack_tag_t mpack_tag_make_double ( double value ) mpack_tag_t`.

**Форма вызова `mpack_tag_make_raw_double`:** Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [mpack-common.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364) · [Описание LMX: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399)

Источник: [mpack-common.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-363) · [Описание LMX: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399) · [mpack-common.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364) · [Описание LMX: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:364 (mpack: mpack_tag_make_raw_double)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364) · [Описание LMX: archives_mpack.lmx:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399)


<a id="method-capi_d228c55915d190b9"></a>
## `mpack_tag_make_raw_float`

Генерирует тег float из необработанного uint32_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint32_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_float ( float value ) MPACK_INLINE mpack_tag_t mpack_tag_make_raw_float ( uint32_t value )
```

**Нативный результат:** `mpack_tag_t mpack_tag_make_float ( float value ) mpack_tag_t`.

**Форма вызова `mpack_tag_make_raw_float`:** Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [mpack-common.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350) · [Описание LMX: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400)

Источник: [mpack-common.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-349) · [Описание LMX: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400) · [mpack-common.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350) · [Описание LMX: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:350 (mpack: mpack_tag_make_raw_float)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350) · [Описание LMX: archives_mpack.lmx:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400)


<a id="method-capi_9e5a20e66dc63617"></a>
## `mpack_tag_make_str`

Создает тег str.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_str ( uint32_t length )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_str`](../document.lm2#L7113):**

```lm2
document\binary\mpack\mpack_tag_make_str(input_length)
```

**Реализация в заголовке:** [mpack-common.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

Источник: [mpack-common.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101) · [mpack-common.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:390 (mpack: mpack_tag_make_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:7101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)


<a id="method-capi_7dff2d38203a9da4"></a>
## `mpack_tag_make_true`

Создает тег bool со значением true.

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_true ( void )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_true`](../document.lm2#L6404):**

```lm2
document\binary\mpack\mpack_tag_make_true()
```

**Реализация в заголовке:** [mpack-common.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

Источник: [mpack-common.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:314 (mpack: mpack_tag_make_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)


<a id="method-capi_0ad0428cfda1f04f"></a>
## `mpack_tag_make_uint`

Создает unsigned тег int.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_make_uint ( uint64_t value )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_make_uint`](../document.lm2#L7135):**

```lm2
document\binary\mpack\mpack_tag_make_uint(input_value)
```

**Реализация в заголовке:** [mpack-common.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

Источник: [mpack-common.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129) · [mpack-common.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:338 (mpack: mpack_tag_make_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)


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

**Форма вызова [`mpack_tag_map`](../document.lm2#L2924):**

```lm2
document\binary\mpack\mpack_tag_map(input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_map().

</details>

**Реализация в заголовке:** [mpack-common.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

Источник: [mpack-common.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-810) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914) · [mpack-common.h:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:811 (mpack: mpack_tag_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:2914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)


<a id="method-capi_20d93423fcb376bb"></a>
## `mpack_tag_map_count`

Получает количество пар ключ-значение в теге карты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_map_count ( mpack_tag_t * tag )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_tag_map_count`](../document.lm2#L6808):**

```lm2
document\binary\mpack\mpack_tag_map_count(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_map`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

см.: mpack_type_map

</details>

**Реализация в заголовке:** [mpack-common.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

Источник: [mpack-common.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:549 (mpack: mpack_tag_map_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)


<a id="method-capi_697b1e7ee1fb1eb2"></a>
## `mpack_tag_nil`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_nil ( void )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_nil`](../document.lm2#L6409):**

```lm2
document\binary\mpack\mpack_tag_nil()
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_nil().

</details>

**Реализация в заголовке:** [mpack-common.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

Источник: [mpack-common.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:762 (mpack: mpack_tag_nil)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)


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

**Реализация в заголовке:** [mpack-common.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521) · [Описание LMX: archives_mpack.lmx:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-407)

Источник: [mpack-common.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521) · [Описание LMX: archives_mpack.lmx:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-407)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:521 (mpack: mpack_tag_raw_double_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521) · [Описание LMX: archives_mpack.lmx:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-407)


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

**Реализация в заголовке:** [mpack-common.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499) · [Описание LMX: archives_mpack.lmx:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-408)

Источник: [mpack-common.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499) · [Описание LMX: archives_mpack.lmx:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-408)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:499 (mpack: mpack_tag_raw_float_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499) · [Описание LMX: archives_mpack.lmx:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-408)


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

**Форма вызова [`mpack_tag_str`](../document.lm2#L2938):**

```lm2
document\binary\mpack\mpack_tag_str(input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_str().

</details>

**Реализация в заголовке:** [mpack-common.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

Источник: [mpack-common.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928) · [mpack-common.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:816 (mpack: mpack_tag_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:2928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)


<a id="method-capi_525e780db4f15c6a"></a>
## `mpack_tag_str_length`

Получает длину в byte тега type str.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint32_t`.

```c
MPACK_INLINE uint32_t mpack_tag_str_length ( mpack_tag_t * tag )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mpack_tag_str_length`](../document.lm2#L6814):**

```lm2
document\binary\mpack\mpack_tag_str_length(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_str`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

см.: mpack_type_str

</details>

**Реализация в заголовке:** [mpack-common.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

Источник: [mpack-common.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:562 (mpack: mpack_tag_str_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:6778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)


<a id="method-capi_644e65908d26219e"></a>
## `mpack_tag_true`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mpack_tag_t`.

```c
MPACK_INLINE mpack_tag_t mpack_tag_true ( void )
```

**Нативный результат:** `mpack_tag_t`.

**Форма вызова [`mpack_tag_true`](../document.lm2#L6414):**

```lm2
document\binary\mpack\mpack_tag_true()
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_true().

</details>

**Реализация в заголовке:** [mpack-common.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

Источник: [mpack-common.h:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-771) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:772 (mpack: mpack_tag_true)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)


<a id="method-capi_36bb2744bc542fe2"></a>
## `mpack_tag_type`

Получает type тега.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `mpack_type_t`.

```c
MPACK_INLINE mpack_type_t mpack_tag_type ( mpack_tag_t * tag )
```

**Нативный результат:** `mpack_type_t`.

**Форма вызова [`mpack_tag_type`](../document.lm2#L6764):**

```lm2
document\binary\mpack\mpack_tag_type(input_tag)
```

**Реализация в заголовке:** [mpack-common.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758)

Источник: [mpack-common.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-429) · [Адаптер LMX: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758) · [mpack-common.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:432 (mpack: mpack_tag_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:6758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758)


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

**Форма вызова [`mpack_tag_uint`](../document.lm2#L7140):**

```lm2
document\binary\mpack\mpack_tag_uint(input_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tag_make_uint().

</details>

**Реализация в заголовке:** [mpack-common.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

Источник: [mpack-common.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-786) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129) · [mpack-common.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:787 (mpack: mpack_tag_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:7129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)


<a id="method-capi_7f439a9d3cd40603"></a>
## `mpack_tag_uint_value`

Получает unsigned целое значение тега type uint.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tag` | `@mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

**Тип результата LMX:** `uint64_t`.

```c
MPACK_INLINE uint64_t mpack_tag_uint_value ( mpack_tag_t * tag )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mpack_tag_uint_value`](../document.lm2#L6824):**

```lm2
document\binary\mpack\mpack_tag_uint_value(input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это утверждает, что type тега — `mpack_type_uint`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

предупреждение: это не преобразует подписанные и неподписанные теги! Положительное integer может храниться в теге как `mpack_type_int` или @ref mpack_type_uint. Сначала вы должны проверить type; это можно использовать только в том случае, если type `mpack_type_uint`.

см.: mpack_type_uint

</details>

**Реализация в заголовке:** [mpack-common.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818)

Источник: [mpack-common.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818) · [mpack-common.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:479 (mpack: mpack_tag_uint_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818)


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

**Форма вызова [`mpack_track_bytes`](../document.lm2#L4927):**

```lm2
document\binary\mpack\mpack_track_bytes(input_track input_read input_count)
```

**Реализация C:** [mpack-common.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-528)

Источник: [mpack-common.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4918)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1146 (mpack: mpack_track_bytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4918)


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

**Форма вызова [`mpack_track_check_empty`](../document.lm2#L6834):**

```lm2
document\binary\mpack\mpack_track_check_empty(input_track)
```

**Реализация C:** [mpack-common.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-581)

Источник: [mpack-common.h:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1148) · [Адаптер LMX: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6829)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1148 (mpack: mpack_track_check_empty)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1148) · [Адаптер LMX: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6829)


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

**Форма вызова [`mpack_track_destroy`](../document.lm2#L4896):**

```lm2
document\binary\mpack\mpack_track_destroy(input_track input_cancel)
```

**Реализация C:** [mpack-common.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-589)

Источник: [mpack-common.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:4888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4888)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1149 (mpack: mpack_track_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1149) · [Адаптер LMX: document.lm2:4888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4888)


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

**Форма вызова [`mpack_track_element`](../document.lm2#L4907):**

```lm2
document\binary\mpack\mpack_track_element(input_track input_read)
```

**Реализация C:** [mpack-common.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-508)

Источник: [mpack-common.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4900)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1144 (mpack: mpack_track_element)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4900)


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

**Форма вызова [`mpack_track_grow`](../document.lm2#L6839):**

```lm2
document\binary\mpack\mpack_track_grow(input_track)
```

**Реализация C:** [mpack-common.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-376)

Источник: [mpack-common.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1139) · [Адаптер LMX: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6829)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1139 (mpack: mpack_track_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1139) · [Адаптер LMX: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6829)


<a id="method-capi_08a69a416692ac63"></a>
## `mpack_track_init`

кажется разумным числом. мы растем за счет удвоения, и его длина должна быть равна максимальной глубине сообщения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_init ( mpack_track_t * track )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_init`](../document.lm2#L6846):**

```lm2
document\binary\mpack\mpack_track_init(input_track)
```

**Реализация C:** [mpack-common.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-367)

Источник: [mpack-common.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-362) · [mpack-common.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1138) · [Адаптер LMX: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6829)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1138 (mpack: mpack_track_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1138) · [Адаптер LMX: document.lm2:6829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6829)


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

**Форма вызова [`mpack_track_peek_element`](../document.lm2#L4913):**

```lm2
document\binary\mpack\mpack_track_peek_element(input_track input_read)
```

**Реализация C:** [mpack-common.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-483)

Источник: [mpack-common.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4900)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1145 (mpack: mpack_track_peek_element)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1145) · [Адаптер LMX: document.lm2:4900](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4900)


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

**Форма вызова [`mpack_track_pop`](../document.lm2#L4856):**

```lm2
document\binary\mpack\mpack_track_pop(input_track input_type)
```

**Реализация C:** [mpack-common.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-475)

Источник: [mpack-common.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1142) · [Адаптер LMX: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4849)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1142 (mpack: mpack_track_pop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1142) · [Адаптер LMX: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4849)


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

**Форма вызова [`mpack_track_pop_builder`](../document.lm2#L4862):**

```lm2
document\binary\mpack\mpack_track_pop_builder(input_track input_type)
```

**Реализация C:** [mpack-common.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-479)

Источник: [mpack-common.h:1143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1143) · [Адаптер LMX: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4849)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1143 (mpack: mpack_track_pop_builder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1143) · [Адаптер LMX: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4849)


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

**Форма вызова [`mpack_track_push`](../document.lm2#L4883):**

```lm2
document\binary\mpack\mpack_track_push(input_track input_type input_count)
```

**Реализация C:** [mpack-common.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-392)

Источник: [mpack-common.h:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:4874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4874)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1140 (mpack: mpack_track_push)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1140) · [Адаптер LMX: document.lm2:4874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4874)


<a id="method-capi_d5d14000b42250bf"></a>
## `mpack_track_push_builder`

TODO дедупликация этого

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `track` | `@mpack_track_t` | Состояние учёта вложенных контейнеров MessagePack и их оставшегося содержимого. † |
| `type` | `mpack_type_t` | Тип контейнера или данных MessagePack, состояние открытия/закрытия которого отслеживается. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_track_push_builder ( mpack_track_t * track , mpack_type_t type )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_track_push_builder`](../document.lm2#L4869):**

```lm2
document\binary\mpack\mpack_track_push_builder(input_track input_type)
```

**Реализация C:** [mpack-common.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-413)

Источник: [mpack-common.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-412) · [mpack-common.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1141) · [Адаптер LMX: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4849)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1141 (mpack: mpack_track_push_builder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1141) · [Адаптер LMX: document.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4849)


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

**Форма вызова [`mpack_track_str_bytes_all`](../document.lm2#L4934):**

```lm2
document\binary\mpack\mpack_track_str_bytes_all(input_track input_read input_count)
```

**Реализация C:** [mpack-common.c:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-561)

Источник: [mpack-common.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4918)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1147 (mpack: mpack_track_str_bytes_all)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1147) · [Адаптер LMX: document.lm2:4918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4918)


<a id="method-capi_ea234ce4878c7653"></a>
## `mpack_tree_context`

Возвращает пользовательский context для callback дерева.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `@`.

```c
MPACK_INLINE void * mpack_tree_context ( mpack_tree_t * tree )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_tree_context`](../document.lm2#L6903):**

```lm2
document\binary\mpack\mpack_tree_context(input_tree)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_tree_set_context
см.: mpack_tree_init_stream

</details>

**Реализация в заголовке:** [mpack-node.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6897)

Источник: [mpack-node.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6897) · [mpack-node.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6897)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:549 (mpack: mpack_tree_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6897)


<a id="method-capi_d82bd3f9b9389285"></a>
## `mpack_tree_destroy`

Уничтожает дерево.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_tree_destroy ( mpack_tree_t * tree )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_tree_destroy`](../document.lm2#L6857):**

```lm2
document\binary\mpack\mpack_tree_destroy(input_tree)
```

**Реализация C:** [mpack-node.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1218)

Источник: [mpack-node.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851) · [mpack-node.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:529 (mpack: mpack_tree_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851)


<a id="method-capi_4ff9db1471756334"></a>
## `mpack_tree_error`

Возвращает состояние ошибки дерева.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_tree_error ( mpack_tree_t * tree )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_tree_error`](../document.lm2#L6863):**

```lm2
document\binary\mpack\mpack_tree_error(input_tree)
```

**Реализация в заголовке:** [mpack-node.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851)

Источник: [mpack-node.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-505) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851) · [mpack-node.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:508 (mpack: mpack_tree_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:6851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6851)


<a id="method-capi_8e68a095e8fb8e30"></a>
## `mpack_tree_flag_error`

Помещает дерево в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_tree_flag_error ( mpack_tree_t * tree , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_flag_error`](../document.lm2#L5008):**

```lm2
document\binary\mpack\mpack_tree_flag_error(input_tree input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

Если дерево уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

</details>

**Реализация C:** [mpack-node.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1233)

Источник: [mpack-node.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5001) · [mpack-node.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5001)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:593 (mpack: mpack_tree_flag_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5001)


<a id="method-capi_b5f4785bd744c09f"></a>
## `mpack_tree_init`

Устарело.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `const: @char` | Байты MessagePack, из которых будет разобрано дерево. † |
| `length` | `size_t` | Длина входных данных дерева в байтах. † |

```c
MPACK_INLINE void mpack_tree_init ( mpack_tree_t * tree , const char * data , size_t length )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init`](../document.lm2#L4948):**

```lm2
document\binary\mpack\mpack_tree_init(input_tree input_data input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tree_init_data().

</details>

**Реализация в заголовке:** [mpack-node.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939)

Источник: [mpack-node.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939) · [mpack-node.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:325 (mpack: mpack_tree_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939)


<a id="method-capi_b9db04ab02eec767"></a>
## `mpack_tree_init_data`

Инициализирует анализатор дерева с заданными данными.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `const: @char` | Байты MessagePack, из которых будет разобрано дерево. † |
| `length` | `size_t` | Длина входных данных дерева в байтах. † |

```c
void mpack_tree_init_data ( mpack_tree_t * tree , const char * data , size_t length )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_data`](../document.lm2#L4956):**

```lm2
document\binary\mpack\mpack_tree_init_data(input_tree input_data input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При необходимости настройте дерево, затем вызовите mpack_tree_parse() для его анализа. Дерево будет выделять страницы узлов по мере необходимости и освобождать их при уничтожении.

Дерево необходимо уничтожить с помощью mpack_tree_destroy().

Любые datatype string или blob ссылаются на исходные данные, поэтому данный pointer данных должен оставаться действительным до тех пор, пока дерево не будет уничтожено.

</details>

**Реализация C:** [mpack-node.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1019)

Источник: [mpack-node.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939) · [mpack-node.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:318 (mpack: mpack_tree_init_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:4939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4939)


<a id="method-capi_ed9fb60c06aea73e"></a>
## `mpack_tree_init_error`

Инициализирует дерево MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для другой function <tt>mpack_tree_init*()</tt> , установка которой может привести к сбою.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_tree_init_error ( mpack_tree_t * tree , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_error`](../document.lm2#L5016):**

```lm2
document\binary\mpack\mpack_tree_init_error(input_tree input_error)
```

**Реализация C:** [mpack-node.c:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1063)

Источник: [mpack-node.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5001) · [mpack-node.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5001)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:379 (mpack: mpack_tree_init_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:5001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5001)


<a id="method-capi_89b5ec8723c3ebc8"></a>
## `mpack_tree_init_file`

Устарело.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево для инициализации |
| `filename` | `const: @char` | Имя файла, переданное в fopen() для чтения файла. |
| `max_bytes` | `size_t` | Максимальный размер загружаемого файла или 0 для неограниченного размера. |

```c
MPACK_INLINE void mpack_tree_init_file ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_file`](../document.lm2#L4969):**

```lm2
document\binary\mpack\mpack_tree_init_file(input_tree input_filename input_max_bytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_tree_init_filename().

</details>

**Реализация в заголовке:** [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960)

Источник: [mpack-node.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960) · [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960) · [mpack-node.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960) · [mpack-node.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:400 (mpack: mpack_tree_init_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960)


<a id="method-capi_e000073b4aad11ac"></a>
## `mpack_tree_init_filename`

Инициализирует дерево для анализа данного файла. Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево для инициализации |
| `filename` | `const: @char` | Имя файла, переданное в fopen() для чтения файла. |
| `max_bytes` | `size_t` | Максимальный размер загружаемого файла или 0 для неограниченного размера. |

```c
void mpack_tree_init_filename ( mpack_tree_t * tree , const char * filename , size_t max_bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_filename`](../document.lm2#L4978):**

```lm2
document\binary\mpack\mpack_tree_init_filename(input_tree input_filename input_max_bytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Файл открывается, полностью загружается в memory и закрывается до возврата этого вызова.

</details>

**Реализация C:** [mpack-node.c:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1203)

Источник: [mpack-node.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960) · [mpack-node.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:393 (mpack: mpack_tree_init_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-393) · [Адаптер LMX: document.lm2:4960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4960)


<a id="method-capi_93e2e3aadc3dcf0d"></a>
## `mpack_tree_init_pool`

Инициализирует анализатор дерева с заданными данными, используя заданный пул данных узла для хранения результатов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |
| `data` | `const: @char` | Байты MessagePack, из которых будет разобрано дерево. † |
| `length` | `size_t` | Длина входных данных дерева в байтах. † |
| `node_pool` | `@mpack_node_data_t` | Предоставленный вызывающей стороной массив записей узлов для хранения разобранного дерева. † |
| `node_pool_count` | `size_t` | Количество элементов `node_pool`. † |

```c
void mpack_tree_init_pool ( mpack_tree_t * tree , const char * data , size_t length , mpack_node_data_t * node_pool , size_t node_pool_count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_pool`](../document.lm2#L4996):**

```lm2
document\binary\mpack\mpack_tree_init_pool(input_tree input_data input_length input_node_pool input_node_pool_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При необходимости настройте дерево, затем вызовите mpack_tree_parse() для его анализа.

Если данные не помещаются в пул, в дереве будет помечен флаг `mpack_error_too_big`.

Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

</details>

**Реализация C:** [mpack-node.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1039)

Источник: [mpack-node.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:4983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4983) · [mpack-node.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:4983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4983)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:371 (mpack: mpack_tree_init_pool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:4983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-4983)


<a id="method-capi_4e18b47ce8fa9e08"></a>
## `mpack_tree_init_stdfile`

Инициализирует дерево для анализа данного libc FILE. Это можно использовать для чтения со стандартного ввода или из файла, открытого отдельно.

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

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_stdfile`](../document.lm2#L5088):**

```lm2
document\binary\mpack\mpack_tree_init_stdfile(input_tree input_stdfile input_max_bytes input_close_when_done)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Дерево должно быть уничтожено с помощью mpack_tree_destroy(), даже если анализ не удался.

FILE полностью загружается в memory (и закрывается, если требуется) до возврата этого вызова.

предупреждение: дерево прочитает все данные в FILE перед их анализом. Если это используется на стандартном вводе, parser будет блокироваться до тех пор, пока не закроется, даже если в него было записано полное сообщение!

</details>

**Реализация C:** [mpack-node.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1193)

Источник: [mpack-node.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:5075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5075) · [mpack-node.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:5075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5075)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:424 (mpack: mpack_tree_init_stdfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:5075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5075)


<a id="method-capi_2428ea94225aa229"></a>
## `mpack_tree_init_stream`

Инициализирует анализатор дерева из неограниченного stream или stream неизвестной длины.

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

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_init_stream`](../document.lm2#L5046):**

```lm2
document\binary\mpack\mpack_tree_init_stream(input_tree input_read_fn input_context input_max_message_size input_max_message_nodes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Анализатор можно использовать для чтения одного сообщения из stream неизвестной длины или нескольких сообщений из неограниченного stream, что позволяет использовать его для связи RPC. Вызовите `mpack_tree_parse`() для анализа сообщения из блокирующего stream или `mpack_tree_try_parse`() для неблокирующего stream.

stream будет использовать расширяемый внутренний buffer для хранения самого последнего сообщения, а также выделенные страницы узлов для дерева синтаксического анализа.

В этой function должны быть указаны максимальные допуски на размер сообщения и количество узлов (поскольку stream не ограничен). Их можно изменить позже с помощью mpack_tree_set_limits().

mpack_node_data_t  для размера узлов.

см.: mpack_tree_read_t
см.: mpack_reader_context()

</details>

**Реализация C:** [mpack-node.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1072)

Источник: [mpack-node.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:5033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5033) · [mpack-node.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:5033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5033)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:356 (mpack: mpack_tree_init_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:5033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5033)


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

**Форма вызова [`mpack_tree_missing_node`](../document.lm2#L6872):**

```lm2
document\binary\mpack\mpack_tree_missing_node(input_tree)
```

**Реализация в заголовке:** [mpack-node.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

Источник: [mpack-node.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:292 (mpack: mpack_tree_missing_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)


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

**Форма вызова [`mpack_tree_nil_node`](../document.lm2#L6877):**

```lm2
document\binary\mpack\mpack_tree_nil_node(input_tree)
```

**Реализация в заголовке:** [mpack-node.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

Источник: [mpack-node.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:288 (mpack: mpack_tree_nil_node)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)


<a id="method-capi_eef4ec5a7dc3f07d"></a>
## `mpack_tree_parse`

Анализирует сообщение MessagePack в дереве immutable узлов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

```c
void mpack_tree_parse ( mpack_tree_t * tree )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_parse`](../document.lm2#L6922):**

```lm2
document\binary\mpack\mpack_tree_parse(input_tree)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В случае успеха корневой узел будет доступен под именем `mpack_tree_root`().
В противном случае будет отмечена соответствующая ошибка.

Его можно вызывать повторно для анализа серии сообщений из источника данных. При этом все предыдущие узлы этого дерева и их содержимое (включая корневой узел) становятся недействительными.

Если это вызывается с stream (см. `mpack_tree_init_stream`()), stream должен блокироваться до тех пор, пока данные не станут доступны. (В противном случае, если это вызывается в неблокирующем stream, синтаксический анализ завершится с ошибкой `mpack_error_io`, когда function заполнения вернет 0.)

Невозможно восстановить дерево в состоянии ошибки. Его необходимо уничтожить.

</details>

**Реализация C:** [mpack-node.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-939)

Источник: [mpack-node.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6917) · [mpack-node.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6917)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:470 (mpack: mpack_tree_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:6917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6917)


<a id="method-capi_f8e99d1f938a5226"></a>
## `mpack_tree_root`

Возвращает корневой узел дерева, если дерево не находится в состоянии ошибки. В противном случае возвращает нулевой узел.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `mpack_node_t`.

```c
mpack_node_t mpack_tree_root ( mpack_tree_t * tree )
```

**Нативный результат:** `mpack_node_t`.

**Форма вызова [`mpack_tree_root`](../document.lm2#L6883):**

```lm2
document\binary\mpack\mpack_tree_root(input_tree)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_tree_parse() никогда не вызывался, дерево подтвердит.

Древовидные function

предупреждение: перед вызовом этого метода необходимо вызвать mpack_tree_parse(). Если

</details>

**Реализация C:** [mpack-node.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-993)

Источник: [mpack-node.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-989) · [mpack-node.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867) · [mpack-node.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:503 (mpack: mpack_tree_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-503) · [Адаптер LMX: document.lm2:6867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)


<a id="method-capi_c805ded352b63f2f"></a>
## `mpack_tree_set_context`

Устанавливает пользовательский pointer для передачи в callback дерева, такие как демонтаж.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево MPack. |
| `context` | `@` | Пользовательские данные для передачи в callback дерева. |

```c
MPACK_INLINE void mpack_tree_set_context ( mpack_tree_t * tree , void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_set_context`](../document.lm2#L5070):**

```lm2
document\binary\mpack\mpack_tree_set_context(input_tree input_context)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_reader_context()

</details>

**Реализация в заголовке:** [mpack-node.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5063)

Источник: [mpack-node.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5063) · [mpack-node.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5063)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:539 (mpack: mpack_tree_set_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:5063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5063)


<a id="method-capi_7c545f350576b7e9"></a>
## `mpack_tree_set_error_handler`

Устанавливает function ошибки, которая будет вызываться, когда в дереве отмечена ошибка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево MPack. |
| `error_fn` | `mpack_tree_error_t` | function, вызываемая при обнаружении ошибки в дереве. |

```c
MPACK_INLINE void mpack_tree_set_error_handler ( mpack_tree_t * tree , mpack_tree_error_t error_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_set_error_handler`](../document.lm2#L5028):**

```lm2
document\binary\mpack\mpack_tree_set_error_handler(input_tree input_error_fn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно это следует использовать с mpack_tree_set_context() для регистрации пользовательского pointer для передачи function ошибки.

См. определение mpack_tree_error_t для получения дополнительной информации о том, что вы можете сделать с помощью callback при ошибке.

см.: mpack_tree_error_t

</details>

**Реализация в заголовке:** [mpack-node.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5021)

Источник: [mpack-node.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-553) · [Адаптер LMX: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5021) · [mpack-node.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5021)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:566 (mpack: mpack_tree_set_error_handler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5021)


<a id="method-capi_cffb990a5e1d2993"></a>
## `mpack_tree_set_limits`

Устанавливает максимальный размер byte и максимальное количество узлов, разрешенных для одного сообщения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | parser дерева |
| `max_message_size` | `size_t` | Максимальный размер сообщения в byte |
| `max_message_nodes` | `size_t` | Максимальное количество узлов в сообщении. См. |

```c
void mpack_tree_set_limits ( mpack_tree_t * tree , size_t max_message_size , size_t max_message_nodes )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_set_limits`](../document.lm2#L5116):**

```lm2
document\binary\mpack\mpack_tree_set_limits(input_tree input_max_message_size input_max_message_nodes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

По умолчанию используется SIZE_MAX (без ограничений), если не вызывается `mpack_tree_init_stream`() (где требуются максимальные значения).

Если используется пул узлов, предел узлов равен меньшему из этого предела и размера пула.

mpack_node_data_t для размера узлов.

</details>

**Реализация C:** [mpack-node.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1089)

Источник: [mpack-node.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:5107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5107) · [mpack-node.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:5107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5107)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:450 (mpack: mpack_tree_set_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-450) · [Адаптер LMX: document.lm2:5107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5107)


<a id="method-capi_c2bc267336e27c1a"></a>
## `mpack_tree_set_teardown`

Устанавливает function удаления, которая будет вызываться при уничтожении дерева.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево MPack. |
| `teardown` | `mpack_tree_teardown_t` | function, вызываемая при уничтожении дерева. |

```c
MPACK_INLINE void mpack_tree_set_teardown ( mpack_tree_t * tree , mpack_tree_teardown_t teardown )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_tree_set_teardown`](../document.lm2#L5058):**

```lm2
document\binary\mpack\mpack_tree_set_teardown(input_tree input_teardown)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно это следует использовать с mpack_tree_set_context() для регистрации пользовательского pointer для передачи function удаления.

</details>

**Реализация в заголовке:** [mpack-node.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5051)

Источник: [mpack-node.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-570) · [Адаптер LMX: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5051) · [mpack-node.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5051)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:579 (mpack: mpack_tree_set_teardown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5051)


<a id="method-capi_a5ac14d4475c244a"></a>
## `mpack_tree_size`

Возвращает размер текущего проанализированного сообщения в byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_tree_size ( mpack_tree_t * tree )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_tree_size`](../document.lm2#L6913):**

```lm2
document\binary\mpack\mpack_tree_size(input_tree)
```

<a id="worked-capi_a5ac14d4475c244a"></a>
**Пример на LMX · `mpack_tree_size`**

Сравним результат `mpack_tree_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := document\binary\mpack\mpack_tree_size(tree)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Если в buffer есть что-то после object MessagePack, это можно использовать для его поиска.

Это значение равно нулю, если во время анализа дерева произошла ошибка (поскольку часть данных, которую занимает первый полный object, не может быть определена, если данные недействительны или повреждены).

</details>

**Реализация в заголовке:** [mpack-node.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6907)

Источник: [mpack-node.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6907) · [mpack-node.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6907)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:522 (mpack: mpack_tree_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6907)


<a id="method-capi_b06c3d134583060c"></a>
## `mpack_tree_try_parse`

Пытается проанализировать сообщение MessagePack из неблокирующего stream в дерево immutable узлов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tree` | `@mpack_tree_t` | Дерево разобранного сообщения MessagePack и его узлов. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_tree_try_parse ( mpack_tree_t * tree )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_tree_try_parse`](../document.lm2#L6893):**

```lm2
document\binary\mpack\mpack_tree_try_parse(input_tree)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В дерево в mpack_tree_init_stream() должна быть передана неблокирующая function чтения.

Если это возвращает true, сообщение доступно в mpack_tree_root(). Узлы дерева и данные будут действительны до следующего запуска анализа.

Если это возвращает false, сообщение недоступно, поскольку либо еще недостаточно данных, либо произошла ошибка. Вы должны проверять дерево на наличие ошибок всякий раз, когда это возвращает false. Если ошибки нет, попробуйте еще раз позже, когда будет доступно больше данных. (Вам потребуется выбрать()/poll() для базового socket или использовать какой-либо другой асинхронный механизм, чтобы определить, когда у него есть данные.)

Невозможно восстановить дерево в состоянии ошибки. Его необходимо уничтожить.

см.: mpack_tree_init_stream()

</details>

**Реализация C:** [mpack-node.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-970)

Источник: [mpack-node.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-472) · [Адаптер LMX: document.lm2:6887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6887) · [mpack-node.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:6887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6887)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:494 (mpack: mpack_tree_try_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-494) · [Адаптер LMX: document.lm2:6887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6887)


<a id="method-capi_fc0210441f572c98"></a>
## `mpack_type_to_string`

Преобразует type MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `mpack_type_t` | Категория значения MessagePack, для которой требуется текстовое имя. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mpack_type_to_string ( mpack_type_t type )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mpack_type_to_string`](../document.lm2#L6311):**

```lm2
document\binary\mpack\mpack_type_to_string(input_type)
```

**Реализация C:** [mpack-common.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-52)

Источник: [mpack-common.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:6305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6305) · [mpack-common.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:6305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6305)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:214 (mpack: mpack_type_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:6305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6305)


<a id="method-capi_bbbb000d8d92d23f"></a>
## `mpack_utf8_check`

Возвращает true, если заданная string UTF-8  действительна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_utf8_check ( const char * str , size_t bytes )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_utf8_check`](../document.lm2#L2992):**

```lm2
document\binary\mpack\mpack_utf8_check(input_str input_bytes)
```

**Реализация C:** [mpack-common.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-691)

Источник: [mpack-common.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977) · [mpack-common.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1167 (mpack: mpack_utf8_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977)


<a id="method-capi_cb79da0415c2c689"></a>
## `mpack_utf8_check_no_null`

Возвращает true, если заданная string UTF-8  действительна и не содержит нулевых символов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool mpack_utf8_check_no_null ( const char * str , size_t bytes )
```

**Нативный результат:** `bool`.

**Форма вызова [`mpack_utf8_check_no_null`](../document.lm2#L2999):**

```lm2
document\binary\mpack\mpack_utf8_check_no_null(input_str input_bytes)
```

**Реализация C:** [mpack-common.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-695)

Источник: [mpack-common.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1169) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977) · [mpack-common.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1172) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1172 (mpack: mpack_utf8_check_no_null)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1172) · [Адаптер LMX: document.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2977)


<a id="method-capi_f0839668df1a57fa"></a>
## `mpack_write`

Универсальные средства записи C++ для примитивных значений

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

**Тип результата LMX:** `MPACK_EXTERN_C_END_void`.

```c
MPACK_EXTERN_C_END MPACK_INLINE void mpack_write ( mpack_writer_t * writer , int8_t value )
```

**Нативный результат:** `MPACK_EXTERN_C_END void`.

**Форма вызова [`mpack_write`](../document.lm2#L5351):**

```lm2
document\binary\mpack\mpack_write(input_writer input_value)
```

<details>
<summary>Реализация в заголовке — варианты исходников (13)</summary>

- [mpack-writer.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1189) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1193) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1197) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1201) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1205) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1209) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1213) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1217) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1221) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1225) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1229) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)
- [mpack-writer.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1233) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)

</details>

Источник: [mpack-writer.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1176) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343) · [mpack-writer.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5343)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41bdf82b81018ad8"></a>
## `mpack_write_bin`

Записывает двоичный объект.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `data` | `const: @char` | Байты данных для записи через writer MessagePack. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_bin ( mpack_writer_t * writer , const char * data , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_bin`](../document.lm2#L5225):**

```lm2
document\binary\mpack\mpack_write_bin(input_writer input_data input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для потоковой передачи двоичного объекта по частям используйте вместо этого mpack_start_bin().

Вам не следует вызывать mpack_finish_bin() после этого вызова; это выполняет как старт, так и финиш.

</details>

**Реализация C:** [mpack-writer.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1303)

Источник: [mpack-writer.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-930) · [Адаптер LMX: document.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5216) · [mpack-writer.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5216)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)

<a id="scenario-data_mpack_binary"></a>
**Сохранить нулевой байт в бинарном значении**

Бинарное значение MessagePack получает явную длину. Поэтому последовательность A, ноль, B, ! сохраняется целиком, хотя строковые функции остановились бы на втором байте.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/mpack.lm2"

MpackBinary:
    return: int
    run:
        []char: payloadBytes := "A\0B!\0"
        const: @char: payload := @payloadBytes[0]
        document\binary\mpack\mpack_writer_t: writer
        document\binary\mpack\mpack_tree_t: tree
        @char: data := 0
        size_t: bytes := 0
        document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
        document\binary\mpack_write_bin(@writer, payload, 4)
        Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
        document\binary\mpack_tree_init_data(@tree, data, bytes)
        document\binary\mpack_tree_parse(@tree)
        Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
        document\binary\mpack\mpack_node_t: value := document\binary\mpack_tree_root(@tree)
        Standard\assert(document\binary\mpack_node_bin_size(value) = 4)
        Standard\assert(Standard\memcmp(document\binary\mpack_node_bin_data(value), payload, 4) = 0)
        Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
        Standard\free(data)
        Standard\puts("binary bytes: 4, zero preserved")
        return: 0
```

После чтения размер снова равен 4, а побайтовое сравнение подтверждает совпадение всей последовательности. Дерево чтения удаляем до освобождения закодированных данных.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_binary.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_835683f852b2a7d8"></a>
## `mpack_write_bool`

Записывает boolean значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `native_bool` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_bool ( mpack_writer_t * writer , bool value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_bool`](../document.lm2#L5540):**

```lm2
document\binary\mpack\mpack_write_bool(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-648)

Источник: [mpack-writer.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-618) · [Адаптер LMX: document.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5533) · [mpack-writer.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5533)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_82bdb2ab5af035be"></a>
## `mpack_write_bytes`

Записывает часть byte для string, двоичного объекта или type расширения, который был открыт mpack_write_tag() или одной из function mpack_start_*().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `data` | `const: @char` | Байты данных для записи через writer MessagePack. † |
| `count` | `size_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_bytes ( mpack_writer_t * writer , const char * data , size_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_bytes`](../document.lm2#L5211):**

```lm2
document\binary\mpack\mpack_write_bytes(input_writer input_data input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Его можно вызывать несколько раз для записи данных порциями, если общее количество записанных byte соответствует счетчику, указанному при запуске составного type.

По завершении необходимо вызвать соответствующую function mpack_finish_*().

Чтобы сразу записать целую string, двоичный объект или type расширения, используйте вместо этого одну из function mpack_write_*().

см.: mpack_write_tag()
см.: mpack_start_str()
см.: mpack_start_bin()
см.: mpack_start_ext()
см.: mpack_finish_str()
см.: mpack_finish_bin()
см.: mpack_finish_ext()
см.: mpack_finish_type()

</details>

**Реализация C:** [mpack-writer.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1319)

Источник: [mpack-writer.h:1000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1000) · [Адаптер LMX: document.lm2:5201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5201) · [mpack-writer.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1022) · [Адаптер LMX: document.lm2:5201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5201)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b07f3659922b6d07"></a>
## `mpack_write_cstr`

Записывает string, завершающуюся нулем. (Нулевой терминатор не записывается.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_cstr ( mpack_writer_t * writer , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_cstr`](../document.lm2#L5128):**

```lm2
document\binary\mpack\mpack_write_cstr(input_writer input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8_cstr(), особенно если вы будете читать его как UTF-8.

. Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

</details>

**Реализация C:** [mpack-writer.c:1325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1325)

Источник: [mpack-writer.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-874) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121) · [mpack-writer.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7fa961f4f87b4eae"></a>
## `mpack_write_cstr_or_nil`

Записывает string с нулевым завершением или нулевой узел, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_cstr_or_nil`](../document.lm2#L5136):**

```lm2
document\binary\mpack\mpack_write_cstr_or_nil(input_writer input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8_cstr_or_nil(), особенно если вы будете читать его как UTF-8.

. Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

</details>

**Реализация C:** [mpack-writer.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1333)

Источник: [mpack-writer.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-887) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121) · [mpack-writer.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-899) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7442950fa35fd528"></a>
## `mpack_write_double`

Пишет double.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `double` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_double ( mpack_writer_t * writer , double value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_double`](../document.lm2#L5258):**

```lm2
document\binary\mpack\mpack_write_double(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1084)

Источник: [mpack-writer.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-611) · [Адаптер LMX: document.lm2:5251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5251) · [mpack-writer.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:5251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2229d4f1c281bfe2"></a>
## `mpack_write_ext`

Записывает type расширения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `exttype` | `int8_t` | Знаковый идентификатор типа расширения, записываемый вместе с данными. † |
| `data` | `const: @char` | Байты данных для записи через writer MessagePack. † |
| `count` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_ext ( mpack_writer_t * writer , int8_t exttype , const char * data , uint32_t count )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_ext`](../document.lm2#L5378):**

```lm2
document\binary\mpack\mpack_write_ext(input_writer input_exttype input_data input_count)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для потоковой передачи BLOB-объекта расширения частями используйте вместо этого mpack_start_ext().

type расширений [0, 127] a доступны для type, специфичных для приложения. type расширений [-128, -1] a зарезервированы для будущих расширений MessagePack.

Вам не следует вызывать mpack_finish_ext() после этого вызова; это выполняет как старт, так и финиш.

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-writer.c:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1311)

Источник: [mpack-writer.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:5367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5367) · [mpack-writer.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-954) · [Адаптер LMX: document.lm2:5367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5367)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f67947729fefdee6"></a>
## `mpack_write_false`

Записывает boolean значение со значением false.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_write_false ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_false`](../document.lm2#L7024):**

```lm2
document\binary\mpack\mpack_write_false(input_writer)
```

**Реализация C:** [mpack-writer.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-656)

Источник: [mpack-writer.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-625) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_3e6baab94dd58df6"></a>
## `mpack_write_float`

Пишет float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `float` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_float ( mpack_writer_t * writer , float value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_float`](../document.lm2#L5270):**

```lm2
document\binary\mpack\mpack_write_float(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1072)

Источник: [mpack-writer.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:5263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5263) · [mpack-writer.h:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-604) · [Адаптер LMX: document.lm2:5263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5263)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e47410e655b94d05"></a>
## `mpack_write_i16`

Записывает 16-битное integer в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int16_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i16 ( mpack_writer_t * writer , int16_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i16`](../document.lm2#L5282):**

```lm2
document\binary\mpack\mpack_write_i16(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-986)

Источник: [mpack-writer.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:5275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5275) · [mpack-writer.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-563) · [Адаптер LMX: document.lm2:5275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5275)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c1eafd5678fd8bab"></a>
## `mpack_write_i32`

Записывает 32-битное integer в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int32_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i32 ( mpack_writer_t * writer , int32_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i32`](../document.lm2#L5294):**

```lm2
document\binary\mpack\mpack_write_i32(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1008)

Источник: [mpack-writer.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:5287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5287) · [mpack-writer.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:5287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5287)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_a9a9b202f7e51c5b"></a>
## `mpack_write_i64`

Записывает 64-битное integer в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i64 ( mpack_writer_t * writer , int64_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i64`](../document.lm2#L5317):**

```lm2
document\binary\mpack\mpack_write_i64(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1034)

Источник: [mpack-writer.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-568) · [Адаптер LMX: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5310) · [mpack-writer.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-569) · [Адаптер LMX: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0fce32f512f6b486"></a>
## `mpack_write_i8`

Записывает 8-битное integer в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_i8 ( mpack_writer_t * writer , int8_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_i8`](../document.lm2#L5362):**

```lm2
document\binary\mpack\mpack_write_i8(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-972)

Источник: [mpack-writer.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-559) · [Адаптер LMX: document.lm2:5355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5355) · [mpack-writer.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-560) · [Адаптер LMX: document.lm2:5355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5355)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_0bd2ec2bd48cd56d"></a>
## `mpack_write_int`

Записывает integer в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `int64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE void mpack_write_int ( mpack_writer_t * writer , int64_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_int`](../document.lm2#L5324):**

```lm2
document\binary\mpack\mpack_write_int(input_writer input_value)
```

**Реализация в заголовке:** [mpack-writer.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5310)

Источник: [mpack-writer.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-571) · [Адаптер LMX: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5310) · [mpack-writer.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:5310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b53f1222a57a609b"></a>
## `mpack_write_kv`

Универсальная запись C++ для пар ключ-значение

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `key` | `const: @char` | Строковый ключ с завершающим нулём, записываемый перед соответствующим значением. † |
| `value` | `int8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE void mpack_write_kv ( mpack_writer_t * writer , const char * key , int8_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_kv`](../document.lm2#L5183):**

```lm2
document\binary\mpack\mpack_write_kv(input_writer input_key input_value)
```

<details>
<summary>Реализация в заголовке — варианты исходников (13)</summary>

- [mpack-writer.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1244) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1249) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1254) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1259) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1264) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1269) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1274) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1279) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1284) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1289) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1294) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)
- [mpack-writer.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1299) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)

</details>

Источник: [mpack-writer.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1237) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174) · [mpack-writer.h:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5174)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cefc3dba276d9ec8"></a>
## `mpack_write_nil`

Пишет ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_write_nil ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_nil`](../document.lm2#L7030):**

```lm2
document\binary\mpack\mpack_write_nil(input_writer)
```

**Реализация C:** [mpack-writer.c:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-644)

Источник: [mpack-writer.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-628) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_23fd96a6c4aba9f1"></a>
## `mpack_write_object_bytes`

Напишите предварительно закодированный object пакета сообщений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `data` | `const: @char` | Готовый объект в кодировке MessagePack для прямого копирования в выходной поток. † |
| `bytes` | `size_t` | Объём данных в байтах. † |

```c
void mpack_write_object_bytes ( mpack_writer_t * writer , const char * data , size_t bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_object_bytes`](../document.lm2#L5197):**

```lm2
document\binary\mpack\mpack_write_object_bytes(input_writer input_data input_bytes)
```

**Реализация C:** [mpack-writer.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-660)

Источник: [mpack-writer.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-630) · [Адаптер LMX: document.lm2:5188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5188) · [mpack-writer.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-631) · [Адаптер LMX: document.lm2:5188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5188)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c7f5cd4217023529"></a>
## `mpack_write_raw_double`

Записывает double из необработанного uint64_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `raw_value` | `uint64_t` | Битовое представление числа IEEE для записи без преобразования через C-число с плавающей точкой. † |

```c
void mpack_write_raw_double ( mpack_writer_t * writer , uint64_t raw_value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_raw_double`](../document.lm2#L5688):**

```lm2
document\binary\mpack\mpack_write_raw_double(input_writer input_raw_value)
```

**Реализация C:** [mpack-writer.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1089)

Источник: [mpack-writer.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:5681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5681) · [mpack-writer.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-615) · [Адаптер LMX: document.lm2:5681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5681)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cfb729cd54ec5cb6"></a>
## `mpack_write_raw_float`

Записывает float из необработанного uint32_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `raw_value` | `uint32_t` | Битовое представление числа IEEE для записи без преобразования через C-число с плавающей точкой. † |

```c
void mpack_write_raw_float ( mpack_writer_t * writer , uint32_t raw_value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_raw_float`](../document.lm2#L5665):**

```lm2
document\binary\mpack\mpack_write_raw_float(input_writer input_raw_value)
```

**Реализация C:** [mpack-writer.c:1077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1077)

Источник: [mpack-writer.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5658) · [mpack-writer.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-607) · [Адаптер LMX: document.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5658)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1fa06c4dd09eba00"></a>
## `mpack_write_str`

Пишет string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_str ( mpack_writer_t * writer , const char * str , uint32_t length )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_str`](../document.lm2#L5238):**

```lm2
document\binary\mpack\mpack_write_str(input_writer input_str input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для потоковой передачи string частями используйте вместо этого mpack_start_str().

MPack не заботится о базовой кодировке, но настоятельно рекомендуется использовать UTF-8 , особенно для совместимости с JSON. Вместо этого вам следует рассмотреть возможность вызова mpack_write_utf8(), особенно если вы будете читать его обратно как UTF-8.

. Вам не следует вызывать mpack_finish_str() после вызова этого; это выполняет как старт, так и финиш.

Составные помощники и другие function

</details>

**Реализация C:** [mpack-writer.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1248)

Источник: [mpack-writer.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1244) · [mpack-writer.h:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-846) · [Адаптер LMX: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5229) · [mpack-writer.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-859) · [Адаптер LMX: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5229)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_41db42b324b84b29"></a>
## `mpack_write_tag`

Записывает заголовок object MessagePack (тег MPack).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `tag` | `mpack_tag_t` | Тег значения MessagePack: тип закодированного значения и связанное скалярное значение либо длина. † |

```c
void mpack_write_tag ( mpack_writer_t * writer , mpack_tag_t tag )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_tag`](../document.lm2#L5425):**

```lm2
document\binary\mpack\mpack_write_tag(input_writer input_tag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если значение представляет собой карту, array, string, двоичный type или type расширения, содержащиеся в нем элементы или byte должны быть записаны отдельно и должна быть вызвана соответствующая function завершения (как если бы была вызвана одна из function mpack_start_*().)

см.: mpack_write_bytes()
см.: mpack_finish_map()
см.: mpack_finish_array()
см.: mpack_finish_str()
см.: mpack_finish_bin()
см.: mpack_finish_ext()
см.: mpack_finish_type()

</details>

**Реализация C:** [mpack-writer.c:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-592)

Источник: [mpack-writer.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5418) · [mpack-writer.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5418)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_7b216b4948881c38"></a>
## `mpack_write_timestamp`

Записывает timestamp.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Писатель |
| `seconds` | `int64_t` | Число секунд (со знаком) с момента 1970-01-01T00:00:00Z. |
| `nanoseconds` | `uint32_t` | Дополнительное количество наносекунд от 0 до 999,999,999  включительно. |

```c
void mpack_write_timestamp ( mpack_writer_t * writer , int64_t seconds , uint32_t nanoseconds )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_timestamp`](../document.lm2#L5338):**

```lm2
document\binary\mpack\mpack_write_timestamp(input_writer input_seconds input_nanoseconds)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация C:** [mpack-writer.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1096)

Источник: [mpack-writer.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-634) · [Адаптер LMX: document.lm2:5329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5329) · [mpack-writer.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-643) · [Адаптер LMX: document.lm2:5329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5329)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_9365c7522e4c4420"></a>
## `mpack_write_timestamp_seconds`

Записывает метку времени с заданным количеством секунд (и нулевыми наносекундами).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Писатель |
| `seconds` | `int64_t` | Число секунд (со знаком) с момента 1970-01-01T00:00:00Z. |

```c
MPACK_INLINE void mpack_write_timestamp_seconds ( mpack_writer_t * writer , int64_t seconds )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_timestamp_seconds`](../document.lm2#L5306):**

```lm2
document\binary\mpack\mpack_write_timestamp_seconds(input_writer input_seconds)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация в заголовке:** [mpack-writer.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:5299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5299)

Источник: [mpack-writer.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-645) · [Адаптер LMX: document.lm2:5299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5299) · [mpack-writer.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:5299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5299)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c315c6bcdba2c294"></a>
## `mpack_write_timestamp_struct`

Записывает timestamp.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `timestamp` | `mpack_timestamp_t` | Временная отметка с секундами и наносекундами для кодирования. † |

```c
MPACK_INLINE void mpack_write_timestamp_struct ( mpack_writer_t * writer , mpack_timestamp_t timestamp )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_timestamp_struct`](../document.lm2#L5437):**

```lm2
document\binary\mpack\mpack_write_timestamp_struct(input_writer input_timestamp)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: для этого требуется `MPACK_EXTENSIONS`.

</details>

**Реализация в заголовке:** [mpack-writer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5430)

Источник: [mpack-writer.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-657) · [Адаптер LMX: document.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5430) · [mpack-writer.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5430)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_02f008906efffc20"></a>
## `mpack_write_true`

Записывает boolean значение со значением true.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_write_true ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_true`](../document.lm2#L7036):**

```lm2
document\binary\mpack\mpack_write_true(input_writer)
```

**Реализация C:** [mpack-writer.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-652)

Источник: [mpack-writer.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-621) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-622) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_d89ddcc75333315a"></a>
## `mpack_write_u16`

Записывает 16-битное integer без знака в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint16_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u16 ( mpack_writer_t * writer , uint16_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u16`](../document.lm2#L5619):**

```lm2
document\binary\mpack\mpack_write_u16(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-924)

Источник: [mpack-writer.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-579) · [Адаптер LMX: document.lm2:5612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5612) · [mpack-writer.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-580) · [Адаптер LMX: document.lm2:5612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5612)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b697484f272de59"></a>
## `mpack_write_u32`

Записывает 32-битное integer без знака в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint32_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u32 ( mpack_writer_t * writer , uint32_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u32`](../document.lm2#L5676):**

```lm2
document\binary\mpack\mpack_write_u32(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-939)

Источник: [mpack-writer.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-582) · [Адаптер LMX: document.lm2:5669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5669) · [mpack-writer.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:5669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5669)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b40115b7786d8fa"></a>
## `mpack_write_u64`

Записывает 64-битное integer без знака в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u64 ( mpack_writer_t * writer , uint64_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u64`](../document.lm2#L5699):**

```lm2
document\binary\mpack\mpack_write_u64(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-956)

Источник: [mpack-writer.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-585) · [Адаптер LMX: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5692) · [mpack-writer.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-586) · [Адаптер LMX: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5692)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_b442bbd42e269639"></a>
## `mpack_write_u8`

Записывает 8-битное integer без знака в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint8_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
void mpack_write_u8 ( mpack_writer_t * writer , uint8_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_u8`](../document.lm2#L5718):**

```lm2
document\binary\mpack\mpack_write_u8(input_writer input_value)
```

**Реализация C:** [mpack-writer.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-911)

Источник: [mpack-writer.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-576) · [Адаптер LMX: document.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5711) · [mpack-writer.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:5711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5711)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_93efe0fac0270d80"></a>
## `mpack_write_uint`

Записывает integer без знака в наиболее эффективной доступной упаковке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `value` | `uint64_t` | Скалярное значение, записываемое в выходные данные MessagePack. † |

```c
MPACK_INLINE void mpack_write_uint ( mpack_writer_t * writer , uint64_t value )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_uint`](../document.lm2#L5706):**

```lm2
document\binary\mpack\mpack_write_uint(input_writer input_value)
```

**Реализация в заголовке:** [mpack-writer.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5692)

Источник: [mpack-writer.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-588) · [Адаптер LMX: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5692) · [mpack-writer.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-589) · [Адаптер LMX: document.lm2:5692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5692)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6ae4f0263848e039"></a>
## `mpack_write_utf8`

Записывает string, проверяя ее корректность UTF-8..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `length` | `uint32_t` | Длина данных или сравниваемой строки в байтах, без завершающего нуля C-строки. † |

```c
void mpack_write_utf8 ( mpack_writer_t * writer , const char * str , uint32_t length )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_utf8`](../document.lm2#L5246):**

```lm2
document\binary\mpack\mpack_write_utf8(input_writer input_str input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

mpack_error_invalid, если string недействительна UTF-8

</details>

**Реализация C:** [mpack-writer.c:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1340)

Источник: [mpack-writer.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-861) · [Адаптер LMX: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5229) · [mpack-writer.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-872) · [Адаптер LMX: document.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5229)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4dad4c2af4a596f6"></a>
## `mpack_write_utf8_cstr`

Записывает string с нулевым завершением, гарантируя, что она действительна. UTF-8. (Нулевой терминатор не записывается.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_utf8_cstr ( mpack_writer_t * writer , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_utf8_cstr`](../document.lm2#L5143):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr(input_writer input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

mpack_error_invalid, если string недействительна UTF-8

</details>

**Реализация C:** [mpack-writer.c:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1349)

Источник: [mpack-writer.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-901) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121) · [mpack-writer.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-913) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_f3f8c85f230e598b"></a>
## `mpack_write_utf8_cstr_or_nil`

Записывает string с нулевым завершением, гарантируя, что она действительна UTF-8, или записывает ноль, если данный pointer cstr равен NULL. (Нулевой терминатор не записывается.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `cstr` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void mpack_write_utf8_cstr_or_nil ( mpack_writer_t * writer , const char * cstr )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_write_utf8_cstr_or_nil`](../document.lm2#L5151):**

```lm2
document\binary\mpack\mpack_write_utf8_cstr_or_nil(input_writer input_cstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Здесь не принимаются никакие варианты UTF-8 , такие как модифицированный UTF-8, CESU-8  или WTF-8. . Разрешается только чистый UTF-8 .

Вам не следует вызывать mpack_finish_str() после этого вызова; это выполняет как старт, так и финиш.

mpack_error_invalid, если string недействительна UTF-8

</details>

**Реализация C:** [mpack-writer.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-1359)

Источник: [mpack-writer.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121) · [mpack-writer.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-928) · [Адаптер LMX: document.lm2:5121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_2b8976a67a745d6f"></a>
## `mpack_writer_buffer_left`

Возвращает объем оставшегося места в buffer. Это значение может быть сброшено после записи, если byte сбрасываются в базовый stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_left ( mpack_writer_t * writer )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_writer_buffer_left`](../document.lm2#L6961):**

```lm2
document\binary\mpack\mpack_writer_buffer_left(input_writer)
```

**Реализация в заголовке:** [mpack-writer.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954)

Источник: [mpack-writer.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954) · [mpack-writer.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_c65c200fe1e86757"></a>
## `mpack_writer_buffer_size`

Возвращает (текущий) размер buffer. Это может измениться после записи, если callback сброса изменит buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_size ( mpack_writer_t * writer )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_writer_buffer_size`](../document.lm2#L6968):**

```lm2
document\binary\mpack\mpack_writer_buffer_size(input_writer)
```

<a id="worked-capi_c65c200fe1e86757"></a>
**Пример на LMX · `mpack_writer_buffer_size`**

Сверим ответ `mpack_writer_buffer_size` с контрольным значением `expected` того же типа.

```lm2
size_t: observed := document\binary\mpack\mpack_writer_buffer_size(writer)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [mpack-writer.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954)

Источник: [mpack-writer.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954) · [mpack-writer.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4bdcb9ebc7c45162"></a>
## `mpack_writer_buffer_used`

Возвращает количество byte, хранящихся в данный момент в buffer. Это может быть меньше общего количества записанных byte, если byte были сброшены в базовый stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `size_t`.

```c
MPACK_INLINE size_t mpack_writer_buffer_used ( mpack_writer_t * writer )
```

**Нативный результат:** `size_t`.

**Форма вызова [`mpack_writer_buffer_used`](../document.lm2#L6975):**

```lm2
document\binary\mpack\mpack_writer_buffer_used(input_writer)
```

**Реализация в заголовке:** [mpack-writer.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954)

Источник: [mpack-writer.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954) · [mpack-writer.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:6954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6954)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_ab9d21f22d7f79c3"></a>
## `mpack_writer_context`

Возвращает пользовательский context для callback записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `@`.

```c
MPACK_INLINE void * mpack_writer_context ( mpack_writer_t * writer )
```

**Нативный результат:** `void *`.

**Форма вызова [`mpack_writer_context`](../document.lm2#L6950):**

```lm2
document\binary\mpack\mpack_writer_context(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_writer_set_context
см.: mpack_writer_set_flush

</details>

**Реализация в заголовке:** [mpack-writer.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6944)

Источник: [mpack-writer.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-394) · [Адаптер LMX: document.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6944) · [mpack-writer.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:6944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6944)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_1feed7fdf766ac83"></a>
## `mpack_writer_destroy`

Очищает модуль записи MPack, очищая и закрывая базовый stream, если таковой имеется. Возвращает окончательное состояние ошибки средства записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
mpack_error_t mpack_writer_destroy ( mpack_writer_t * writer )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_writer_destroy`](../document.lm2#L6934):**

```lm2
document\binary\mpack\mpack_writer_destroy(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сброс не выполняется, если устройство записи находится в состоянии ошибки. Присоединенная function удаления вызывается независимо от того, находится ли записывающее устройство в состоянии ошибки.

Это будет подтверждено в режиме отслеживания, если средство записи не находится в состоянии ошибки и имеет какие-либо незакрытые составные type. Если вы хотите отменить запись в середине документа, вам необходимо пометить ошибку в записывающем устройстве перед его уничтожением (например, mpack_error_data).

Обратите внимание, что программа записи может вызвать ошибку и вызвать обработчик ошибок во время финальной очистки. Выполнять longjmp или выбрасывать этот обработчик ошибок безопасно, но если вы это сделаете, модуль записи не будет уничтожен и function удаления не будет вызвана. Вы по-прежнему можете получить состояние ошибки записи, и вам придется снова вызвать `mpack_writer_destroy`(). (Второй вызов гарантированно не приведет к повторному вызову вашего обработчика ошибок, поскольку модуль записи уже находится в состоянии ошибки.)

см.: mpack_writer_set_error_handler
см.: mpack_writer_set_flush
см.: mpack_writer_set_teardown
см.: mpack_writer_flag_error
см.: mpack_error_data

</details>

**Реализация C:** [mpack-writer.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-531)

Источник: [mpack-writer.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6927) · [mpack-writer.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6927)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_031ac310a99cd714"></a>
## `mpack_writer_error`

Запрашивает состояние ошибки средства записи MPack.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

**Тип результата LMX:** `mpack_error_t`.

```c
MPACK_INLINE mpack_error_t mpack_writer_error ( mpack_writer_t * writer )
```

**Нативный результат:** `mpack_error_t`.

**Форма вызова [`mpack_writer_error`](../document.lm2#L6940):**

```lm2
document\binary\mpack\mpack_writer_error(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если модуль записи находится в состоянии ошибки, вам следует удалить все данные с момента последней проверки flag ошибки. flag ошибки не может быть сброшен.

</details>

**Реализация в заголовке:** [mpack-writer.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6927)

Источник: [mpack-writer.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6927) · [mpack-writer.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6927)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4faaa64440a4d631"></a>
## `mpack_writer_flag_error`

Помещает средство записи в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_writer_flag_error ( mpack_writer_t * writer , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_flag_error`](../document.lm2#L5405):**

```lm2
document\binary\mpack\mpack_writer_flag_error(input_writer input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это позволяет вам помечать ошибки извне, например, если вы проверяете данные во время их записи или если вы хотите отменить запись в середине документа. (Автор записи подтвердит, если вы попытаетесь уничтожить его без ошибок и с незамкнутыми составными type. В этом случае вам следует пометить mpack_error_data перед его уничтожением.)

Если средство записи уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

см.: mpack_writer_destroy
см.: mpack_error_data

</details>

**Реализация C:** [mpack-writer.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-363)

Источник: [mpack-writer.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-504) · [Адаптер LMX: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5398) · [mpack-writer.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_4028be0111232b5d"></a>
## `mpack_writer_flush_message`

Сбрасывает любые буферизованные данные в базовый stream.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |

```c
void mpack_writer_flush_message ( mpack_writer_t * writer )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_flush_message`](../document.lm2#L7042):**

```lm2
document\binary\mpack\mpack_writer_flush_message(input_writer)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если средство записи подключено к socket и вы держите его открытым, вам нужно будет вызвать его после написания сообщения (или набора сообщений), чтобы данные действительно были отправлены.

Нет необходимости вызывать это, если впоследствии вы не оставите средство записи открытым. Вы можете просто вызвать `mpack_writer_destroy()`, и он будет очищен перед очисткой.

Это будет подтверждено, если записывающему устройству не назначена function очистки.

Если отслеживание записи включено, это приведет к прерыванию и пометке @ref mpack_error_bug, если у средства записи есть какие-либо открытые составные type, гарантируя, что ни один составной type еще не открыт. Это предотвращает появление бесконечного сообщения из-за ошибки «отсутствует завершение».

</details>

**Реализация C:** [mpack-writer.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-382)

Источник: [mpack-writer.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-459) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979) · [mpack-writer.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:6979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6979)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_07873768560b69d6"></a>
## `mpack_writer_init`

Инициализирует модуль записи MPack с заданным buffer. Средство записи не принимает на себя владение buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `buffer` | `@char` | buffer, в который записываются данные MessagePack. |
| `size` | `size_t` | Размер buffer. |

```c
void mpack_writer_init ( mpack_writer_t * writer , char * buffer , size_t size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init`](../document.lm2#L5582):**

```lm2
document\binary\mpack\mpack_writer_init(input_writer input_buffer input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Попытка записи за пределы buffer приведет к ошибке mpack_error_too_big, если только с помощью mpack_writer_set_flush() не установлена function очистки. Чтобы использовать данные без очистки, вызовите mpack_writer_buffer_used(), чтобы определить количество записанных byte.

</details>

**Реализация C:** [mpack-writer.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-124)

Источник: [mpack-writer.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-231) · [Адаптер LMX: document.lm2:5573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5573) · [mpack-writer.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-244) · [Адаптер LMX: document.lm2:5573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5573)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_673b615344c00b20"></a>
## `mpack_writer_init_error`

Инициализирует модуль записи MPack непосредственно в состояние ошибки. Используйте это, если вы пишете оболочку для mpack_writer_init(), которая может привести к сбою при настройке.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `error` | `mpack_error_t` | Код ошибки MPack для описания или записи в состояние ошибки объекта. † |

```c
void mpack_writer_init_error ( mpack_writer_t * writer , mpack_error_t error )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_error`](../document.lm2#L5413):**

```lm2
document\binary\mpack\mpack_writer_init_error(input_writer input_error)
```

**Реализация C:** [mpack-writer.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-139)

Источник: [mpack-writer.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5398) · [mpack-writer.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:5398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5398)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_cbff09b5417446b4"></a>
## `mpack_writer_init_file`

Устарело.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
MPACK_INLINE void mpack_writer_init_file ( mpack_writer_t * writer , const char * filename )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_file`](../document.lm2#L5162):**

```lm2
document\binary\mpack\mpack_writer_init_file(input_writer input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

устарел: переименован в mpack_writer_init_filename().

</details>

**Реализация в заголовке:** [mpack-writer.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5155)

Источник: [mpack-writer.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5155) · [mpack-writer.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_13c0e4297473490b"></a>
## `mpack_writer_init_filename`

Инициализирует модуль записи MPack, который записывает в файл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `filename` | `const: @char` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void mpack_writer_init_filename ( mpack_writer_t * writer , const char * filename )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_filename`](../document.lm2#L5169):**

```lm2
document\binary\mpack\mpack_writer_init_filename(input_writer input_filename)
```

<details>
<summary>Подробности из документации библиотеки</summary>

mpack_error_memory, если выделение не удалось. mpack_error_io, если файл невозможно открыть.

</details>

**Реализация C:** [mpack-writer.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-350)

Источник: [mpack-writer.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5155) · [mpack-writer.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:5155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5155)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_076a676cd78471eb"></a>
## `mpack_writer_init_growable`

Инициализирует модуль записи MPack, используя расширяемый buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `data` | `@@char` | Где разместить выделенные данные. |
| `size` | `@size_t` | Где писать размер данных. |

```c
void mpack_writer_init_growable ( mpack_writer_t * writer , char * * data , size_t * size )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_growable`](../document.lm2#L5596):**

```lm2
document\binary\mpack\mpack_writer_init_growable(input_writer input_data input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Данные помещаются в данный pointer данных, если и когда средство записи уничтожается без ошибок. pointer данных имеет вид NULL во время записи и останется NULL в случае возникновения ошибки.

Выделенные данные должны быть освобождены с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

mpack_error_memory, если buffer не увеличивается при очистке.

</details>

**Реализация C:** [mpack-writer.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-276)

Источник: [mpack-writer.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:5587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5587) · [mpack-writer.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:5587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5587)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_6c37617af322963d"></a>
## `mpack_writer_init_stdfile`

Инициализирует модуль записи MPack, который записывает в libc FILE. Это можно использовать для записи в стандартный вывод или стандартный поток ошибок или в файл, открытый отдельно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `stdfile` | `@FILE` | FILE. |
| `close_when_done` | `native_bool` | Если это правда, fclose() будет вызываться для FILE, когда он больше не нужен. Если значение равно false, файл не будет сброшен или закрыт после завершения записи. |

```c
void mpack_writer_init_stdfile ( mpack_writer_t * writer , FILE * stdfile , bool close_when_done )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_init_stdfile`](../document.lm2#L5568):**

```lm2
document\binary\mpack\mpack_writer_init_stdfile(input_writer input_stdfile input_close_when_done)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: запись находится в буфере. Если вы хотите записать другие данные в FILE между сообщениями, вы должны сначала очистить его.

см.: mpack_writer_flush_message

</details>

**Реализация C:** [mpack-writer.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-329)

Источник: [mpack-writer.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-291) · [Адаптер LMX: document.lm2:5557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5557) · [mpack-writer.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:5557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5557)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_8bf1978dceba90f3"></a>
## `mpack_writer_set_context`

Устанавливает пользовательский pointer для передачи в callback средства записи, такие как сброс или удаление.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `context` | `@` | Пользовательские данные для передачи в callback средства записи. |

```c
MPACK_INLINE void mpack_writer_set_context ( mpack_writer_t * writer , void * context )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_set_context`](../document.lm2#L5552):**

```lm2
document\binary\mpack\mpack_writer_set_context(input_writer input_context)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: mpack_writer_context()

</details>

**Реализация в заголовке:** [mpack-writer.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5545)

Источник: [mpack-writer.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5545) · [mpack-writer.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5545)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_fbe555075402e1db"></a>
## `mpack_writer_set_error_handler`

Устанавливает function ошибки, которая будет вызываться, когда на записывающем устройстве отмечена ошибка.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `error_fn` | `mpack_writer_error_t` | function, вызываемая при обнаружении ошибки в записывающем устройстве. |

```c
MPACK_INLINE void mpack_writer_set_error_handler ( mpack_writer_t * writer , mpack_writer_error_t error_fn )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_set_error_handler`](../document.lm2#L5504):**

```lm2
document\binary\mpack\mpack_writer_set_error_handler(input_writer input_error_fn)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи function ошибки.

См. определение mpack_writer_error_t для получения дополнительной информации о том, что можно сделать с помощью callback при ошибке.

см.: mpack_writer_error_t

</details>

**Реализация в заголовке:** [mpack-writer.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5497)

Источник: [mpack-writer.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5497) · [mpack-writer.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-433) · [Адаптер LMX: document.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5497)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_97db13325372ab5e"></a>
## `mpack_writer_set_flush`

Устанавливает function сброса для записи данных, когда buffer заполнен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `flush` | `mpack_writer_flush_t` | function записи данных из buffer. |

```c
void mpack_writer_set_flush ( mpack_writer_t * writer , mpack_writer_flush_t flush )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_set_flush`](../document.lm2#L5516):**

```lm2
document\binary\mpack\mpack_writer_set_flush(input_writer input_flush)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если function очистки не используется, попытка записи за пределы buffer приведет к результату mpack_error_too_big.

Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи в function сброса.

см.: mpack_writer_context()

</details>

**Реализация C:** [mpack-writer.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-147)

Источник: [mpack-writer.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5509) · [mpack-writer.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5509)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_165b885842a63868"></a>
## `mpack_writer_set_teardown`

Устанавливает function удаления, которая будет вызываться при уничтожении средства записи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Автор MPack. |
| `teardown` | `mpack_writer_teardown_t` | function, вызываемая при уничтожении средства записи. |

```c
MPACK_INLINE void mpack_writer_set_teardown ( mpack_writer_t * writer , mpack_writer_teardown_t teardown )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_set_teardown`](../document.lm2#L5528):**

```lm2
document\binary\mpack\mpack_writer_set_teardown(input_writer input_teardown)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Обычно это следует использовать с mpack_writer_set_context() для регистрации пользовательского pointer для передачи function удаления.

</details>

**Реализация в заголовке:** [mpack-writer.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:5521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5521)

Источник: [mpack-writer.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:5521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5521) · [mpack-writer.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-446) · [Адаптер LMX: document.lm2:5521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5521)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)


<a id="method-capi_e4fb99da4091d31b"></a>
## `mpack_writer_set_version`

Устанавливает версию спецификации MessagePack, которая будет создана.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `writer` | `@mpack_writer_t` | Записыватель MessagePack и его состояние кодирования. † |
| `version` | `mpack_version_t` | Версия формата MessagePack, определяющая способы кодирования при записи. † |

```c
MPACK_INLINE void mpack_writer_set_version ( mpack_writer_t * writer , mpack_version_t version )
```

**Нативный результат:** `void`.

**Форма вызова [`mpack_writer_set_version`](../document.lm2#L5492):**

```lm2
document\binary\mpack\mpack_writer_set_version(input_writer input_version)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это можно использовать для взаимодействия со старыми библиотеками, которые не поддерживают новейшие функции MessagePack (например, type `str8`).

примечание: для этого требуется `MPACK_COMPATIBILITY`.

</details>

**Реализация в заголовке:** [mpack-writer.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:5485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5485)

Источник: [mpack-writer.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:5485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5485) · [mpack-writer.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:5485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5485)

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

**Форма вызова [`mpack_writer_track_bytes`](../document.lm2#L5607):**

```lm2
document\binary\mpack\mpack_writer_track_bytes(input_writer input_count)
```

**Реализация C:** [mpack-writer.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-60)

**Реализация в заголовке:** [mpack-writer.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:5601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5601)

Источник: [mpack-writer.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:5601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5601)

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

**Форма вызова [`mpack_writer_track_pop`](../document.lm2#L5455):**

```lm2
document\binary\mpack\mpack_writer_track_pop(input_writer input_type)
```

**Реализация C:** [mpack-writer.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-50)

**Реализация в заголовке:** [mpack-writer.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

Источник: [mpack-writer.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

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

**Форма вызова [`mpack_writer_track_pop_builder`](../document.lm2#L5461):**

```lm2
document\binary\mpack\mpack_writer_track_pop_builder(input_writer input_type)
```

**Реализация C:** [mpack-writer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-55)

**Реализация в заголовке:** [mpack-writer.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

Источник: [mpack-writer.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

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

**Форма вызова [`mpack_writer_track_push`](../document.lm2#L5480):**

```lm2
document\binary\mpack\mpack_writer_track_push(input_writer input_type input_count)
```

**Реализация C:** [mpack-writer.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-40)

**Реализация в заголовке:** [mpack-writer.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:5472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5472)

Источник: [mpack-writer.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:5472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5472)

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

**Форма вызова [`mpack_writer_track_push_builder`](../document.lm2#L5467):**

```lm2
document\binary\mpack\mpack_writer_track_push_builder(input_writer input_type)
```

**Реализация C:** [mpack-writer.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.c&lang=ru#line-45)

**Реализация в заголовке:** [mpack-writer.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

Источник: [mpack-writer.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-writer.h&lang=ru#line-196) · [Адаптер LMX: document.lm2:5442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5442)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: mpack](https://github.com/ludocode/mpack)
