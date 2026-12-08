# base:klib — справка по методам

Закреплённая версия исходников: `snapshot 97a0fcb790b4`. Лицензия: MIT; LICENSE.txt и уведомления в отдельных файлах сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_87da63c2c0b7a463"></a>
## `bgzf_check_EOF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | Обработчик файла BGZF открыт для чтения |

**Тип результата LMX:** `int`.

```c
int bgzf_check_EOF ( BGZF * fp )
```

Проверьте, присутствует ли маркер конца файла BGZF (EOF).

**Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

**Форма вызова [`bgzf_check_EOF`](../seq.lm2#L4324):**

```lm2
seq\klib\bgzf_check_EOF(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-460)

Источник: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_check_EOF](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)


<a id="method-capi_f50ac6a22fbbccee"></a>
## `bgzf_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |

**Тип результата LMX:** `int`.

```c
int bgzf_close ( BGZF * fp )
```

Закройте BGZF и освободите все связанные ресурсы.

**Результат:** 0 в случае успеха и -1 в случае ошибки.

**Форма вызова [`bgzf_close`](../seq.lm2#L4331):**

```lm2
seq\klib\bgzf_close(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-433)

Источник: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_close](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)


<a id="method-capi_485ef2424e2c4cf8"></a>
## `bgzf_dopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | file descriptor |
| `mode` | `const_char_ptr` | соответствие режима /[rwu0-9]+/: 'r'  для чтения, 'w' для записи, а цифра указывает уровень сжатия zlib; если присутствуют оба 'r' и 'w', 'w' игнорируется. |

**Тип результата LMX:** `@BGZF`.

```c
BGZF * bgzf_dopen ( int fd , const char * mode )
```

Откройте существующий file descriptor для чтения или записи.

**Результат:** обработчик файлов BGZF; 0 при ошибке

**Форма вызова [`bgzf_dopen`](../seq.lm2#L3307):**

```lm2
seq\klib\bgzf_dopen(input_fd input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-154)

Источник: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_dopen](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)


<a id="method-capi_ebd7fe240f351982"></a>
## `bgzf_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | Состояние потока блочного gzip с файловым дескриптором и буферами сжатого и распакованного блока. † |

**Тип результата LMX:** `int`.

```c
int bgzf_flush ( BGZF * fp )
```

Запишите данные из buffer в файл.

**Нативный результат:** `int`.

**Форма вызова [`bgzf_flush`](../seq.lm2#L4337):**

```lm2
seq\klib\bgzf_flush(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-391)

Источник: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_flush](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)


<a id="method-capi_56fe30f9a753d09e"></a>
## `bgzf_flush_try`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | Состояние потока блочного gzip с файловым дескриптором и буферами сжатого и распакованного блока. † |
| `size` | `native_ssize_t` | Число дополнительных несжатых байтов, вместимость которых проверяется перед сбросом блока. † |

**Тип результата LMX:** `int`.

```c
int bgzf_flush_try ( BGZF * fp , ssize_t size )
```

Сбросить файл, если оставшийся размер buffer меньше _size_.

**Нативный результат:** `int`.

**Форма вызова [`bgzf_flush_try`](../seq.lm2#L3590):**

```lm2
seq\klib\bgzf_flush_try(input_fp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-407)

Источник: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_flush_try](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)


<a id="method-capi_81ab0deea6128d3d"></a>
## `bgzf_getc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |

**Тип результата LMX:** `int`.

```c
int bgzf_getc ( BGZF * fp )
```

Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

**Результат:** чтение byte; -1 о конце файла или ошибке

**Форма вызова [`bgzf_getc`](../seq.lm2#L4344):**

```lm2
seq\klib\bgzf_getc(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-505)

Источник: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_getc](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)


<a id="method-capi_349a1e80170a7bc3"></a>
## `bgzf_getline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |
| `delim` | `int` | разделитель |
| `str` | `@kstring_t` | string для записи; должен быть инициализирован |

**Тип результата LMX:** `int`.

```c
int bgzf_getline ( BGZF * fp , int delim , kstring_t * str )
```

Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

**Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

**Форма вызова [`bgzf_getline`](../seq.lm2#L3577):**

```lm2
seq\klib\bgzf_getline(input_fp input_delim input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-525)

Источник: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_getline](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)


<a id="method-capi_95c28d4ddeed065c"></a>
## `bgzf_is_bgzf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const_char_ptr` | имя файла |

**Тип результата LMX:** `int`.

```c
int bgzf_is_bgzf ( const char * fn )
```

Проверьте, имеет ли файл format BGZF.

**Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

**Форма вызова [`bgzf_is_bgzf`](../seq.lm2#L2564):**

```lm2
seq\klib\bgzf_is_bgzf(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-493)

Источник: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_is_bgzf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)


<a id="method-capi_d8853ded5ecc1cf0"></a>
## `bgzf_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mode` | `const_char_ptr` | Строка режима файлового доступа и сжатия потока BGZF. † |

**Тип результата LMX:** `@BGZF`.

```c
BGZF * bgzf_open ( const char * path , const char * mode )
```

Откройте указанный файл для чтения или записи.

**Нативный результат:** `BGZF *`.

**Форма вызова [`bgzf_open`](../seq.lm2#L2585):**

```lm2
seq\klib\bgzf_open(input_path input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-137)

Источник: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_open](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)


<a id="method-capi_82e5a7ae726769ca"></a>
## `bgzf_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |
| `data` | `@` | array данных для чтения |
| `length` | `native_ssize_t` | размер данных для чтения |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t bgzf_read ( BGZF * fp , void * data , ssize_t length )
```

Считайте до _length_ byte из файла, хранящегося в _data_.

**Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

**Форма вызова [`bgzf_read`](../seq.lm2#L3606):**

```lm2
seq\klib\bgzf_read(input_fp input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-363)

Источник: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_read](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)


<a id="method-capi_787f4bf5c702b0f4"></a>
## `bgzf_read_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | Состояние потока блочного gzip с файловым дескриптором и буферами сжатого и распакованного блока. † |

**Тип результата LMX:** `int`.

```c
int bgzf_read_block ( BGZF * fp )
```

Прочтите следующий блок BGZF.

**Нативный результат:** `int`.

**Форма вызова [`bgzf_read_block`](../seq.lm2#L4350):**

```lm2
seq\klib\bgzf_read_block(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-328)

Источник: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_read_block](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)


<a id="method-capi_193863d0615ac20f"></a>
## `bgzf_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |
| `pos` | `int64_t` | offset виртуального файла, возвращаемое bgzf_tell() |
| `whence` | `int` | должно быть SEEK_SET |

**Тип результата LMX:** `int64_t`.

```c
int64_t bgzf_seek ( BGZF * fp , int64_t pos , int whence )
```

Установите файл для чтения из местоположения, указанного _pos_.

**Результат:** 0 в случае успеха и -1 в случае ошибки.

**Форма вызова [`bgzf_seek`](../seq.lm2#L3561):**

```lm2
seq\klib\bgzf_seek(input_fp input_pos input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-472)

Источник: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_seek](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)


<a id="method-capi_c133e6ae9c5c5404"></a>
## `bgzf_set_cache_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |
| `size` | `int` | размер cache в byte; 0 для отключения кэширования (по умолчанию) |

```c
void bgzf_set_cache_size ( BGZF * fp , int size )
```

Установите размер cache. Эффективен только при компиляции с -DBGZF_CACHE.

**Нативный результат:** `void`.

**Форма вызова [`bgzf_set_cache_size`](../seq.lm2#L3545):**

```lm2
seq\klib\bgzf_set_cache_size(input_fp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-455)

Источник: [bgzf.h:157](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L157) · [bgzf.h:163](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_set_cache_size](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)


<a id="method-capi_bbe2962e08dbdaca"></a>
## `bgzf_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@BGZF` | BGZF обработчик файлов |
| `data` | `const_void_ptr` | array данных для записи |
| `length` | `native_ssize_t` | размер данных для записи |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t bgzf_write ( BGZF * fp , const void * data , ssize_t length )
```

Запишите _length_ byte из _data_ в файл.

**Результат:** количество фактически записанных byte; -1 при ошибке

**Форма вызова [`bgzf_write`](../seq.lm2#L3533):**

```lm2
seq\klib\bgzf_write(input_fp input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bgzf.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fbgzf.c&lang=ru#line-414)

Источник: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: bgzf_write](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)


<a id="method-capi_97684286baa2bfe7"></a>
## `calloc2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_row` | `int` | Число отдельно выделяемых строк двумерного массива. † |
| `n_col` | `int` | Число элементов с нулевым начальным содержимым в каждой строке. † |
| `size` | `int` | Размер одного элемента массива в байтах. † |

**Тип результата LMX:** `@@`.

```c
static inline void * * calloc2 ( int n_row , int n_col , int size )
```

**Нативный результат:** `void * *`.

**Форма вызова [`calloc2`](../seq.lm2#L2812):**

```lm2
seq\klib\calloc2(input_n_row input_n_col input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [khmm.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.h&lang=ru#line-97)

Источник: [khmm.h:97](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: calloc2](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)


<a id="method-capi_38d28ecff2186262"></a>
## `hmm_Q`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `he` | `@const_hmm_exp_t` | Ожидаемые числа переходов и эмиссий вместе с сохранённым вкладом в целевую функцию EM. † |

**Тип результата LMX:** `FLOAT`.

```c
FLOAT hmm_Q ( const hmm_par_t * hp , const hmm_exp_t * he )
```

function Q, которая должна быть максимизирована в EM

function EM-Q

**Нативный результат:** `FLOAT`.

**Форма вызова [`hmm_Q`](../seq.lm2#L3786):**

```lm2
seq\klib\hmm_Q(input_hp input_he)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-363)

Источник: [khmm.c:361](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L361) · [khmm.h:88](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L88) · [khmm.h:89](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_Q](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)


<a id="method-capi_8ab9b8dd7b27c47c"></a>
## `hmm_Q0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `he` | `@hmm_exp_t` | Ожидаемые числа переходов и эмиссий вместе с сохранённым вкладом в целевую функцию EM. † |

**Тип результата LMX:** `FLOAT`.

```c
FLOAT hmm_Q0 ( const hmm_par_t * hp , hmm_exp_t * he )
```

**Нативный результат:** `FLOAT`.

**Форма вызова [`hmm_Q0`](../seq.lm2#L3836):**

```lm2
seq\klib\hmm_Q0(input_hp input_he)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-326)

Источник: [khmm.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_Q0](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)


<a id="method-capi_4d0108a8a1c8b39a"></a>
## `hmm_Viterbi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `hd` | `@hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

**Тип результата LMX:** `FLOAT`.

```c
FLOAT hmm_Viterbi ( const hmm_par_t * hp , hmm_data_t * hd )
```

Витерби, прямые и обратные алгоритмы

Алгоритм Витерби

**Нативный результат:** `FLOAT`.

**Форма вызова [`hmm_Viterbi`](../seq.lm2#L3799):**

```lm2
seq\klib\hmm_Viterbi(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-83)

Источник: [khmm.c:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L81) · [khmm.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L73) · [khmm.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_Viterbi](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)


<a id="method-capi_cdb1f0d3d77383c2"></a>
## `hmm_add_expect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `he0` | `@const_hmm_exp_t` | Исходные ожидаемые числа, добавляемые к целевой статистике. † |
| `he1` | `@hmm_exp_t` | Входные и выходные ожидаемые числа, накапливающие исходную статистику. † |

```c
void hmm_add_expect ( const hmm_exp_t * he0 , hmm_exp_t * he1 )
```

добавить счетчики he0 к счетчикам he1

добавить he0 к he1

**Нативный результат:** `void`.

**Форма вызова [`hmm_add_expect`](../seq.lm2#L3730):**

```lm2
seq\klib\hmm_add_expect(input_he0 input_he1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-346)

Источник: [khmm.c:344](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L344) · [khmm.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L86) · [khmm.h:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_add_expect](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)


<a id="method-capi_0606e983e49f42ba"></a>
## `hmm_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `hd` | `@hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

```c
void hmm_backward ( const hmm_par_t * hp , hmm_data_t * hd )
```

обратный алгоритм

**Нативный результат:** `void`.

**Форма вызова [`hmm_backward`](../seq.lm2#L3810):**

```lm2
seq\klib\hmm_backward(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-210)

Источник: [khmm.c:208](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L208) · [khmm.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_backward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)


<a id="method-capi_a34e58252f35fa8b"></a>
## `hmm_delete_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hd` | `@hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

```c
void hmm_delete_data ( hmm_data_t * hd )
```

**Нативный результат:** `void`.

**Форма вызова [`hmm_delete_data`](../seq.lm2#L4429):**

```lm2
seq\klib\hmm_delete_data(input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-46)

Источник: [khmm.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_delete_data](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)


<a id="method-capi_b4ecf8377bdac2a5"></a>
## `hmm_delete_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `he` | `@hmm_exp_t` | Ожидаемые числа переходов и эмиссий вместе с сохранённым вкладом в целевую функцию EM. † |

```c
void hmm_delete_exp ( hmm_exp_t * he )
```

**Нативный результат:** `void`.

**Форма вызова [`hmm_delete_exp`](../seq.lm2#L4438):**

```lm2
seq\klib\hmm_delete_exp(input_he)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-71)

Источник: [khmm.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_delete_exp](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)


<a id="method-capi_7fcbac7ebdf22e16"></a>
## `hmm_delete_par`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |

```c
void hmm_delete_par ( hmm_par_t * hp )
```

**Нативный результат:** `void`.

**Форма вызова [`hmm_delete_par`](../seq.lm2#L4447):**

```lm2
seq\klib\hmm_delete_par(input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-24)

Источник: [khmm.h:66](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_delete_par](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)


<a id="method-capi_52e3a753c87ca7f4"></a>
## `hmm_expect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `hd` | `@const_hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

**Тип результата LMX:** `@hmm_exp_t`.

```c
hmm_exp_t * hmm_expect ( const hmm_par_t * hp , const hmm_data_t * hd )
```

ожидаемое количество переходов и выбросов

ожидаемое количество

**Нативный результат:** `hmm_exp_t *`.

**Форма вызова [`hmm_expect`](../seq.lm2#L3756):**

```lm2
seq\klib\hmm_expect(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-297)

Источник: [khmm.c:295](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L295) · [khmm.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L84) · [khmm.h:85](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_expect](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)


<a id="method-capi_8389c1ec5280e5e2"></a>
## `hmm_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `hd` | `@hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

```c
void hmm_forward ( const hmm_par_t * hp , hmm_data_t * hd )
```

прямой алгоритм

**Нативный результат:** `void`.

**Форма вызова [`hmm_forward`](../seq.lm2#L3817):**

```lm2
seq\klib\hmm_forward(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-145)

Источник: [khmm.c:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L143) · [khmm.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_forward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)


<a id="method-capi_f29b7270c41e4a0e"></a>
## `hmm_lk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hd` | `@const_hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

**Тип результата LMX:** `FLOAT`.

```c
FLOAT hmm_lk ( const hmm_data_t * hd )
```

логарифмическое правдоподобие наблюдений (естественное)

логарифмическое правдоподобие наблюдения

**Нативный результат:** `FLOAT`.

**Форма вызова [`hmm_lk`](../seq.lm2#L4361):**

```lm2
seq\klib\hmm_lk(input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-245)

Источник: [khmm.c:243](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L243) · [khmm.h:78](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L78) · [khmm.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_lk](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)


<a id="method-capi_56c17ecfddd8f7d6"></a>
## `hmm_new_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `L` | `int` | Число наблюдаемых либо моделируемых символов последовательности. † |
| `seq` | `const_char_ptr` | Закодированные символы наблюдений для анализа правдоподобия и пути состояний. † |
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |

**Тип результата LMX:** `@hmm_data_t`.

```c
hmm_data_t * hmm_new_data ( int L , const char * seq , const hmm_par_t * hp )
```

инициализировать и уничтожить hmm_data_t

новый/удалить hmm_data_t

**Нативный результат:** `hmm_data_t *`.

**Форма вызова [`hmm_new_data`](../seq.lm2#L3334):**

```lm2
seq\klib\hmm_new_data(input_L input_seq input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-37)

Источник: [khmm.c:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L35) · [khmm.h:67](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L67) · [khmm.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_new_data](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)


<a id="method-capi_eef47ff45daf158f"></a>
## `hmm_new_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |

**Тип результата LMX:** `@hmm_exp_t`.

```c
hmm_exp_t * hmm_new_exp ( const hmm_par_t * hp )
```

инициализировать и уничтожить hmm_exp_t

новый/удалить hmm_exp_t

**Нативный результат:** `hmm_exp_t *`.

**Форма вызова [`hmm_new_exp`](../seq.lm2#L4372):**

```lm2
seq\klib\hmm_new_exp(input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-60)

Источник: [khmm.c:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L58) · [khmm.h:70](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L70) · [khmm.h:71](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_new_exp](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)


<a id="method-capi_146269dc5da7c7de"></a>
## `hmm_new_par`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Число возможных символов наблюдения в алфавите модели. † |
| `n` | `int` | Число скрытых состояний модели. † |

**Тип результата LMX:** `@hmm_par_t`.

```c
hmm_par_t * hmm_new_par ( int m , int n )
```

инициализировать и уничтожить hmm_par_t

новый/удалить hmm_par_t

**Нативный результат:** `hmm_par_t *`.

**Форма вызова [`hmm_new_par`](../seq.lm2#L2799):**

```lm2
seq\klib\hmm_new_par(input_m input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-10)

Источник: [khmm.c:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L8) · [khmm.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L64) · [khmm.h:65](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_new_par](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)


<a id="method-capi_896d6db68f4a1387"></a>
## `hmm_post_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `hd` | `@hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |

```c
void hmm_post_decode ( const hmm_par_t * hp , hmm_data_t * hd )
```

апостериорное декодирование

**Нативный результат:** `void`.

**Форма вызова [`hmm_post_decode`](../seq.lm2#L3824):**

```lm2
seq\klib\hmm_post_decode(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-264)

Источник: [khmm.c:262](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L262) · [khmm.h:82](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L82) · [khmm.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_post_decode](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)


<a id="method-capi_d49a601b24731755"></a>
## `hmm_post_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `hd` | `@const_hmm_data_t` | Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний. † |
| `u` | `int` | Позиция в последовательности наблюдений, начиная с единицы, для расчёта апостериорных вероятностей состояний. † |
| `prob` | `@FLOAT` | Выходной массив для одной апостериорной вероятности на скрытое состояние. † |

**Тип результата LMX:** `FLOAT`.

```c
FLOAT hmm_post_state ( const hmm_par_t * hp , const hmm_data_t * hd , int u , FLOAT * prob )
```

апостериорная вероятность в позиции последовательности

апостериорная вероятность состояний

**Нативный результат:** `FLOAT`.

**Форма вызова [`hmm_post_state`](../seq.lm2#L3773):**

```lm2
seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-286)

Источник: [khmm.c:284](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L284) · [khmm.h:80](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L80) · [khmm.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_post_state](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)


<a id="method-capi_4fb2bac07983c619"></a>
## `hmm_pre_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |

```c
void hmm_pre_backward ( hmm_par_t * hp )
```

предварительно рассчитать hp->ae

**Нативный результат:** `void`.

**Форма вызова [`hmm_pre_backward`](../seq.lm2#L4453):**

```lm2
seq\klib\hmm_pre_backward(input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-194)

Источник: [khmm.c:192](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L192) · [khmm.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_pre_backward](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)


<a id="method-capi_d936d36d9ec5b7c2"></a>
## `hmm_simulate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@const_hmm_par_t` | Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий. † |
| `L` | `int` | Число наблюдаемых либо моделируемых символов последовательности. † |

**Тип результата LMX:** `@char`.

```c
char * hmm_simulate ( const hmm_par_t * hp , int L )
```

моделировать последовательности

симулировать последовательность

**Нативный результат:** `char *`.

**Форма вызова [`hmm_simulate`](../seq.lm2#L3743):**

```lm2
seq\klib\hmm_simulate(input_hp input_L)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [khmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhmm.c&lang=ru#line-386)

Источник: [khmm.c:384](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L384) · [khmm.h:91](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L91) · [khmm.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: hmm_simulate](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)


<a id="method-capi_2b30ff58570fae00"></a>
## `kba_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | Состояние блочной арены с выделенными участками и сохранённой позицией выделения. † |
| `len` | `uint` | размер memory, которую нужно выделить |
| `aln` | `uint` | alignment; должна быть степенью 2 |

**Тип результата LMX:** `@`.

```c
void * kba_alloc ( void * kba , unsigned len , unsigned aln )
```

Выделить memory из заблокированной arena

**Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

**Форма вызова [`kba_alloc`](../seq.lm2#L3701):**

```lm2
seq\klib\kba_alloc(input_kba input_len input_aln)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kbarena.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-62)

Источник: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f6d2f072a45130d1"></a>
## `kba_capacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ba_` | `const_void_ptr` | Состояние блочной арены с выделенными участками и сохранённой позицией выделения. † |

**Тип результата LMX:** `size_t`.

```c
size_t kba_capacity ( const void * ba_ )
```

Получить емкость в byte

**Нативный результат:** `size_t`.

**Форма вызова [`kba_capacity`](../seq.lm2#L2687):**

```lm2
seq\klib\kba_capacity(input_ba_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kbarena.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-52)

Источник: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7618572d6b658ce5"></a>
## `kba_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | Состояние блочной арены с выделенными участками и сохранённой позицией выделения. † |

```c
void kba_destroy ( void * kba )
```

Уничтожить заблокированную arena

**Нативный результат:** `void`.

**Форма вызова [`kba_destroy`](../seq.lm2#L4267):**

```lm2
seq\klib\kba_destroy(input_kba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kbarena.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-42)

Источник: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bd8c66105a13329d"></a>
## `kba_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blen` | `uint` | длина блока в byte |

**Тип результата LMX:** `@`.

```c
void * kba_init ( unsigned blen )
```

Инициализировать заблокированную arena

**Результат:** pointer на заблокированную arena

**Форма вызова [`kba_init`](../seq.lm2#L4577):**

```lm2
seq\klib\kba_init(input_blen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kbarena.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-29)

Источник: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_45db50e4dcaf93f8"></a>
## `kba_restore`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | Состояние блочной арены с выделенными участками и сохранённой позицией выделения. † |

**Тип результата LMX:** `int`.

```c
int kba_restore ( void * kba )
```

Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

**Нативный результат:** `int`.

**Форма вызова [`kba_restore`](../seq.lm2#L4252):**

```lm2
seq\klib\kba_restore(input_kba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kbarena.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-96)

Источник: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ef03f2a5b75c09d2"></a>
## `kba_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | Состояние блочной арены с выделенными участками и сохранённой позицией выделения. † |

**Тип результата LMX:** `int`.

```c
int kba_save ( void * kba )
```

Сохранить состояние

**Нативный результат:** `int`.

**Форма вызова [`kba_save`](../seq.lm2#L4258):**

```lm2
seq\klib\kba_save(input_kba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kbarena.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbarena.c&lang=ru#line-86)

Источник: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7df32c931ac1efdd"></a>
## `kbi_DNAcount64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `uint64_t` | Упакованные символы ДНК с двумя битами на нуклеотид. † |
| `c` | `int` | Двухбитный код нуклеотида, вхождения которого подсчитываются. † |

**Тип результата LMX:** `uint64_t`.

```c
static inline uint64_t kbi_DNAcount64 ( uint64_t y , int c )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`kbi_DNAcount64`](../seq.lm2#L4188):**

```lm2
seq\klib\kbi_DNAcount64(input_y input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kbit.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=ru#line-13)

Источник: [kbit.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L13)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_b4d0dbe3a1b44fd8"></a>
## `kbi_popcount64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `uint64_t` | 64-битное слово, единичные биты которого подсчитываются. † |

**Тип результата LMX:** `uint64_t`.

```c
static inline uint64_t kbi_popcount64 ( uint64_t y )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`kbi_popcount64`](../seq.lm2#L4605):**

```lm2
seq\klib\kbi_popcount64(input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kbit.h:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkbit.h&lang=ru#line-6)

Источник: [kbit.h:6](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L6)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6bfaf7ab6ec12b22"></a>
## `kcalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |
| `count` | `size_t` | Число выделяемых элементов с нулевым начальным содержимым. † |
| `size` | `size_t` | Размер одного выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * kcalloc ( void * km , size_t count , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`kcalloc`](../seq.lm2#L3685):**

```lm2
seq\klib\kcalloc(input_km input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-157)

Источник: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7ed11dd71058eaf8"></a>
## `kclose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@` | Непрозрачный дескриптор открытого входа, связанные ресурсы которого освобождаются. † |

**Тип результата LMX:** `int`.

```c
int kclose ( void * handle )
```

**Нативный результат:** `int`.

**Форма вызова [`kclose`](../seq.lm2#L4242):**

```lm2
seq\klib\kclose(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kopen.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-305)

Источник: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bb652c4c124466ac"></a>
## `ke_core_sstq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | измерение |
| `b` | `@double` | диагональ и собственные значения при возврате ([n]; вход и выход) |
| `c` | `@double` | субдиагональный ([n]; в) |
| `q` | `@double` | матрица преобразования и собственные векторы при возврате ([n*n]; вход и выход) |
| `cal_ev` | `int` | вычислять собственные векторы или нет (без векторов быстрее) |
| `eps` | `double` | точность |
| `l` | `int` | максимальное количество итераций |

**Тип результата LMX:** `int`.

```c
int ke_core_sstq ( int n , double * b , double * c , double * q , int cal_ev , double eps , int l )
```

Вычислите собственные значения и собственные векторы для трехдиагональной матрицы

**Результат:** 0 об успехе; KE_EXCESS_ITER, если слишком много итераций

**Форма вызова [`ke_core_sstq`](../seq.lm2#L3438):**

```lm2
seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keigen.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=ru#line-79)

Источник: [keigen.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L34) · [keigen.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_151dd692a6911762"></a>
## `ke_core_strq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | измерение |
| `q` | `@double` | входная матрица и матрица преобразования ([n*n]; вход и выход) |
| `b` | `@double` | диагональ ([n]; выход) |
| `c` | `@double` | субдиагональный ([n]; выход) |

```c
void ke_core_strq ( int n , double * q , double * b , double * c )
```

Преобразуйте действительную симметричную матрицу в трехдиагональную матрицу

**Нативный результат:** `void`.

**Форма вызова [`ke_core_strq`](../seq.lm2#L3414):**

```lm2
seq\klib\ke_core_strq(input_n input_q input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keigen.c:5](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=ru#line-5)

Источник: [keigen.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L24) · [keigen.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L32)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7a7904e9de8bd086"></a>
## `ke_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |

```c
void ke_destroy ( kexpr_t * ke )
```

свободная memory, выделяемая во время синтаксического анализа

**Нативный результат:** `void`.

**Форма вызова [`ke_destroy`](../seq.lm2#L4482):**

```lm2
seq\klib\ke_destroy(input_ke)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-421)

Источник: [kexpr.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L34) · [kexpr.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L35)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dfbe229775c63c57"></a>
## `ke_eigen_sd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | измерение |
| `a` | `@double` | входная матрица и собственные значения при возврате ([n*n]; вход и выход) |
| `v` | `@double` | собственные значения ([n]; out) |
| `cal_ev` | `int` | вычислять собственные векторы или нет (быстрее без векторов) |
| `eps` | `double` | точность (<= 0 по умолчанию) |
| `max_iter` | `int` | Максимальное число итераций, разрешённых решателю собственных значений. † |

**Тип результата LMX:** `int`.

```c
int ke_eigen_sd ( int n , double * a , double * v , int cal_ev , double eps , int max_iter )
```

Вычислите собственные значения/векторы для плотной симметричной матрицы

**Результат:** 0 об успехе; KE_EXCESS_ITER, если слишком много итераций

**Форма вызова [`ke_eigen_sd`](../seq.lm2#L3398):**

```lm2
seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [keigen.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkeigen.c&lang=ru#line-175)

Источник: [keigen.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L10) · [keigen.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L22)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_54aa953f83028ec5"></a>
## `ke_eval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@const_kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `_i` | `@int64_t` | Принимает вычисленное значение при целочисленном результате выражения. † |
| `_r` | `@double` | Принимает вычисленное значение при вещественном результате выражения. † |
| `_s` | `const_char_ptr_ptr` | Принимает указатель строки при текстовом результате выражения. † |
| `ret_type` | `@int` | Принимает признак типа вычисленного результата. † |

**Тип результата LMX:** `int`.

```c
int ke_eval ( const kexpr_t * ke , int64_t * _i , double * _r , const char * * _s , int * ret_type )
```

оценить выражение; вернуть error code; окончательное значение возвращается через pointer

**Нативный результат:** `int`.

**Форма вызова [`ke_eval`](../seq.lm2#L3878):**

```lm2
seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-366)

Источник: [kexpr.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L56) · [kexpr.h:57](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L57)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_204bff263cf8d2cf"></a>
## `ke_eval_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@const_kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `err` | `@int` | Принимает сведения об ошибке разбора либо вычисления. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t ke_eval_int ( const kexpr_t * ke , int * err )
```

**Нативный результат:** `int64_t`.

**Форма вызова [`ke_eval_int`](../seq.lm2#L3859):**

```lm2
seq\klib\ke_eval_int(input_ke input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-401)

Источник: [kexpr.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L58)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c4c2774230082fc6"></a>
## `ke_eval_real`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@const_kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `err` | `@int` | Принимает сведения об ошибке разбора либо вычисления. † |

**Тип результата LMX:** `double`.

```c
double ke_eval_real ( const kexpr_t * ke , int * err )
```

**Нативный результат:** `double`.

**Форма вызова [`ke_eval_real`](../seq.lm2#L3848):**

```lm2
seq\klib\ke_eval_real(input_ke input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-411)

Источник: [kexpr.h:59](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fad7a63f20eb6de0"></a>
## `ke_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_s` | `const_char_ptr` | Текст выражения для разбора во внутреннее представление. † |
| `err` | `@int` | Принимает сведения об ошибке разбора либо вычисления. † |

**Тип результата LMX:** `@kexpr_t`.

```c
kexpr_t * ke_parse ( const char * _s , int * err )
```

проанализировать выражение и вернуть ошибки в $err

**Нативный результат:** `kexpr_t *`.

**Форма вызова [`ke_parse`](../seq.lm2#L3168):**

```lm2
seq\klib\ke_parse(input__s input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-354)

Источник: [kexpr.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L31) · [kexpr.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L32)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_3315d02ab00bf953"></a>
## `ke_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@const_kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |

```c
void ke_print ( const kexpr_t * ke )
```

напечатайте выражение в обратной польской записи (RPN)

**Нативный результат:** `void`.

**Форма вызова [`ke_print`](../seq.lm2#L4382):**

```lm2
seq\klib\ke_print(input_ke)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-517)

Источник: [kexpr.h:61](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L61) · [kexpr.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c079b72b7b7175ba"></a>
## `ke_set_default_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |

**Тип результата LMX:** `int`.

```c
int ke_set_default_func ( kexpr_t * ke )
```

установить математические function по умолчанию

**Нативный результат:** `int`.

**Форма вызова [`ke_set_default_func`](../seq.lm2#L4473):**

```lm2
seq\klib\ke_set_default_func(input_ke)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-494)

Источник: [kexpr.h:50](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L50) · [kexpr.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_c7f2bd29dd19f81a"></a>
## `ke_set_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `var` | `const_char_ptr` | Имя переменной выражения, которой назначается значение. † |
| `x` | `int64_t` | Целое, вещественное либо строковое значение выбранной переменной выражения. † |

**Тип результата LMX:** `int`.

```c
int ke_set_int ( kexpr_t * ke , const char * var , int64_t x )
```

установите для переменной integer значение и верните вхождение переменной

**Нативный результат:** `int`.

**Форма вызова [`ke_set_int`](../seq.lm2#L3983):**

```lm2
seq\klib\ke_set_int(input_ke input_var input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-432)

Источник: [kexpr.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L37) · [kexpr.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L38)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_2152d7fcafceb936"></a>
## `ke_set_real`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `var` | `const_char_ptr` | Имя переменной выражения, которой назначается значение. † |
| `x` | `double` | Целое, вещественное либо строковое значение выбранной переменной выражения. † |

**Тип результата LMX:** `int`.

```c
int ke_set_real ( kexpr_t * ke , const char * var , double x )
```

установите для переменной реальное значение и верните вхождение переменной

**Нативный результат:** `int`.

**Форма вызова [`ke_set_real`](../seq.lm2#L3968):**

```lm2
seq\klib\ke_set_real(input_ke input_var input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-444)

Источник: [kexpr.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L40) · [kexpr.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L41)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d01f5fe0eed0132d"></a>
## `ke_set_real_func1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `name` | `const_char_ptr` | Имя функции, делаемой доступной для вызова внутри разобранных выражений. † |
| `func` | `ke_set_real_func1_func_callback` | Машинный обработчик с вещественным результатом и объявленным числом аргументов. † |

**Тип результата LMX:** `int`.

```c
int ke_set_real_func1 ( kexpr_t * ke , const char * name , double ( * func ) ( double ) )
```

установить пользовательскую function

**Нативный результат:** `int`.

**Форма вызова [`ke_set_real_func1`](../seq.lm2#L3998):**

```lm2
seq\klib\ke_set_real_func1(input_ke input_name input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-472)

Источник: [kexpr.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L46) · [kexpr.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_17fe4aa4dcc1f7e2"></a>
## `ke_set_real_func2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `name` | `const_char_ptr` | Имя функции, делаемой доступной для вызова внутри разобранных выражений. † |
| `func` | `ke_set_real_func2_func_callback` | Машинный обработчик с вещественным результатом и объявленным числом аргументов. † |

**Тип результата LMX:** `int`.

```c
int ke_set_real_func2 ( kexpr_t * ke , const char * name , double ( * func ) ( double , double ) )
```

**Нативный результат:** `int`.

**Форма вызова [`ke_set_real_func2`](../seq.lm2#L4012):**

```lm2
seq\klib\ke_set_real_func2(input_ke input_name input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-483)

Источник: [kexpr.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L48)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_2801ef6b87b2af61"></a>
## `ke_set_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |
| `var` | `const_char_ptr` | Имя переменной выражения, которой назначается значение. † |
| `x` | `const_char_ptr` | Целое, вещественное либо строковое значение выбранной переменной выражения. † |

**Тип результата LMX:** `int`.

```c
int ke_set_str ( kexpr_t * ke , const char * var , const char * x )
```

установите переменную в строковое значение и верните вхождение переменной

**Нативный результат:** `int`.

**Форма вызова [`ke_set_str`](../seq.lm2#L3953):**

```lm2
seq\klib\ke_set_str(input_ke input_var input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-456)

Источник: [kexpr.h:43](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L43) · [kexpr.h:44](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_02e4f818aba28355"></a>
## `ke_unset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@kexpr_t` | Разобранное выражение с операторами, переменными и привязанными значениями функций. † |

```c
void ke_unset ( kexpr_t * e )
```

отметить все переменные как неустановленные

**Нативный результат:** `void`.

**Форма вызова [`ke_unset`](../seq.lm2#L4463):**

```lm2
seq\klib\ke_unset(input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kexpr.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkexpr.c&lang=ru#line-508)

Источник: [kexpr.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L53) · [kexpr.h:54](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L54)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_267113ae0eade2bf"></a>
## `ketopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@ketopt_t` | статус; должен быть инициализирован KETOPT_INIT при первом вызове |
| `argc` | `int` | длина argv[] |
| `argv` | `char_ptr_array_parameter` | список argument командной строки; argv[0] игнорируется |
| `permute` | `int` | ненулевое значение, чтобы переместить параметры перед argument, не являющимися опциями. |
| `ostr` | `const_char_ptr` | string опции |
| `longopts` | `@const_ko_longopt_t` | длинные варианты |

**Тип результата LMX:** `int`.

```c
static int ketopt ( ketopt_t * s , int argc , char * argv [ ] , int permute , const char * ostr , const ko_longopt_t * longopts )
```

Анализ параметров и argument командной строки

Эта function имеет интерфейс, аналогичный GNU() getopt_long(). Каждый вызов анализирует одну опцию и возвращает имя опции.  s->arg указывает на argument опции, если он присутствует. function возвращает -1 при анализе всех argument командной строки. В этом случае s->ind — это index первого argument, не являющегося опцией.

**Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

**Форма вызова [`ketopt`](../seq.lm2#L3938):**

```lm2
seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ketopt.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-56)

Источник: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_164756a04184d721"></a>
## `ketopt_permute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argv` | `char_ptr_array_parameter` | Массив указателей аргументов, переставляемый переносом одного элемента влево. † |
| `j` | `int` | Индекс перемещаемого элемента аргументов. † |
| `n` | `int` | Число позиций переноса выбранного элемента влево. † |

```c
static void ketopt_permute ( char * argv [ ] , int j , int n )
```

**Нативный результат:** `void`.

**Форма вызова [`ketopt_permute`](../seq.lm2#L3095):**

```lm2
seq\klib\ketopt_permute(input_argv input_j input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [ketopt.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fketopt.h&lang=ru#line-27)

Источник: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_066063310a7efb8e"></a>
## `kf_betai`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | Параметр формы регуляризованной неполной бета-функции. † |
| `b` | `double` | Параметр формы регуляризованной неполной бета-функции. † |
| `x` | `double` | Верхняя граница интегрирования регуляризованной неполной бета-функции. † |

**Тип результата LMX:** `double`.

```c
double kf_betai ( double a , double b , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`kf_betai`](../seq.lm2#L2709):**

```lm2
seq\klib\kf_betai(input_a input_b input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-405)

Источник: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1d8797c65cb29796"></a>
## `kf_erfc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | Вещественный аргумент дополнительной функции ошибок. † |

**Тип результата LMX:** `double`.

```c
double kf_erfc ( double x )
```

дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
seq\klib\kf_erfc(0.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 1.0. Пример не запускался (NOT_RUN).

**Форма вызова [`kf_erfc`](../seq.lm2#L2737):**

```lm2
seq\klib\kf_erfc(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-287)

Источник: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_488079c8de741d53"></a>
## `kf_gammap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | Параметр формы регуляризованной неполной гамма-функции. † |
| `z` | `double` | Аргумент границы интегрирования неполной гамма-функции. † |

**Тип результата LMX:** `double`.

```c
double kf_gammap ( double s , double z )
```

**Нативный результат:** `double`.

**Форма вызова [`kf_gammap`](../seq.lm2#L2720):**

```lm2
seq\klib\kf_gammap(input_s input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-364)

Источник: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1292d6a1fe0b9bfc"></a>
## `kf_gammaq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | Параметр формы регуляризованной неполной гамма-функции. † |
| `z` | `double` | Аргумент границы интегрирования неполной гамма-функции. † |

**Тип результата LMX:** `double`.

```c
double kf_gammaq ( double s , double z )
```

**Нативный результат:** `double`.

**Форма вызова [`kf_gammaq`](../seq.lm2#L2726):**

```lm2
seq\klib\kf_gammaq(input_s input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-369)

Источник: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f822c21eb8a00132"></a>
## `kf_lgamma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `double` | Аргумент, логарифм гамма-функции которого вычисляется. † |

**Тип результата LMX:** `double`.

```c
double kf_lgamma ( double z )
```

****************** Специальные function * *******************

Логарифм гамма-function {\Gamma(z)} AS245, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/245

**Нативный результат:** `double`.

**Форма вызова [`kf_lgamma`](../seq.lm2#L2747):**

```lm2
seq\klib\kf_lgamma(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-268)

Источник: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24) · [kmath.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4c0805b572634c48"></a>
## `kfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |
| `ptr` | `@` | Существующее выделение пула памяти для освобождения либо изменения размера. † |

```c
void kfree ( void * km , void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`kfree`](../seq.lm2#L4277):**

```lm2
seq\klib\kfree(input_km input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-80)

Источник: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dbe88944f6deb6a0"></a>
## `kgetline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |
| `fgets` | `@kgets_func` | Обработчик построчного чтения текста из пользовательского входного потока. † |
| `fp` | `@` | Контекст пользовательского входного потока, передаваемый обработчику построчного чтения. † |

**Тип результата LMX:** `int`.

```c
int kgetline ( kstring_t * s , kgets_func * fgets , void * fp )
```

**Нативный результат:** `int`.

**Форма вызова [`kgetline`](../seq.lm2#L4096):**

```lm2
seq\klib\kgetline(input_s input_fgets input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-109)

Источник: [kstring.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kgetline](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)


<a id="method-capi_c84aa7525d610f03"></a>
## `kh_hash_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `int` | Число байтов хешируемого ключа. † |
| `s` | `const_uchar_ptr` | Байтовая последовательность, используемая как ключ хеш-таблицы. † |

**Тип результата LMX:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_bytes ( int len , const unsigned char * s )
```

**Нативный результат:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_bytes`](../seq.lm2#L3346):**

```lm2
seq\klib\kh_hash_bytes(input_len input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [khashl.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-474)

Источник: [khashl.h:474](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L474)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fb4d44cf84051e59"></a>
## `kh_hash_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `kh_cstr_t` | Строка с завершающим нулём, для которой вычисляется хеш ключа. † |

**Тип результата LMX:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_str ( kh_cstr_t s )
```

**Нативный результат:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_str`](../seq.lm2#L2891):**

```lm2
seq\klib\kh_hash_str(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [khashl.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-466)

Источник: [khashl.h:466](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L466)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_595e61d227a3a7d0"></a>
## `kh_hash_uint32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `khint_t` | Беззнаковый целочисленный ключ, хеш которого вычисляется. † |

**Тип результата LMX:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_uint32 ( khint_t x )
```

*********************************** Общие function хеширования и равенства * *************************************

**Нативный результат:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_uint32`](../seq.lm2#L2942):**

```lm2
seq\klib\kh_hash_uint32(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [khashl.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-448)

Источник: [khashl.h:440](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L440) · [khashl.h:448](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L448)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_59fb101745a9a391"></a>
## `kh_hash_uint64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `khint64_t` | Беззнаковый целочисленный ключ, хеш которого вычисляется. † |

**Тип результата LMX:** `kh_inline_khint_t`.

```c
static kh_inline khint_t kh_hash_uint64 ( khint64_t x )
```

**Нативный результат:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_uint64`](../seq.lm2#L2921):**

```lm2
seq\klib\kh_hash_uint64(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [khashl.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkhashl.h&lang=ru#line-457)

Источник: [khashl.h:457](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L457)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6c112a6e25587cc7"></a>
## `km_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |

```c
void km_destroy ( void * km )
```

**Нативный результат:** `void`.

**Форма вызова [`km_destroy`](../seq.lm2#L4285):**

```lm2
seq\klib\km_destroy(input_km)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-50)

Источник: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_a7848bf20e3dea50"></a>
## `km_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
void * km_init ( void )
```

**Нативный результат:** `void *`.

**Форма вызова [`km_init`](../seq.lm2#L4217):**

```lm2
seq\klib\km_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kalloc.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-48)

Источник: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dbf9d7c0252d5a23"></a>
## `km_init2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km_par` | `@` | Необязательный родительский пул памяти, предоставляющий опорные выделения. † |
| `min_core_size` | `size_t` | Минимальный размер опорного блока нового пула памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
void * km_init2 ( void * km_par , size_t min_core_size )
```

**Нативный результат:** `void *`.

**Форма вызова [`km_init2`](../seq.lm2#L3660):**

```lm2
seq\klib\km_init2(input_km_par input_min_core_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-38)

Источник: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_5690b54fd4babcc9"></a>
## `km_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_km` | `const_void_ptr` | Пул памяти, статистика выделений которого просматривается. † |
| `s` | `@km_stat_t` | Структура для статистики пула: доступных байтов, числа блоков и опорных участков. † |

```c
void km_stat ( const void * _km , km_stat_t * s )
```

**Нативный результат:** `void`.

**Форма вызова [`km_stat`](../seq.lm2#L3292):**

```lm2
seq\klib\km_stat(input__km input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-197)

Источник: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6dd29116e31cbe03"></a>
## `km_stat_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `const_void_ptr` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |

```c
void km_stat_print ( const void * km )
```

**Нативный результат:** `void`.

**Форма вызова [`km_stat_print`](../seq.lm2#L2695):**

```lm2
seq\klib\km_stat_print(input_km)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-218)

Источник: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d8a4ee7ef195d3fc"></a>
## `kmalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |
| `size` | `size_t` | Требуемый размер выделения в байтах. † |

**Тип результата LMX:** `@`.

```c
void * kmalloc ( void * km , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`kmalloc`](../seq.lm2#L3671):**

```lm2
seq\klib\kmalloc(input_km input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-128)

Источник: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0e467b574fbbaef6"></a>
## `kmemmem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_str` | `const_void_ptr` | Ограниченная входная байтовая последовательность для поиска шаблона. † |
| `n` | `int` | Максимальное число входных байтов, охватываемых поиском. † |
| `_pat` | `const_void_ptr` | Байтовый шаблон для поиска во входе. † |
| `m` | `int` | Длина шаблона в байтах. † |
| `_prep` | `@@int` | Входной и выходной указатель на повторно используемые данные подготовки шаблона для поиска подстрок. † |

**Тип результата LMX:** `@`.

```c
void * kmemmem ( const void * _str , int n , const void * _pat , int m , int * * _prep )
```

**Нативный результат:** `void *`.

**Форма вызова [`kmemmem`](../seq.lm2#L3267):**

```lm2
seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-176)

Источник: [kstring.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kmemmem](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)


<a id="method-capi_457bab0de5be9faa"></a>
## `kmin_brent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `kmin1_f` | Обработчик целевой функции, минимум которой ищется. † |
| `a` | `double` | Нижний конец одномерного интервала поиска. † |
| `b` | `double` | Верхний конец одномерного интервала поиска. † |
| `data` | `@` | Контекст приложения, передаваемый при вычислениях целевой функции. † |
| `tol` | `double` | Допуск сходимости одномерной минимизации. † |
| `xmin` | `@double` | Принимает аргумент найденного минимума функции. † |

**Тип результата LMX:** `double`.

```c
double kmin_brent ( kmin1_f func , double a , double b , void * data , double tol , double * xmin )
```

Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

**Нативный результат:** `double`.

**Форма вызова [`kmin_brent`](../seq.lm2#L3483):**

```lm2
seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-88)

Источник: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_733be385083c2ea9"></a>
## `kmin_hj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `kmin_f` | Обработчик целевой функции, минимум которой ищется. † |
| `n` | `int` | Число координат вектора оптимизации. † |
| `x` | `@double` | Входной и выходной вектор координат с начальным приближением и обновлённым минимумом. † |
| `data` | `@` | Контекст приложения, передаваемый при вычислениях целевой функции. † |
| `r` | `double` | Начальный относительный множитель шага поиска, также используемый для уменьшения радиуса. † |
| `eps` | `double` | Порог радиуса поиска для завершения минимизации. † |
| `max_calls` | `int` | Верхний предел для прекращения дальнейших вычислений целевой функции. † |

**Тип результата LMX:** `double`.

```c
double kmin_hj ( kmin_f func , int n , double * x , void * data , double r , double eps , int max_calls )
```

**Нативный результат:** `double`.

**Форма вызова [`kmin_hj`](../seq.lm2#L3505):**

```lm2
seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmath.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-46)

Источник: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6443aff1768f9e84"></a>
## `kmp_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@` | Состояние пула объектов фиксированного размера с выделенными и повторно используемыми местами. † |

**Тип результата LMX:** `@`.

```c
void * kmp_alloc ( void * mp )
```

**Нативный результат:** `void *`.

**Форма вызова [`kmp_alloc`](../seq.lm2#L4294):**

```lm2
seq\klib\kmp_alloc(input_mp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmempool.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-51)

Источник: [kmempool.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L10)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e8c7a248698c2b49"></a>
## `kmp_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@` | Состояние пула объектов фиксированного размера с выделенными и повторно используемыми местами. † |

```c
void kmp_destroy ( void * mp )
```

**Нативный результат:** `void`.

**Форма вызова [`kmp_destroy`](../seq.lm2#L4312):**

```lm2
seq\klib\kmp_destroy(input_mp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmempool.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-42)

Источник: [kmempool.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L9)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e12d0dc607dc2dd2"></a>
## `kmp_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@` | Состояние пула объектов фиксированного размера с выделенными и повторно используемыми местами. † |
| `p` | `@` | Место объекта, возвращаемое в пул для повторного использования. † |

```c
void kmp_free ( void * mp , void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`kmp_free`](../seq.lm2#L4304):**

```lm2
seq\klib\kmp_free(input_mp input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmempool.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-65)

Источник: [kmempool.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L11)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ac11ad4c97cc8455"></a>
## `kmp_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `uint` | Размер одного объекта пула в байтах. † |

**Тип результата LMX:** `@`.

```c
void * kmp_init ( unsigned sz )
```

**Нативный результат:** `void *`.

**Форма вызова [`kmp_init`](../seq.lm2#L4586):**

```lm2
seq\klib\kmp_init(input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kmempool.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmempool.c&lang=ru#line-37)

Источник: [kmempool.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L8)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_60b0e8fef4bd3302"></a>
## `kn_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `@const_knhx1_t` | Массив разобранных узлов дерева Newick/NHX для форматирования поддерева. † |
| `root` | `int` | Индекс корневого узла форматируемого поддерева. † |
| `s` | `@kstring_t` | Динамическая строка для сериализованного текста дерева. † |

```c
void kn_format ( const knhx1_t * node , int root , kstring_t * s )
```

**Нативный результат:** `void`.

**Форма вызова [`kn_format`](../seq.lm2#L3891):**

```lm2
seq\klib\kn_format(input_node input_root input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knhx.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-145)

Источник: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_69f6d1e03ed29dc4"></a>
## `kn_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nhx` | `const_char_ptr` | Текст дерева Newick/NHX для разбора. † |
| `_n` | `@int` | Принимает число разобранных узлов дерева. † |
| `_error` | `@int` | Принимает сведения об ошибке разбора дерева. † |

**Тип результата LMX:** `@knhx1_t`.

```c
knhx1_t * kn_parse ( const char * nhx , int * _n , int * _error )
```

**Нативный результат:** `knhx1_t *`.

**Форма вызова [`kn_parse`](../seq.lm2#L3193):**

```lm2
seq\klib\kn_parse(input_nhx input__n input__error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knhx.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-44)

Источник: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ebfedf6fb5774ca8"></a>
## `knet_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@knetFile` | Состояние сетевого файла с локальным, HTTP- либо FTP-входом и текущей позицией. † |

**Тип результата LMX:** `int`.

```c
int knet_close ( knetFile * fp )
```

**Нативный результат:** `int`.

**Форма вызова [`knet_close`](../seq.lm2#L4492):**

```lm2
seq\klib\knet_close(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knetfile.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-572)

Источник: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_70284ead63756455"></a>
## `knet_dopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | Существующий системный файловый дескриптор, оборачиваемый потоком. † |
| `mode` | `const_char_ptr` | Строка режима доступа потока при открытии источника. † |

**Тип результата LMX:** `@knetFile`.

```c
knetFile * knet_dopen ( int fd , const char * mode )
```

Это работает только с локальными файлами.

**Нативный результат:** `knetFile *`.

**Форма вызова [`knet_dopen`](../seq.lm2#L3319):**

```lm2
seq\klib\knet_dopen(input_fd input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knetfile.c:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-495)

Источник: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_9f83cf5ffdc79db7"></a>
## `knet_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `const_char_ptr` | Локальный путь либо поддерживаемый сетевой URL входного файла. † |
| `mode` | `const_char_ptr` | Строка режима доступа потока при открытии источника. † |

**Тип результата LMX:** `@knetFile`.

```c
knetFile * knet_open ( const char * fn , const char * mode )
```

***************** Общие процедуры * *******************

**Нативный результат:** `knetFile *`.

**Форма вызова [`knet_open`](../seq.lm2#L2553):**

```lm2
seq\klib\knet_open(input_fn input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knetfile.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-451)

Источник: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_1b4b6a2b89a8d2b4"></a>
## `knet_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@knetFile` | Состояние сетевого файла с локальным, HTTP- либо FTP-входом и текущей позицией. † |
| `buf` | `@` | Целевой буфер для входных байтов. † |
| `len` | `off_t` | Максимальное число байтов, запрошенных из потока. † |

**Тип результата LMX:** `off_t`.

```c
off_t knet_read ( knetFile * fp , void * buf , off_t len )
```

Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

**Нативный результат:** `off_t`.

**Форма вызова [`knet_read`](../seq.lm2#L4042):**

```lm2
seq\klib\knet_read(input_fp input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knetfile.c:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-503)

Источник: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ff18aab6c6890b92"></a>
## `knet_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@knetFile` | Состояние сетевого файла с локальным, HTTP- либо FTP-входом и текущей позицией. † |
| `off` | `int64_t` | Байтовое смещение для изменения позиции потока. † |
| `whence` | `int` | Точка отсчёта смещения: начало, текущая позиция либо конец там, где это поддерживается. † |

**Тип результата LMX:** `off_t`.

```c
off_t knet_seek ( knetFile * fp , int64_t off , int whence )
```

Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

**Нативный результат:** `off_t`.

**Форма вызова [`knet_seek`](../seq.lm2#L4027):**

```lm2
seq\klib\knet_seek(input_fp input_off input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knetfile.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-531)

Источник: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d2635788711bcae8"></a>
## `knet_win32_destroy`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void knet_win32_destroy ( )
```

**Нативный результат:** `void`.

**Форма вызова `knet_win32_destroy`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [knetfile.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-139)

Источник: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_55800a160677fdd8"></a>
## `knet_win32_init`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
int knet_win32_init ( )
```

**Нативный результат:** `int`.

**Форма вызова `knet_win32_init`:** Объявление f() в C99 не задаёт требования к argument

**Реализация C:** [knetfile.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknetfile.c&lang=ru#line-134)

Источник: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_8b130bd833d3b248"></a>
## `kopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `fd` | `@int` | Принимает системный дескриптор открытого входа. † |

**Тип результата LMX:** `@`.

```c
void * kopen ( const char * filename , int * fd )
```

**Нативный результат:** `void *`.

**Форма вызова [`kopen`](../seq.lm2#L3179):**

```lm2
seq\klib\kopen(input_filename input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kopen.c:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkopen.c&lang=ru#line-236)

Источник: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6de02f8cf9193cdb"></a>
## `kputc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | Байт символа, добавляемый в динамическую строку. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputc ( int c , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputc`](../seq.lm2#L3450):**

```lm2
seq\klib\kputc(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [knhx.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-110)

**Реализация в заголовке:** [kstring.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-154)

Источник: [kstring.h:154](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputc](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)


<a id="method-capi_07c4cc335c91daa5"></a>
## `kputc_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | Байт символа, добавляемый в динамическую строку. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputc_ ( int c , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputc_`](../seq.lm2#L3456):**

```lm2
seq\klib\kputc_(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-170)

Источник: [kstring.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputc_](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)


<a id="method-capi_f932c72937b07ab7"></a>
## `kputl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `long` | Целое, форматируемое в десятичной записи и добавляемое в динамическую строку. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputl ( long c , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputl`](../seq.lm2#L3517):**

```lm2
seq\klib\kputl(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-244)

Источник: [kstring.h:244](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputl](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)


<a id="method-capi_1c72c7eb93234261"></a>
## `kputs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Исходная строка либо байтовая последовательность для добавления в динамическую строку. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputs ( const char * p , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputs`](../seq.lm2#L3205):**

```lm2
seq\klib\kputs(input_p input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-149)

Источник: [kstring.h:149](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputs](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)


<a id="method-capi_e625cb1e50973be8"></a>
## `kputsn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_char_ptr` | Исходная строка либо байтовая последовательность для добавления в динамическую строку. † |
| `l` | `int` | Число добавляемых исходных байтов. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputsn ( const char * p , int l , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputsn`](../seq.lm2#L3155):**

```lm2
seq\klib\kputsn(input_p input_l input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [knhx.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fknhx.c&lang=ru#line-98) · [kurl.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-469)

**Реализация в заголовке:** [kstring.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-132)

Источник: [kstring.h:132](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputsn](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)


<a id="method-capi_974312389bc596d9"></a>
## `kputsn_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const_void_ptr` | Исходная строка либо байтовая последовательность для добавления в динамическую строку. † |
| `l` | `int` | Число добавляемых исходных байтов. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputsn_ ( const void * p , int l , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputsn_`](../seq.lm2#L3281):**

```lm2
seq\klib\kputsn_(input_p input_l input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-185)

Источник: [kstring.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputsn_](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)


<a id="method-capi_efc48c116154e556"></a>
## `kputuw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `uint` | Целое, форматируемое в десятичной записи и добавляемое в динамическую строку. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputuw ( unsigned c , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputuw`](../seq.lm2#L4200):**

```lm2
seq\klib\kputuw(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-223)

Источник: [kstring.h:223](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputuw](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)


<a id="method-capi_75c86f02252f7967"></a>
## `kputw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | Целое, форматируемое в десятичной записи и добавляемое в динамическую строку. † |
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `int`.

```c
static inline int kputw ( int c , kstring_t * s )
```

**Нативный результат:** `int`.

**Форма вызова [`kputw`](../seq.lm2#L3462):**

```lm2
seq\klib\kputw(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-201)

Источник: [kstring.h:201](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kputw](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)


<a id="method-capi_e04f1401b500c272"></a>
## `kr_drand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@krng_t` | Изменяемое состояние генератора псевдослучайных чисел с его внутренними словами. † |

**Тип результата LMX:** `double`.

```c
static inline double kr_drand_r ( krng_t * r )
```

**Нативный результат:** `double`.

**Форма вызова [`kr_drand_r`](../seq.lm2#L4502):**

```lm2
seq\klib\kr_drand_r(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [krng.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-47)

Источник: [krng.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L47)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_5227200831c24753"></a>
## `kr_jump_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@krng_t` | Изменяемое состояние генератора псевдослучайных чисел с его внутренними словами. † |

```c
static inline void kr_jump_r ( krng_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`kr_jump_r`](../seq.lm2#L4519):**

```lm2
seq\klib\kr_jump_r(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [krng.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-27)

Источник: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4bd0f812a24298f5"></a>
## `kr_rand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@krng_t` | Изменяемое состояние генератора псевдослучайных чисел с его внутренними словами. † |

**Тип результата LMX:** `uint64_t`.

```c
static inline uint64_t kr_rand_r ( krng_t * r )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`kr_rand_r`](../seq.lm2#L4511):**

```lm2
seq\klib\kr_rand_r(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [krng.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-16)

Источник: [krng.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L16)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_15e106d5859a0bf6"></a>
## `kr_splitmix64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `uint64_t` | Входное слово для перемешивания в псевдослучайное 64-битное значение. † |

**Тип результата LMX:** `uint64_t`.

```c
static inline uint64_t kr_splitmix64 ( uint64_t x )
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`kr_splitmix64`](../seq.lm2#L4596):**

```lm2
seq\klib\kr_splitmix64(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [krng.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-8)

Источник: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_876368020a19db7b"></a>
## `kr_srand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@krng_t` | Изменяемое состояние генератора псевдослучайных чисел с его внутренними словами. † |
| `seed` | `uint64_t` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
static inline void kr_srand_r ( krng_t * r , uint64_t seed )
```

**Нативный результат:** `void`.

**Форма вызова [`kr_srand_r`](../seq.lm2#L4053):**

```lm2
seq\klib\kr_srand_r(input_r input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [krng.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkrng.h&lang=ru#line-41)

Источник: [krng.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L41)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f79ee37bb30d4da2"></a>
## `krealloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |
| `ptr` | `@` | Существующее выделение пула памяти для освобождения либо изменения размера. † |
| `size` | `size_t` | Требуемый размер выделения в байтах. † |

**Тип результата LMX:** `@`.

```c
void * krealloc ( void * km , void * ptr , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`krealloc`](../seq.lm2#L3648):**

```lm2
seq\klib\krealloc(input_km input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-168)

Источник: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_70387ab551504eea"></a>
## `krelocate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается. † |
| `ap` | `@` | Существующее выделение, копируемое в новый блок пула и затем освобождаемое. † |
| `n_bytes` | `size_t` | Число байтов, копируемых в заменяющее выделение. † |

**Тип результата LMX:** `@`.

```c
void * krelocate ( void * km , void * ap , size_t n_bytes )
```

**Нативный результат:** `void *`.

**Форма вызова [`krelocate`](../seq.lm2#L3635):**

```lm2
seq\klib\krelocate(input_km input_ap input_n_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kalloc.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkalloc.c&lang=ru#line-187)

Источник: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_dc2863b7a3402dba"></a>
## `ks_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `size_t`.

```c
static inline size_t ks_len ( kstring_t * s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`ks_len`](../seq.lm2#L4555):**

```lm2
seq\klib\ks_len(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-115)

Источник: [kstring.h:115](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ks_len](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)


<a id="method-capi_36e1c3ab5cc97d26"></a>
## `ks_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `@char`.

```c
static inline char * ks_release ( kstring_t * s )
```

Передайте право владения базовым buffer чему-то другому (сделав это чем-то другим ответственным за его освобождение), оставив kstring_t пустым и готовым к использованию снова или готовым выйти за пределы области действия без необходимости использования free(str.s) для предотвращения утечки memory.

**Нативный результат:** `char *`.

**Форма вызова [`ks_release`](../seq.lm2#L4541):**

```lm2
seq\klib\ks_release(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-124)

Источник: [kstring.h:120](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L120) · [kstring.h:124](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ks_release](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)


<a id="method-capi_98f45ffff194b0e9"></a>
## `ks_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |
| `size` | `size_t` | Требуемая вместимость динамической строки в байтах. † |

**Тип результата LMX:** `int`.

```c
static inline int ks_resize ( kstring_t * s , size_t size )
```

**Нативный результат:** `int`.

**Форма вызова [`ks_resize`](../seq.lm2#L4108):**

```lm2
seq\klib\ks_resize(input_s input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-96)

Источник: [kstring.h:96](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ks_resize](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)


<a id="method-capi_285eea2cfa0cb52b"></a>
## `ks_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |

**Тип результата LMX:** `@char`.

```c
static inline char * ks_str ( kstring_t * s )
```

**Нативный результат:** `char *`.

**Форма вызова [`ks_str`](../seq.lm2#L4546):**

```lm2
seq\klib\ks_str(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-110)

Источник: [kstring.h:110](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ks_str](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)


<a id="method-capi_1ef1fe81deae22a0"></a>
## `ksa_bwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@uchar` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `int` | Число символов последовательности для суффиксной сортировки либо преобразования. † |
| `k` | `int` | Размер алфавита закодированного входа. † |

**Тип результата LMX:** `int`.

```c
int ksa_bwt ( unsigned char * text , int n , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`ksa_bwt`](../seq.lm2#L4176):**

```lm2
seq\klib\ksa_bwt(input_text input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ksa.c:231 (SAIS_BWT)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

Источник: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6a62bb59ad999d66"></a>
## `ksa_bwt64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `@uchar` | Символьные данные, обрабатываемые текстовой операцией. † |
| `n` | `int64_t` | Число символов последовательности для суффиксной сортировки либо преобразования. † |
| `k` | `int` | Размер алфавита закодированного входа. † |

**Тип результата LMX:** `int`.

```c
int ksa_bwt64 ( unsigned char * text , int64_t n , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`ksa_bwt64`](../seq.lm2#L4162):**

```lm2
seq\klib\ksa_bwt64(input_text input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ksa.c:231 (SAIS_BWT)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-231)

Источник: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_ccdc0bc387d82b22"></a>
## `ksa_sa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const_uchar_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `suffix_array` | `@int` | Выходной массив начальных позиций суффиксов в отсортированном порядке. † |
| `n` | `int` | Число символов последовательности для суффиксной сортировки либо преобразования. † |
| `k` | `int` | Размер алфавита закодированного входа. † |

**Тип результата LMX:** `int`.

```c
int ksa_sa ( const unsigned char * text , int * suffix_array , int n , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`ksa_sa`](../seq.lm2#L3249):**

```lm2
seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ksa.c:224 (SAIS_MAIN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

Источник: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0a4b483227fbe3ae"></a>
## `ksa_sa64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const_uchar_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `suffix_array` | `@int64_t` | Выходной массив начальных позиций суффиксов в отсортированном порядке. † |
| `n` | `int64_t` | Число символов последовательности для суффиксной сортировки либо преобразования. † |
| `k` | `int` | Размер алфавита закодированного входа. † |

**Тип результата LMX:** `int`.

```c
int ksa_sa64 ( const unsigned char * text , int64_t * suffix_array , int64_t n , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`ksa_sa64`](../seq.lm2#L3233):**

```lm2
seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ksa.c:224 (SAIS_MAIN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fksa.c&lang=ru#line-224)

Источник: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d6d933ac736dd654"></a>
## `kson_by_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_kson_node_t` | Узел массива либо объекта JSON, дочерний элемент которого ищется. † |
| `i` | `long` | Индекс требуемого элемента массива JSON, начиная с нуля. † |

**Тип результата LMX:** `@const_kson_node_t`.

```c
static inline const kson_node_t * kson_by_index ( const kson_node_t * p , long i )
```

**Нативный результат:** `const kson_node_t *`.

**Форма вызова [`kson_by_index`](../seq.lm2#L3915):**

```lm2
seq\klib\kson_by_index(input_p input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kson.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-58)

Источник: [kson.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L58)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_3d3fc868c10ca42c"></a>
## `kson_by_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@const_kson_node_t` | Узел массива либо объекта JSON, дочерний элемент которого ищется. † |
| `key` | `const_char_ptr` | Имя искомого поля объекта JSON. † |

**Тип результата LMX:** `@const_kson_node_t`.

```c
static inline const kson_node_t * kson_by_key ( const kson_node_t * p , const char * key )
```

**Нативный результат:** `const kson_node_t *`.

**Форма вызова [`kson_by_key`](../seq.lm2#L3903):**

```lm2
seq\klib\kson_by_key(input_p input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kson.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.h&lang=ru#line-46)

Источник: [kson.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_6a6994a7b0ac0713"></a>
## `kson_by_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@const_kson_node_t` | Корневой узел разобранного поддерева JSON для обхода либо сериализации. † |
| `path_len` | `int` | Число компонентов пути для обхода дерева JSON. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@const_kson_node_t`.

```c
const kson_node_t * kson_by_path ( const kson_node_t * root , int path_len , ... )
```

**Нативный результат:** `const kson_node_t *`.

**Форма вызова `kson_by_path`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kson.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-138)

Источник: [kson.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L37)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bc0a0cca7795359b"></a>
## `kson_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kson` | `@kson_t` | Разобранный документ JSON, владеющий памятью узлов и текста. † |

```c
void kson_destroy ( kson_t * kson )
```

**Нативный результат:** `void`.

**Форма вызова [`kson_destroy`](../seq.lm2#L4528):**

```lm2
seq\klib\kson_destroy(input_kson)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kson.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-111)

Источник: [kson.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L36)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_65c59da2d3e09df6"></a>
## `kson_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `@const_kson_node_t` | Корневой узел разобранного поддерева JSON для обхода либо сериализации. † |

```c
void kson_format ( const kson_node_t * root )
```

**Нативный результат:** `void`.

**Форма вызова [`kson_format`](../seq.lm2#L4391):**

```lm2
seq\klib\kson_format(input_root)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kson.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-186)

Источник: [kson.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L38)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0425f146f2569bbb"></a>
## `kson_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const_char_ptr` | Текст JSON для разбора в дерево узлов. † |

**Тип результата LMX:** `@kson_t`.

```c
kson_t * kson_parse ( const char * json )
```

**Нативный результат:** `kson_t *`.

**Форма вызова [`kson_parse`](../seq.lm2#L2573):**

```lm2
seq\klib\kson_parse(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kson.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkson.c&lang=ru#line-121)

Источник: [kson.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L35)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_e23b2bd51ed296f3"></a>
## `ksplit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |
| `delimiter` | `int` | Символ-разделитель для разбиения текста на поля. † |
| `n` | `@int` | Принимает число полученных полей. † |

**Тип результата LMX:** `@int`.

```c
static inline int * ksplit ( kstring_t * s , int delimiter , int * n )
```

Возвращает 's', разделенный разделителем, где *n — количество компонентов; NULL при сбое.

**Нативный результат:** `int *`.

**Форма вызова [`ksplit`](../seq.lm2#L4082):**

```lm2
seq\klib\ksplit(input_s input_delimiter input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [kstring.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.h&lang=ru#line-270)

Источник: [kstring.h:266](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L266) · [kstring.h:270](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ksplit](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)


<a id="method-capi_4777eee2fcedbe54"></a>
## `ksplit_core`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | Изменяемый текст, разбиваемый заменой разделителей нулевыми байтами. † |
| `delimiter` | `int` | Символ-разделитель для разбиения текста на поля. † |
| `_max` | `@int` | Входная и выходная вместимость массива смещений полей. † |
| `_offsets` | `@@int` | Входной и выходной указатель массива для смещений начал полей. † |

**Тип результата LMX:** `int`.

```c
int ksplit_core ( char * s , int delimiter , int * _max , int * * _offsets )
```

s должна быть string BE, завершающейся нулем; л = strlen(s)

**Нативный результат:** `int`.

**Форма вызова [`ksplit_core`](../seq.lm2#L3718):**

```lm2
seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-65)

Источник: [kstring.c:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.c#L64) · [kstring.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ksplit_core](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)


<a id="method-capi_592a35fedc146d3e"></a>
## `ksprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int ksprintf ( kstring_t * s , const char * fmt , ... ) KS_ATTR_PRINTF ( 2 , 3 )
```

**Нативный результат:** `int`.

**Форма вызова `ksprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [kstring.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-27)

Источник: [kstring.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: ksprintf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)


<a id="method-capi_bbdca4b3de7d1f52"></a>
## `kstrnstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `pat` | `const_char_ptr` | Искомая подстрока с завершающим нулём. † |
| `n` | `int` | Максимальное число входных байтов, охватываемых поиском. † |
| `_prep` | `@@int` | Входной и выходной указатель на повторно используемые данные подготовки шаблона для поиска подстрок. † |

**Тип результата LMX:** `@char`.

```c
char * kstrnstr ( const char * str , const char * pat , int n , int * * _prep )
```

**Нативный результат:** `char *`.

**Форма вызова [`kstrnstr`](../seq.lm2#L3111):**

```lm2
seq\klib\kstrnstr(input_str input_pat input_n input__prep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-202)

Источник: [kstring.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kstrnstr](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)


<a id="method-capi_7bf61c60820554bc"></a>
## `kstrstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `pat` | `const_char_ptr` | Искомая подстрока с завершающим нулём. † |
| `_prep` | `@@int` | Входной и выходной указатель на повторно используемые данные подготовки шаблона для поиска подстрок. † |

**Тип результата LMX:** `@char`.

```c
char * kstrstr ( const char * str , const char * pat , int * * _prep )
```

**Нативный результат:** `char *`.

**Форма вызова [`kstrstr`](../seq.lm2#L3141):**

```lm2
seq\klib\kstrstr(input_str input_pat input__prep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-197)

Источник: [kstring.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kstrstr](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)


<a id="method-capi_9b363cdd80130acb"></a>
## `kstrtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `sep` | `const_char_ptr` | Набор символов-разделителей токенов. † |
| `aux` | `@ks_tokaux_t` | Состояние выделения токенов с границами текущего токена и позицией просмотра. † |

**Тип результата LMX:** `@char`.

```c
char * kstrtok ( const char * str , const char * sep , ks_tokaux_t * aux )
```

kstrtok() аналогичен strtok_r(), за исключением того, что строка не изменяется, а строка и sep могут быть NULL. В целях эффективности рекомендуется установить для обоих значение NULL в последующих вызовах, если sep не изменен.

**Нативный результат:** `char *`.

**Форма вызова [`kstrtok`](../seq.lm2#L3127):**

```lm2
seq\klib\kstrtok(input_str input_sep input_aux)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-37)

Источник: [kstring.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L79) · [kstring.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kstrtok](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)


<a id="method-capi_82b9d4ab2138a4b3"></a>
## `kt_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_threads` | `int` | Число рабочих потоков, запрашиваемых для параллельной обработки. † |
| `func` | `kt_for_func_callback` | Обработчик одного элемента работы по индексу с получением индекса рабочего потока. † |
| `data` | `@` | Общий контекст приложения, передаваемый каждому обработчику элемента работы. † |
| `n` | `long` | Число обрабатываемых элементов работы с индексами. † |

```c
void kt_for ( int n_threads , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Нативный результат:** `void`.

**Форма вызова [`kt_for`](../seq.lm2#L3361):**

```lm2
seq\klib\kt_for(input_n_threads input_func input_data input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kthread.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-48)

Источник: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_78ce89e770030eef"></a>
## `kt_forpool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_fp` | `@` | Повторно используемое состояние пула работников для распределения параллельных задач по индексам. † |
| `func` | `kt_forpool_func_callback` | Обработчик одного элемента работы по индексу с получением индекса рабочего потока. † |
| `data` | `@` | Общий контекст приложения, передаваемый каждому обработчику элемента работы. † |
| `n` | `long` | Число обрабатываемых элементов работы с индексами. † |

```c
void kt_forpool ( void * _fp , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Нативный результат:** `void`.

**Форма вызова [`kt_forpool`](../seq.lm2#L3621):**

```lm2
seq\klib\kt_forpool(input__fp input_func input_data input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kthread.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-158)

Источник: [kthread.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L13)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_747c463067d38bd6"></a>
## `kt_forpool_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_fp` | `@` | Повторно используемое состояние пула работников для распределения параллельных задач по индексам. † |

```c
void kt_forpool_destroy ( void * _fp )
```

**Нативный результат:** `void`.

**Форма вызова [`kt_forpool_destroy`](../seq.lm2#L4233):**

```lm2
seq\klib\kt_forpool_destroy(input__fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kthread.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-145)

Источник: [kthread.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L12)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_070b45324d58ab3a"></a>
## `kt_forpool_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_threads` | `int` | Число рабочих потоков, запрашиваемых для параллельной обработки. † |

**Тип результата LMX:** `@`.

```c
void * kt_forpool_init ( int n_threads )
```

**Нативный результат:** `void *`.

**Форма вызова [`kt_forpool_init`](../seq.lm2#L2821):**

```lm2
seq\klib\kt_forpool_init(input_n_threads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kthread.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-126)

Источник: [kthread.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L11)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_8efff6fdce9faf4f"></a>
## `kt_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_threads` | `int` | Число рабочих потоков, запрашиваемых для параллельной обработки. † |
| `func` | `kt_pipeline_func_callback` | Обработчик конвейера для выполнения определённого этапа над текущим элементом. † |
| `shared_data` | `@` | Общий контекст приложения, передаваемый обработчикам этапов конвейера. † |
| `n_steps` | `int` | Число этапов обработки в конвейере. † |

```c
void kt_pipeline ( int n_threads , void * ( * func ) ( void * , int , void * ) , void * shared_data , int n_steps )
```

**Нативный результат:** `void`.

**Форма вызова [`kt_pipeline`](../seq.lm2#L3376):**

```lm2
seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kthread.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkthread.c&lang=ru#line-228)

Источник: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_561dd46dd2579bcd"></a>
## `kurl_buflen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |
| `len` | `int` | Требуемая вместимость входного буфера в байтах. † |

**Тип результата LMX:** `int`.

```c
int kurl_buflen ( kurl_t * ku , int len )
```

**Нативный результат:** `int`.

**Форма вызова [`kurl_buflen`](../seq.lm2#L4120):**

```lm2
seq\klib\kurl_buflen(input_ku input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-209)

Источник: [kurl.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L32)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_419fcb1ef4a5e3a0"></a>
## `kurl_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |

**Тип результата LMX:** `int`.

```c
int kurl_close ( kurl_t * ku )
```

**Нативный результат:** `int`.

**Форма вызова [`kurl_close`](../seq.lm2#L4565):**

```lm2
seq\klib\kurl_close(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-127)

Источник: [kurl.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L29)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_4939f5d3b5eb24e3"></a>
## `kurl_destroy`

### Аргументы

Без аргументов.

```c
void kurl_destroy ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`kurl_destroy`](../seq.lm2#L4224):**

```lm2
seq\klib\kurl_destroy()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kurl.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-48)

Источник: [kurl.h:25](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_641b0b47e6c3d65c"></a>
## `kurl_dopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | Существующий системный файловый дескриптор, оборачиваемый потоком. † |

**Тип результата LMX:** `@kurl_t`.

```c
kurl_t * kurl_dopen ( int fd )
```

**Нативный результат:** `kurl_t *`.

**Форма вызова [`kurl_dopen`](../seq.lm2#L2787):**

```lm2
seq\klib\kurl_dopen(input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-195)

Источник: [kurl.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L28)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_f8e0bd2d1d84c821"></a>
## `kurl_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@const_kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |

**Тип результата LMX:** `int`.

```c
int kurl_eof ( const kurl_t * ku )
```

**Нативный результат:** `int`.

**Форма вызова [`kurl_eof`](../seq.lm2#L4401):**

```lm2
seq\klib\kurl_eof(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-281)

Источник: [kurl.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L35)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_75a1e06a63d62b87"></a>
## `kurl_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@const_kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |

**Тип результата LMX:** `int`.

```c
int kurl_error ( const kurl_t * ku )
```

**Нативный результат:** `int`.

**Форма вызова [`kurl_error`](../seq.lm2#L4406):**

```lm2
seq\klib\kurl_error(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-293)

Источник: [kurl.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L37)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_bd8691a0e231a6d6"></a>
## `kurl_fileno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@const_kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |

**Тип результата LMX:** `int`.

```c
int kurl_fileno ( const kurl_t * ku )
```

**Нативный результат:** `int`.

**Форма вызова [`kurl_fileno`](../seq.lm2#L4411):**

```lm2
seq\klib\kurl_fileno(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-287)

Источник: [kurl.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L36)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_7a4ddbf7679d72cd"></a>
## `kurl_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int kurl_init ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`kurl_init`](../seq.lm2#L4209):**

```lm2
seq\klib\kurl_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [kurl.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-43)

Источник: [kurl.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_0cca500a4b08c221"></a>
## `kurl_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `const_char_ptr` | URI или URL ресурса, используемого операцией. † |
| `opt` | `@kurl_opt_t` | Настройки URL-потока с параметрами транспорта и буферизации. † |

**Тип результата LMX:** `@kurl_t`.

```c
kurl_t * kurl_open ( const char * url , kurl_opt_t * opt )
```

**Нативный результат:** `kurl_t *`.

**Форма вызова [`kurl_open`](../seq.lm2#L3217):**

```lm2
seq\klib\kurl_open(input_url input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-141)

Источник: [kurl.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L27)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_b90ee98781deacbf"></a>
## `kurl_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |
| `buf` | `@` | Целевой буфер для входных байтов. † |
| `nbytes` | `size_t` | Объём данных в байтах. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t kurl_read ( kurl_t * ku , void * buf , size_t nbytes )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`kurl_read`](../seq.lm2#L4148):**

```lm2
seq\klib\kurl_read(input_ku input_buf input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-219)

Источник: [kurl.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L30)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_23c9c8d4325d88b7"></a>
## `kurl_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |
| `offset` | `off_t` | Байтовое смещение для изменения позиции потока. † |
| `whence` | `int` | Точка отсчёта смещения: начало, текущая позиция либо конец там, где это поддерживается. † |

**Тип результата LMX:** `off_t`.

```c
off_t kurl_seek ( kurl_t * ku , off_t offset , int whence )
```

**Нативный результат:** `off_t`.

**Форма вызова [`kurl_seek`](../seq.lm2#L4134):**

```lm2
seq\klib\kurl_seek(input_ku input_offset input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-241)

Источник: [kurl.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L31)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_fb43f7497500e365"></a>
## `kurl_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@const_kurl_t` | Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах. † |

**Тип результата LMX:** `off_t`.

```c
off_t kurl_tell ( const kurl_t * ku )
```

**Нативный результат:** `off_t`.

**Форма вызова [`kurl_tell`](../seq.lm2#L4420):**

```lm2
seq\klib\kurl_tell(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kurl.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkurl.c&lang=ru#line-275)

Источник: [kurl.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L34)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)


<a id="method-capi_d7ffd06d948c0176"></a>
## `kvsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@kstring_t` | Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью. † |
| `fmt` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
int kvsprintf ( kstring_t * s , const char * fmt , va_list ap ) KS_ATTR_PRINTF ( 2 , 0 )
```

**Нативный результат:** `int`.

**Форма вызова [`kvsprintf`](../seq.lm2#L4067):**

```lm2
seq\klib\kvsprintf(input_s input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [kstring.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkstring.c&lang=ru#line-8)

Источник: [kstring.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib: kvsprintf](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)


<a id="method-capi_a3a5a0cc000bbc49"></a>
## `lmx_klib_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Строка с завершающим нулём для копирования в новый выделенный буфер. † |

**Тип результата LMX:** `@char`.

```c
static char * lmx_klib_strdup ( const char * s )
```

Адаптер LMX, MIT. Частная замена ISO C99  для вызовов strdup POSIX. Исходный код восходящего потока включается оболочкой только после стандартных заголовков.

**Нативный результат:** `char *`.

**Форма вызова [`lmx_klib_strdup`](../seq.lm2#L2596):**

```lm2
seq\klib\lmx_klib_strdup(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [c99_strdup.h:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Flmx%2Fc99_strdup.h&lang=ru#line-7)

Источник: [c99_strdup.h:1](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L1) · [c99_strdup.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L7)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)
