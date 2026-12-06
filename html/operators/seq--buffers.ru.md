# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2101) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L710) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1615)

  empty out an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list. This is similar to apr_brigade_destroy(), except that it does not deregister the brigade's pool cleanup function. Generally, you should use apr_brigade_destroy(). This function can be useful in situations where you have a single brigade that you wish to reuse many times by destroying all of the buckets in the brigade and putting new buckets into it later.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_cleanup(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L670) · [apr_buckets.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_189a4962e07b8dbe).

- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1421)

  Create a new bucket brigade. The bucket brigade is originally empty.

  **Результат:** The empty bucket brigade

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_create(p := input_p; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L653) · [apr_buckets.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0617cc82c392d856).

- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1716)

  destroy an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_destroy(b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L663) · [apr_buckets.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_447e3fcca0986361).

- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1055)

  Take a bucket brigade and store the data in a flat char*

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_flatten(bb := input_bb; c := input_c; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L744) · [apr_buckets.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2e491dc485252c07).

- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1039)

  Utility function to insert a file (or a segment of a file) onto the end of the brigade. The file is split into multiple buckets if it is larger than the maximum size which can be represented by a single bucket.

  **Результат:** the last bucket inserted

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_insert_file(bb := input_bb; f := input_f; start := input_start; len := input_len; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L914) · [apr_buckets.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1bc42ae65b22cf34).

- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L966)

  Return the total length of the brigade.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_length(bb := input_bb; read_all := input_read_all; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L732) · [apr_buckets.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_94d289b68256a79d).

- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L933)

  Partition a bucket brigade at a given offset (in bytes from the start of the brigade). This is useful whenever a filter wants to use known ranges of bytes from the brigade; the ranges can even overlap. if APR_INCOMPLETE is returned, `after_point` will be set to the brigade sentinel.

  **Результат:** APR_SUCCESS on success, APR_INCOMPLETE if the contents of the
  brigade were shorter than `point`, or an error code.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_partition(b := input_b; point := input_point; after_point := input_after_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L716) · [apr_buckets.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eef131b778bbf9bd).

- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1072)

  Creates a pool-allocated string representing a flat bucket brigade

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_pflatten(bb := input_bb; c := input_c; len := input_len; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L755) · [apr_buckets.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4017f4a198db6b8e).

- [`seq\brigade_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021)

  Evaluate a printf and put the resulting string at the end of the bucket brigade. ... The arguments to fill out the format

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [apr_buckets.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L883) · [apr_buckets.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021).

- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L896)

  This function writes a character into a bucket brigade.

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_putc(b := input_b; flush := input_flush; ctx := input_ctx; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L859) · [apr_buckets.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_16d79b2ed9bfbb43).

- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L818)

  This function writes a string into a bucket brigade.

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_puts(bb := input_bb; flush := input_flush; ctx := input_ctx; str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L847) · [apr_buckets.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L855)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_29fbe6564f9a7346).

- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e)

  This function writes an unspecified number of strings into a bucket brigade. ... The strings to add

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [apr_buckets.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L871) · [apr_buckets.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e).

- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L981)

  Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade. Buckets from e to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade.

  **Результат:** The new brigade

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_split(b := input_b; e := input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L702) · [apr_buckets.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34b96fa0f5966f6f).

- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1018)

  Move the buckets from the tail end of the existing brigade `b` into the brigade `a.` If `a` is NULL a new brigade is created. Buckets from `e` to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade `a.`

  **Результат:** The brigade supplied in `a` or a new one if `a` was NULL.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_split_ex(b := input_b; e := input_e; a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L683) · [apr_buckets.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_295c5b2a8dee77da).

- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L999)

  Split a brigade to represent one LF line.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_split_line(bbOut := input_bbOut; bbIn := input_bbIn; block := input_block; maxbytes := input_maxbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L767) · [apr_buckets.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_af1b891db5d65d5e).

- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L950)

  Create an iovec of the elements in a bucket_brigade... return number of elements used. This is useful for writing to a file or to the network efficiently.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_to_iovec(b := input_b; vec := input_vec; nvec := input_nvec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L780) · [apr_buckets.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3a9458a92a269002).

- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L838)

  Evaluate a printf and put the resulting string at the end of the bucket brigade.

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_vprintf(b := input_b; flush := input_flush; ctx := input_ctx; fmt := input_fmt; va := input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L899) · [apr_buckets.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5e6e791eab13941b).

- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L914)

  This function writes a list of strings into a bucket brigade.

  **Результат:** APR_SUCCESS or error code.

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_vputstrs(b := input_b; flush := input_flush; ctx := input_ctx; va := input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L792) · [apr_buckets.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c258f019b916cec6).

- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L878)

  This function writes a string into a bucket brigade.

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_write(b := input_b; flush := input_flush; ctx := input_ctx; str := input_str; nbyte := input_nbyte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L805) · [apr_buckets.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5e51269f3b37d21a).

- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L858)

  This function writes multiple strings into a bucket brigade.

  **Результат:** APR_SUCCESS or error code

  **Форма вызова:**

  ```lm2
  seq\apr_util\brigade_writev(b := input_b; flush := input_flush; ctx := input_ctx; vec := input_vec; nvec := input_nvec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L832) · [apr_buckets.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4eb1f1773734938e).

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L721)

  Allocate memory for use by the buckets.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_alloc(size := input_size; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L978) · [apr_buckets.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eaa38629d5d1b489).

- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L800)

  Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.

  **Результат:** The corresponding aligned/floored size.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_alloc_aligned_floor(list := input_list; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L966) · [apr_buckets.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_87c12bf88b69b8a5).

- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L1731)

  Create a bucket allocator. The reason the allocator gets its memory from the pool's apr_allocator_t rather than from the pool itself is because the bucket allocator will free large memory blocks back to the allocator when it's done with them, thereby preventing memory footprint growth that would occur if we allocated from the pool.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_alloc_create(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L935) · [apr_buckets.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_495c547084212257).

- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1653)

  Create a bucket allocator.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_alloc_create_ex(allocator := input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L950) · [apr_buckets.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7fcd663738e803ff).

- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1704)

  Destroy a bucket allocator.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_alloc_destroy(list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L960) · [apr_buckets.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L964)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cbe29002b4e8233a).

- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1350)

  A place holder function that signifies that the copy function was not implemented for this bucket

  **Результат:** APR_ENOTIMPL

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_copy_notimpl(e := input_e; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1152) · [apr_buckets.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_465f71e3af48ea5c).

- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1640)

  A place holder function that signifies that this bucket does not need to do anything special to be destroyed. That's only the case for buckets that either have no data (metadata buckets) or buckets whose data pointer points to something that's not a bucket-type-specific structure, as with simple buckets where data points to a string and pipe buckets where data points directly to the apr_file_t.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_destroy_noop(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1162) · [apr_buckets.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c8accfc0286e9c2e).

- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1687)

  Create an End of Stream bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_eos_create(list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1337) · [apr_buckets.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b809c9baf30197b2).

- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1666)

  Make the bucket passed in an EOS bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_eos_make(b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1345) · [apr_buckets.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e6f00a40ef700cb3).

- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1374)

  Create a bucket referring to a file. If the file is truncated such that the segment of the file referenced by the bucket no longer exists, an attempt to read from the bucket will fail with APR_EOF. apr_brigade_insert_file() should generally be used to insert files into brigades, since that function can correctly handle large file issues.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_file_create(fd := input_fd; offset := input_offset; len := input_len; p := input_p; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1537) · [apr_buckets.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0ef445fe02ca12a5).

- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1201)

  Enable or disable memory-mapping for a FILE bucket (default is enabled)

  **Результат:** APR_SUCCESS normally, or an error code if the operation fails

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_file_enable_mmap(b := input_b; enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1573) · [apr_buckets.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_958f6e27605bd115).

- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1256)

  Make the bucket passed in a bucket refer to a file

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_file_make(b := input_b; fd := input_fd; offset := input_offset; len := input_len; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1559) · [apr_buckets.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8857cc632d12dd5e).

- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1695)

  Create a flush bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_flush_create(list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1354) · [apr_buckets.h:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_16b38b973d744f16).

- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1674)

  Make the bucket passed in a FLUSH bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_flush_make(b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1363) · [apr_buckets.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c852c4c74faf88dd).

- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1602)

  Free memory previously allocated with apr_bucket_alloc().

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_free(block := input_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L985) · [apr_buckets.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bd5c5da21d4da640).

- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L776)

  Create a bucket referring to long-lived data.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_immortal_create(buf := input_buf; nbyte := input_nbyte; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1372) · [apr_buckets.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d4bf645cd002b30f).

- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1178)

  Make the bucket passed in a bucket refer to long-lived data

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_immortal_make(b := input_b; buf := input_buf; nbyte := input_nbyte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1383) · [apr_buckets.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4559eed0add1a882).

- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1406)

  Create a bucket referring to mmap()ed memory.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_mmap_create(mm := input_mm; start := input_start; length := input_length; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1474) · [apr_buckets.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fa53ccef35c61dcb).

- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1274)

  Make the bucket passed in a bucket refer to an MMAP'ed file

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_mmap_make(b := input_b; mm := input_mm; start := input_start; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1488) · [apr_buckets.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_85dce27e290cab57).

- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1388)

  Create a bucket referring to a pipe.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_pipe_create(thispipe := input_thispipe; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1519) · [apr_buckets.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c6d57eff7fad9ada).

- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1235)

  Make the bucket passed in a bucket refer to a pipe

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_pipe_make(b := input_b; thispipe := input_thispipe)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1528) · [apr_buckets.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8f805a9c42a84db8).

- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1290)

  This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function. This is appropriate for buckets that have "immortal" data -- the data will live at least as long as the bucket.

  **Результат:** APR_SUCCESS

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_setaside_noop(data := input_data; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1120) · [apr_buckets.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b3ee05dd7b792069).

- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1298)

  A place holder function that signifies that the setaside function was not implemented for this bucket

  **Результат:** APR_ENOTIMPL

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_setaside_notimpl(data := input_data; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1132) · [apr_buckets.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ce9b04c2a1a50a02).

- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1327)

  Copy a refcounted bucket, incrementing the reference count. Most reference-counting bucket types will be able to use this function as their copy function without any additional type-specific handling.

  **Результат:** APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_shared_copy(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1312) · [apr_buckets.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5faa19b502e2fb9e).

- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1628)

  Decrement the refcount of the data in the bucket. This function should only be called by type-specific bucket destruction functions.

  **Результат:** TRUE or FALSE; TRUE if the reference count is now
  zero, indicating that the shared resource itself can
  be destroyed by the caller.

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_shared_destroy(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1288) · [apr_buckets.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a5966b2f9444a8d4).

- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1221)

  Initialize a bucket containing reference-counted data that may be shared. The caller must allocate the bucket if necessary and initialize its type-dependent fields, and allocate and initialize its own private data structure. This function should only be called by type-specific bucket creation functions.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_shared_make(b := input_b; data := input_data; start := input_start; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1270) · [apr_buckets.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c55598af80105969).

- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1088)

  Split a bucket into two at the given point, and adjust the refcount to the underlying data. Most reference-counting bucket types will be able to use this function as their split function without any additional type-specific handling.

  **Результат:** APR_EINVAL if the point is not within the bucket;
  APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_shared_split(b := input_b; point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1298) · [apr_buckets.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e939898eca2903cd).

- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1337)

  Copy a simple bucket. Most non-reference-counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their copy function without any additional type-specific handling.

  **Результат:** APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_simple_copy(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1254) · [apr_buckets.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fa64cb98902e85f4).

- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1098)

  Split a simple bucket into two at the given point. Most non-reference counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their split function without any additional type-specific handling.

  **Результат:** APR_EINVAL if the point is not within the bucket;
  APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_simple_split(b := input_b; point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1240) · [apr_buckets.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1f341daac9b324bb).

- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1545)

  Create a bucket referring to a socket.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_socket_create(thissock := input_thissock; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1502) · [apr_buckets.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d1cf72281c1fbb59).

- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1312)

  Make the bucket passed in a bucket refer to a socket

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_socket_make(b := input_b; thissock := input_thissock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1510) · [apr_buckets.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1516)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d462d986c1b01e75).

- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1125)

  A place holder function that signifies that the split function was not implemented for this bucket

  **Результат:** APR_ENOTIMPL

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_split_notimpl(data := input_data; point := input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1142) · [apr_buckets.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_817c715a5d5d94b8).

- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L785)

  Create a bucket referring to data on the stack.

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_transient_create(buf := input_buf; nbyte := input_nbyte; list := input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1394) · [apr_buckets.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_335ccf2dc8107726).

- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1187)

  Make the bucket passed in a bucket refer to stack data

  **Результат:** The new bucket, or NULL if allocation failed

  **Форма вызова:**

  ```lm2
  seq\apr_util\bucket_transient_make(b := input_b; buf := input_buf; nbyte := input_nbyte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_buckets.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1405) · [apr_buckets.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1412)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_69ec586bff4816db).

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2319)

  **Форма вызова:**

  ```lm2
  seq\klib\kf_gammap(s := input_s; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_488079c8de741d53).

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
