# bundles_extra:cute_sync — справка по методам

Закреплённая версия исходников: `1.02`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_3b197b4c8378747a"></a>
## `cute_atomic_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `cute_atomic_int_t *` | Параметр исходного C-объявления. |
| `addend` | `int` | Параметр исходного C-объявления. |

```c
int cute_atomic_add ( cute_atomic_int_t * atomic , int addend )
```

Реализация атомики. Используйте реализацию SDL3, если она доступна, в противном случае compiler, подобные WIN32 и GCC, поддерживаются «из коробки».

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_add(atomic := input_atomic; addend := input_addend)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L395) · [cute_sync.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L190)


<a id="method-capi_9b0f17d04a998de7"></a>
## `cute_atomic_cas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `cute_atomic_int_t *` | Параметр исходного C-объявления. |
| `expected` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
int cute_atomic_cas ( cute_atomic_int_t * atomic , int expected , int value )
```

atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_cas(atomic := input_atomic; expected := input_expected; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L202) · [cute_sync.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L206)


<a id="method-capi_1485a27592554898"></a>
## `cute_atomic_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `cute_atomic_int_t *` | Параметр исходного C-объявления. |

```c
int cute_atomic_get ( cute_atomic_int_t * atomic )
```

atomic извлекает значение по адресу `atomic`.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_get(atomic := input_atomic)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L197) · [cute_sync.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L200)


<a id="method-capi_9a15bfa1eda3f4fa"></a>
## `cute_atomic_ptr_cas`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `void * *` | Параметр исходного C-объявления. |
| `expected` | `void *` | Параметр исходного C-объявления. |
| `value` | `void *` | Параметр исходного C-объявления. |

```c
int cute_atomic_ptr_cas ( void * * atomic , void * expected , void * value )
```

atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_ptr_cas(atomic := input_atomic; expected := input_expected; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L218) · [cute_sync.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L222)


<a id="method-capi_0e1dd35e3e87f689"></a>
## `cute_atomic_ptr_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `void * *` | Параметр исходного C-объявления. |

```c
void * cute_atomic_ptr_get ( void * * atomic )
```

atomic извлекает значение по адресу `atomic`.

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_ptr_get(atomic := input_atomic)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L213) · [cute_sync.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L216)


<a id="method-capi_0110f724f313e669"></a>
## `cute_atomic_ptr_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `void * *` | Параметр исходного C-объявления. |
| `value` | `void *` | Параметр исходного C-объявления. |

```c
void * cute_atomic_ptr_set ( void * * atomic , void * value )
```

atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

**Native result:** `void *`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_ptr_set(atomic := input_atomic; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L208) · [cute_sync.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L211)


<a id="method-capi_fb5c01c55b8ba325"></a>
## `cute_atomic_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `atomic` | `cute_atomic_int_t *` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
int cute_atomic_set ( cute_atomic_int_t * atomic , int value )
```

atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_atomic_set(atomic := input_atomic; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L192) · [cute_sync.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L195)


<a id="method-capi_093da2395376c214"></a>
## `cute_cacheline_size`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
int cute_cacheline_size ( )
```

Возвращает размер строки cache CPU L1 в byte.

**Native result:** `int`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L177) · [cute_sync.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L180)


<a id="method-capi_1e5cf3e629de3a08"></a>
## `cute_core_count`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
int cute_core_count ( )
```

Возвращает количество ядер CPU на машине. Может быть затронута моя машинно-зависимая технология, такая как гиперпоточность Intel.

**Native result:** `int`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L171) · [cute_sync.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L175)


<a id="method-capi_4db5a852c15c5a59"></a>
## `cute_cv_create`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
cute_cv_t cute_cv_create ( )
```

Создает условную переменную, используемую для перевода thread в режим сна или пробуждения.

**Native result:** `cute_cv_t`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L99) · [cute_sync.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L102)


<a id="method-capi_463fce82a5ff5123"></a>
## `cute_cv_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cv` | `cute_cv_t *` | Параметр исходного C-объявления. |

```c
void cute_cv_destroy ( cute_cv_t * cv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_cv_destroy(cv := input_cv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56735de19e06366b"></a>
## `cute_cv_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cv` | `cute_cv_t *` | Параметр исходного C-объявления. |
| `mutex` | `cute_mutex_t *` | Параметр исходного C-объявления. |

```c
int cute_cv_wait ( cute_cv_t * cv , cute_mutex_t * mutex )
```

Размещает thread для ожидания условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_cv_wait(cv := input_cv; mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L116) · [cute_sync.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L120)


<a id="method-capi_bb4c907529177bf3"></a>
## `cute_cv_wake_all`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cv` | `cute_cv_t *` | Параметр исходного C-объявления. |

```c
int cute_cv_wake_all ( cute_cv_t * cv )
```

Сигнализирует о пробуждении всем спящим thread, ожидающим условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_cv_wake_all(cv := input_cv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L104) · [cute_sync.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L108)


<a id="method-capi_8e73aebd5dcff0d1"></a>
## `cute_cv_wake_one`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cv` | `cute_cv_t *` | Параметр исходного C-объявления. |

```c
int cute_cv_wake_one ( cute_cv_t * cv )
```

Сигнализирует о пробуждении одному thread, ожидающему условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_cv_wake_one(cv := input_cv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L110) · [cute_sync.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L114)


<a id="method-capi_5f88c2dd009e6783"></a>
## `cute_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `cute_mutex_t *` | Параметр исходного C-объявления. |

```c
int cute_lock ( cute_mutex_t * mutex )
```

Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_lock(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L82) · [cute_sync.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L85)


<a id="method-capi_976e1f48c0ed3e12"></a>
## `cute_mutex_create`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
cute_mutex_t cute_mutex_create ( )
```

Создает разблокированный mutex.

**Native result:** `cute_mutex_t`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L77) · [cute_sync.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L80)


<a id="method-capi_8d9fbf7bab4062b0"></a>
## `cute_mutex_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `cute_mutex_t *` | Параметр исходного C-объявления. |

```c
void cute_mutex_destroy ( cute_mutex_t * mutex )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_mutex_destroy(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60b26145a6d4b5f6"></a>
## `cute_ram_size`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
int cute_ram_size ( )
```

Возвращает размер RAM машины в мегабайтах.

**Native result:** `int`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L182) · [cute_sync.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L185)


<a id="method-capi_2f396e4c4b5f2d11"></a>
## `cute_read_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rw` | `cute_rw_lock_t *` | Параметр исходного C-объявления. |

```c
void cute_read_lock ( cute_rw_lock_t * rw )
```

lock для чтения. Допускается одновременное использование нескольких читателей.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_read_lock(rw := input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L239) · [cute_sync.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L242)


<a id="method-capi_3e88166780ee8498"></a>
## `cute_read_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rw` | `cute_rw_lock_t *` | Параметр исходного C-объявления. |

```c
void cute_read_unlock ( cute_rw_lock_t * rw )
```

Отменяет одиночный вызов `cute_read_lock`.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_read_unlock(rw := input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L244) · [cute_sync.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L247)


<a id="method-capi_5c534ed27f6792c0"></a>
## `cute_rw_lock_create`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
cute_rw_lock_t cute_rw_lock_create ( )
```

Создает разблокированную lock чтения/записи взаимного исключения. Замок `rw` может безопасно храниться в stack.

**Native result:** `cute_rw_lock_t`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L233) · [cute_sync.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L237)


<a id="method-capi_47bd4ab7f5be3f30"></a>
## `cute_rw_lock_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rw` | `cute_rw_lock_t *` | Параметр исходного C-объявления. |

```c
void cute_rw_lock_destroy ( cute_rw_lock_t * rw )
```

Уничтожает внутренние semaphore и mutex.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_rw_lock_destroy(rw := input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L262) · [cute_sync.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L265)


<a id="method-capi_152910621df72896"></a>
## `cute_semaphore_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `initial_count` | `int` | Параметр исходного C-объявления. |

```c
cute_semaphore_t cute_semaphore_create ( int initial_count )
```

Создает semaphore с начальным внутренним значением `initial_count`. Возвращает NULL в случае сбоя.

**Native result:** `cute_semaphore_t`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_semaphore_create(initial_count := input_initial_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L123) · [cute_sync.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L127)


<a id="method-capi_68cf45f9d492a2f7"></a>
## `cute_semaphore_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `semaphore` | `cute_semaphore_t *` | Параметр исходного C-объявления. |

```c
void cute_semaphore_destroy ( cute_semaphore_t * semaphore )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_semaphore_destroy(semaphore := input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cbf2cb43b92c277"></a>
## `cute_semaphore_post`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `semaphore` | `cute_semaphore_t *` | Параметр исходного C-объявления. |

```c
int cute_semaphore_post ( cute_semaphore_t * semaphore )
```

Автоматически увеличивает значение semaphore, а затем пробуждает спящий thread. Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_semaphore_post(semaphore := input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L129) · [cute_sync.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L133)


<a id="method-capi_324231e1dc372afe"></a>
## `cute_semaphore_try`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `semaphore` | `cute_semaphore_t *` | Параметр исходного C-объявления. |

```c
int cute_semaphore_try ( cute_semaphore_t * semaphore )
```

Неблокирующая версия `cute_semaphore_wait`. Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_semaphore_try(semaphore := input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L135) · [cute_sync.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L139)


<a id="method-capi_03970cc22bab7d03"></a>
## `cute_semaphore_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `semaphore` | `cute_semaphore_t *` | Параметр исходного C-объявления. |

```c
int cute_semaphore_value ( cute_semaphore_t * semaphore )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_semaphore_value(semaphore := input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3cbf45c69d469f5"></a>
## `cute_semaphore_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `semaphore` | `cute_semaphore_t *` | Параметр исходного C-объявления. |

```c
int cute_semaphore_wait ( cute_semaphore_t * semaphore )
```

Приостанавливает выполнение вызывающего thread, если значение semaphore не является положительным. После этого значение будет уменьшаться атомарно. Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_semaphore_wait(semaphore := input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L141) · [cute_sync.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L146)


<a id="method-capi_b69fbdd447c214db"></a>
## `cute_thread_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func` | `cute_thread_fn` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |
| `udata` | `void *` | Параметр исходного C-объявления. |

```c
cute_thread_t * cute_thread_create ( cute_thread_fn func , const char * name , void * udata )
```

**Native result:** `cute_thread_t *`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_thread_create(func := input_func; name := input_name; udata := input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6b36eff8e33b8ad"></a>
## `cute_thread_detach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thread` | `cute_thread_t *` | Параметр исходного C-объявления. |

```c
void cute_thread_detach ( cute_thread_t * thread )
```

Оптимизация, означающая, что thread никогда не будет вызывать `cute_thread_wait`. Полезно для некоторых долгоживущих thread. Недопустимо вызывать `cute_thread_wait` в отдельном thread. Недопустимо вызывать `cute_thread_wait` в thread более одного раза. Более подробное описание смотрите по этой ссылке: https://wiki.libsdl.org/SDL3/SDL_DetachThread.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_thread_detach(thread := input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L152) · [cute_sync.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L159)


<a id="method-capi_600144cc7da8077f"></a>
## `cute_thread_get_id`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thread` | `cute_thread_t *` | Параметр исходного C-объявления. |

```c
cute_thread_id_t cute_thread_get_id ( cute_thread_t * thread )
```

**Native result:** `cute_thread_id_t`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_thread_get_id(thread := input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c76f3f12ee1686d"></a>
## `cute_thread_id`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
cute_thread_id_t cute_thread_id ( )
```

**Native result:** `cute_thread_id_t`.

**Форма вызова:** Объявление f() в C99 не задаёт требования к argument

Источник: [cute_sync.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_def9e8b0c15c1ce1"></a>
## `cute_thread_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thread` | `cute_thread_t *` | Параметр исходного C-объявления. |

```c
int cute_thread_wait ( cute_thread_t * thread )
```

Ожидает завершения thread (если он еще не завершился) и возвращает код возврата thread. Если thread не был отсоединен, эту function необходимо использовать, в противном случае утечкой считается оставление thread висеть (даже если он завершил выполнение и вернулся).

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_thread_wait(thread := input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L163) · [cute_sync.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L169)


<a id="method-capi_5309bdba957c9aad"></a>
## `cute_threadpool_add_task`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `cute_threadpool_t *` | Параметр исходного C-объявления. |
| `func` | `void ( * ) ( void * )` | Параметр исходного C-объявления. |
| `param` | `void *` | Параметр исходного C-объявления. |

```c
void cute_threadpool_add_task ( cute_threadpool_t * pool , void ( * func ) ( void * ) , void * param )
```

Атомарно добавляет одну задачу во внутренний stack задач (порядок FIFO). Задача представлена ​​в виде function pointer `func`, которая работает. `param` передается `func` при запуске задачи.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_threadpool_add_task(pool := input_pool; func := input_func; param := input_param)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L281) · [cute_sync.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L286)


<a id="method-capi_0f6eb245efb585b9"></a>
## `cute_threadpool_create`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `thread_count` | `int` | Параметр исходного C-объявления. |
| `mem_ctx` | `void *` | Параметр исходного C-объявления. |

```c
cute_threadpool_t * cute_threadpool_create ( int thread_count , void * mem_ctx )
```

Создает пул потоков, содержащий `thread_count`, полезный для реализации систем заданий/задач. `mem_ctx` может быть NULL и используется для целей пользовательского распределения.

Возвращает NULL в случае ошибки. Возвращает NULL, если `CUTE_SYNC_CACHELINE_SIZE` меньше фактического размера строки cache на данной машине. `CUTE_SYNC_CACHELINE_SIZE` по умолчанию равен 128 byte, и его можно переопределить, определив CUTE_SYNC_CACHELINE_SIZE перед включением cute_sync.h.

Делает скромную попытку выравнивания memory, чтобы избежать ложного разделения в качестве оптимизации.

**Native result:** `cute_threadpool_t *`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_threadpool_create(thread_count := input_thread_count; mem_ctx := input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L269) · [cute_sync.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L279)


<a id="method-capi_c826adbcc3ff62e6"></a>
## `cute_threadpool_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `cute_threadpool_t *` | Параметр исходного C-объявления. |

```c
void cute_threadpool_destroy ( cute_threadpool_t * pool )
```

Очищает все ресурсы, созданные из `cute_threadpool_create`.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_threadpool_destroy(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L299) · [cute_sync.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L302)


<a id="method-capi_7ca1d6785cfa4b14"></a>
## `cute_threadpool_kick`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `cute_threadpool_t *` | Параметр исходного C-объявления. |

```c
void cute_threadpool_kick ( cute_threadpool_t * pool )
```

Пробуждает внутренние thread для выполнения задач и немедленно возвращается.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_threadpool_kick(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L294) · [cute_sync.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L297)


<a id="method-capi_892a8321564b6f4c"></a>
## `cute_threadpool_kick_and_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pool` | `cute_threadpool_t *` | Параметр исходного C-объявления. |

```c
void cute_threadpool_kick_and_wait ( cute_threadpool_t * pool )
```

Пробуждает внутренние thread для выполнения задач и ожидает завершения всех задач перед возвратом. Вызывающий thread поможет выполнить доступные задачи во время ожидания.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_threadpool_kick_and_wait(pool := input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L288) · [cute_sync.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L292)


<a id="method-capi_54d4465b6ed2b8a7"></a>
## `cute_trylock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `cute_mutex_t *` | Параметр исходного C-объявления. |

```c
int cute_trylock ( cute_mutex_t * mutex )
```

Пытается заблокировать mutex без lock. Возвращает единицу, если была получена lock, в противном случае возвращает ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_trylock(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L92) · [cute_sync.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L96)


<a id="method-capi_8a6f831c599e07f8"></a>
## `cute_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `cute_mutex_t *` | Параметр исходного C-объявления. |

```c
int cute_unlock ( cute_mutex_t * mutex )
```

Возвращает 1 в случае успеха, в противном случае — ноль.

**Native result:** `int`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_unlock(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L87) · [cute_sync.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L90)


<a id="method-capi_daaa4b874469aac3"></a>
## `cute_write_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rw` | `cute_rw_lock_t *` | Параметр исходного C-объявления. |

```c
void cute_write_lock ( cute_rw_lock_t * rw )
```

Замки для записи. При lock записи может присутствовать только один писатель и ни один читатель.

Будет ждать, пока активные читатели позвонят по `cute_read_unlock` или активные писатели позвонят по `cute_write_unlock`.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_write_lock(rw := input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L249) · [cute_sync.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L255)


<a id="method-capi_99ea10d80d5e2f0a"></a>
## `cute_write_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rw` | `cute_rw_lock_t *` | Параметр исходного C-объявления. |

```c
void cute_write_unlock ( cute_rw_lock_t * rw )
```

Отменяет одиночный вызов `cute_write_lock`.

**Native result:** `void`.

**Форма вызова:**

```lm2
os\thread\cute_sync\cute_write_unlock(rw := input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cute_sync.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L257) · [cute_sync.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L260)
