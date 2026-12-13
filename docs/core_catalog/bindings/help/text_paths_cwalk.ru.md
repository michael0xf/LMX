# text_paths:cwalk — справка по методам

Закреплённая версия исходников: `1.2.9`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `cwk_path_normalize`

Выберем правила Unix. Для строки C `/a/./b/../c` подготовим отдельный выходной буфер на восемь байтов.

```lm2
SimplifyPath:
    const: @char: path
    @char: buffer
    return: size_t
    run:
        size_t: capacity := 8
        return: os\path\cwalk\cwk_path_normalize(path buffer capacity)
```

Компонент `.` оставляет текущий каталог, а `..` отменяет переход в `b`. Получаем `/a/c` длиной 4 байта без завершающего нуля.

[`cwk_path_normalize`](#method-capi_1470bbef0221734d)

## Практические примеры

- [Сменить расширение выходного файла](#scenario-data_path_extension)
- [Убрать лишние переходы в пути](#scenario-data_path_normalize)
- [Построить относительную ссылку](#scenario-data_path_relative)

## Примеры вызовов

[`cwk_path_has_extension`](#worked-capi_3b21db6a7aba0a1a) · [`cwk_path_is_absolute`](#worked-capi_57429dc8c975e83d) · [`cwk_path_is_separator`](#worked-capi_670ea66024d36ce0)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_69c121dbf7dbe341"></a>
## `cwk_path_change_basename`

Изменяет базовое имя пути к файлу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Исходный путь, который будет использоваться для измененного пути. |
| `new_basename` | `const: @char` | Новое базовое имя, которое заменит старое. |
| `buffer` | `@char` | buffer, в который будет записан измененный путь. |
| `buffer_size` | `size_t` | Размер buffer результатов, в который записывается измененный путь. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_basename ( const char * path , const char * new_basename , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает размер, который имел бы полный новый путь, если бы он не был усечен.

**Форма вызова [`cwk_path_change_basename`](../os.lm2#L6364):**

```lm2
os\path\cwalk\cwk_path_change_basename(input_path input_new_basename input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function изменяет базовое имя пути к файлу. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

</details>

**Реализация C:** [cwalk.c:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-972)

Источник: [cwalk.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-231) · [Адаптер LMX: os.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6352) · [cwalk.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6352)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:249 (cwalk: cwk_path_change_basename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6352)


<a id="method-capi_a8bd7373d7c02b53"></a>
## `cwk_path_change_extension`

Изменяет расширение пути к файлу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет использоваться для внесения изменений. |
| `new_extension` | `const: @char` | Расширение, которое будет помещено в новый путь. |
| `buffer` | `@char` | output buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер output buffer, в который будет записан результат. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_extension ( const char * path , const char * new_extension , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общий размер вывода, если бы он не был усечен.

**Форма вызова [`cwk_path_change_extension`](../os.lm2#L6380):**

```lm2
os\path\cwalk\cwk_path_change_extension(input_path input_new_extension input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function изменяет расширение имени файла. function добавит расширение, если базовое имя не имеет расширения, или будет использовать расширение в качестве базового имени, если путь не имеет базового имени. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

</details>

**Реализация C:** [cwalk.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1075)

Источник: [cwalk.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-294) · [Адаптер LMX: os.lm2:6368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6368) · [cwalk.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-315) · [Адаптер LMX: os.lm2:6368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6368)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:315 (cwalk: cwk_path_change_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-315) · [Адаптер LMX: os.lm2:6368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6368)

<a id="scenario-data_path_extension"></a>
**Сменить расширение выходного файла**

Имя выходного файла получим из имени входного, заменив расширение. Затем отдельно выделим новое расширение, чтобы проверить его без повторного разбора пути вручную.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/os.lm2"
include: "../bindings/extensions/cwalk.lm2"

PathExtension:
    return: int
    run:
        []char:
            sourcePath := "archive/report.csv\0"
            newExtension := ".json\0"
        @char:
            output := Standard\malloc(128)
            extension := 0
        size_t: length := 0
        Standard\assert(output != 0)
        os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
        Standard\assert(os\path\cwk_path_change_extension(@sourcePath[0], @newExtension[0], output, 128) < 128)
        Standard\assert(Standard\strcmp(output, "archive/report.json") = 0)
        Standard\assert(os\path\cwk_path_get_extension(output, @extension, @length))
        Standard\assert(length = 5 && Standard\memcmp(extension, ".json", length) = 0)
        Standard\puts(output)
        Standard\free(output)
        return: 0
```

archive/report.csv превращается в archive/report.json; выделенное расширение — .json длиной 5 байт. Оно указывает внутрь общего буфера и отдельно не освобождается.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_723ee1a29966d7d8"></a>
## `cwk_path_change_root`

Изменяет корень пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Исходный путь, который получит новый корень. |
| `new_root` | `const: @char` | Новый корень, который будет помещен в путь. |
| `buffer` | `@char` | output buffer, в который записывается результат. |
| `buffer_size` | `size_t` | Размер output buffer, в который записывается результат. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_root ( const char * path , const char * new_root , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общее количество символов нового пути.

**Форма вызова [`cwk_path_change_root`](../os.lm2#L6396):**

```lm2
os\path\cwalk\cwk_path_change_root(input_path input_new_root input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function изменяет корень пути. Это не нормализует результат.
Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

</details>

**Реализация C:** [cwalk.c:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-895)

Источник: [cwalk.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-171) · [Адаптер LMX: os.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6384) · [cwalk.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6384)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:188 (cwalk: cwk_path_change_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6384)


<a id="method-capi_8ee943a741172dff"></a>
## `cwk_path_change_segment`

Изменяет содержимое сегмента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `@struct_cwk_segment` | Сегмент, который будет модификатором. |
| `value` | `const: @char` | Новое содержание сегмента. |
| `buffer` | `@char` | buffer, в который будет записан измененный путь. |
| `buffer_size` | `size_t` | Размер output buffer. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_change_segment ( struct cwk_segment * segment , const char * value , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общий размер, который был бы записан, если бы выходные данные не были усечены.

**Форма вызова [`cwk_path_change_segment`](../os.lm2#L6487):**

```lm2
os\path\cwalk\cwk_path_change_segment(input_segment input_value input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function заменяет содержимое сегмента отправленным значением и выводит весь новый путь к отправленному buffer. Результату может потребоваться меньше или больше места, чем раньше, если длина нового значения отличается от исходной длины. Вывод усекается, если новый путь превышает размер отправленного buffer, но он всегда завершается нулем. Источник сегмента и отправленный buffer могут быть одинаковыми.

</details>

**Реализация C:** [cwalk.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1361)

Источник: [cwalk.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-426) · [Адаптер LMX: os.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6474) · [cwalk.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-443) · [Адаптер LMX: os.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6474)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:443 (cwalk: cwk_path_change_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-443) · [Адаптер LMX: os.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6474)


<a id="method-capi_216201e0298dc98c"></a>
## `cwk_path_get_absolute`

Генерирует абсолютный путь на основе базы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `const: @char` | Абсолютный базовый путь, к которому будет применен относительный путь. |
| `path` | `const: @char` | Относительный путь, который будет применен к базовому пути. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_absolute ( const char * base , const char * path , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общее количество символов нового абсолютного пути.

**Форма вызова [`cwk_path_get_absolute`](../os.lm2#L6332):**

```lm2
os\path\cwalk\cwk_path_get_absolute(input_base input_path input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function генерирует абсолютный путь на основе базового пути и другого пути. Гарантированно возвращается абсолютный путь. Если второй отправленный путь является абсолютным, он переопределит базовый путь. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

</details>

**Реализация C:** [cwalk.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-681)

Источник: [cwalk.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-74) · [Адаптер LMX: os.lm2:6320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6320) · [cwalk.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-93) · [Адаптер LMX: os.lm2:6320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6320)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:93 (cwalk: cwk_path_get_absolute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-93) · [Адаптер LMX: os.lm2:6320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6320)


<a id="method-capi_f6ccd4486c2de713"></a>
## `cwk_path_get_basename`

Получает базовое имя пути к файлу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |
| `basename` | `const: @@char` | Вывод pointer базового имени. |
| `length` | `@size_t` | Вывод длины базового имени. Это значение может быть нулевым, если оно не требуется. |

```c
CWK_PUBLIC void cwk_path_get_basename ( const char * path , const char * * basename , size_t * length )
```

**Нативный результат:** `void`.

**Форма вызова [`cwk_path_get_basename`](../os.lm2#L6284):**

```lm2
os\path\cwalk\cwk_path_get_basename(input_path input_basename input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function получает базовое имя пути к файлу. pointer на начало базового имени будет возвращен через parameter basename. Этот pointer будет расположен на первой букве после разделителя. Длина пути к файлу будет возвращена через parameter длины. Длина будет равна нулю, а базовое имя — NULL, если базовое имя недоступно.

</details>

**Реализация C:** [cwalk.c:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-947)

Источник: [cwalk.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-213) · [Адаптер LMX: os.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6275) · [cwalk.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-228) · [Адаптер LMX: os.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6275)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:228 (cwalk: cwk_path_get_basename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-228) · [Адаптер LMX: os.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6275)


<a id="method-capi_1c7dbb91c503421f"></a>
## `cwk_path_get_dirname`

Получает имя пути к файлу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |
| `length` | `@size_t` | Длина имени каталога. |

```c
CWK_PUBLIC void cwk_path_get_dirname ( const char * path , size_t * length )
```

**Нативный результат:** `void`.

**Форма вызова [`cwk_path_get_dirname`](../os.lm2#L6440):**

```lm2
os\path\cwalk\cwk_path_get_dirname(input_path input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function определяет имя каталога пути к файлу и возвращает длину, до которой символ считается его частью. Если имя каталога не найдено, длина будет равна нулю. Начало имени каталога всегда равно отправленному pointer пути.

</details>

**Реализация C:** [cwalk.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1021)

Источник: [cwalk.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-252) · [Адаптер LMX: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433) · [cwalk.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-263) · [Адаптер LMX: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:263 (cwalk: cwk_path_get_dirname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-263) · [Адаптер LMX: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)


<a id="method-capi_490390dac14bebc0"></a>
## `cwk_path_get_extension`

Получает расширение пути к файлу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |
| `extension` | `const: @@char` | Вывод pointer расширения. |
| `length` | `@size_t` | Вывод длины расширения. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_extension ( const char * path , const char * * extension , size_t * length )
```

**Результат:** Возвращает true, если расширение найдено, или false в противном случае.

**Форма вызова [`cwk_path_get_extension`](../os.lm2#L6299):**

```lm2
os\path\cwalk\cwk_path_get_extension(input_path input_extension input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function извлекает часть расширения пути к файлу. pointer на начало расширения будет возвращен через parameter расширения, если расширение найдено и возвращается true. Этот pointer будет расположен на точке. Длина имени расширения будет возвращена через parameter длины. Если расширение не найдено, оба parameter не будут затронуты и будет возвращено значение false.

</details>

**Реализация C:** [cwalk.c:1038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1038)

Источник: [cwalk.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-265) · [Адаптер LMX: os.lm2:6288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6288) · [cwalk.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-280) · [Адаптер LMX: os.lm2:6288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6288)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:280 (cwalk: cwk_path_get_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-280) · [Адаптер LMX: os.lm2:6288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6288)


<a id="method-capi_a3ed9c04ac6e8da5"></a>
## `cwk_path_get_first_segment`

Получает первый сегмент пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |
| `segment` | `@struct_cwk_segment` | Сегмент, который будет извлечен. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_first_segment ( const char * path , struct cwk_segment * segment )
```

**Результат:** Возвращает true, если сегмент есть, или false, если его нет.

**Форма вызова [`cwk_path_get_first_segment`](../os.lm2#L6461):**

```lm2
os\path\cwalk\cwk_path_get_first_segment(input_path input_segment)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function находит первый сегмент пути. Позиция сегмента устанавливается по первому символу после разделителя, а длина учитывает все символы до следующего разделителя (исключая разделитель).

</details>

**Реализация C:** [cwalk.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1227)

Источник: [cwalk.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-357) · [Адаптер LMX: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452) · [cwalk.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:368 (cwalk: cwk_path_get_first_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)


<a id="method-capi_4a01ef7cfcfaeab9"></a>
## `cwk_path_get_intersection`

Находит общие части в двух путях.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path_base` | `const: @char` | Базовый путь, который будет сравниваться с другим путем. |
| `path_other` | `const: @char` | Другой путь, который будет сравниваться с базовым путем. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_intersection ( const char * path_base , const char * path_other )
```

**Результат:** Возвращает количество символов, которые являются общими в базовом пути.

**Форма вызова [`cwk_path_get_intersection`](../os.lm2#L6189):**

```lm2
os\path\cwalk\cwk_path_get_intersection(input_path_base input_path_other)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function находит общие части в двух путях и возвращает числовые символы из начала базового пути, которые равны другому пути.

</details>

**Реализация C:** [cwalk.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1158)

Источник: [cwalk.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-343) · [Адаптер LMX: os.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6181) · [cwalk.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6181)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:354 (cwalk: cwk_path_get_intersection)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6181)


<a id="method-capi_d21933e8977a4e19"></a>
## `cwk_path_get_last_segment`

Получает последний сегмент пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |
| `segment` | `@struct_cwk_segment` | Сегмент, который будет извлечен. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_last_segment ( const char * path , struct cwk_segment * segment )
```

**Результат:** Возвращает true, если сегмент есть, или false, если его нет.

**Форма вызова [`cwk_path_get_last_segment`](../os.lm2#L6469):**

```lm2
os\path\cwalk\cwk_path_get_last_segment(input_path input_segment)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function получает последний сегмент пути. Эта function может возвращать значение false, если путь не содержит сегментов, и в этом случае отправленный parameter сегмента не изменяется. Позиция сегмента устанавливается по первому символу после разделителя, а длина учитывает все символы до конца пути (исключая разделитель).

</details>

**Реализация C:** [cwalk.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1242)

Источник: [cwalk.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-371) · [Адаптер LMX: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452) · [cwalk.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-384) · [Адаптер LMX: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:384 (cwalk: cwk_path_get_last_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-384) · [Адаптер LMX: os.lm2:6452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6452)


<a id="method-capi_6cdac48814727d0f"></a>
## `cwk_path_get_next_segment`

Переход к следующему сегменту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `@struct_cwk_segment` | Текущий сегмент, который будет переведен на следующий. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_next_segment ( struct cwk_segment * segment )
```

**Результат:** Возвращает true, если был найден другой сегмент, или false в противном случае.

**Форма вызова [`cwk_path_get_next_segment`](../os.lm2#L6522):**

```lm2
os\path\cwalk\cwk_path_get_next_segment(input_segment)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function перемещает текущий сегмент к следующему сегменту. Если сегментов больше не осталось, отправленная structure сегмента останется неизменной и будет возвращено значение false.

</details>

**Реализация C:** [cwalk.c:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1261)

Источник: [cwalk.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-387) · [Адаптер LMX: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515) · [cwalk.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-397) · [Адаптер LMX: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:397 (cwalk: cwk_path_get_next_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-397) · [Адаптер LMX: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)


<a id="method-capi_a367a53e0140b6f9"></a>
## `cwk_path_get_previous_segment`

Переход к предыдущему сегменту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `@struct_cwk_segment` | Текущий сегмент, который будет перенесен на предыдущий. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_get_previous_segment ( struct cwk_segment * segment )
```

**Результат:** Возвращает true, если перед этим сегментом есть сегмент, или false в противном случае.

**Форма вызова [`cwk_path_get_previous_segment`](../os.lm2#L6529):**

```lm2
os\path\cwalk\cwk_path_get_previous_segment(input_segment)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function перемещает текущий сегмент к предыдущему сегменту. Если текущий сегмент является первым, отправленная structure сегмента останется неизменной и будет возвращено значение false.

</details>

**Реализация C:** [cwalk.c:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1299)

Источник: [cwalk.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-399) · [Адаптер LMX: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515) · [cwalk.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:410 (cwalk: cwk_path_get_previous_segment)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:6515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6515)


<a id="method-capi_8bdafbb7f8f05bcb"></a>
## `cwk_path_get_relative`

Генерирует относительный путь на основе базы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base_directory` | `const: @char` | Базовый путь, с которого начнется относительный путь. |
| `path` | `const: @char` | Целевой путь, на который будет указывать относительный путь. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_get_relative ( const char * base_directory , const char * path , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общее количество символов полного пути.

**Форма вызова [`cwk_path_get_relative`](../os.lm2#L6316):**

```lm2
os\path\cwalk\cwk_path_get_relative(input_base_directory input_path input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function генерирует относительный путь на основе базового пути и другого пути. Он определяет, как добраться до отправленного пути, начиная с базового каталога. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

</details>

**Реализация C:** [cwalk.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-753)

Источник: [cwalk.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-96) · [Адаптер LMX: os.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6304) · [cwalk.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6304)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:114 (cwalk: cwk_path_get_relative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:6304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6304)

<a id="scenario-data_path_relative"></a>
**Построить относительную ссылку**

Найдём путь от каталога страницы к изображению в соседнем каталоге. Затем восстановим абсолютный адрес по этой ссылке: обратное преобразование проверит выбранную точку отсчёта.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/os.lm2"
include: "../bindings/extensions/cwalk.lm2"

PathRelative:
    return: int
    run:
        []char:
            basePath := "/srv/site/pages\0"
            imagePath := "/srv/site/assets/logo.svg\0"
        @char:
            relative := Standard\malloc(128)
            restored := Standard\malloc(128)
        Standard\assert(relative != 0 && restored != 0)
        os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
        Standard\assert(os\path\cwk_path_get_relative(@basePath[0], @imagePath[0], relative, 128) < 128)
        Standard\assert(Standard\strcmp(relative, "../assets/logo.svg") = 0)
        Standard\assert(os\path\cwk_path_get_absolute(@basePath[0], relative, restored, 128) < 128)
        Standard\assert(Standard\strcmp(restored, "/srv/site/assets/logo.svg") = 0)
        Standard\assert(Standard\strcmp(relative "../assets/logo.svg") = 0)
        Standard\puts("link: ../assets/logo.svg")
        Standard\free(restored)
        Standard\free(relative)
        return: 0
```

От /srv/site/pages до изображения нужна ссылка ../assets/logo.svg. Её разрешение относительно каталога страницы возвращает /srv/site/assets/logo.svg.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_ca73545fb5618350"></a>
## `cwk_path_get_root`

Определяет корень пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |
| `length` | `@size_t` | Вывод длины корня. |

```c
CWK_PUBLIC void cwk_path_get_root ( const char * path , size_t * length )
```

**Нативный результат:** `void`.

**Форма вызова [`cwk_path_get_root`](../os.lm2#L6447):**

```lm2
os\path\cwalk\cwk_path_get_root(input_path input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function определяет корень пути, находя его длину. Корень всегда начинается с указанного пути. Если путь не имеет корня, длина будет равна нулю.

</details>

**Реализация C:** [cwalk.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-884)

Источник: [cwalk.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-159) · [Адаптер LMX: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433) · [cwalk.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:169 (cwalk: cwk_path_get_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:6433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6433)


<a id="method-capi_ba6c3f7205f18531"></a>
## `cwk_path_get_segment_type`

Получает type отправленного сегмента пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `const: @struct_cwk_segment` | Сегмент, который будет проверен. |

**Тип результата LMX:** `enum_cwk_segment_type`.

```c
CWK_PUBLIC enum cwk_segment_type cwk_path_get_segment_type ( const struct cwk_segment * segment )
```

**Результат:** Возвращает type сегмента.

**Форма вызова [`cwk_path_get_segment_type`](../os.lm2#L6510):**

```lm2
os\path\cwalk\cwk_path_get_segment_type(input_segment)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function проверяет содержимое сегмента и определяет его type. В настоящее время существует три type CWK_NORMAL, CWK_CURRENT  и CWK_BACK. Сегмент CWK_NORMAL — это обычная папка или запись в файле. CWK_CURRENT — это "./", а CWK_BACK — это сегмент "../".

</details>

**Реализация C:** [cwalk.c:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1330)

Источник: [cwalk.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-412) · [Адаптер LMX: os.lm2:6503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6503) · [cwalk.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-423) · [Адаптер LMX: os.lm2:6503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6503)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:423 (cwalk: cwk_path_get_segment_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-423) · [Адаптер LMX: os.lm2:6503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6503)


<a id="method-capi_825eaee5cbc088aa"></a>
## `cwk_path_get_style`

Получает конфигурацию стиля пути.

### Аргументы

Без аргументов.

**Тип результата LMX:** `enum_cwk_path_style`.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_get_style ( void )
```

**Результат:** Возвращает текущую конфигурацию стиля пути.

**Форма вызова [`cwk_path_get_style`](../os.lm2#L6498):**

```lm2
os\path\cwalk\cwk_path_get_style()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function получает конфигурацию стиля, которая в настоящее время используется для путей. Эта конфигурация определяет, как анализируются и генерируются пути.

</details>

**Реализация C:** [cwalk.c:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1475)

Источник: [cwalk.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-484) · [Адаптер LMX: os.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6491) · [cwalk.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-492) · [Адаптер LMX: os.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6491)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:492 (cwalk: cwk_path_get_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-492) · [Адаптер LMX: os.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6491)


<a id="method-capi_3c35b8300cc05418"></a>
## `cwk_path_guess_style`

Угадывает стиль пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |

**Тип результата LMX:** `enum_cwk_path_style`.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_guess_style ( const char * path )
```

**Результат:** Возвращает стиль, который, скорее всего, используется для пути.

**Форма вызова [`cwk_path_guess_style`](../os.lm2#L6200):**

```lm2
os\path\cwalk\cwk_path_guess_style(input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function угадывает стиль пути на основе отправленной string пути. При догадке будут учитываться корень и type косых черт, содержащихся в пути, и возвращаться стиль, который с большей вероятностью используется в пути.

</details>

**Реализация C:** [cwalk.c:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1414)

Источник: [cwalk.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-459) · [Адаптер LMX: os.lm2:6193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6193) · [cwalk.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-469) · [Адаптер LMX: os.lm2:6193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6193)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:469 (cwalk: cwk_path_guess_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-469) · [Адаптер LMX: os.lm2:6193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6193)


<a id="method-capi_3b21db6a7aba0a1a"></a>
## `cwk_path_has_extension`

Определяет, имеет ли путь к файлу расширение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверен. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_has_extension ( const char * path )
```

**Результат:** Возвращает true, если путь имеет расширение, или false в противном случае.

**Форма вызова [`cwk_path_has_extension`](../os.lm2#L6211):**

```lm2
os\path\cwalk\cwk_path_has_extension(input_path)
```

<a id="worked-capi_3b21db6a7aba0a1a"></a>
**Пример на LMX · `cwk_path_has_extension`**

Сохраним ответ `cwk_path_has_extension` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := os\path\cwalk\cwk_path_has_extension(path)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function определяет, имеет ли путь к отправленному файлу расширение.
Это будет иметь значение true, если последний сегмент пути содержит точку.

</details>

**Реализация C:** [cwalk.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1066)

Источник: [cwalk.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-283) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204) · [cwalk.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:292 (cwalk: cwk_path_has_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)


<a id="method-capi_57429dc8c975e83d"></a>
## `cwk_path_is_absolute`

Определите, является ли путь абсолютным или нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверяться. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_absolute ( const char * path )
```

**Результат:** Возвращает true, если путь абсолютный, или false в противном случае.

**Форма вызова [`cwk_path_is_absolute`](../os.lm2#L6218):**

```lm2
os\path\cwalk\cwk_path_is_absolute(input_path)
```

<a id="worked-capi_57429dc8c975e83d"></a>
**Пример на LMX · `cwk_path_is_absolute`**

Сохраним ответ `cwk_path_is_absolute` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := os\path\cwalk\cwk_path_is_absolute(path)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function проверяет, является ли путь абсолютным путем или нет. Путь считается абсолютным, если его корень заканчивается разделителем.

</details>

**Реализация C:** [cwalk.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-929)

Источник: [cwalk.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-191) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204) · [cwalk.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:200 (cwalk: cwk_path_is_absolute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)


<a id="method-capi_373e6cb7184a409a"></a>
## `cwk_path_is_relative`

Определите, является ли путь относительным или нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет проверяться. |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_relative ( const char * path )
```

**Результат:** Возвращает true, если путь относительный, или false в противном случае.

**Форма вызова [`cwk_path_is_relative`](../os.lm2#L6225):**

```lm2
os\path\cwalk\cwk_path_is_relative(input_path)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function проверяет, является ли путь относительным или нет. Путь считается относительным, если корень не заканчивается разделителем.

</details>

**Реализация C:** [cwalk.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-941)

Источник: [cwalk.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204) · [cwalk.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:211 (cwalk: cwk_path_is_relative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:6204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6204)


<a id="method-capi_670ea66024d36ce0"></a>
## `cwk_path_is_separator`

Проверяет, указывает ли отправленный pointer на разделитель.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
CWK_PUBLIC bool cwk_path_is_separator ( const char * str )
```

**Результат:** Возвращает true, если это разделитель, или false в противном случае.

**Форма вызова [`cwk_path_is_separator`](../os.lm2#L6236):**

```lm2
os\path\cwalk\cwk_path_is_separator(input_str)
```

<a id="worked-capi_670ea66024d36ce0"></a>
**Пример на LMX · `cwk_path_is_separator`**

Сохраним ответ `cwk_path_is_separator` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := os\path\cwalk\cwk_path_is_separator(str)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function просто проверяет, указывает ли отправленный pointer на разделитель, который должен заканчиваться нулем (но не обязательно после разделителя). function вернет true, если это разделитель, или false в противном случае.

</details>

**Реализация C:** [cwalk.c:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1344)

Источник: [cwalk.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-446) · [Адаптер LMX: os.lm2:6229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6229) · [cwalk.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:6229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6229)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:457 (cwalk: cwk_path_is_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-457) · [Адаптер LMX: os.lm2:6229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6229)


<a id="method-capi_56b69d2109e12f89"></a>
## `cwk_path_join`

Соединяет два пути вместе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path_a` | `const: @char` | Первый путь, который приходит первым. |
| `path_b` | `const: @char` | Второй путь, следующий за первым. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_join ( const char * path_a , const char * path_b , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общее количество символов полного объединенного пути.

**Форма вызова [`cwk_path_join`](../os.lm2#L6348):**

```lm2
os\path\cwalk\cwk_path_join(input_path_a input_path_b input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function генерирует новый путь путем объединения двух отправленных путей. Он удалит разделители double и, в отличие от cwk_path_get_absolute, позволяет использовать два относительных пути для объединения. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (исключая символ, завершающийся нулем).

</details>

**Реализация C:** [cwalk.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-860)

Источник: [cwalk.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-117) · [Адаптер LMX: os.lm2:6336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6336) · [cwalk.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-135) · [Адаптер LMX: os.lm2:6336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6336)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:135 (cwalk: cwk_path_join)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-135) · [Адаптер LMX: os.lm2:6336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6336)


<a id="method-capi_981e5c75a2c15d7d"></a>
## `cwk_path_join_multiple`

Объединяет несколько путей вместе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `paths` | `const: @@char` | array путей, которые будут соединены. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_join_multiple ( const char * * paths , char * buffer , size_t buffer_size )
```

**Результат:** Возвращает общее количество символов полного объединенного пути.

**Форма вызова [`cwk_path_join_multiple`](../os.lm2#L6412):**

```lm2
os\path\cwalk\cwk_path_join_multiple(input_paths input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function генерирует новый путь, объединяя несколько путей вместе. Он удалит разделители double и, в отличие от cwk_path_get_absolute, позволяет использовать несколько относительных путей для объединения. Последний путь отправленного array string должен быть установлен как NULL. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (исключая символ, завершающийся нулем).

</details>

**Реализация C:** [cwalk.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-876)

Источник: [cwalk.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-138) · [Адаптер LMX: os.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6401) · [cwalk.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-156) · [Адаптер LMX: os.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6401)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:156 (cwalk: cwk_path_join_multiple)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-156) · [Адаптер LMX: os.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6401)


<a id="method-capi_1470bbef0221734d"></a>
## `cwk_path_normalize`

Создает нормализованную версию пути.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const: @char` | Путь, который будет нормализован. |
| `buffer` | `@char` | buffer, в который записывается новый путь. |
| `buffer_size` | `size_t` | Размер buffer. |

**Тип результата LMX:** `size_t`.

```c
CWK_PUBLIC size_t cwk_path_normalize ( const char * path , char * buffer , size_t buffer_size )
```

**Результат:** Размер полного нормализованного пути, если он не был усечен.

**Форма вызова [`cwk_path_normalize`](../os.lm2#L6428):**

```lm2
os\path\cwalk\cwk_path_normalize(input_path input_buffer input_buffer_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function создает нормализованную версию пути в указанном buffer. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

Для нормализованного пути будет справедливо следующее:
1) "../"  будет решена.
2) "./"  будет удален.
Разделители 3) double  будут закреплены одним разделителем.
4) суффиксы-разделители будут удалены.

</details>

**Реализация C:** [cwalk.c:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1146)

Источник: [cwalk.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-318) · [Адаптер LMX: os.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6417) · [cwalk.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-340) · [Адаптер LMX: os.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6417)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:340 (cwalk: cwk_path_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-340) · [Адаптер LMX: os.lm2:6417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6417)

<a id="scenario-data_path_normalize"></a>
**Убрать лишние переходы в пути**

Выберем Unix-правила разделителей и уберём из пути текущий каталог и переход назад. Это строковое преобразование: существование файла для него не требуется.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/os.lm2"
include: "../bindings/extensions/cwalk.lm2"

PathNormalize:
    return: int
    run:
        []char: sourcePath := "/home/ana/./notes/../report.txt\0"
        @char: normalized := Standard\malloc(128)
        Standard\assert(normalized != 0)
        os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
        size_t: length := os\path\cwk_path_normalize(@sourcePath[0], normalized, 128)
        Standard\assert(length < 128 && length = Standard\strlen(normalized))
        Standard\assert(Standard\strcmp(normalized, "/home/ana/report.txt") = 0)
        Standard\puts(normalized)
        Standard\free(normalized)
        return: 0
```

Путь /home/ana/./notes/../report.txt становится /home/ana/report.txt. Проверяем длину результата и освобождаем буфер.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_037b944d5b838ad2"></a>
## `cwk_path_set_style`

Настраивает, какой стиль пути используется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `enum_cwk_path_style` | Стиль, который будет использоваться в дальнейшем. |

```c
CWK_PUBLIC void cwk_path_set_style ( enum cwk_path_style style )
```

**Нативный результат:** `void`.

**Форма вызова [`cwk_path_set_style`](../os.lm2#L6258):**

```lm2
os\path\cwalk\cwk_path_set_style(input_style)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function определяет, какой стиль пути используется. В настоящее время поддерживаются следующие стили.

CWK_STYLE_WINDOWS: используйте обратную косую черту в качестве разделителя и тома для корня.
CWK_STYLE_UNIX: используйте косую черту в качестве разделителя и косую черту для корня.

</details>

**Реализация C:** [cwalk.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=ru#line-1467)

Источник: [cwalk.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-471) · [Адаптер LMX: os.lm2:6253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6253) · [cwalk.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-482) · [Адаптер LMX: os.lm2:6253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6253)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Исходник C: cwalk.h:482 (cwalk: cwk_path_set_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Finclude%2Fcwalk.h&lang=ru#line-482) · [Адаптер LMX: os.lm2:6253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-6253)
