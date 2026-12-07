# base:klib — справка по методам

Закреплённая версия исходников: `snapshot 97a0fcb790b4`. Лицензия: MIT; LICENSE.txt и уведомления в отдельных файлах сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_87da63c2c0b7a463"></a>
## `bgzf_check_EOF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | Обработчик файла BGZF открыт для чтения |

```c
int bgzf_check_EOF ( BGZF * fp )
```

Проверьте, присутствует ли маркер конца файла BGZF (EOF).

**Результат:** 1, если присутствует EOF; 0, если нет или ошибка ввода-вывода

**Форма вызова [`bgzf_check_EOF`](../seq.lm2#L3632):**

```lm2
seq\klib\bgzf_check_EOF(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:137](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L137) · [bgzf.h:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L143)


<a id="method-capi_f50ac6a22fbbccee"></a>
## `bgzf_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |

```c
int bgzf_close ( BGZF * fp )
```

Закройте BGZF и освободите все связанные ресурсы.

**Результат:** 0 в случае успеха и -1 в случае ошибки.

**Форма вызова [`bgzf_close`](../seq.lm2#L3639):**

```lm2
seq\klib\bgzf_close(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L86) · [bgzf.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L92)


<a id="method-capi_485ef2424e2c4cf8"></a>
## `bgzf_dopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | file descriptor |
| `mode` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | соответствие режима /[rwu0-9]+/: 'r'  для чтения, 'w' для записи, а цифра указывает уровень сжатия zlib; если присутствуют оба 'r' и 'w', 'w' игнорируется. |

```c
BGZF * bgzf_dopen ( int fd , const char * mode )
```

Откройте существующий file descriptor для чтения или записи.

**Результат:** обработчик файлов BGZF; 0 при ошибке

**Форма вызова [`bgzf_dopen`](../seq.lm2#L2907):**

```lm2
seq\klib\bgzf_dopen(input_fd input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L69) · [bgzf.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L77)


<a id="method-capi_ebd7fe240f351982"></a>
## `bgzf_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | — |

```c
int bgzf_flush ( BGZF * fp )
```

Запишите данные из buffer в файл.

**Native result:** `int`.

**Форма вызова [`bgzf_flush`](../seq.lm2#L3645):**

```lm2
seq\klib\bgzf_flush(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:114](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L114) · [bgzf.h:117](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L117)


<a id="method-capi_56fe30f9a753d09e"></a>
## `bgzf_flush_try`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | — |
| `size` | `c.ssize_t` | — |

```c
int bgzf_flush_try ( BGZF * fp , ssize_t size )
```

Сбросить файл, если оставшийся размер buffer меньше _size_.

**Native result:** `int`.

**Форма вызова [`bgzf_flush_try`](../seq.lm2#L3202):**

```lm2
seq\klib\bgzf_flush_try(input_fp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:165](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L165) · [bgzf.h:168](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L168)


<a id="method-capi_81ab0deea6128d3d"></a>
## `bgzf_getc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |

```c
int bgzf_getc ( BGZF * fp )
```

Прочитайте один byte из файла BGZF. Это быстрее, чем bgzf_read().

**Результат:** чтение byte; -1 о конце файла или ошибке

**Форма вызова [`bgzf_getc`](../seq.lm2#L3652):**

```lm2
seq\klib\bgzf_getc(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L170) · [bgzf.h:175](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L175)


<a id="method-capi_349a1e80170a7bc3"></a>
## `bgzf_getline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |
| `delim` | `int` | разделитель |
| `str` | `@c.kstring_t` | string для записи; должен быть инициализирован |

```c
int bgzf_getline ( BGZF * fp , int delim , kstring_t * str )
```

Прочитайте одну строку из файла BGZF. Это быстрее, чем bgzf_getc().

**Результат:** длина string; 0 в конце файла; отрицательный результат по ошибке

**Форма вызова [`bgzf_getline`](../seq.lm2#L3230):**

```lm2
seq\klib\bgzf_getline(input_fp input_delim input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:177](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L177) · [bgzf.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L185)


<a id="method-capi_95c28d4ddeed065c"></a>
## `bgzf_is_bgzf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | имя файла |

```c
int bgzf_is_bgzf ( const char * fn )
```

Проверьте, имеет ли файл format BGZF.

**Результат:** 1, если _fn_ равен BGZF; 0 , если нет или ошибка ввода-вывода

**Форма вызова [`bgzf_is_bgzf`](../seq.lm2#L2154):**

```lm2
seq\klib\bgzf_is_bgzf(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:145](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L145) · [bgzf.h:151](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L151)


<a id="method-capi_d8853ded5ecc1cf0"></a>
## `bgzf_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `mode` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
BGZF * bgzf_open ( const char * path , const char * mode )
```

Откройте указанный файл для чтения или записи.

**Native result:** `BGZF *`.

**Форма вызова [`bgzf_open`](../seq.lm2#L2175):**

```lm2
seq\klib\bgzf_open(input_path input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L81) · [bgzf.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L84)


<a id="method-capi_82e5a7ae726769ca"></a>
## `bgzf_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |
| `data` | `@` | array данных для чтения |
| `length` | `c.ssize_t` | размер данных для чтения |

```c
ssize_t bgzf_read ( BGZF * fp , void * data , ssize_t length )
```

Считайте до _length_ byte из файла, хранящегося в _data_.

**Результат:** количество фактически прочитанных byte; 0 при конце файла и -1 при ошибке.

**Форма вызова [`bgzf_read`](../seq.lm2#L3246):**

```lm2
seq\klib\bgzf_read(input_fp input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:94](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L94) · [bgzf.h:102](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L102)


<a id="method-capi_787f4bf5c702b0f4"></a>
## `bgzf_read_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | — |

```c
int bgzf_read_block ( BGZF * fp )
```

Прочтите следующий блок BGZF.

**Native result:** `int`.

**Форма вызова [`bgzf_read_block`](../seq.lm2#L3658):**

```lm2
seq\klib\bgzf_read_block(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:187](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L187) · [bgzf.h:190](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L190)


<a id="method-capi_193863d0615ac20f"></a>
## `bgzf_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |
| `pos` | `c.int64_t` | offset виртуального файла, возвращаемое bgzf_tell() |
| `whence` | `int` | должно быть SEEK_SET |

```c
int64_t bgzf_seek ( BGZF * fp , int64_t pos , int whence )
```

Установите файл для чтения из местоположения, указанного _pos_.

**Результат:** 0 в случае успеха и -1 в случае ошибки.

**Форма вызова [`bgzf_seek`](../seq.lm2#L3173):**

```lm2
seq\klib\bgzf_seek(input_fp input_pos input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:127](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L127) · [bgzf.h:135](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L135)


<a id="method-capi_c133e6ae9c5c5404"></a>
## `bgzf_set_cache_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |
| `size` | `int` | размер cache в byte; 0 для отключения кэширования (по умолчанию) |

```c
void bgzf_set_cache_size ( BGZF * fp , int size )
```

Установите размер cache. Эффективен только при компиляции с -DBGZF_CACHE.

**Native result:** `void`.

**Форма вызова [`bgzf_set_cache_size`](../seq.lm2#L3214):**

```lm2
seq\klib\bgzf_set_cache_size(input_fp input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:157](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L157) · [bgzf.h:163](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L163)


<a id="method-capi_bbe2962e08dbdaca"></a>
## `bgzf_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.BGZF` | BGZF обработчик файлов |
| `data` | `c.lmx_base_klib_readonly_void_c7148274e8` | array данных для записи |
| `length` | `c.ssize_t` | размер данных для записи |

```c
ssize_t bgzf_write ( BGZF * fp , const void * data , ssize_t length )
```

Запишите _length_ byte из _data_ в файл.

**Результат:** количество фактически записанных byte; -1 при ошибке

**Форма вызова [`bgzf_write`](../seq.lm2#L3189):**

```lm2
seq\klib\bgzf_write(input_fp input_data input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bgzf.h:104](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L104) · [bgzf.h:112](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/bgzf.h#L112)


<a id="method-capi_97684286baa2bfe7"></a>
## `calloc2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_row` | `int` | — |
| `n_col` | `int` | — |
| `size` | `int` | — |

```c
static inline void * * calloc2 ( int n_row , int n_col , int size )
```

**Native result:** `void * *`.

**Форма вызова [`calloc2`](../seq.lm2#L2381):**

```lm2
seq\klib\calloc2(input_n_row input_n_col input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.h:97](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38d28ecff2186262"></a>
## `hmm_Q`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `he` | `c.lmx_base_klib_readonly_hmm_exp_t_6b8f9588ff` | — |

```c
FLOAT hmm_Q ( const hmm_par_t * hp , const hmm_exp_t * he )
```

function Q, которая должна быть максимизирована в EM

function EM-Q

**Native result:** `FLOAT`.

**Форма вызова [`hmm_Q`](../seq.lm2#L2623):**

```lm2
seq\klib\hmm_Q(input_hp input_he)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:361](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L361) · [khmm.h:88](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L88) · [khmm.h:89](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L89)


<a id="method-capi_8ab9b8dd7b27c47c"></a>
## `hmm_Q0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `he` | `@c.hmm_exp_t` | — |

```c
FLOAT hmm_Q0 ( const hmm_par_t * hp , hmm_exp_t * he )
```

**Native result:** `FLOAT`.

**Форма вызова [`hmm_Q0`](../seq.lm2#L2686):**

```lm2
seq\klib\hmm_Q0(input_hp input_he)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d0108a8a1c8b39a"></a>
## `hmm_Viterbi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `hd` | `@c.hmm_data_t` | — |

```c
FLOAT hmm_Viterbi ( const hmm_par_t * hp , hmm_data_t * hd )
```

Витерби, прямые и обратные алгоритмы

Алгоритм Витерби

**Native result:** `FLOAT`.

**Форма вызова [`hmm_Viterbi`](../seq.lm2#L2649):**

```lm2
seq\klib\hmm_Viterbi(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L81) · [khmm.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L73) · [khmm.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L74)


<a id="method-capi_cdb1f0d3d77383c2"></a>
## `hmm_add_expect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `he0` | `c.lmx_base_klib_readonly_hmm_exp_t_6b8f9588ff` | — |
| `he1` | `@c.hmm_exp_t` | — |

```c
void hmm_add_expect ( const hmm_exp_t * he0 , hmm_exp_t * he1 )
```

добавить счетчики he0 к счетчикам he1

добавить he0 к he1

**Native result:** `void`.

**Форма вызова [`hmm_add_expect`](../seq.lm2#L2580):**

```lm2
seq\klib\hmm_add_expect(input_he0 input_he1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:344](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L344) · [khmm.h:86](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L86) · [khmm.h:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L87)


<a id="method-capi_0606e983e49f42ba"></a>
## `hmm_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `hd` | `@c.hmm_data_t` | — |

```c
void hmm_backward ( const hmm_par_t * hp , hmm_data_t * hd )
```

обратный алгоритм

**Native result:** `void`.

**Форма вызова [`hmm_backward`](../seq.lm2#L2660):**

```lm2
seq\klib\hmm_backward(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:208](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L208) · [khmm.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L77)


<a id="method-capi_a34e58252f35fa8b"></a>
## `hmm_delete_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hd` | `@c.hmm_data_t` | — |

```c
void hmm_delete_data ( hmm_data_t * hd )
```

**Native result:** `void`.

**Форма вызова [`hmm_delete_data`](../seq.lm2#L3667):**

```lm2
seq\klib\hmm_delete_data(input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4ecf8377bdac2a5"></a>
## `hmm_delete_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `he` | `@c.hmm_exp_t` | — |

```c
void hmm_delete_exp ( hmm_exp_t * he )
```

**Native result:** `void`.

**Форма вызова [`hmm_delete_exp`](../seq.lm2#L3676):**

```lm2
seq\klib\hmm_delete_exp(input_he)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7fcbac7ebdf22e16"></a>
## `hmm_delete_par`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@c.hmm_par_t` | — |

```c
void hmm_delete_par ( hmm_par_t * hp )
```

**Native result:** `void`.

**Форма вызова [`hmm_delete_par`](../seq.lm2#L3685):**

```lm2
seq\klib\hmm_delete_par(input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.h:66](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52e3a753c87ca7f4"></a>
## `hmm_expect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `hd` | `c.lmx_base_klib_readonly_hmm_data_t_887d8c20d8` | — |

```c
hmm_exp_t * hmm_expect ( const hmm_par_t * hp , const hmm_data_t * hd )
```

ожидаемое количество переходов и выбросов

ожидаемое количество

**Native result:** `hmm_exp_t *`.

**Форма вызова [`hmm_expect`](../seq.lm2#L2610):**

```lm2
seq\klib\hmm_expect(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:295](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L295) · [khmm.h:84](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L84) · [khmm.h:85](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L85)


<a id="method-capi_8389c1ec5280e5e2"></a>
## `hmm_forward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `hd` | `@c.hmm_data_t` | — |

```c
void hmm_forward ( const hmm_par_t * hp , hmm_data_t * hd )
```

прямой алгоритм

**Native result:** `void`.

**Форма вызова [`hmm_forward`](../seq.lm2#L2667):**

```lm2
seq\klib\hmm_forward(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:143](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L143) · [khmm.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L76)


<a id="method-capi_f29b7270c41e4a0e"></a>
## `hmm_lk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hd` | `c.lmx_base_klib_readonly_hmm_data_t_887d8c20d8` | — |

```c
FLOAT hmm_lk ( const hmm_data_t * hd )
```

логарифмическое правдоподобие наблюдений (естественное)

логарифмическое правдоподобие наблюдения

**Native result:** `FLOAT`.

**Форма вызова [`hmm_lk`](../seq.lm2#L2197):**

```lm2
seq\klib\hmm_lk(input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:243](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L243) · [khmm.h:78](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L78) · [khmm.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L79)


<a id="method-capi_56c17ecfddd8f7d6"></a>
## `hmm_new_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `L` | `int` | — |
| `seq` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |

```c
hmm_data_t * hmm_new_data ( int L , const char * seq , const hmm_par_t * hp )
```

инициализировать и уничтожить hmm_data_t

новый/удалить hmm_data_t

**Native result:** `hmm_data_t *`.

**Форма вызова [`hmm_new_data`](../seq.lm2#L2934):**

```lm2
seq\klib\hmm_new_data(input_L input_seq input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L35) · [khmm.h:67](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L67) · [khmm.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L68)


<a id="method-capi_eef47ff45daf158f"></a>
## `hmm_new_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |

```c
hmm_exp_t * hmm_new_exp ( const hmm_par_t * hp )
```

инициализировать и уничтожить hmm_exp_t

новый/удалить hmm_exp_t

**Native result:** `hmm_exp_t *`.

**Форма вызова [`hmm_new_exp`](../seq.lm2#L2208):**

```lm2
seq\klib\hmm_new_exp(input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L58) · [khmm.h:70](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L70) · [khmm.h:71](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L71)


<a id="method-capi_146269dc5da7c7de"></a>
## `hmm_new_par`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |

```c
hmm_par_t * hmm_new_par ( int m , int n )
```

инициализировать и уничтожить hmm_par_t

новый/удалить hmm_par_t

**Native result:** `hmm_par_t *`.

**Форма вызова [`hmm_new_par`](../seq.lm2#L2368):**

```lm2
seq\klib\hmm_new_par(input_m input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L8) · [khmm.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L64) · [khmm.h:65](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L65)


<a id="method-capi_896d6db68f4a1387"></a>
## `hmm_post_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `hd` | `@c.hmm_data_t` | — |

```c
void hmm_post_decode ( const hmm_par_t * hp , hmm_data_t * hd )
```

апостериорное декодирование

**Native result:** `void`.

**Форма вызова [`hmm_post_decode`](../seq.lm2#L2674):**

```lm2
seq\klib\hmm_post_decode(input_hp input_hd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:262](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L262) · [khmm.h:82](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L82) · [khmm.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L83)


<a id="method-capi_d49a601b24731755"></a>
## `hmm_post_state`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `hd` | `c.lmx_base_klib_readonly_hmm_data_t_887d8c20d8` | — |
| `u` | `int` | — |
| `prob` | `@c.FLOAT` | — |

```c
FLOAT hmm_post_state ( const hmm_par_t * hp , const hmm_data_t * hd , int u , FLOAT * prob )
```

апостериорная вероятность в позиции последовательности

апостериорная вероятность состояний

**Native result:** `FLOAT`.

**Форма вызова [`hmm_post_state`](../seq.lm2#L2597):**

```lm2
seq\klib\hmm_post_state(input_hp input_hd input_u input_prob)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:284](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L284) · [khmm.h:80](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L80) · [khmm.h:81](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L81)


<a id="method-capi_4fb2bac07983c619"></a>
## `hmm_pre_backward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `@c.hmm_par_t` | — |

```c
void hmm_pre_backward ( hmm_par_t * hp )
```

предварительно рассчитать hp->ae

**Native result:** `void`.

**Форма вызова [`hmm_pre_backward`](../seq.lm2#L3691):**

```lm2
seq\klib\hmm_pre_backward(input_hp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:192](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L192) · [khmm.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L75)


<a id="method-capi_d936d36d9ec5b7c2"></a>
## `hmm_simulate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hp` | `c.lmx_base_klib_readonly_hmm_par_t_0f3da75414` | — |
| `L` | `int` | — |

```c
char * hmm_simulate ( const hmm_par_t * hp , int L )
```

моделировать последовательности

симулировать последовательность

**Native result:** `char *`.

**Форма вызова [`hmm_simulate`](../seq.lm2#L2636):**

```lm2
seq\klib\hmm_simulate(input_hp input_L)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khmm.c:384](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.c#L384) · [khmm.h:91](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L91) · [khmm.h:92](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khmm.h#L92)


<a id="method-capi_2b30ff58570fae00"></a>
## `kba_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | — |
| `len` | `unsigned` | размер memory, которую нужно выделить |
| `aln` | `unsigned` | alignment; должна быть степенью 2 |

```c
void * kba_alloc ( void * kba , unsigned len , unsigned aln )
```

Выделить memory из заблокированной arena

**Результат:** pointer на memory об успехе; NULL при недостаточности memory или когда len превышает длину блока

**Форма вызова [`kba_alloc`](../seq.lm2#L3157):**

```lm2
seq\klib\kba_alloc(input_kba input_len input_aln)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbarena.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L22) · [kbarena.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L31)


<a id="method-capi_f6d2f072a45130d1"></a>
## `kba_capacity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ba_` | `c.lmx_base_klib_readonly_void_c7148274e8` | — |

```c
size_t kba_capacity ( const void * ba_ )
```

Получить емкость в byte

**Native result:** `size_t`.

**Форма вызова [`kba_capacity`](../seq.lm2#L2267):**

```lm2
seq\klib\kba_capacity(input_ba_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbarena.h:39](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L39) · [kbarena.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L40)


<a id="method-capi_7618572d6b658ce5"></a>
## `kba_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | — |

```c
void kba_destroy ( void * kba )
```

Уничтожить заблокированную arena

**Native result:** `void`.

**Форма вызова [`kba_destroy`](../seq.lm2#L3575):**

```lm2
seq\klib\kba_destroy(input_kba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbarena.h:19](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L19) · [kbarena.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L20)


<a id="method-capi_bd8c66105a13329d"></a>
## `kba_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blen` | `unsigned` | длина блока в byte |

```c
void * kba_init ( unsigned blen )
```

Инициализировать заблокированную arena

**Результат:** pointer на заблокированную arena

**Форма вызова [`kba_init`](../seq.lm2#L3815):**

```lm2
seq\klib\kba_init(input_blen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbarena.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L10) · [kbarena.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L17)


<a id="method-capi_45db50e4dcaf93f8"></a>
## `kba_restore`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | — |

```c
int kba_restore ( void * kba )
```

Восстановить состояние (эффективно освободить всю memory, выделенную после сохранения сопряжения)

**Native result:** `int`.

**Форма вызова [`kba_restore`](../seq.lm2#L3560):**

```lm2
seq\klib\kba_restore(input_kba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbarena.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L36) · [kbarena.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L37)


<a id="method-capi_ef03f2a5b75c09d2"></a>
## `kba_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kba` | `@` | — |

```c
int kba_save ( void * kba )
```

Сохранить состояние

**Native result:** `int`.

**Форма вызова [`kba_save`](../seq.lm2#L3566):**

```lm2
seq\klib\kba_save(input_kba)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbarena.h:33](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L33) · [kbarena.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbarena.h#L34)


<a id="method-capi_7df32c931ac1efdd"></a>
## `kbi_DNAcount64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `c.uint64_t` | — |
| `c` | `int` | — |

```c
static inline uint64_t kbi_DNAcount64 ( uint64_t y , int c )
```

**Native result:** `uint64_t`.

**Форма вызова [`kbi_DNAcount64`](../seq.lm2#L2892):**

```lm2
seq\klib\kbi_DNAcount64(input_y input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbit.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4d0dbe3a1b44fd8"></a>
## `kbi_popcount64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `y` | `c.uint64_t` | — |

```c
static inline uint64_t kbi_popcount64 ( uint64_t y )
```

**Native result:** `uint64_t`.

**Форма вызова [`kbi_popcount64`](../seq.lm2#L2294):**

```lm2
seq\klib\kbi_popcount64(input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kbit.h:6](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kbit.h#L6)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bfaf7ab6ec12b22"></a>
## `kcalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |

```c
void * kcalloc ( void * km , size_t count , size_t size )
```

**Native result:** `void *`.

**Форма вызова [`kcalloc`](../seq.lm2#L3141):**

```lm2
seq\klib\kcalloc(input_km input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:17](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ed11dd71058eaf8"></a>
## `kclose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@` | — |

```c
int kclose ( void * handle )
```

**Native result:** `int`.

**Форма вызова [`kclose`](../seq.lm2#L3550):**

```lm2
seq\klib\kclose(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kopen.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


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

```c
int ke_core_sstq ( int n , double * b , double * c , double * q , int cal_ev , double eps , int l )
```

Вычислите собственные значения и собственные векторы для трехдиагональной матрицы

**Результат:** 0 об успехе; KE_EXCESS_ITER, если слишком много итераций

**Форма вызова [`ke_core_sstq`](../seq.lm2#L3062):**

```lm2
seq\klib\ke_core_sstq(input_n input_b input_c input_q input_cal_ev input_eps input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [keigen.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L34) · [keigen.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L47)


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

**Native result:** `void`.

**Форма вызова [`ke_core_strq`](../seq.lm2#L3038):**

```lm2
seq\klib\ke_core_strq(input_n input_q input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [keigen.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L24) · [keigen.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L32)


<a id="method-capi_7a7904e9de8bd086"></a>
## `ke_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |

```c
void ke_destroy ( kexpr_t * ke )
```

свободная memory, выделяемая во время синтаксического анализа

**Native result:** `void`.

**Форма вызова [`ke_destroy`](../seq.lm2#L3720):**

```lm2
seq\klib\ke_destroy(input_ke)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L34) · [kexpr.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L35)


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
| `max_iter` | `int` | — |

```c
int ke_eigen_sd ( int n , double * a , double * v , int cal_ev , double eps , int max_iter )
```

Вычислите собственные значения/векторы для плотной симметричной матрицы

**Результат:** 0 об успехе; KE_EXCESS_ITER, если слишком много итераций

**Форма вызова [`ke_eigen_sd`](../seq.lm2#L3022):**

```lm2
seq\klib\ke_eigen_sd(input_n input_a input_v input_cal_ev input_eps input_max_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [keigen.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L10) · [keigen.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/keigen.h#L22)


<a id="method-capi_54aa953f83028ec5"></a>
## `ke_eval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `c.lmx_base_klib_readonly_kexpr_t_fb9f71e6f5` | — |
| `_i` | `@c.int64_t` | — |
| `_r` | `@double` | — |
| `_s` | `c.lmx_base_klib_readonly_char_e6deb4d55d` | — |
| `ret_type` | `@int` | — |

```c
int ke_eval ( const kexpr_t * ke , int64_t * _i , double * _r , const char * * _s , int * ret_type )
```

оценить выражение; вернуть error code; окончательное значение возвращается через pointer

**Native result:** `int`.

**Форма вызова [`ke_eval`](../seq.lm2#L2705):**

```lm2
seq\klib\ke_eval(input_ke input__i input__r input__s input_ret_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L56) · [kexpr.h:57](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L57)


<a id="method-capi_204bff263cf8d2cf"></a>
## `ke_eval_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `c.lmx_base_klib_readonly_kexpr_t_fb9f71e6f5` | — |
| `err` | `@int` | — |

```c
int64_t ke_eval_int ( const kexpr_t * ke , int * err )
```

**Native result:** `int64_t`.

**Форма вызова [`ke_eval_int`](../seq.lm2#L2717):**

```lm2
seq\klib\ke_eval_int(input_ke input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4c2774230082fc6"></a>
## `ke_eval_real`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `c.lmx_base_klib_readonly_kexpr_t_fb9f71e6f5` | — |
| `err` | `@int` | — |

```c
double ke_eval_real ( const kexpr_t * ke , int * err )
```

**Native result:** `double`.

**Форма вызова [`ke_eval_real`](../seq.lm2#L2728):**

```lm2
seq\klib\ke_eval_real(input_ke input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:59](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fad7a63f20eb6de0"></a>
## `ke_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_s` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `err` | `@int` | — |

```c
kexpr_t * ke_parse ( const char * _s , int * err )
```

проанализировать выражение и вернуть ошибки в $err

**Native result:** `kexpr_t *`.

**Форма вызова [`ke_parse`](../seq.lm2#L2543):**

```lm2
seq\klib\ke_parse(input__s input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L31) · [kexpr.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L32)


<a id="method-capi_3315d02ab00bf953"></a>
## `ke_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `c.lmx_base_klib_readonly_kexpr_t_fb9f71e6f5` | — |

```c
void ke_print ( const kexpr_t * ke )
```

напечатайте выражение в обратной польской записи (RPN)

**Native result:** `void`.

**Форма вызова [`ke_print`](../seq.lm2#L2218):**

```lm2
seq\klib\ke_print(input_ke)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:61](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L61) · [kexpr.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L62)


<a id="method-capi_c079b72b7b7175ba"></a>
## `ke_set_default_func`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |

```c
int ke_set_default_func ( kexpr_t * ke )
```

установить математические function по умолчанию

**Native result:** `int`.

**Форма вызова [`ke_set_default_func`](../seq.lm2#L3711):**

```lm2
seq\klib\ke_set_default_func(input_ke)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:50](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L50) · [kexpr.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L51)


<a id="method-capi_c7f2bd29dd19f81a"></a>
## `ke_set_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |
| `var` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `x` | `c.int64_t` | — |

```c
int ke_set_int ( kexpr_t * ke , const char * var , int64_t x )
```

установите для переменной integer значение и верните вхождение переменной

**Native result:** `int`.

**Форма вызова [`ke_set_int`](../seq.lm2#L3284):**

```lm2
seq\klib\ke_set_int(input_ke input_var input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L37) · [kexpr.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L38)


<a id="method-capi_2152d7fcafceb936"></a>
## `ke_set_real`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |
| `var` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `x` | `double` | — |

```c
int ke_set_real ( kexpr_t * ke , const char * var , double x )
```

установите для переменной реальное значение и верните вхождение переменной

**Native result:** `int`.

**Форма вызова [`ke_set_real`](../seq.lm2#L3343):**

```lm2
seq\klib\ke_set_real(input_ke input_var input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:40](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L40) · [kexpr.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L41)


<a id="method-capi_d01f5fe0eed0132d"></a>
## `ke_set_real_func1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |
| `name` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `func` | `c.lmx_base_klib_double_double_5943730e29` | — |

```c
int ke_set_real_func1 ( kexpr_t * ke , const char * name , double ( * func ) ( double ) )
```

установить пользовательскую function

**Native result:** `int`.

**Форма вызова [`ke_set_real_func1`](../seq.lm2#L3314):**

```lm2
seq\klib\ke_set_real_func1(input_ke input_name input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L46) · [kexpr.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L47)


<a id="method-capi_17fe4aa4dcc1f7e2"></a>
## `ke_set_real_func2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |
| `name` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `func` | `c.lmx_base_klib_double_double_double_9fc8727e15` | — |

```c
int ke_set_real_func2 ( kexpr_t * ke , const char * name , double ( * func ) ( double , double ) )
```

**Native result:** `int`.

**Форма вызова [`ke_set_real_func2`](../seq.lm2#L3328):**

```lm2
seq\klib\ke_set_real_func2(input_ke input_name input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2801ef6b87b2af61"></a>
## `ke_set_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ke` | `@c.kexpr_t` | — |
| `var` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `x` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
int ke_set_str ( kexpr_t * ke , const char * var , const char * x )
```

установите переменную в строковое значение и верните вхождение переменной

**Native result:** `int`.

**Форма вызова [`ke_set_str`](../seq.lm2#L3299):**

```lm2
seq\klib\ke_set_str(input_ke input_var input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:43](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L43) · [kexpr.h:44](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L44)


<a id="method-capi_02e4f818aba28355"></a>
## `ke_unset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e` | `@c.kexpr_t` | — |

```c
void ke_unset ( kexpr_t * e )
```

отметить все переменные как неустановленные

**Native result:** `void`.

**Форма вызова [`ke_unset`](../seq.lm2#L3701):**

```lm2
seq\klib\ke_unset(input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kexpr.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L53) · [kexpr.h:54](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kexpr.h#L54)


<a id="method-capi_267113ae0eade2bf"></a>
## `ketopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.ketopt_t` | статус; должен быть инициализирован KETOPT_INIT при первом вызове |
| `argc` | `int` | длина argv[] |
| `argv` | `c.lmx_base_klib_char_b69bd15ae6` | список argument командной строки; argv[0] игнорируется |
| `permute` | `int` | ненулевое значение, чтобы переместить параметры перед argument, не являющимися опциями. |
| `ostr` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | string опции |
| `longopts` | `c.lmx_base_klib_readonly_ko_longopt_t_58c4d61677` | длинные варианты |

```c
static int ketopt ( ketopt_t * s , int argc , char * argv [ ] , int permute , const char * ostr , const ko_longopt_t * longopts )
```

Анализ параметров и argument командной строки

Эта function имеет интерфейс, аналогичный GNU() getopt_long(). Каждый вызов анализирует одну опцию и возвращает имя опции.  s->arg указывает на argument опции, если он присутствует. function возвращает -1 при анализе всех argument командной строки. В этом случае s->ind — это index первого argument, не являющегося опцией.

**Результат:** ASCII для короткого опциона; ko_longopt_t::val для длинного варианта; -1, если argv[] полностью обработан; '?' для неизвестной опции или неоднозначной длинной опции; ':', если argument опции отсутствует

**Форма вызова [`ketopt`](../seq.lm2#L3269):**

```lm2
seq\klib\ketopt(input_s input_argc input_argv input_permute input_ostr input_longopts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ketopt.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L36) · [ketopt.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L56)


<a id="method-capi_164756a04184d721"></a>
## `ketopt_permute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argv` | `c.lmx_base_klib_char_b69bd15ae6` | — |
| `j` | `int` | — |
| `n` | `int` | — |

```c
static void ketopt_permute ( char * argv [ ] , int j , int n )
```

**Native result:** `void`.

**Форма вызова [`ketopt_permute`](../seq.lm2#L2446):**

```lm2
seq\klib\ketopt_permute(input_argv input_j input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ketopt.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/ketopt.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_066063310a7efb8e"></a>
## `kf_betai`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | — |
| `b` | `double` | — |
| `x` | `double` | — |

```c
double kf_betai ( double a , double b , double x )
```

**Native result:** `double`.

**Форма вызова [`kf_betai`](../seq.lm2#L2308):**

```lm2
seq\klib\kf_betai(input_a input_b input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d8797c65cb29796"></a>
## `kf_erfc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | — |

```c
double kf_erfc ( double x )
```

дополнительная function ошибок {2}{\sqrt{\pi}} \int_x^{\infty} e^{-t^2} dt AS66, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/66

**Native result:** `double`.

**Пример LMX:**

```lm2
seq\klib\kf_erfc(0.0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 1.0. Пример не запускался (NOT_RUN).

**Форма вызова [`kf_erfc`](../seq.lm2#L2336):**

```lm2
seq\klib\kf_erfc(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.c:283](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L283) · [kmath.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L29)


<a id="method-capi_488079c8de741d53"></a>
## `kf_gammap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | — |
| `z` | `double` | — |

```c
double kf_gammap ( double s , double z )
```

**Native result:** `double`.

**Форма вызова [`kf_gammap`](../seq.lm2#L2319):**

```lm2
seq\klib\kf_gammap(input_s input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1292d6a1fe0b9bfc"></a>
## `kf_gammaq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | — |
| `z` | `double` | — |

```c
double kf_gammaq ( double s , double z )
```

**Native result:** `double`.

**Форма вызова [`kf_gammaq`](../seq.lm2#L2325):**

```lm2
seq\klib\kf_gammaq(input_s input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f822c21eb8a00132"></a>
## `kf_lgamma`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `double` | — |

```c
double kf_lgamma ( double z )
```

****************** Специальные function * *******************

Логарифм гамма-function {\Gamma(z)} AS245, 2-й алгоритм, http://lib.stat.cmu.edu/apstat/245

**Native result:** `double`.

**Форма вызова [`kf_lgamma`](../seq.lm2#L2346):**

```lm2
seq\klib\kf_lgamma(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.c:264](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L264) · [kmath.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L24) · [kmath.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L28)


<a id="method-capi_4c0805b572634c48"></a>
## `kfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | — |
| `ptr` | `@` | — |

```c
void kfree ( void * km , void * ptr )
```

**Native result:** `void`.

**Форма вызова [`kfree`](../seq.lm2#L3585):**

```lm2
seq\klib\kfree(input_km input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:18](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbe88944f6deb6a0"></a>
## `kgetline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |
| `fgets` | `@c.kgets_func` | — |
| `fp` | `@` | — |

```c
int kgetline ( kstring_t * s , kgets_func * fgets , void * fp )
```

**Native result:** `int`.

**Форма вызова [`kgetline`](../seq.lm2#L3427):**

```lm2
seq\klib\kgetline(input_s input_fgets input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:90](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c84aa7525d610f03"></a>
## `kh_hash_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `len` | `int` | — |
| `s` | `c.lmx_base_klib_readonly_unsigned_char_ddc9e276a5` | — |

```c
static kh_inline khint_t kh_hash_bytes ( int len , const unsigned char * s )
```

**Native result:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_bytes`](../seq.lm2#L2946):**

```lm2
seq\klib\kh_hash_bytes(input_len input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khashl.h:474](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L474)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb4d44cf84051e59"></a>
## `kh_hash_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.kh_cstr_t` | — |

```c
static kh_inline khint_t kh_hash_str ( kh_cstr_t s )
```

**Native result:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_str`](../seq.lm2#L2109):**

```lm2
seq\klib\kh_hash_str(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khashl.h:466](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L466)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_595e61d227a3a7d0"></a>
## `kh_hash_uint32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.khint_t` | — |

```c
static kh_inline khint_t kh_hash_uint32 ( khint_t x )
```

*********************************** Общие function хеширования и равенства * *************************************

**Native result:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_uint32`](../seq.lm2#L2130):**

```lm2
seq\klib\kh_hash_uint32(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khashl.h:440](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L440) · [khashl.h:448](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L448)


<a id="method-capi_59fb101745a9a391"></a>
## `kh_hash_uint64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.khint64_t` | — |

```c
static kh_inline khint_t kh_hash_uint64 ( khint64_t x )
```

**Native result:** `kh_inline khint_t`.

**Форма вызова [`kh_hash_uint64`](../seq.lm2#L2119):**

```lm2
seq\klib\kh_hash_uint64(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [khashl.h:457](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/khashl.h#L457)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c112a6e25587cc7"></a>
## `km_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | — |

```c
void km_destroy ( void * km )
```

**Native result:** `void`.

**Форма вызова [`km_destroy`](../seq.lm2#L3593):**

```lm2
seq\klib\km_destroy(input_km)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7848bf20e3dea50"></a>
## `km_init`

### Аргументы

Без аргументов.

```c
void * km_init ( void )
```

**Native result:** `void *`.

**Форма вызова [`km_init`](../seq.lm2#L3525):**

```lm2
seq\klib\km_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [kalloc.h:20](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbf9d7c0252d5a23"></a>
## `km_init2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km_par` | `@` | — |
| `min_core_size` | `size_t` | — |

```c
void * km_init2 ( void * km_par , size_t min_core_size )
```

**Native result:** `void *`.

**Форма вызова [`km_init2`](../seq.lm2#L3116):**

```lm2
seq\klib\km_init2(input_km_par input_min_core_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5690b54fd4babcc9"></a>
## `km_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_km` | `c.lmx_base_klib_readonly_void_c7148274e8` | — |
| `s` | `@c.km_stat_t` | — |

```c
void km_stat ( const void * _km , km_stat_t * s )
```

**Native result:** `void`.

**Форма вызова [`km_stat`](../seq.lm2#L2840):**

```lm2
seq\klib\km_stat(input__km input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:23](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dd29116e31cbe03"></a>
## `km_stat_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `c.lmx_base_klib_readonly_void_c7148274e8` | — |

```c
void km_stat_print ( const void * km )
```

**Native result:** `void`.

**Форма вызова [`km_stat_print`](../seq.lm2#L2275):**

```lm2
seq\klib\km_stat_print(input_km)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8a4ee7ef195d3fc"></a>
## `kmalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | — |
| `size` | `size_t` | — |

```c
void * kmalloc ( void * km , size_t size )
```

**Native result:** `void *`.

**Форма вызова [`kmalloc`](../seq.lm2#L3127):**

```lm2
seq\klib\kmalloc(input_km input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:14](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e467b574fbbaef6"></a>
## `kmemmem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_str` | `c.lmx_base_klib_readonly_void_c7148274e8` | — |
| `n` | `int` | — |
| `_pat` | `c.lmx_base_klib_readonly_void_c7148274e8` | — |
| `m` | `int` | — |
| `_prep` | `@@int` | — |

```c
void * kmemmem ( const void * _str , int n , const void * _pat , int m , int * * _prep )
```

**Native result:** `void *`.

**Форма вызова [`kmemmem`](../seq.lm2#L2815):**

```lm2
seq\klib\kmemmem(input__str input_n input__pat input_m input__prep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:77](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_457bab0de5be9faa"></a>
## `kmin_brent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `c.kmin1_f` | — |
| `a` | `double` | — |
| `b` | `double` | — |
| `data` | `@` | — |
| `tol` | `double` | — |
| `xmin` | `@double` | — |

```c
double kmin_brent ( kmin1_f func , double a , double b , void * data , double tol , double * xmin )
```

Эту function я скопировал где-то несколько лет назад с некоторыми своими модификациями, но забыл исходник.

**Native result:** `double`.

**Форма вызова [`kmin_brent`](../seq.lm2#L2411):**

```lm2
seq\klib\kmin_brent(input_func input_a input_b input_data input_tol input_xmin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.c:87](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.c#L87) · [kmath.h:22](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L22)


<a id="method-capi_733be385083c2ea9"></a>
## `kmin_hj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `c.kmin_f` | — |
| `n` | `int` | — |
| `x` | `@double` | — |
| `data` | `@` | — |
| `r` | `double` | — |
| `eps` | `double` | — |
| `max_calls` | `int` | — |

```c
double kmin_hj ( kmin_f func , int n , double * x , void * data , double r , double eps , int max_calls )
```

**Native result:** `double`.

**Форма вызова [`kmin_hj`](../seq.lm2#L2433):**

```lm2
seq\klib\kmin_hj(input_func input_n input_x input_data input_r input_eps input_max_calls)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmath.h:21](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6443aff1768f9e84"></a>
## `kmp_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@` | — |

```c
void * kmp_alloc ( void * mp )
```

**Native result:** `void *`.

**Форма вызова [`kmp_alloc`](../seq.lm2#L3602):**

```lm2
seq\klib\kmp_alloc(input_mp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmempool.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L10)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8c7a248698c2b49"></a>
## `kmp_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@` | — |

```c
void kmp_destroy ( void * mp )
```

**Native result:** `void`.

**Форма вызова [`kmp_destroy`](../seq.lm2#L3620):**

```lm2
seq\klib\kmp_destroy(input_mp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmempool.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L9)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e12d0dc607dc2dd2"></a>
## `kmp_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@` | — |
| `p` | `@` | — |

```c
void kmp_free ( void * mp , void * p )
```

**Native result:** `void`.

**Форма вызова [`kmp_free`](../seq.lm2#L3612):**

```lm2
seq\klib\kmp_free(input_mp input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmempool.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac11ad4c97cc8455"></a>
## `kmp_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `unsigned` | — |

```c
void * kmp_init ( unsigned sz )
```

**Native result:** `void *`.

**Форма вызова [`kmp_init`](../seq.lm2#L3824):**

```lm2
seq\klib\kmp_init(input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kmempool.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmempool.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60b0e8fef4bd3302"></a>
## `kn_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `node` | `c.lmx_base_klib_readonly_knhx1_t_3ca39cd54d` | — |
| `root` | `int` | — |
| `s` | `@c.kstring_t` | — |

```c
void kn_format ( const knhx1_t * node , int root , kstring_t * s )
```

**Native result:** `void`.

**Форма вызова [`kn_format`](../seq.lm2#L2741):**

```lm2
seq\klib\kn_format(input_node input_root input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knhx.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_69f6d1e03ed29dc4"></a>
## `kn_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nhx` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `_n` | `@int` | — |
| `_error` | `@int` | — |

```c
knhx1_t * kn_parse ( const char * nhx , int * _n , int * _error )
```

**Native result:** `knhx1_t *`.

**Форма вызова [`kn_parse`](../seq.lm2#L2568):**

```lm2
seq\klib\kn_parse(input_nhx input__n input__error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knhx.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knhx.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebfedf6fb5774ca8"></a>
## `knet_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.knetFile` | — |

```c
int knet_close ( knetFile * fp )
```

**Native result:** `int`.

**Форма вызова [`knet_close`](../seq.lm2#L3730):**

```lm2
seq\klib\knet_close(input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knetfile.h:69](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70284ead63756455"></a>
## `knet_dopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | — |
| `mode` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
knetFile * knet_dopen ( int fd , const char * mode )
```

Это работает только с локальными файлами.

**Native result:** `knetFile *`.

**Форма вызова [`knet_dopen`](../seq.lm2#L2919):**

```lm2
seq\klib\knet_dopen(input_fd input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knetfile.h:53](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L53) · [knetfile.h:56](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L56)


<a id="method-capi_9f83cf5ffdc79db7"></a>
## `knet_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `mode` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
knetFile * knet_open ( const char * fn , const char * mode )
```

***************** Общие процедуры * *******************

**Native result:** `knetFile *`.

**Форма вызова [`knet_open`](../seq.lm2#L2143):**

```lm2
seq\klib\knet_open(input_fn input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knetfile.c:447](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.c#L447) · [knetfile.h:51](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L51)


<a id="method-capi_1b4b6a2b89a8d2b4"></a>
## `knet_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.knetFile` | — |
| `buf` | `@` | — |
| `len` | `c.off_t` | — |

```c
off_t knet_read ( knetFile * fp , void * buf , off_t len )
```

Если ->is_ready==0, эта процедура обновляет ->fd; в противном случае он просто читает из ->fd.

**Native result:** `off_t`.

**Форма вызова [`knet_read`](../seq.lm2#L3373):**

```lm2
seq\klib\knet_read(input_fp input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knetfile.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L58) · [knetfile.h:62](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L62)


<a id="method-capi_ff18aab6c6890b92"></a>
## `knet_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@c.knetFile` | — |
| `off` | `c.int64_t` | — |
| `whence` | `int` | — |

```c
off_t knet_seek ( knetFile * fp , int64_t off , int whence )
```

Эта процедура устанавливает только ->offset и ->is_ready=0. . Она не взаимодействует с сервером FTP.

**Native result:** `off_t`.

**Форма вызова [`knet_seek`](../seq.lm2#L3358):**

```lm2
seq\klib\knet_seek(input_fp input_off input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [knetfile.h:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L64) · [knetfile.h:68](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L68)


<a id="method-capi_d2635788711bcae8"></a>
## `knet_win32_destroy`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
void knet_win32_destroy ( )
```

**Native result:** `void`.

**Форма вызова `knet_win32_destroy`:** Объявление f() в C99 не задаёт требования к argument

Источник: [knetfile.h:48](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55800a160677fdd8"></a>
## `knet_win32_init`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
int knet_win32_init ( )
```

**Native result:** `int`.

**Форма вызова `knet_win32_init`:** Объявление f() в C99 не задаёт требования к argument

Источник: [knetfile.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/knetfile.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b130bd833d3b248"></a>
## `kopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `fd` | `@int` | — |

```c
void * kopen ( const char * filename , int * fd )
```

**Native result:** `void *`.

**Форма вызова [`kopen`](../seq.lm2#L2554):**

```lm2
seq\klib\kopen(input_filename input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kopen.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/kopen.h#L7)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6de02f8cf9193cdb"></a>
## `kputc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputc ( int c , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputc`](../seq.lm2#L2988):**

```lm2
seq\klib\kputc(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:154](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07c4cc335c91daa5"></a>
## `kputc_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputc_ ( int c , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputc_`](../seq.lm2#L2994):**

```lm2
seq\klib\kputc_(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:170](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L170)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f932c72937b07ab7"></a>
## `kputl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `c.long` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputl ( long c , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputl`](../seq.lm2#L2880):**

```lm2
seq\klib\kputl(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:244](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c72c7eb93234261"></a>
## `kputs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputs ( const char * p , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputs`](../seq.lm2#L2518):**

```lm2
seq\klib\kputs(input_p input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:149](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e625cb1e50973be8"></a>
## `kputsn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `l` | `int` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputsn ( const char * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputsn`](../seq.lm2#L2506):**

```lm2
seq\klib\kputsn(input_p input_l input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:132](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_974312389bc596d9"></a>
## `kputsn_`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_klib_readonly_void_c7148274e8` | — |
| `l` | `int` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputsn_ ( const void * p , int l , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputsn_`](../seq.lm2#L2829):**

```lm2
seq\klib\kputsn_(input_p input_l input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:185](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L185)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efc48c116154e556"></a>
## `kputuw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `unsigned` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputuw ( unsigned c , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputuw`](../seq.lm2#L3508):**

```lm2
seq\klib\kputuw(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:223](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L223)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75c86f02252f7967"></a>
## `kputw`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `c` | `int` | — |
| `s` | `@c.kstring_t` | — |

```c
static inline int kputw ( int c , kstring_t * s )
```

**Native result:** `int`.

**Форма вызова [`kputw`](../seq.lm2#L3000):**

```lm2
seq\klib\kputw(input_c input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:201](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e04f1401b500c272"></a>
## `kr_drand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@c.krng_t` | — |

```c
static inline double kr_drand_r ( krng_t * r )
```

**Native result:** `double`.

**Форма вызова [`kr_drand_r`](../seq.lm2#L3749):**

```lm2
seq\klib\kr_drand_r(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [krng.h:47](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5227200831c24753"></a>
## `kr_jump_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@c.krng_t` | — |

```c
static inline void kr_jump_r ( krng_t * r )
```

**Native result:** `void`.

**Форма вызова [`kr_jump_r`](../seq.lm2#L3757):**

```lm2
seq\klib\kr_jump_r(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [krng.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bd0f812a24298f5"></a>
## `kr_rand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@c.krng_t` | — |

```c
static inline uint64_t kr_rand_r ( krng_t * r )
```

**Native result:** `uint64_t`.

**Форма вызова [`kr_rand_r`](../seq.lm2#L3740):**

```lm2
seq\klib\kr_rand_r(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [krng.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15e106d5859a0bf6"></a>
## `kr_splitmix64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.uint64_t` | — |

```c
static inline uint64_t kr_splitmix64 ( uint64_t x )
```

**Native result:** `uint64_t`.

**Форма вызова [`kr_splitmix64`](../seq.lm2#L2285):**

```lm2
seq\klib\kr_splitmix64(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [krng.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_876368020a19db7b"></a>
## `kr_srand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@c.krng_t` | — |
| `seed` | `c.uint64_t` | — |

```c
static inline void kr_srand_r ( krng_t * r , uint64_t seed )
```

**Native result:** `void`.

**Форма вызова [`kr_srand_r`](../seq.lm2#L3384):**

```lm2
seq\klib\kr_srand_r(input_r input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [krng.h:41](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/krng.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f79ee37bb30d4da2"></a>
## `krealloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | — |
| `ptr` | `@` | — |
| `size` | `size_t` | — |

```c
void * krealloc ( void * km , void * ptr , size_t size )
```

**Native result:** `void *`.

**Форма вызова [`krealloc`](../seq.lm2#L3104):**

```lm2
seq\klib\krealloc(input_km input_ptr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:15](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70387ab551504eea"></a>
## `krelocate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `km` | `@` | — |
| `ap` | `@` | — |
| `n_bytes` | `size_t` | — |

```c
void * krelocate ( void * km , void * ap , size_t n_bytes )
```

**Native result:** `void *`.

**Форма вызова [`krelocate`](../seq.lm2#L3091):**

```lm2
seq\klib\krelocate(input_km input_ap input_n_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kalloc.h:16](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kalloc.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc2863b7a3402dba"></a>
## `ks_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |

```c
static inline size_t ks_len ( kstring_t * s )
```

**Native result:** `size_t`.

**Форма вызова [`ks_len`](../seq.lm2#L3793):**

```lm2
seq\klib\ks_len(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:115](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36e1c3ab5cc97d26"></a>
## `ks_release`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |

```c
static inline char * ks_release ( kstring_t * s )
```

Передайте право владения базовым buffer чему-то другому (сделав это чем-то другим ответственным за его освобождение), оставив kstring_t пустым и готовым к использованию снова или готовым выйти за пределы области действия без необходимости использования free(str.s) для предотвращения утечки memory.

**Native result:** `char *`.

**Форма вызова [`ks_release`](../seq.lm2#L3779):**

```lm2
seq\klib\ks_release(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:120](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L120) · [kstring.h:124](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L124)


<a id="method-capi_98f45ffff194b0e9"></a>
## `ks_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |
| `size` | `size_t` | — |

```c
static inline int ks_resize ( kstring_t * s , size_t size )
```

**Native result:** `int`.

**Форма вызова [`ks_resize`](../seq.lm2#L3439):**

```lm2
seq\klib\ks_resize(input_s input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:96](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_285eea2cfa0cb52b"></a>
## `ks_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |

```c
static inline char * ks_str ( kstring_t * s )
```

**Native result:** `char *`.

**Форма вызова [`ks_str`](../seq.lm2#L3784):**

```lm2
seq\klib\ks_str(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:110](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ef1fe81deae22a0"></a>
## `ksa_bwt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `c.lmx_base_klib_unsigned_char_2fbb32064b` | — |
| `n` | `int` | — |
| `k` | `int` | — |

```c
int ksa_bwt ( unsigned char * text , int n , int k )
```

**Native result:** `int`.

**Форма вызова [`ksa_bwt`](../seq.lm2#L2868):**

```lm2
seq\klib\ksa_bwt(input_text input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ksa.h:10](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L10)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a62bb59ad999d66"></a>
## `ksa_bwt64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `c.lmx_base_klib_unsigned_char_2fbb32064b` | — |
| `n` | `c.int64_t` | — |
| `k` | `int` | — |

```c
int ksa_bwt64 ( unsigned char * text , int64_t n , int k )
```

**Native result:** `int`.

**Форма вызова [`ksa_bwt64`](../seq.lm2#L2854):**

```lm2
seq\klib\ksa_bwt64(input_text input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ksa.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccdc0bc387d82b22"></a>
## `ksa_sa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `c.lmx_base_klib_readonly_unsigned_char_ddc9e276a5` | — |
| `suffix_array` | `@int` | — |
| `n` | `int` | — |
| `k` | `int` | — |

```c
int ksa_sa ( const unsigned char * text , int * suffix_array , int n , int k )
```

**Native result:** `int`.

**Форма вызова [`ksa_sa`](../seq.lm2#L2797):**

```lm2
seq\klib\ksa_sa(input_text input_suffix_array input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ksa.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L9)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a4b483227fbe3ae"></a>
## `ksa_sa64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `c.lmx_base_klib_readonly_unsigned_char_ddc9e276a5` | — |
| `suffix_array` | `@c.int64_t` | — |
| `n` | `c.int64_t` | — |
| `k` | `int` | — |

```c
int ksa_sa64 ( const unsigned char * text , int64_t * suffix_array , int64_t n , int k )
```

**Native result:** `int`.

**Форма вызова [`ksa_sa64`](../seq.lm2#L2781):**

```lm2
seq\klib\ksa_sa64(input_text input_suffix_array input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ksa.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/ksa.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6d933ac736dd654"></a>
## `kson_by_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_klib_readonly_kson_node_t_6c551ca7c0` | — |
| `i` | `c.long` | — |

```c
static inline const kson_node_t * kson_by_index ( const kson_node_t * p , long i )
```

**Native result:** `const kson_node_t *`.

**Форма вызова [`kson_by_index`](../seq.lm2#L2765):**

```lm2
seq\klib\kson_by_index(input_p input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kson.h:58](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d3fc868c10ca42c"></a>
## `kson_by_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c.lmx_base_klib_readonly_kson_node_t_6c551ca7c0` | — |
| `key` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
static inline const kson_node_t * kson_by_key ( const kson_node_t * p , const char * key )
```

**Native result:** `const kson_node_t *`.

**Форма вызова [`kson_by_key`](../seq.lm2#L2753):**

```lm2
seq\klib\kson_by_key(input_p input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kson.h:46](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a6994a7b0ac0713"></a>
## `kson_by_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `c.lmx_base_klib_readonly_kson_node_t_6c551ca7c0` | — |
| `path_len` | `int` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
const kson_node_t * kson_by_path ( const kson_node_t * root , int path_len , ... )
```

**Native result:** `const kson_node_t *`.

**Форма вызова `kson_by_path`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [kson.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc0a0cca7795359b"></a>
## `kson_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `kson` | `@c.kson_t` | — |

```c
void kson_destroy ( kson_t * kson )
```

**Native result:** `void`.

**Форма вызова [`kson_destroy`](../seq.lm2#L3766):**

```lm2
seq\klib\kson_destroy(input_kson)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kson.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65c59da2d3e09df6"></a>
## `kson_format`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `root` | `c.lmx_base_klib_readonly_kson_node_t_6c551ca7c0` | — |

```c
void kson_format ( const kson_node_t * root )
```

**Native result:** `void`.

**Форма вызова [`kson_format`](../seq.lm2#L2227):**

```lm2
seq\klib\kson_format(input_root)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kson.h:38](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0425f146f2569bbb"></a>
## `kson_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
kson_t * kson_parse ( const char * json )
```

**Native result:** `kson_t *`.

**Форма вызова [`kson_parse`](../seq.lm2#L2163):**

```lm2
seq\klib\kson_parse(input_json)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kson.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kson.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e23b2bd51ed296f3"></a>
## `ksplit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |
| `delimiter` | `int` | — |
| `n` | `@int` | — |

```c
static inline int * ksplit ( kstring_t * s , int delimiter , int * n )
```

Возвращает 's', разделенный разделителем, где *n — количество компонентов; NULL при сбое.

**Native result:** `int *`.

**Форма вызова [`ksplit`](../seq.lm2#L3413):**

```lm2
seq\klib\ksplit(input_s input_delimiter input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:266](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L266) · [kstring.h:270](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L270)


<a id="method-capi_4777eee2fcedbe54"></a>
## `ksplit_core`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | — |
| `delimiter` | `int` | — |
| `_max` | `@int` | — |
| `_offsets` | `@@int` | — |

```c
int ksplit_core ( char * s , int delimiter , int * _max , int * * _offsets )
```

s должна быть string BE, завершающейся нулем; л = strlen(s)

**Native result:** `int`.

**Форма вызова [`ksplit_core`](../seq.lm2#L3496):**

```lm2
seq\klib\ksplit_core(input_s input_delimiter input__max input__offsets)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.c:64](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.c#L64) · [kstring.h:74](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L74)


<a id="method-capi_592a35fedc146d3e"></a>
## `ksprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |
| `fmt` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
int ksprintf ( kstring_t * s , const char * fmt , ... ) KS_ATTR_PRINTF ( 2 , 3 )
```

**Native result:** `int`.

**Форма вызова `ksprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [kstring.h:73](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbdca4b3de7d1f52"></a>
## `kstrnstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `pat` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `n` | `int` | — |
| `_prep` | `@@int` | — |

```c
char * kstrnstr ( const char * str , const char * pat , int n , int * * _prep )
```

**Native result:** `char *`.

**Форма вызова [`kstrnstr`](../seq.lm2#L2492):**

```lm2
seq\klib\kstrnstr(input_str input_pat input_n input__prep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:76](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bf61c60820554bc"></a>
## `kstrstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `pat` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `_prep` | `@@int` | — |

```c
char * kstrstr ( const char * str , const char * pat , int * * _prep )
```

**Native result:** `char *`.

**Форма вызова [`kstrstr`](../seq.lm2#L2476):**

```lm2
seq\klib\kstrstr(input_str input_pat input__prep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:75](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b363cdd80130acb"></a>
## `kstrtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `sep` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `aux` | `@c.ks_tokaux_t` | — |

```c
char * kstrtok ( const char * str , const char * sep , ks_tokaux_t * aux )
```

kstrtok() аналогичен strtok_r(), за исключением того, что строка не изменяется, а строка и sep могут быть NULL. В целях эффективности рекомендуется установить для обоих значение NULL в последующих вызовах, если sep не изменен.

**Native result:** `char *`.

**Форма вызова [`kstrtok`](../seq.lm2#L2462):**

```lm2
seq\klib\kstrtok(input_str input_sep input_aux)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:79](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L79) · [kstring.h:83](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L83)


<a id="method-capi_82b9d4ab2138a4b3"></a>
## `kt_for`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_threads` | `int` | — |
| `func` | `c.lmx_base_klib_void_void_long_int_eea24fe8c7` | — |
| `data` | `@` | — |
| `n` | `c.long` | — |

```c
void kt_for ( int n_threads , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Native result:** `void`.

**Форма вызова [`kt_for`](../seq.lm2#L2976):**

```lm2
seq\klib\kt_for(input_n_threads input_func input_data input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kthread.h:8](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78ce89e770030eef"></a>
## `kt_forpool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_fp` | `@` | — |
| `func` | `c.lmx_base_klib_void_void_long_int_eea24fe8c7` | — |
| `data` | `@` | — |
| `n` | `c.long` | — |

```c
void kt_forpool ( void * _fp , void ( * func ) ( void * , long , int ) , void * data , long n )
```

**Native result:** `void`.

**Форма вызова [`kt_forpool`](../seq.lm2#L3077):**

```lm2
seq\klib\kt_forpool(input__fp input_func input_data input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kthread.h:13](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_747c463067d38bd6"></a>
## `kt_forpool_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_fp` | `@` | — |

```c
void kt_forpool_destroy ( void * _fp )
```

**Native result:** `void`.

**Форма вызова [`kt_forpool_destroy`](../seq.lm2#L3541):**

```lm2
seq\klib\kt_forpool_destroy(input__fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kthread.h:12](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_070b45324d58ab3a"></a>
## `kt_forpool_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_threads` | `int` | — |

```c
void * kt_forpool_init ( int n_threads )
```

**Native result:** `void *`.

**Форма вызова [`kt_forpool_init`](../seq.lm2#L2390):**

```lm2
seq\klib\kt_forpool_init(input_n_threads)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kthread.h:11](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8efff6fdce9faf4f"></a>
## `kt_pipeline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_threads` | `int` | — |
| `func` | `c.lmx_base_klib_void_void_int_void_cba89b112e` | — |
| `shared_data` | `@` | — |
| `n_steps` | `int` | — |

```c
void kt_pipeline ( int n_threads , void * ( * func ) ( void * , int , void * ) , void * shared_data , int n_steps )
```

**Native result:** `void`.

**Форма вызова [`kt_pipeline`](../seq.lm2#L2961):**

```lm2
seq\klib\kt_pipeline(input_n_threads input_func input_shared_data input_n_steps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kthread.h:9](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kthread.h#L9)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_561dd46dd2579bcd"></a>
## `kurl_buflen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@c.kurl_t` | — |
| `len` | `int` | — |

```c
int kurl_buflen ( kurl_t * ku , int len )
```

**Native result:** `int`.

**Форма вызова [`kurl_buflen`](../seq.lm2#L3465):**

```lm2
seq\klib\kurl_buflen(input_ku input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:32](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_419fcb1ef4a5e3a0"></a>
## `kurl_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@c.kurl_t` | — |

```c
int kurl_close ( kurl_t * ku )
```

**Native result:** `int`.

**Форма вызова [`kurl_close`](../seq.lm2#L3803):**

```lm2
seq\klib\kurl_close(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:29](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4939f5d3b5eb24e3"></a>
## `kurl_destroy`

### Аргументы

Без аргументов.

```c
void kurl_destroy ( void )
```

**Native result:** `void`.

**Форма вызова [`kurl_destroy`](../seq.lm2#L3532):**

```lm2
seq\klib\kurl_destroy()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [kurl.h:25](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_641b0b47e6c3d65c"></a>
## `kurl_dopen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | — |

```c
kurl_t * kurl_dopen ( int fd )
```

**Native result:** `kurl_t *`.

**Форма вызова [`kurl_dopen`](../seq.lm2#L2356):**

```lm2
seq\klib\kurl_dopen(input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:28](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8e0bd2d1d84c821"></a>
## `kurl_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `c.lmx_base_klib_readonly_kurl_t_196ddd8220` | — |

```c
int kurl_eof ( const kurl_t * ku )
```

**Native result:** `int`.

**Форма вызова [`kurl_eof`](../seq.lm2#L2246):**

```lm2
seq\klib\kurl_eof(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:35](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_75a1e06a63d62b87"></a>
## `kurl_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `c.lmx_base_klib_readonly_kurl_t_196ddd8220` | — |

```c
int kurl_error ( const kurl_t * ku )
```

**Native result:** `int`.

**Форма вызова [`kurl_error`](../seq.lm2#L2251):**

```lm2
seq\klib\kurl_error(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:37](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd8691a0e231a6d6"></a>
## `kurl_fileno`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `c.lmx_base_klib_readonly_kurl_t_196ddd8220` | — |

```c
int kurl_fileno ( const kurl_t * ku )
```

**Native result:** `int`.

**Форма вызова [`kurl_fileno`](../seq.lm2#L2256):**

```lm2
seq\klib\kurl_fileno(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:36](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a4ddbf7679d72cd"></a>
## `kurl_init`

### Аргументы

Без аргументов.

```c
int kurl_init ( void )
```

**Native result:** `int`.

**Форма вызова [`kurl_init`](../seq.lm2#L3517):**

```lm2
seq\klib\kurl_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [kurl.h:24](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cca500a4b08c221"></a>
## `kurl_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `url` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `opt` | `@c.kurl_opt_t` | — |

```c
kurl_t * kurl_open ( const char * url , kurl_opt_t * opt )
```

**Native result:** `kurl_t *`.

**Форма вызова [`kurl_open`](../seq.lm2#L2530):**

```lm2
seq\klib\kurl_open(input_url input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:27](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b90ee98781deacbf"></a>
## `kurl_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@c.kurl_t` | — |
| `buf` | `@` | — |
| `nbytes` | `size_t` | — |

```c
ssize_t kurl_read ( kurl_t * ku , void * buf , size_t nbytes )
```

**Native result:** `ssize_t`.

**Форма вызова [`kurl_read`](../seq.lm2#L3479):**

```lm2
seq\klib\kurl_read(input_ku input_buf input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23c9c8d4325d88b7"></a>
## `kurl_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `@c.kurl_t` | — |
| `offset` | `c.off_t` | — |
| `whence` | `int` | — |

```c
off_t kurl_seek ( kurl_t * ku , off_t offset , int whence )
```

**Native result:** `off_t`.

**Форма вызова [`kurl_seek`](../seq.lm2#L3453):**

```lm2
seq\klib\kurl_seek(input_ku input_offset input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:31](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fb43f7497500e365"></a>
## `kurl_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ku` | `c.lmx_base_klib_readonly_kurl_t_196ddd8220` | — |

```c
off_t kurl_tell ( const kurl_t * ku )
```

**Native result:** `off_t`.

**Форма вызова [`kurl_tell`](../seq.lm2#L2237):**

```lm2
seq\klib\kurl_tell(input_ku)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kurl.h:34](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kurl.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7ffd06d948c0176"></a>
## `kvsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@c.kstring_t` | — |
| `fmt` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |
| `ap` | `c.va_list` | — |

```c
int kvsprintf ( kstring_t * s , const char * fmt , va_list ap ) KS_ATTR_PRINTF ( 2 , 0 )
```

**Native result:** `int`.

**Форма вызова [`kvsprintf`](../seq.lm2#L3398):**

```lm2
seq\klib\kvsprintf(input_s input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [kstring.h:72](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kstring.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3a5a0cc000bbc49"></a>
## `lmx_klib_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_base_klib_readonly_char_9a5664cfb2` | — |

```c
static char * lmx_klib_strdup ( const char * s )
```

Адаптер LMX, MIT. Частная замена ISO C99  для вызовов strdup POSIX. Исходный код восходящего потока включается оболочкой только после стандартных заголовков.

**Native result:** `char *`.

**Форма вызова [`lmx_klib_strdup`](../seq.lm2#L2186):**

```lm2
seq\klib\lmx_klib_strdup(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [c99_strdup.h:1](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L1) · [c99_strdup.h:7](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/lmx/c99_strdup.h#L7)
