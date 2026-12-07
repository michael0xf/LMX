# text_paths:cwalk — справка по методам

Закреплённая версия исходников: `1.2.9`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_69c121dbf7dbe341"></a>
## `cwk_path_change_basename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Исходный путь, который будет использоваться для измененного пути. |
| `new_basename` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Новое базовое имя, которое заменит старое. |
| `buffer` | `@char` | buffer, в который будет записан измененный путь. |
| `buffer_size` | `size_t` | Размер buffer результатов, в который записывается измененный путь. |

```c
CWK_PUBLIC size_t cwk_path_change_basename ( const char * path , const char * new_basename , char * buffer , size_t buffer_size )
```

Изменяет базовое имя пути к файлу.

Эта function изменяет базовое имя пути к файлу. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

**Результат:** Возвращает размер, который имел бы полный новый путь, если бы он не был усечен.

**Форма вызова [`cwk_path_change_basename`](../os.lm2#L4989):**

```lm2
os\path\cwalk\cwk_path_change_basename(input_path input_new_basename input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:231](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L231) · [cwalk.h:249](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L249)


<a id="method-capi_a8bd7373d7c02b53"></a>
## `cwk_path_change_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет использоваться для внесения изменений. |
| `new_extension` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Расширение, которое будет помещено в новый путь. |
| `buffer` | `@char` | output buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер output buffer, в который будет записан результат. |

```c
CWK_PUBLIC size_t cwk_path_change_extension ( const char * path , const char * new_extension , char * buffer , size_t buffer_size )
```

Изменяет расширение пути к файлу.

Эта function изменяет расширение имени файла. function добавит расширение, если базовое имя не имеет расширения, или будет использовать расширение в качестве базового имени, если путь не имеет базового имени. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

**Результат:** Возвращает общий размер вывода, если бы он не был усечен.

**Форма вызова [`cwk_path_change_extension`](../os.lm2#L5006):**

```lm2
os\path\cwalk\cwk_path_change_extension(input_path input_new_extension input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:294](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L294) · [cwalk.h:315](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L315)


<a id="method-capi_723ee1a29966d7d8"></a>
## `cwk_path_change_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Исходный путь, который получит новый корень. |
| `new_root` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Новый корень, который будет помещен в путь. |
| `buffer` | `@char` | output buffer, в который записывается результат. |
| `buffer_size` | `size_t` | Размер output buffer, в который записывается результат. |

```c
CWK_PUBLIC size_t cwk_path_change_root ( const char * path , const char * new_root , char * buffer , size_t buffer_size )
```

Изменяет корень пути.

Эта function изменяет корень пути. Это не нормализует результат.
Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

**Результат:** Возвращает общее количество символов нового пути.

**Форма вызова [`cwk_path_change_root`](../os.lm2#L5023):**

```lm2
os\path\cwalk\cwk_path_change_root(input_path input_new_root input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:171](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L171) · [cwalk.h:188](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L188)


<a id="method-capi_8ee943a741172dff"></a>
## `cwk_path_change_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `c.lmx_text_paths_cwalk_struct_cwk_segment_f2be711500` | Сегмент, который будет модификатором. |
| `value` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Новое содержание сегмента. |
| `buffer` | `@char` | buffer, в который будет записан измененный путь. |
| `buffer_size` | `size_t` | Размер output buffer. |

```c
CWK_PUBLIC size_t cwk_path_change_segment ( struct cwk_segment * segment , const char * value , char * buffer , size_t buffer_size )
```

Изменяет содержимое сегмента.

Эта function заменяет содержимое сегмента отправленным значением и выводит весь новый путь к отправленному buffer. Результату может потребоваться меньше или больше места, чем раньше, если длина нового значения отличается от исходной длины. Вывод усекается, если новый путь превышает размер отправленного buffer, но он всегда завершается нулем. Источник сегмента и отправленный buffer могут быть одинаковыми.

**Результат:** Возвращает общий размер, который был бы записан, если бы выходные данные не были усечены.

**Форма вызова [`cwk_path_change_segment`](../os.lm2#L5143):**

```lm2
os\path\cwalk\cwk_path_change_segment(input_segment input_value input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:426](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L426) · [cwalk.h:443](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L443)


<a id="method-capi_216201e0298dc98c"></a>
## `cwk_path_get_absolute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Абсолютный базовый путь, к которому будет применен относительный путь. |
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Относительный путь, который будет применен к базовому пути. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

```c
CWK_PUBLIC size_t cwk_path_get_absolute ( const char * base , const char * path , char * buffer , size_t buffer_size )
```

Генерирует абсолютный путь на основе базы.

Эта function генерирует абсолютный путь на основе базового пути и другого пути. Гарантированно возвращается абсолютный путь. Если второй отправленный путь является абсолютным, он переопределит базовый путь. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

**Результат:** Возвращает общее количество символов нового абсолютного пути.

**Форма вызова [`cwk_path_get_absolute`](../os.lm2#L4955):**

```lm2
os\path\cwalk\cwk_path_get_absolute(input_base input_path input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:74](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L74) · [cwalk.h:93](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L93)


<a id="method-capi_f6ccd4486c2de713"></a>
## `cwk_path_get_basename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |
| `basename` | `c.lmx_text_paths_cwalk_readonly_char_a1e5e4b02c` | Вывод pointer базового имени. |
| `length` | `@size_t` | Вывод длины базового имени. Это значение может быть нулевым, если оно не требуется. |

```c
CWK_PUBLIC void cwk_path_get_basename ( const char * path , const char * * basename , size_t * length )
```

Получает базовое имя пути к файлу.

Эта function получает базовое имя пути к файлу. pointer на начало базового имени будет возвращен через parameter basename. Этот pointer будет расположен на первой букве после разделителя. Длина пути к файлу будет возвращена через parameter длины. Длина будет равна нулю, а базовое имя — NULL, если базовое имя недоступно.

**Native result:** `void`.

**Форма вызова [`cwk_path_get_basename`](../os.lm2#L5059):**

```lm2
os\path\cwalk\cwk_path_get_basename(input_path input_basename input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:213](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L213) · [cwalk.h:228](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L228)


<a id="method-capi_1c7dbb91c503421f"></a>
## `cwk_path_get_dirname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |
| `length` | `@size_t` | Длина имени каталога. |

```c
CWK_PUBLIC void cwk_path_get_dirname ( const char * path , size_t * length )
```

Получает имя пути к файлу.

Эта function определяет имя каталога пути к файлу и возвращает длину, до которой символ считается его частью. Если имя каталога не найдено, длина будет равна нулю. Начало имени каталога всегда равно отправленному pointer пути.

**Native result:** `void`.

**Форма вызова [`cwk_path_get_dirname`](../os.lm2#L5102):**

```lm2
os\path\cwalk\cwk_path_get_dirname(input_path input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:252](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L252) · [cwalk.h:263](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L263)


<a id="method-capi_490390dac14bebc0"></a>
## `cwk_path_get_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |
| `extension` | `c.lmx_text_paths_cwalk_readonly_char_a1e5e4b02c` | Вывод pointer расширения. |
| `length` | `@size_t` | Вывод длины расширения. |

```c
CWK_PUBLIC bool cwk_path_get_extension ( const char * path , const char * * extension , size_t * length )
```

Получает расширение пути к файлу.

Эта function извлекает часть расширения пути к файлу. pointer на начало расширения будет возвращен через parameter расширения, если расширение найдено и возвращается true. Этот pointer будет расположен на точке. Длина имени расширения будет возвращена через parameter длины. Если расширение не найдено, оба parameter не будут затронуты и будет возвращено значение false.

**Результат:** Возвращает true, если расширение найдено, или false в противном случае.

**Форма вызова [`cwk_path_get_extension`](../os.lm2#L5074):**

```lm2
os\path\cwalk\cwk_path_get_extension(input_path input_extension input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:265](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L265) · [cwalk.h:280](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L280)


<a id="method-capi_a3ed9c04ac6e8da5"></a>
## `cwk_path_get_first_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |
| `segment` | `c.lmx_text_paths_cwalk_struct_cwk_segment_f2be711500` | Сегмент, который будет извлечен. |

```c
CWK_PUBLIC bool cwk_path_get_first_segment ( const char * path , struct cwk_segment * segment )
```

Получает первый сегмент пути.

Эта function находит первый сегмент пути. Позиция сегмента устанавливается по первому символу после разделителя, а длина учитывает все символы до следующего разделителя (исключая разделитель).

**Результат:** Возвращает true, если сегмент есть, или false, если его нет.

**Форма вызова [`cwk_path_get_first_segment`](../os.lm2#L5037):**

```lm2
os\path\cwalk\cwk_path_get_first_segment(input_path input_segment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:357](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L357) · [cwalk.h:368](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L368)


<a id="method-capi_4a01ef7cfcfaeab9"></a>
## `cwk_path_get_intersection`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path_base` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Базовый путь, который будет сравниваться с другим путем. |
| `path_other` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Другой путь, который будет сравниваться с базовым путем. |

```c
CWK_PUBLIC size_t cwk_path_get_intersection ( const char * path_base , const char * path_other )
```

Находит общие части в двух путях.

Эта function находит общие части в двух путях и возвращает числовые символы из начала базового пути, которые равны другому пути.

**Результат:** Возвращает количество символов, которые являются общими в базовом пути.

**Форма вызова [`cwk_path_get_intersection`](../os.lm2#L4842):**

```lm2
os\path\cwalk\cwk_path_get_intersection(input_path_base input_path_other)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:343](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L343) · [cwalk.h:354](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L354)


<a id="method-capi_d21933e8977a4e19"></a>
## `cwk_path_get_last_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |
| `segment` | `c.lmx_text_paths_cwalk_struct_cwk_segment_f2be711500` | Сегмент, который будет извлечен. |

```c
CWK_PUBLIC bool cwk_path_get_last_segment ( const char * path , struct cwk_segment * segment )
```

Получает последний сегмент пути.

Эта function получает последний сегмент пути. Эта function может возвращать значение false, если путь не содержит сегментов, и в этом случае отправленный parameter сегмента не изменяется. Позиция сегмента устанавливается по первому символу после разделителя, а длина учитывает все символы до конца пути (исключая разделитель).

**Результат:** Возвращает true, если сегмент есть, или false, если его нет.

**Форма вызова [`cwk_path_get_last_segment`](../os.lm2#L5045):**

```lm2
os\path\cwalk\cwk_path_get_last_segment(input_path input_segment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:371](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L371) · [cwalk.h:384](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L384)


<a id="method-capi_6cdac48814727d0f"></a>
## `cwk_path_get_next_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `c.lmx_text_paths_cwalk_struct_cwk_segment_f2be711500` | Текущий сегмент, который будет переведен на следующий. |

```c
CWK_PUBLIC bool cwk_path_get_next_segment ( struct cwk_segment * segment )
```

Переход к следующему сегменту.

Эта function перемещает текущий сегмент к следующему сегменту. Если сегментов больше не осталось, отправленная structure сегмента останется неизменной и будет возвращено значение false.

**Результат:** Возвращает true, если был найден другой сегмент, или false в противном случае.

**Форма вызова [`cwk_path_get_next_segment`](../os.lm2#L4913):**

```lm2
os\path\cwalk\cwk_path_get_next_segment(input_segment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:387](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L387) · [cwalk.h:397](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L397)


<a id="method-capi_a367a53e0140b6f9"></a>
## `cwk_path_get_previous_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `c.lmx_text_paths_cwalk_struct_cwk_segment_f2be711500` | Текущий сегмент, который будет перенесен на предыдущий. |

```c
CWK_PUBLIC bool cwk_path_get_previous_segment ( struct cwk_segment * segment )
```

Переход к предыдущему сегменту.

Эта function перемещает текущий сегмент к предыдущему сегменту. Если текущий сегмент является первым, отправленная structure сегмента останется неизменной и будет возвращено значение false.

**Результат:** Возвращает true, если перед этим сегментом есть сегмент, или false в противном случае.

**Форма вызова [`cwk_path_get_previous_segment`](../os.lm2#L4920):**

```lm2
os\path\cwalk\cwk_path_get_previous_segment(input_segment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:399](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L399) · [cwalk.h:410](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L410)


<a id="method-capi_8bdafbb7f8f05bcb"></a>
## `cwk_path_get_relative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base_directory` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Базовый путь, с которого начнется относительный путь. |
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Целевой путь, на который будет указывать относительный путь. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

```c
CWK_PUBLIC size_t cwk_path_get_relative ( const char * base_directory , const char * path , char * buffer , size_t buffer_size )
```

Генерирует относительный путь на основе базы.

Эта function генерирует относительный путь на основе базового пути и другого пути. Он определяет, как добраться до отправленного пути, начиная с базового каталога. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (за исключением символа, завершающегося нулем).

**Результат:** Возвращает общее количество символов полного пути.

**Форма вызова [`cwk_path_get_relative`](../os.lm2#L4938):**

```lm2
os\path\cwalk\cwk_path_get_relative(input_base_directory input_path input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:96](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L96) · [cwalk.h:114](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L114)


<a id="method-capi_ca73545fb5618350"></a>
## `cwk_path_get_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |
| `length` | `@size_t` | Вывод длины корня. |

```c
CWK_PUBLIC void cwk_path_get_root ( const char * path , size_t * length )
```

Определяет корень пути.

Эта function определяет корень пути, находя его длину. Корень всегда начинается с указанного пути. Если путь не имеет корня, длина будет равна нулю.

**Native result:** `void`.

**Форма вызова [`cwk_path_get_root`](../os.lm2#L5109):**

```lm2
os\path\cwalk\cwk_path_get_root(input_path input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:159](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L159) · [cwalk.h:169](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L169)


<a id="method-capi_ba6c3f7205f18531"></a>
## `cwk_path_get_segment_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segment` | `c.lmx_text_paths_cwalk_readonly_struct_cwk_segment_6250865533` | Сегмент, который будет проверен. |

```c
CWK_PUBLIC enum cwk_segment_type cwk_path_get_segment_type ( const struct cwk_segment * segment )
```

Получает type отправленного сегмента пути.

Эта function проверяет содержимое сегмента и определяет его type. В настоящее время существует три type CWK_NORMAL, CWK_CURRENT  и CWK_BACK. Сегмент CWK_NORMAL — это обычная папка или запись в файле. CWK_CURRENT — это "./", а CWK_BACK — это сегмент "../".

**Результат:** Возвращает type сегмента.

**Форма вызова [`cwk_path_get_segment_type`](../os.lm2#L4901):**

```lm2
os\path\cwalk\cwk_path_get_segment_type(input_segment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:412](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L412) · [cwalk.h:423](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L423)


<a id="method-capi_825eaee5cbc088aa"></a>
## `cwk_path_get_style`

### Аргументы

Без аргументов.

```c
CWK_PUBLIC enum cwk_path_style cwk_path_get_style ( void )
```

Получает конфигурацию стиля пути.

Эта function получает конфигурацию стиля, которая в настоящее время используется для путей. Эта конфигурация определяет, как анализируются и генерируются пути.

**Результат:** Возвращает текущую конфигурацию стиля пути.

**Форма вызова [`cwk_path_get_style`](../os.lm2#L5154):**

```lm2
os\path\cwalk\cwk_path_get_style()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [cwalk.h:484](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L484) · [cwalk.h:492](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L492)


<a id="method-capi_3c35b8300cc05418"></a>
## `cwk_path_guess_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |

```c
CWK_PUBLIC enum cwk_path_style cwk_path_guess_style ( const char * path )
```

Угадывает стиль пути.

Эта function угадывает стиль пути на основе отправленной string пути. При догадке будут учитываться корень и type косых черт, содержащихся в пути, и возвращаться стиль, который с большей вероятностью используется в пути.

**Результат:** Возвращает стиль, который, скорее всего, используется для пути.

**Форма вызова [`cwk_path_guess_style`](../os.lm2#L4878):**

```lm2
os\path\cwalk\cwk_path_guess_style(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:459](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L459) · [cwalk.h:469](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L469)


<a id="method-capi_3b21db6a7aba0a1a"></a>
## `cwk_path_has_extension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверен. |

```c
CWK_PUBLIC bool cwk_path_has_extension ( const char * path )
```

Определяет, имеет ли путь к файлу расширение.

Эта function определяет, имеет ли путь к отправленному файлу расширение.
Это будет иметь значение true, если последний сегмент пути содержит точку.

**Результат:** Возвращает true, если путь имеет расширение, или false в противном случае.

**Форма вызова [`cwk_path_has_extension`](../os.lm2#L4853):**

```lm2
os\path\cwalk\cwk_path_has_extension(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:283](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L283) · [cwalk.h:292](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L292)


<a id="method-capi_57429dc8c975e83d"></a>
## `cwk_path_is_absolute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверяться. |

```c
CWK_PUBLIC bool cwk_path_is_absolute ( const char * path )
```

Определите, является ли путь абсолютным или нет.

Эта function проверяет, является ли путь абсолютным путем или нет. Путь считается абсолютным, если его корень заканчивается разделителем.

**Результат:** Возвращает true, если путь абсолютный, или false в противном случае.

**Форма вызова [`cwk_path_is_absolute`](../os.lm2#L4860):**

```lm2
os\path\cwalk\cwk_path_is_absolute(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:191](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L191) · [cwalk.h:200](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L200)


<a id="method-capi_373e6cb7184a409a"></a>
## `cwk_path_is_relative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет проверяться. |

```c
CWK_PUBLIC bool cwk_path_is_relative ( const char * path )
```

Определите, является ли путь относительным или нет.

Эта function проверяет, является ли путь относительным или нет. Путь считается относительным, если корень не заканчивается разделителем.

**Результат:** Возвращает true, если путь относительный, или false в противном случае.

**Форма вызова [`cwk_path_is_relative`](../os.lm2#L4867):**

```lm2
os\path\cwalk\cwk_path_is_relative(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:202](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L202) · [cwalk.h:211](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L211)


<a id="method-capi_670ea66024d36ce0"></a>
## `cwk_path_is_separator`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | — |

```c
CWK_PUBLIC bool cwk_path_is_separator ( const char * str )
```

Проверяет, указывает ли отправленный pointer на разделитель.

Эта function просто проверяет, указывает ли отправленный pointer на разделитель, который должен заканчиваться нулем (но не обязательно после разделителя). function вернет true, если это разделитель, или false в противном случае.

**Результат:** Возвращает true, если это разделитель, или false в противном случае.

**Форма вызова [`cwk_path_is_separator`](../os.lm2#L4889):**

```lm2
os\path\cwalk\cwk_path_is_separator(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:446](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L446) · [cwalk.h:457](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L457)


<a id="method-capi_56b69d2109e12f89"></a>
## `cwk_path_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path_a` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Первый путь, который приходит первым. |
| `path_b` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Второй путь, следующий за первым. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

```c
CWK_PUBLIC size_t cwk_path_join ( const char * path_a , const char * path_b , char * buffer , size_t buffer_size )
```

Соединяет два пути вместе.

Эта function генерирует новый путь путем объединения двух отправленных путей. Он удалит разделители double и, в отличие от cwk_path_get_absolute, позволяет использовать два относительных пути для объединения. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (исключая символ, завершающийся нулем).

**Результат:** Возвращает общее количество символов полного объединенного пути.

**Форма вызова [`cwk_path_join`](../os.lm2#L4972):**

```lm2
os\path\cwalk\cwk_path_join(input_path_a input_path_b input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:117](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L117) · [cwalk.h:135](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L135)


<a id="method-capi_981e5c75a2c15d7d"></a>
## `cwk_path_join_multiple`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `paths` | `c.lmx_text_paths_cwalk_readonly_char_a1e5e4b02c` | array путей, которые будут соединены. |
| `buffer` | `@char` | buffer, в который будет записан результат. |
| `buffer_size` | `size_t` | Размер buffer результатов. |

```c
CWK_PUBLIC size_t cwk_path_join_multiple ( const char * * paths , char * buffer , size_t buffer_size )
```

Объединяет несколько путей вместе.

Эта function генерирует новый путь, объединяя несколько путей вместе. Он удалит разделители double и, в отличие от cwk_path_get_absolute, позволяет использовать несколько относительных путей для объединения. Последний путь отправленного array string должен быть установлен как NULL. Результат будет записан в buffer, который может быть усечен, если buffer недостаточно велик для хранения полного пути. Однако усеченный результат всегда будет завершаться нулем. Возвращаемое значение — это количество символов, которое занял бы результирующий путь, если бы он не был усечен (исключая символ, завершающийся нулем).

**Результат:** Возвращает общее количество символов полного объединенного пути.

**Форма вызова [`cwk_path_join_multiple`](../os.lm2#L5125):**

```lm2
os\path\cwalk\cwk_path_join_multiple(input_paths input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:138](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L138) · [cwalk.h:156](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L156)


<a id="method-capi_1470bbef0221734d"></a>
## `cwk_path_normalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_text_paths_cwalk_readonly_char_32b77d4d53` | Путь, который будет нормализован. |
| `buffer` | `@char` | buffer, в который записывается новый путь. |
| `buffer_size` | `size_t` | Размер buffer. |

```c
CWK_PUBLIC size_t cwk_path_normalize ( const char * path , char * buffer , size_t buffer_size )
```

Создает нормализованную версию пути.

Эта function создает нормализованную версию пути в указанном buffer. Эта function не будет записывать больше, чем может содержать указанный buffer. Однако сгенерированная string всегда заканчивается нулем, даже если записан не весь путь. function возвращает общее количество символов, которое будет иметь полный buffer, даже если он не был записан полностью. Путь может быть тем же адресом memory, что и buffer.

Для нормализованного пути будет справедливо следующее:
1) "../"  будет решена.
2) "./"  будет удален.
Разделители 3) double  будут закреплены одним разделителем.
4) суффиксы-разделители будут удалены.

**Результат:** Размер полного нормализованного пути, если он не был усечен.

**Форма вызова [`cwk_path_normalize`](../os.lm2#L5090):**

```lm2
os\path\cwalk\cwk_path_normalize(input_path input_buffer input_buffer_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:318](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L318) · [cwalk.h:340](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L340)


<a id="method-capi_037b944d5b838ad2"></a>
## `cwk_path_set_style`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `c.lmx_text_paths_cwalk_enum_cwk_path_style_6efb9a015f` | Стиль, который будет использоваться в дальнейшем. |

```c
CWK_PUBLIC void cwk_path_set_style ( enum cwk_path_style style )
```

Настраивает, какой стиль пути используется.

Эта function определяет, какой стиль пути используется. В настоящее время поддерживаются следующие стили.

CWK_STYLE_WINDOWS: используйте обратную косую черту в качестве разделителя и тома для корня.
CWK_STYLE_UNIX: используйте косую черту в качестве разделителя и косую черту для корня.

**Native result:** `void`.

**Форма вызова [`cwk_path_set_style`](../os.lm2#L4828):**

```lm2
os\path\cwalk\cwk_path_set_style(input_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cwalk.h:471](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L471) · [cwalk.h:482](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L482)
