# storage_extra:littlefs — справка по методам

Закреплённая версия исходников: `2.11 (LFS_VERSION 0x0002000b; disk 2.1)`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_c67498f5d593b974"></a>
## `lfs_aligndown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `alignment` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_aligndown ( uint32_t a , uint32_t alignment )
```

Выровнять по ближайшему размеру, кратному размеру

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_aligndown(a := input_a; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:134](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L134) · [lfs_util.h:135](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)


<a id="method-capi_736ce293ff8efd3e"></a>
## `lfs_alignup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `alignment` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_alignup ( uint32_t a , uint32_t alignment )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_alignup(a := input_a; alignment := input_alignment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:139](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f288d7d026fe4d39"></a>
## `lfs_crc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `crc` | `uint32_t` | Параметр исходного C-объявления. |
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
uint32_t lfs_crc ( uint32_t crc , const void * buffer , size_t size )
```

Программная реализация CRC с небольшой справочной таблицей

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_crc(crc := input_crc; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.c:16](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.c#L16) · [lfs_util.h:238](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)


<a id="method-capi_2d0092af553b87ec"></a>
## `lfs_ctz`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_ctz ( uint32_t a )
```

Подсчитайте количество конечных двоичных нулей в lfs_ctz(0) , может быть неопределенным.

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_ctz(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:159](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L159) · [lfs_util.h:161](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)


<a id="method-capi_888448bad9b79919"></a>
## `lfs_dir_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `dir` | `lfs_dir_t *` | Параметр исходного C-объявления. |

```c
int lfs_dir_close ( lfs_t * lfs , lfs_dir_t * dir )
```

Закрыть каталог

Освобождает все выделенные ресурсы.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_dir_close(lfs := input_lfs; dir := input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:676](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L676) · [lfs.h:680](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)


<a id="method-capi_d228af52ecc9100b"></a>
## `lfs_dir_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `dir` | `lfs_dir_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
int lfs_dir_open ( lfs_t * lfs , lfs_dir_t * dir , const char * path )
```

Открыть каталог

После открытия каталога его можно использовать с чтением для перебора файлов.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_dir_open(lfs := input_lfs; dir := input_dir; path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:670](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L670) · [lfs.h:674](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)


<a id="method-capi_45e9f601871c8e69"></a>
## `lfs_dir_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `dir` | `lfs_dir_t *` | Параметр исходного C-объявления. |
| `info` | `struct lfs_info *` | Параметр исходного C-объявления. |

```c
int lfs_dir_read ( lfs_t * lfs , lfs_dir_t * dir , struct lfs_info * info )
```

Прочитать запись в каталоге

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает положительное значение в случае успеха, 0 в конце каталога или отрицательный error code в случае неудачи.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_dir_read(lfs := input_lfs; dir := input_dir; info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:682](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L682) · [lfs.h:687](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)


<a id="method-capi_6ee038a45fe40691"></a>
## `lfs_dir_rewind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `dir` | `lfs_dir_t *` | Параметр исходного C-объявления. |

```c
int lfs_dir_rewind ( lfs_t * lfs , lfs_dir_t * dir )
```

Измените положение каталога на начало каталога

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_dir_rewind(lfs := input_lfs; dir := input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:705](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L705) · [lfs.h:708](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)


<a id="method-capi_83d833cf91e17ead"></a>
## `lfs_dir_seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `dir` | `lfs_dir_t *` | Параметр исходного C-объявления. |
| `off` | `lfs_off_t` | Параметр исходного C-объявления. |

```c
int lfs_dir_seek ( lfs_t * lfs , lfs_dir_t * dir , lfs_off_t off )
```

Изменить положение каталога

Новое значение off должно быть значением, полученным ранее из команды Tell, и задает абсолютное offset при поиске в каталоге.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_dir_seek(lfs := input_lfs; dir := input_dir; off := input_off)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:689](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L689) · [lfs.h:695](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)


<a id="method-capi_da313469df66e007"></a>
## `lfs_dir_tell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `dir` | `lfs_dir_t *` | Параметр исходного C-объявления. |

```c
lfs_soff_t lfs_dir_tell ( lfs_t * lfs , lfs_dir_t * dir )
```

Вернуть позицию каталога

Возвращенное offset предназначено только для использования поиском и может не иметь смысла, но указывает текущую позицию в итерации каталога.

Возвращает позицию каталога или отрицательный error code в случае сбоя.

**Native result:** `lfs_soff_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_dir_tell(lfs := input_lfs; dir := input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:697](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L697) · [lfs.h:703](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)


<a id="method-capi_fac298f7bfa02e40"></a>
## `lfs_file_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |

```c
int lfs_file_close ( lfs_t * lfs , lfs_file_t * file )
```

Закрыть файл

Любые ожидающие записи записываются в storage, как если бы была вызвана синхронизация, и освобождают все выделенные ресурсы.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_close(lfs := input_lfs; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:596](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L596) · [lfs.h:602](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)


<a id="method-capi_690940a9fd865800"></a>
## `lfs_file_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int lfs_file_open ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags )
```

Открыть файл

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_open(lfs := input_lfs; file := input_file; path := input_path; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:569](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L569) · [lfs.h:575](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)


<a id="method-capi_6e8b268b535e49a0"></a>
## `lfs_file_opencfg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |
| `config` | `const struct lfs_file_config *` | Параметр исходного C-объявления. |

```c
int lfs_file_opencfg ( lfs_t * lfs , lfs_file_t * file , const char * path , int flags , const struct lfs_file_config * config )
```

Открыть файл с дополнительной конфигурацией

Режим открытия файла определяется flag, которые представляют собой значения из перечисления lfs_open_flags, которые побитово суммируются.

Структура конфигурации предоставляет дополнительные параметры конфигурации для каждого файла, как описано выше. Структура конфигурации должна оставаться выделенной, пока файл открыт, а структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_opencfg(lfs := input_lfs; file := input_file; path := input_path; flags := input_flags; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:582](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L582) · [lfs.h:592](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)


<a id="method-capi_10fd33f8982a93bb"></a>
## `lfs_file_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `size` | `lfs_size_t` | Параметр исходного C-объявления. |

```c
lfs_ssize_t lfs_file_read ( lfs_t * lfs , lfs_file_t * file , void * buffer , lfs_size_t size )
```

Чтение данных из файла

Принимает buffer и размер, указывающий, где хранить считанные данные.
Возвращает количество прочитанных byte или отрицательный error code в случае сбоя.

**Native result:** `lfs_ssize_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_read(lfs := input_lfs; file := input_file; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:610](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L610) · [lfs.h:614](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)


<a id="method-capi_1ce652a11d5ec996"></a>
## `lfs_file_rewind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |

```c
int lfs_file_rewind ( lfs_t * lfs , lfs_file_t * file )
```

Измените положение файла на начало файла

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
. Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_rewind(lfs := input_lfs; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:648](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L648) · [lfs.h:652](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)


<a id="method-capi_fd0262a1d612a677"></a>
## `lfs_file_seek`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |
| `off` | `lfs_soff_t` | Параметр исходного C-объявления. |
| `whence` | `int` | Параметр исходного C-объявления. |

```c
lfs_soff_t lfs_file_seek ( lfs_t * lfs , lfs_file_t * file , lfs_soff_t off , int whence )
```

Изменить положение файла

Изменение позиции определяется flag offset и откуда.
Возвращает новую позицию файла или отрицательный error code в случае сбоя.

**Native result:** `lfs_soff_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_seek(lfs := input_lfs; file := input_file; off := input_off; whence := input_whence)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:628](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L628) · [lfs.h:632](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)


<a id="method-capi_184f71b945ba3346"></a>
## `lfs_file_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |

```c
lfs_soff_t lfs_file_size ( lfs_t * lfs , lfs_file_t * file )
```

Вернуть размер файла

Аналогично lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
Возвращает размер файла или отрицательный error code в случае сбоя.

**Native result:** `lfs_soff_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_size(lfs := input_lfs; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:654](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L654) · [lfs.h:658](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)


<a id="method-capi_fbd86351756b9f08"></a>
## `lfs_file_sync`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |

```c
int lfs_file_sync ( lfs_t * lfs , lfs_file_t * file )
```

Синхронизировать файл в storage

Любые ожидающие записи записываются в storage.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_sync(lfs := input_lfs; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:604](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L604) · [lfs.h:608](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)


<a id="method-capi_695b3e309f358952"></a>
## `lfs_file_tell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |

```c
lfs_soff_t lfs_file_tell ( lfs_t * lfs , lfs_file_t * file )
```

Вернуть позицию файла

Эквивалент lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
Возвращает позицию файла или отрицательный error code в случае сбоя.

**Native result:** `lfs_soff_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_tell(lfs := input_lfs; file := input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:642](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L642) · [lfs.h:646](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)


<a id="method-capi_aaa6f67f738228e6"></a>
## `lfs_file_truncate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |
| `size` | `lfs_off_t` | Параметр исходного C-объявления. |

```c
int lfs_file_truncate ( lfs_t * lfs , lfs_file_t * file , lfs_off_t size )
```

Усекает размер файла до указанного размера

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_truncate(lfs := input_lfs; file := input_file; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:636](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L636) · [lfs.h:639](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)


<a id="method-capi_9de086690de004a7"></a>
## `lfs_file_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `file` | `lfs_file_t *` | Параметр исходного C-объявления. |
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `lfs_size_t` | Параметр исходного C-объявления. |

```c
lfs_ssize_t lfs_file_write ( lfs_t * lfs , lfs_file_t * file , const void * buffer , lfs_size_t size )
```

Записать данные в файл

Принимает buffer и размер, указывающие данные для записи. Фактически файл не будет обновляться в storage до тех пор, пока не будет вызвана синхронизация или закрытие.

Возвращает количество записанных byte или отрицательный error code в случае сбоя.

**Native result:** `lfs_ssize_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_file_write(lfs := input_lfs; file := input_file; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:618](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L618) · [lfs.h:624](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)


<a id="method-capi_d121f19bace7d4eb"></a>
## `lfs_format`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `config` | `const struct lfs_config *` | Параметр исходного C-объявления. |

```c
int lfs_format ( lfs_t * lfs , const struct lfs_config * config )
```

Отформатируйте блочное устройство с помощью Littlefs.

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

Публичный API

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_format(lfs := input_lfs; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.c:5978](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.c#L5978) · [lfs.h:477](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L477) · [lfs.h:484](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484)


<a id="method-capi_9cca701c6004bf99"></a>
## `lfs_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `void *` | Параметр исходного C-объявления. |

```c
static inline void lfs_free ( void * p )
```

Освободить memory, используется только в том случае, если buffer не предоставлены Littlefs.

**Native result:** `void`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_free(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:256](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L256) · [lfs_util.h:257](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)


<a id="method-capi_bd152e8b78fa2fcd"></a>
## `lfs_frombe32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_frombe32 ( uint32_t a )
```

Преобразование между 32-битным прямым порядком байтов и собственным порядком

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_frombe32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:209](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L209) · [lfs_util.h:210](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)


<a id="method-capi_58291d026c5bef02"></a>
## `lfs_fromle32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_fromle32 ( uint32_t a )
```

Преобразование между 32-битным прямым порядком байтов и собственным порядком

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fromle32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:186](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L186) · [lfs_util.h:187](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)


<a id="method-capi_44fe64437205c7fa"></a>
## `lfs_fs_gc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |

```c
int lfs_fs_gc ( lfs_t * lfs )
```

Попробуйте любую работу по уборке

Это на данный момент:
1. Вызывает mkconsistent, если он еще не согласован с 2. Сжимает метаданные > compact_thresh
3.  Заполняет allocator блоков

Хотя в будущем могут быть добавлены дополнительные работы по уборке.

Вызов этой function не является обязательным, но может позволить перенести дорогостоящую работу по очистке на менее критичный по времени путь кода.

Возвращает отрицательный error code в случае сбоя. Ничего не достичь – это не ошибка.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fs_gc(lfs := input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:749](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L749) · [lfs.h:763](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)


<a id="method-capi_a00f8b023b4041c8"></a>
## `lfs_fs_grow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `block_count` | `lfs_size_t` | Параметр исходного C-объявления. |

```c
int lfs_fs_grow ( lfs_t * lfs , lfs_size_t block_count )
```

Увеличивает файловую систему до нового размера, обновляя суперблок новым количеством блоков.

Если определен LFS_SHRINKNONRELOCATING, эта function также примет block_counts меньшего размера, чем текущая конфигурация, после проверки того, что ни один из удаляемых блоков не используется.
Обратите внимание, что псевдослучайное распределение блоков в Littlefs означает, что в общем случае это вряд ли сработает.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fs_grow(lfs := input_lfs; block_count := input_block_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:767](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L767) · [lfs.h:777](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)


<a id="method-capi_a1e4e1d35ef5a281"></a>
## `lfs_fs_mkconsistent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |

```c
int lfs_fs_mkconsistent ( lfs_t * lfs )
```

Попытайтесь сделать файловую систему согласованной и готовой к записи.

Вызов этой function не является обязательным, согласованность будет неявно обеспечиваться при первой операции записи в файловую систему, но эта function позволяет выполнить работу раньше и без других изменений файловой системы.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fs_mkconsistent(lfs := input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:737](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L737) · [lfs.h:745](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)


<a id="method-capi_2b2c64b0a60be730"></a>
## `lfs_fs_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |

```c
lfs_ssize_t lfs_fs_size ( lfs_t * lfs )
```

Находит текущий размер файловой системы

Примечание. Результат — это лучшее из возможного. Если файлы имеют общую structure COW, возвращаемый размер может быть больше, чем фактический размер файловой системы.

Возвращает количество выделенных блоков или отрицательный error code в случае сбоя.

**Native result:** `lfs_ssize_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fs_size(lfs := input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:719](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L719) · [lfs.h:725](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)


<a id="method-capi_d3841decb195e8a7"></a>
## `lfs_fs_stat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `fsinfo` | `struct lfs_fsinfo *` | Параметр исходного C-объявления. |

```c
int lfs_fs_stat ( lfs_t * lfs , struct lfs_fsinfo * fsinfo )
```

Операции файловой системы на уровне файловой системы

Найдите на диске информацию о файловой системе

Заполняет structure fsinfo на основе файловой системы, найденной на диске.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fs_stat(lfs := input_lfs; fsinfo := input_fsinfo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:711](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L711) · [lfs.h:717](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)


<a id="method-capi_d281d61542ee7c6e"></a>
## `lfs_fs_traverse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `cb` | `int ( * ) ( void * , lfs_block_t )` | Параметр исходного C-объявления. |
| `data` | `void *` | Параметр исходного C-объявления. |

```c
int lfs_fs_traverse ( lfs_t * lfs , int ( * cb ) ( void * , lfs_block_t ) , void * data )
```

Пройти через все блоки, используемые файловой системой.

Предоставленный callback будет вызываться для каждого адреса блока, который в данный момент используется файловой системой. Это можно использовать для определения того, какие блоки используются или какой объем памяти доступен.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_fs_traverse(lfs := input_lfs; cb := input_cb; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:727](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L727) · [lfs.h:734](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)


<a id="method-capi_980354c31342d150"></a>
## `lfs_getattr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `type` | `uint8_t` | Параметр исходного C-объявления. |
| `buffer` | `void *` | Параметр исходного C-объявления. |
| `size` | `lfs_size_t` | Параметр исходного C-объявления. |

```c
lfs_ssize_t lfs_getattr ( lfs_t * lfs , const char * path , uint8_t type , void * buffer , lfs_size_t size )
```

Получить пользовательский атрибут

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если при чтении сохраненный атрибут меньше buffer, он будет дополнен нулями. Если сохраненный атрибут больше, он будет автоматически усечен. Если атрибут не найден, возвращается ошибка LFS_ERR_NOATTR и buffer заполняется нулями.

Возвращает размер атрибута или отрицательный error code в случае сбоя.
Обратите внимание: возвращаемый размер — это размер атрибута на диске, независимо от размера buffer. Это можно использовать для динамического выделения buffer или проверки его существования.

**Native result:** `lfs_ssize_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_getattr(lfs := input_lfs; path := input_path; type := input_type; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:529](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L529) · [lfs.h:541](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)


<a id="method-capi_e625f27624dd60c8"></a>
## `lfs_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
static inline void * lfs_malloc ( size_t size )
```

Выделить memory, используется только в том случае, если для Littlefs не предоставлены buffer.

Littlefs current не имеет требований к alignment, поскольку он выделяет только buffer на уровне byte.

**Native result:** `void *`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:241](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L241) · [lfs_util.h:245](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)


<a id="method-capi_685b4aac2078dfa0"></a>
## `lfs_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_max ( uint32_t a , uint32_t b )
```

Встроенные function могут быть заменены более эффективными реализациями, специфичными для конкретной цепочки инструментов. LFS_NO_INTRINSICS возвращается к более дорогой базовой реализации C для целей отладки.

function мин/макс для unsigned 32-битных чисел

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_max(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:121](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L121) · [lfs_util.h:126](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)


<a id="method-capi_be348c9b5fab59dc"></a>
## `lfs_migrate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `cfg` | `const struct lfs_config *` | Параметр исходного C-объявления. |

```c
int lfs_migrate ( lfs_t * lfs , const struct lfs_config * cfg )
```

Попытки перенести предыдущую версию Littlefs

Работает аналогично function lfs_format. Пытается смонтировать предыдущую версию Littlefs и обновить файловую систему, чтобы ее можно было смонтировать с текущей версией Littlefs.

Требуется object Littlefs и структура конфигурации. Это забивает object Littlefs и не оставляет файловую систему смонтированной. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_migrate(lfs := input_lfs; cfg := input_cfg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:782](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L782) · [lfs.h:793](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)


<a id="method-capi_2f4bbe1e1dcf2f49"></a>
## `lfs_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_min ( uint32_t a , uint32_t b )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_min(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:130](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6236ae4923d8b151"></a>
## `lfs_mkdir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
int lfs_mkdir ( lfs_t * lfs , const char * path )
```

Создать каталог

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_mkdir(lfs := input_lfs; path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:664](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L664) · [lfs.h:667](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)


<a id="method-capi_aced235de146b953"></a>
## `lfs_mount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `config` | `const struct lfs_config *` | Параметр исходного C-объявления. |

```c
int lfs_mount ( lfs_t * lfs , const struct lfs_config * config )
```

Крепится немного

Требуется object Littlefs и структура конфигурации. Несколько файловых систем могут быть смонтированы одновременно с несколькими object Littlefs. И lfs, и config должны быть выделены во время монтирования. Структура конфигурации должна быть обнулена для значений по умолчанию и обратной совместимости.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_mount(lfs := input_lfs; config := input_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:487](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L487) · [lfs.h:495](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)


<a id="method-capi_3476f2a76bf94a23"></a>
## `lfs_npw2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_npw2 ( uint32_t a )
```

Найдите наименьшую степень 2, большую или равную

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_npw2(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:143](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L143) · [lfs_util.h:144](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)


<a id="method-capi_809c15c037b7bbfc"></a>
## `lfs_popc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_popc ( uint32_t a )
```

Посчитайте количество двоичных единиц в

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_popc(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:169](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L169) · [lfs_util.h:170](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)


<a id="method-capi_7e16810b5cc7fb9c"></a>
## `lfs_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
int lfs_remove ( lfs_t * lfs , const char * path )
```

Удаляет файл или каталог

При удалении каталога он должен быть пустым.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_remove(lfs := input_lfs; path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:506](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L506) · [lfs.h:510](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)


<a id="method-capi_605604dc0f4d5f20"></a>
## `lfs_removeattr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `type` | `uint8_t` | Параметр исходного C-объявления. |

```c
int lfs_removeattr ( lfs_t * lfs , const char * path , uint8_t type )
```

Удаляет пользовательский атрибут

Если атрибут не найден, ничего не происходит.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_removeattr(lfs := input_lfs; path := input_path; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:557](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L557) · [lfs.h:562](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)


<a id="method-capi_165f07a9105c62e7"></a>
## `lfs_rename`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `oldpath` | `const char *` | Параметр исходного C-объявления. |
| `newpath` | `const char *` | Параметр исходного C-объявления. |

```c
int lfs_rename ( lfs_t * lfs , const char * oldpath , const char * newpath )
```

Переименуйте или переместите файл или каталог

Если пункт назначения существует, он должен соответствовать type источника.
Если местом назначения является каталог, он должен быть пустым.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_rename(lfs := input_lfs; oldpath := input_oldpath; newpath := input_newpath)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:514](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L514) · [lfs.h:520](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)


<a id="method-capi_6e6913024e7ed885"></a>
## `lfs_scmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline int lfs_scmp ( uint32_t a , uint32_t b )
```

Найдите сравнение последовательностей a и b, это расстояние между a и b, игнорируя переполнение.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_scmp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:180](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L180) · [lfs_util.h:182](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)


<a id="method-capi_9c2b2494b2cf7a90"></a>
## `lfs_setattr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `type` | `uint8_t` | Параметр исходного C-объявления. |
| `buffer` | `const void *` | Параметр исходного C-объявления. |
| `size` | `lfs_size_t` | Параметр исходного C-объявления. |

```c
int lfs_setattr ( lfs_t * lfs , const char * path , uint8_t type , const void * buffer , lfs_size_t size )
```

Установить пользовательские атрибуты

Пользовательские атрибуты однозначно идентифицируются битовым type 8 и ограничены byte LFS_ATTR_MAX. Если атрибут не найден, он будет создан неявно.

Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_setattr(lfs := input_lfs; path := input_path; type := input_type; buffer := input_buffer; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:545](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L545) · [lfs.h:552](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)


<a id="method-capi_627816752992aa9c"></a>
## `lfs_stat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `info` | `struct lfs_info *` | Параметр исходного C-объявления. |

```c
int lfs_stat ( lfs_t * lfs , const char * path , struct lfs_info * info )
```

Найти информацию о файле или каталоге

Заполняет информационную structure на основе указанного файла или каталога.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_stat(lfs := input_lfs; path := input_path; info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:523](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L523) · [lfs.h:527](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)


<a id="method-capi_c2e9f788e7390168"></a>
## `lfs_tobe32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_tobe32 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_tobe32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:228](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df9ba43deda98c35"></a>
## `lfs_tole32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline uint32_t lfs_tole32 ( uint32_t a )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_tole32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs_util.h:205](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2935483c91c5e03"></a>
## `lfs_unmount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `lfs` | `lfs_t *` | Параметр исходного C-объявления. |

```c
int lfs_unmount ( lfs_t * lfs )
```

Размонтирует немногоfs

Ничего не делает, кроме освобождения выделенных ресурсов.
Возвращает отрицательный error code в случае сбоя.

**Native result:** `int`.

**Форма вызова:**

```lm2
fs\littlefs\lfs_unmount(lfs := input_lfs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lfs.h:497](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L497) · [lfs.h:501](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)
