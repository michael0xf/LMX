# platform_extra:apr — справка по методам

Закреплённая версия исходников: `1.7.6`. Лицензия: Apache-2.0; включённые уведомления разрешительных лицензий сохранены.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_82781adb4160f8d7"></a>
## `apr_allocator_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator, из которого будет выделена memory. |
| `size` | `apr_size_t` | Размер для выравнивания |

**Тип результата LMX:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_allocator_align ( apr_allocator_t * allocator , apr_size_t size )
```

Получите истинный размер, который будет выделен для данного размера (включая заголовок и alignment).

**Результат:** Выровненный размер (или ноль при переполнении apr_size_t)

**Форма вызова [`apr_allocator_align`](../os.lm2#L3494):**

```lm2
os\memory\apr\allocator_align(input_allocator input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L107) · [apr_allocator.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L114)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_318d11e9d0f69b86"></a>
## `apr_allocator_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator, из которого необходимо выделить |
| `size` | `apr_size_t` | Размер выделяемой памяти (исключая structure мемнода) |

**Тип результата LMX:** `@apr_memnode_t`.

```c
APR_DECLARE ( apr_memnode_t * ) apr_allocator_alloc ( apr_allocator_t * allocator , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Выделить блок памяти из allocator

**Нативный результат:** `apr_memnode_t *`.

**Форма вызова [`apr_allocator_alloc`](../os.lm2#L3506):**

```lm2
os\memory\apr\allocator_alloc(input_allocator input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L86) · [apr_allocator.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L92)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_875643dd310abb71"></a>
## `apr_allocator_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@@apr_allocator_t` | allocator, который мы только что создали. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_allocator_create ( apr_allocator_t * * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Создать новый allocator

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_allocator_create`](../os.lm2#L4213):**

```lm2
os\memory\apr\allocator_create(input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L69) · [apr_allocator.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L74)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f3aaa74a489016b3"></a>
## `apr_allocator_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator, который будет уничтожен |

```c
APR_DECLARE ( void ) apr_allocator_destroy ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Уничтожение allocator. Любые мемноды, не возвращенные allocator до уничтожения, будут _not_ как free()d.

**Нативный результат:** `void`.

**Форма вызова [`apr_allocator_destroy`](../os.lm2#L4065):**

```lm2
os\memory\apr\allocator_destroy(input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L77) · [apr_allocator.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L83)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_270d86c1591665e0"></a>
## `apr_allocator_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator, которому нужно вернуть память |
| `memnode` | `@apr_memnode_t` | Узел memory для возврата |

```c
APR_DECLARE ( void ) apr_allocator_free ( apr_allocator_t * allocator , apr_memnode_t * memnode ) __attribute__ ( ( nonnull ( 1 , 2 ) ) )
```

Освободите список блоков памяти, вернув их allocator. Список обычно завершается мемнодом со следующим field, установленным в NULL.

**Нативный результат:** `void`.

**Форма вызова [`apr_allocator_free`](../os.lm2#L3530):**

```lm2
os\memory\apr\allocator_free(input_allocator input_memnode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L96) · [apr_allocator.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L103)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_833d8e9dc148ec00"></a>
## `apr_allocator_max_free_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator для установки порога |
| `size` | `apr_size_t` | Порог.  0 == неограниченно. |

```c
APR_DECLARE ( void ) apr_allocator_max_free_set ( apr_allocator_t * allocator , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Установите текущий порог, при котором allocator должен начать возвращать блоки в систему.

**Нативный результат:** `void`.

**Форма вызова [`apr_allocator_max_free_set`](../os.lm2#L3517):**

```lm2
os\memory\apr\allocator_max_free_set(input_allocator input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L141) · [apr_allocator.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L147)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e44fc3456354c4f3"></a>
## `apr_allocator_mutex_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator |

**Тип результата LMX:** `@apr_thread_mutex_t`.

```c
APR_DECLARE ( apr_thread_mutex_t * ) apr_allocator_mutex_get ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получить mutex, установленный в данный момент для allocator.

**Нативный результат:** `apr_thread_mutex_t *`.

**Форма вызова [`apr_allocator_mutex_get`](../os.lm2#L4056):**

```lm2
os\memory\apr\allocator_mutex_get(input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L163) · [apr_allocator.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L167)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0b8c6b15c455b603"></a>
## `apr_allocator_mutex_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator, для которого устанавливается mutex |
| `mutex` | `@apr_thread_mutex_t` | mutex |

```c
APR_DECLARE ( void ) apr_allocator_mutex_set ( apr_allocator_t * allocator , apr_thread_mutex_t * mutex ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Установите mutex для использования allocator

**Нативный результат:** `void`.

**Форма вызова [`apr_allocator_mutex_set`](../os.lm2#L3555):**

```lm2
os\memory\apr\allocator_mutex_set(input_allocator input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L154) · [apr_allocator.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L159)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8a0710ee47396f9b"></a>
## `apr_allocator_owner_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | allocator, из которого нужно получить владельца |

**Тип результата LMX:** `@apr_pool_t`.

```c
APR_DECLARE ( apr_pool_t * ) apr_allocator_owner_get ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получить текущего владельца allocator

**Нативный результат:** `apr_pool_t *`.

**Форма вызова [`apr_allocator_owner_get`](../os.lm2#L4046):**

```lm2
os\memory\apr\allocator_owner_get(input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L134) · [apr_allocator.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L138)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_74411d37e3b45a0f"></a>
## `apr_allocator_owner_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator` | `@apr_allocator_t` | Аллокатор APR, управляющий повторно используемыми блоками памяти пула-владельца. † |
| `pool` | `@apr_pool_t` | Пул памяти APR, владеющий выделениями и зарегистрированными действиями очистки этой операции. † |

```c
APR_DECLARE ( void ) apr_allocator_owner_set ( apr_allocator_t * allocator , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

XXX: посмотрим, сможем ли мы придумать что-нибудь получше. В настоящее время вы можете сделать пул владельцем, но если пул не использует allocator, он никогда не будет уничтожен.

**Нативный результат:** `void`.

**Форма вызова [`apr_allocator_owner_set`](../os.lm2#L3543):**

```lm2
os\memory\apr\allocator_owner_set(input_allocator input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_allocator.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L125) · [apr_allocator.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L130)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fce9271aefbeb732"></a>
## `apr_app_initialize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `argc` | `@int` | pointer на argc, который можно исправить |
| `argv` | `const_char_ptr_const_ptr_ptr` | pointer на аргумент, который можно исправить |
| `env` | `const_char_ptr_const_ptr_ptr` | pointer на окружение, которое можно исправить, может быть NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_app_initialize ( int * argc , char const * const * * argv , char const * const * * env )
```

Настройте приложение с нормализованными argc, argv (и, возможно, env), чтобы справиться со странностями, специфичными для платформы, такими как службы Win32, кодовые страницы и сигналы. Это должна быть первая function, вызываемая для любой программы APR. См. apr_initialize(), если это потребитель библиотеки апреля. В противном случае этот вызов идентичен apr_initialize() и должен быть закрыт вызовом apr_terminate() в конце выполнения программы.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_app_initialize`](../os.lm2#L1051):**

```lm2
os\apr\app_initialize(input_argc input_argv input_env)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_general.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L186) · [apr_general.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L198)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12f730edb47f9831"></a>
## `apr_array_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделен новый array |
| `first` | `@const_apr_array_header_t` | array, который будет помещен первым в новом array. |
| `second` | `@const_apr_array_header_t` | array, который будет помещен вторым в новом array. |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_append ( apr_pool_t * p , const apr_array_header_t * first , const apr_array_header_t * second )
```

Добавьте один array в конец другого, создавая при этом новый array.

**Результат:** Новый array, содержащий данные из двух переданных array.

**Форма вызова [`apr_array_append`](../seq.lm2#L351):**

```lm2
seq\apr\array_append(input_p input_first input_second)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L199) · [apr_tables.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L206)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a806ec14dcd21d8c"></a>
## `apr_array_cat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@apr_array_header_t` | array назначения и тот, который будет первым в объединенном array. |
| `src` | `@const_apr_array_header_t` | Исходный array, добавляемый в целевой array. |

```c
APR_DECLARE ( void ) apr_array_cat ( apr_array_header_t * dst , const apr_array_header_t * src )
```

Объедините два array вместе.

**Нативный результат:** `void`.

**Форма вызова [`apr_array_cat`](../seq.lm2#L165):**

```lm2
seq\apr\array_cat(input_dst input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L168) · [apr_tables.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L174)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d8495f5f495dc06a"></a>
## `apr_array_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@apr_array_header_t` | array, из которого нужно удалить все элементы. |

```c
APR_DECLARE ( void ) apr_array_clear ( apr_array_header_t * arr )
```

Удалить все элементы из array. Поскольку базовое storage выделяется из пула, эта операция не освобождает memory, но доступна для повторного использования.

**Нативный результат:** `void`.

**Форма вызова [`apr_array_clear`](../seq.lm2#L631):**

```lm2
seq\apr\array_clear(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L160) · [apr_tables.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6ce4f2cbf944e471"></a>
## `apr_array_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделена копия array |
| `arr` | `@const_apr_array_header_t` | array для копирования |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_copy ( apr_pool_t * p , const apr_array_header_t * arr )
```

Скопируйте весь array. Альтернативный метод apr_array_copy_hdr() копирует только заголовок и организует копирование элементов, если (и только если) код впоследствии выполняет push или arraycat.

**Результат:** Точная копия переданного array

**Форма вызова [`apr_array_copy`](../seq.lm2#L308):**

```lm2
seq\apr\array_copy(input_p input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L177) · [apr_tables.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L186)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f93fd254360b10e0"></a>
## `apr_array_copy_hdr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделена копия array |
| `arr` | `@const_apr_array_header_t` | array для копирования |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_copy_hdr ( apr_pool_t * p , const apr_array_header_t * arr )
```

Скопируйте заголовки array и организуйте копирование элементов тогда и только тогда, когда код впоследствии выполняет push или arraycat. Альтернативный apr_array_copy() копирует *весь* array.

**Результат:** Точная копия переданного array

**Форма вызова [`apr_array_copy_hdr`](../seq.lm2#L317):**

```lm2
seq\apr\array_copy_hdr(input_p input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L188) · [apr_tables.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec8178bedba39003"></a>
## `apr_array_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделена memory |
| `nelts` | `int` | количество элементов в исходном array |
| `elt_size` | `int` | Размер каждого элемента array. |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_make ( apr_pool_t * p , int nelts , int elt_size )
```

Создайте array.

**Результат:** Новый array

**Форма вызова [`apr_array_make`](../seq.lm2#L276):**

```lm2
seq\apr\array_make(input_p input_nelts input_elt_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L114) · [apr_tables.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_08bc17debf0c4d3b"></a>
## `apr_array_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@apr_array_header_t` | array, из которого нужно удалить элемент. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_array_pop ( apr_array_header_t * arr )
```

Удалить элемент из array (в виде stack «первый вошел — последний вышел»). Если в array нет элементов, возвращается NULL.

**Результат:** Расположение элемента в array.

**Форма вызова [`apr_array_pop`](../seq.lm2#L613):**

```lm2
seq\apr\array_pop(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L152) · [apr_tables.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L158)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f5b61bc87ddf3f13"></a>
## `apr_array_pstrcat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделена string |
| `arr` | `@const_apr_array_header_t` | array, из которого будет сгенерирована string |
| `sep` | `const_char` | Разделитель, который нужно использовать |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_array_pstrcat ( apr_pool_t * p , const apr_array_header_t * arr , const char sep )
```

Создайте новую string из apr_pool_t, содержащую объединенную последовательность подстрок, на которые ссылаются как на элементы внутри array. string будет пустой, если все подстроки пусты или имеют значение NULL или если в array нет элементов. Если sep не NUL, он будет вставлен между элементами в качестве разделителя.

**Результат:** string, содержащая все данные array.

**Форма вызова [`apr_array_pstrcat`](../seq.lm2#L335):**

```lm2
seq\apr\array_pstrcat(input_p input_arr input_sep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L210) · [apr_tables.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a65f7b06606b0c65"></a>
## `apr_array_push`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@apr_array_header_t` | array, в который нужно добавить элемент. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_array_push ( apr_array_header_t * arr )
```

Добавьте новый элемент в array (в виде stack «первым пришел — последним вышел»). Если в array нет свободных мест, то эта function выделит новое место для нового элемента.

**Результат:** Местоположение нового элемента array.

**Форма вызова [`apr_array_push`](../seq.lm2#L621):**

```lm2
seq\apr\array_push(input_arr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L124) · [apr_tables.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L131)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1816d53010ddb39e"></a>
## `apr_atoi64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | string для анализа |

**Тип результата LMX:** `apr_int64_t`.

```c
APR_DECLARE ( apr_int64_t ) apr_atoi64 ( const char * buf )
```

проанализировать числовую string по основанию 10 в числовое значение 64-bit. Эквивалент apr_strtoi64(buf, (char**)NULL, 10).

**Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

**Форма вызова [`apr_atoi64`](../text.lm2#L180):**

```lm2
text\apr\atoi64(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L355) · [apr_strings.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_77f1eca4c5ef643e"></a>
## `apr_atomic_add32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на object |
| `val` | `apr_uint32_t` | сумма для добавления |

**Тип результата LMX:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_add32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

атомарно добавить 'val' к apr_uint32_t

**Результат:** старое значение, указанное в памяти

**Форма вызова [`apr_atomic_add32`](../os.lm2#L9532):**

```lm2
os\thread\apr\atomic_add32(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L68) · [apr_atomic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L74)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3b69c55fe7ebdd1a"></a>
## `apr_atomic_add64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на object |
| `val` | `apr_uint64_t` | сумма для добавления |

**Тип результата LMX:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_add64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

атомарно добавить 'val' к apr_uint64_t

**Результат:** старое значение, указанное в памяти

**Форма вызова [`apr_atomic_add64`](../os.lm2#L9588):**

```lm2
os\thread\apr\atomic_add64(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L135) · [apr_atomic.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L141)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12665e4fc12cd068"></a>
## `apr_atomic_cas32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на значение |
| `with` | `apr_uint32_t` | на что его поменять |
| `cmp` | `apr_uint32_t` | значение, с которым его сравнивать |

**Тип результата LMX:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_cas32 ( volatile apr_uint32_t * mem , apr_uint32_t with , apr_uint32_t cmp )
```

сравните значение apr_uint32_t со значением 'cmp'. Если они одинаковые, замените значение на 'with'.

**Результат:** старое значение *mem

**Форма вызова [`apr_atomic_cas32`](../os.lm2#L9574):**

```lm2
os\thread\apr\atomic_cas32(input_mem input_with input_cmp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L97) · [apr_atomic.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L105)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c1c7ee2bd6f657a8"></a>
## `apr_atomic_cas64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на значение |
| `with` | `apr_uint64_t` | на что его поменять |
| `cmp` | `apr_uint64_t` | значение, с которым его сравнивать |

**Тип результата LMX:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_cas64 ( volatile apr_uint64_t * mem , apr_uint64_t with , apr_uint64_t cmp )
```

сравните значение apr_uint64_t со значением 'cmp'. Если они одинаковые, замените значение на 'with'.

**Результат:** старое значение *mem

**Форма вызова [`apr_atomic_cas64`](../os.lm2#L9630):**

```lm2
os\thread\apr\atomic_cas64(input_mem input_with input_cmp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L164) · [apr_atomic.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L172)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87f87f4135af563a"></a>
## `apr_atomic_casptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `volatile_void_ptr_ptr` | pointer на pointer |
| `with` | `@` | на что его поменять |
| `cmp` | `const_void_ptr` | значение, с которым его сравнивать |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_atomic_casptr ( volatile void * * mem , void * with , const void * cmp )
```

сравните значение pointer с cmp. Если они одинаковые, замените значение на 'with'.

**Результат:** старое значение pointer

**Форма вызова [`apr_atomic_casptr`](../os.lm2#L9660):**

```lm2
os\thread\apr\atomic_casptr(input_mem input_with input_cmp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L183) · [apr_atomic.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L191)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_20ae26dad1f950e0"></a>
## `apr_atomic_dec32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на atomic значение |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_atomic_dec32 ( volatile apr_uint32_t * mem )
```

атомарно уменьшить apr_uint32_t на 1

**Результат:** ноль, если значение становится нулевым при уменьшении, в противном случае ненулевое значение

**Форма вызова [`apr_atomic_dec32`](../os.lm2#L10020):**

```lm2
os\thread\apr\atomic_dec32(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L90) · [apr_atomic.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L95)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb0cbd1745c47af9"></a>
## `apr_atomic_dec64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на atomic значение |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_atomic_dec64 ( volatile apr_uint64_t * mem )
```

атомарно уменьшить apr_uint64_t на 1

**Результат:** ноль, если значение становится нулевым при уменьшении, в противном случае ненулевое значение

**Форма вызова [`apr_atomic_dec64`](../os.lm2#L10049):**

```lm2
os\thread\apr\atomic_dec64(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L157) · [apr_atomic.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L162)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87c940f161b9501b"></a>
## `apr_atomic_inc32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на object |

**Тип результата LMX:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_inc32 ( volatile apr_uint32_t * mem )
```

атомарно увеличить apr_uint32_t на 1

**Результат:** старое значение, указанное в памяти

**Форма вызова [`apr_atomic_inc32`](../os.lm2#L10003):**

```lm2
os\thread\apr\atomic_inc32(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L83) · [apr_atomic.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L88)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62b5b2b442cea557"></a>
## `apr_atomic_inc64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на object |

**Тип результата LMX:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_inc64 ( volatile apr_uint64_t * mem )
```

атомарно увеличить apr_uint64_t на 1

**Результат:** старое значение, указанное в памяти

**Форма вызова [`apr_atomic_inc64`](../os.lm2#L10032):**

```lm2
os\thread\apr\atomic_inc64(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L150) · [apr_atomic.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L155)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2404a740fc7b054d"></a>
## `apr_atomic_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | бассейн |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_atomic_init ( apr_pool_t * p )
```

эта function требуется на некоторых платформах для инициализации внутренних structure atomic операции. Программам не нужно вызывать ее напрямую. APR автоматически вызовет это из apr_initialize().

**Результат:** APR_SUCCESS при успешном завершении

**Форма вызова [`apr_atomic_init`](../os.lm2#L9779):**

```lm2
os\thread\apr\atomic_init(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L38) · [apr_atomic.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L47)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_373b08403921b3b5"></a>
## `apr_atomic_read32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer |

**Тип результата LMX:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_read32 ( volatile apr_uint32_t * mem )
```

атомарно прочитать apr_uint32_t из memory

**Нативный результат:** `apr_uint32_t`.

**Форма вызова [`apr_atomic_read32`](../os.lm2#L10009):**

```lm2
os\thread\apr\atomic_read32(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L55) · [apr_atomic.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L59)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_862ad80b30756355"></a>
## `apr_atomic_read64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer |

**Тип результата LMX:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_read64 ( volatile apr_uint64_t * mem )
```

атомарно прочитать apr_uint64_t из memory

**Нативный результат:** `apr_uint64_t`.

**Форма вызова [`apr_atomic_read64`](../os.lm2#L10038):**

```lm2
os\thread\apr\atomic_read64(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L122) · [apr_atomic.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L126)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_39316844b3acdee7"></a>
## `apr_atomic_set32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на object |
| `val` | `apr_uint32_t` | значение, которое примет object |

```c
APR_DECLARE ( void ) apr_atomic_set32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

атомарно установить apr_uint32_t в memory

**Нативный результат:** `void`.

**Форма вызова [`apr_atomic_set32`](../os.lm2#L9551):**

```lm2
os\thread\apr\atomic_set32(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L61) · [apr_atomic.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L66)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0d093b8e71723400"></a>
## `apr_atomic_set64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на object |
| `val` | `apr_uint64_t` | значение, которое примет object |

```c
APR_DECLARE ( void ) apr_atomic_set64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

атомарно установить apr_uint64_t в memory

**Нативный результат:** `void`.

**Форма вызова [`apr_atomic_set64`](../os.lm2#L9607):**

```lm2
os\thread\apr\atomic_set64(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L128) · [apr_atomic.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L133)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_00b136861fbc657a"></a>
## `apr_atomic_sub32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на object |
| `val` | `apr_uint32_t` | сумма, которую нужно вычесть |

```c
APR_DECLARE ( void ) apr_atomic_sub32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

атомарно вычесть 'val' из apr_uint32_t

**Нативный результат:** `void`.

**Форма вызова [`apr_atomic_sub32`](../os.lm2#L9558):**

```lm2
os\thread\apr\atomic_sub32(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L76) · [apr_atomic.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L81)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_953ee642f88ce588"></a>
## `apr_atomic_sub64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на object |
| `val` | `apr_uint64_t` | сумма, которую нужно вычесть |

```c
APR_DECLARE ( void ) apr_atomic_sub64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

атомарно вычесть 'val' из apr_uint64_t

**Нативный результат:** `void`.

**Форма вызова [`apr_atomic_sub64`](../os.lm2#L9614):**

```lm2
os\thread\apr\atomic_sub64(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L143) · [apr_atomic.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L148)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4b2ccf03812ad8db"></a>
## `apr_atomic_xchg32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer на значение |
| `val` | `apr_uint32_t` | на что его поменять |

**Тип результата LMX:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_xchg32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

обменять значение apr_uint32_t на 'val'.

**Результат:** старое значение *mem

**Форма вызова [`apr_atomic_xchg32`](../os.lm2#L9540):**

```lm2
os\thread\apr\atomic_xchg32(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L108) · [apr_atomic.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L114)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f12c4351973db402"></a>
## `apr_atomic_xchg64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer на значение |
| `val` | `apr_uint64_t` | на что его поменять |

**Тип результата LMX:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_xchg64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

обменять значение apr_uint64_t на 'val'.

**Результат:** старое значение *mem

**Форма вызова [`apr_atomic_xchg64`](../os.lm2#L9596):**

```lm2
os\thread\apr\atomic_xchg64(input_mem input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L175) · [apr_atomic.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L181)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0cbd9ff42723f5c9"></a>
## `apr_atomic_xchgptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `volatile_void_ptr_ptr` | pointer на pointer |
| `with` | `@` | на что его поменять |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_atomic_xchgptr ( volatile void * * mem , void * with )
```

обменяться парой значений pointer

**Результат:** старое значение pointer

**Форма вызова [`apr_atomic_xchgptr`](../os.lm2#L9644):**

```lm2
os\thread\apr\atomic_xchgptr(input_mem input_with)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_atomic.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L193) · [apr_atomic.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L199)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ac42ff0a28855383"></a>
## `apr_collapse_spaces`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения.  Можно изменить string на месте.  А именно dest == src |
| `src` | `const_char_ptr` | string, из которой удаляются пробелы. |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_collapse_spaces ( char * dest , const char * src )
```

Удалить все пробелы из string

**Результат:** pointer на нулевой ограничитель целевой string.

**Форма вызова [`apr_collapse_spaces`](../text.lm2#L962):**

```lm2
text\apr\collapse_spaces(input_dest input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L210) · [apr_strings.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_19c1783d5f276695"></a>
## `apr_cpystrn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@char` | string назначения |
| `src` | `const_char_ptr` | Исходная string |
| `dst_size` | `apr_size_t` | Доступное пространство в dst; dst всегда получает завершение NUL, поэтому, если src длиннее dst_size, фактическое количество скопированных символов равно dst_size - 1.. |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_cpystrn ( char * dst , const char * src , apr_size_t dst_size )
```

Скопируйте до dst_size символов из src в dst; не копирует терминатор NUL в src, но всегда завершает dst с помощью NUL, несмотря ни на что.

Обратите внимание на различия между этой function и strncpy():
1) strncpy() не всегда завершает работу NUL; apr_cpystrn() делает.
2) strncpy() дополняет string назначения NUL, что часто не требуется; apr_cpystrn() — нет.
3) strncpy() возвращает pointer на начало string dst; apr_cpystrn() возвращает pointer на терминатор NUL dst, чтобы разрешить проверку на усечение.

**Результат:** pointer на признак конца NUL string назначения, dst

**Форма вызова [`apr_cpystrn`](../text.lm2#L980):**

```lm2
text\apr\cpystrn(input_dst input_src input_dst_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L185) · [apr_strings.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2138d1aa91721d2c"></a>
## `apr_crypto_sha256_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |

**Тип результата LMX:** `@apr_crypto_hash_t`.

```c
APR_DECLARE ( apr_crypto_hash_t * ) apr_crypto_sha256_new ( apr_pool_t * p )
```

Выделите и инициализируйте context SHA-256 .

**Нативный результат:** `apr_crypto_hash_t *`.

**Форма вызова [`apr_crypto_sha256_new`](../random.lm2#L137):**

```lm2
random\apr\crypto_sha256_new(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L56) · [apr_random.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L60)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_34cd3dcb19149a75"></a>
## `apr_cstr_atoi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@int` | Принимает целое, разобранное из входной строки после проверки диапазона. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoi ( int * n , const char * str )
```

Разберите string C `str` в битовое число 32 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

В остальном поведение такое же, как описано для apr_cstr_strtoi64().

**Нативный результат:** `apr_status_t`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_atoi`](../text.lm2#L1199):**

```lm2
text\apr\cstr_atoi(input_n input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L214) · [apr_cstr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cfe5c5a79504024b"></a>
## `apr_cstr_atoi64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@apr_int64_t` | Принимает целое, разобранное из входной строки после проверки диапазона. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoi64 ( apr_int64_t * n , const char * str )
```

Разберите string C `str` в битовое число 64 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

В остальном поведение такое же, как описано для apr_cstr_strtoi64().

**Нативный результат:** `apr_status_t`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_atoi64`](../text.lm2#L542):**

```lm2
text\apr\cstr_atoi64(input_n input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L203) · [apr_cstr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_11cb29a87809e0b1"></a>
## `apr_cstr_atoui`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@uint` | Принимает целое, разобранное из входной строки после проверки диапазона. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoui ( unsigned int * n , const char * str )
```

Разберите string C `str` на unsigned битовое число 32 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

В остальном поведение такое же, как описано для apr_cstr_strtoui64(), включая верхний предел APR_INT64_MAX.

**Нативный результат:** `apr_status_t`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_atoui`](../text.lm2#L1231):**

```lm2
text\apr\cstr_atoui(input_n input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L264) · [apr_cstr.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ccf274db4b6e1781"></a>
## `apr_cstr_atoui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@apr_uint64_t` | Принимает целое, разобранное из входной строки после проверки диапазона. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoui64 ( apr_uint64_t * n , const char * str )
```

Разберите string C `str` на unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

В остальном поведение такое же, как описано для apr_cstr_strtoui64(), включая верхний предел APR_INT64_MAX.

**Нативный результат:** `apr_status_t`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_atoui64`](../text.lm2#L910):**

```lm2
text\apr\cstr_atoui64(input_n input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L252) · [apr_cstr.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_44941b95dfee448e"></a>
## `apr_cstr_casecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |
| `str2` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_casecmp ( const char * str1 , const char * str2 )
```

Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

Возвращает integer больше, равно или меньше 0 в зависимости от того, считается ли `str1` большим, равным или меньшим, чем `str2.`.

**Нативный результат:** `int`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_casecmp`](../text.lm2#L227):**

```lm2
text\apr\cstr_casecmp(input_str1 input_str2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L149) · [apr_cstr.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_25c75f872f774a49"></a>
## `apr_cstr_casecmpn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |
| `str2` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |
| `n` | `apr_size_t` | Максимальное число сравниваемых байтов строк. † |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_casecmpn ( const char * str1 , const char * str2 , apr_size_t n )
```

Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

Возвращает integer больше, равно или меньше 0 в зависимости от того, считается ли `str1` большим, равным или меньшим, чем `str2.`.

**Нативный результат:** `int`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_casecmpn`](../text.lm2#L300):**

```lm2
text\apr\cstr_casecmpn(input_str1 input_str2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L163) · [apr_cstr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ce193ffa5ddc0802"></a>
## `apr_cstr_count_newlines`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `msg` | `const_char_ptr` | Текст, в котором подсчитываются последовательности перевода строки. † |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_count_newlines ( const char * msg )
```

Возвращает количество разрывов строк в `msg`, допуская любой вид завершения новой строки (CR, LF, CRLF,  или LFCR), даже несовместимый.

**Нативный результат:** `int`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_count_newlines`](../text.lm2#L191):**

```lm2
text\apr\cstr_count_newlines(input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L127) · [apr_cstr.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62136220c38a4d21"></a>
## `apr_cstr_match_glob_list`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `list` | `@const_apr_array_header_t` | Массив строк-кандидатов либо шаблонов glob, с которыми проверяется входное значение. † |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_match_glob_list ( const char * str , const apr_array_header_t * list )
```

Возвращает `TRUE`, если `str` соответствует любому из элементов `list`, списка из нуля или более шаблонов glob.

**Нативный результат:** `int`.

с: Новое в 1.6

**Форма вызова [`apr_cstr_match_glob_list`](../text.lm2#L365):**

```lm2
text\apr\cstr_match_glob_list(input_str input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L99) · [apr_cstr.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a7de0f68b5cca661"></a>
## `apr_cstr_match_list`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `list` | `@const_apr_array_header_t` | Массив строк-кандидатов либо шаблонов glob, с которыми проверяется входное значение. † |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_match_list ( const char * str , const apr_array_header_t * list )
```

Возвращает `TRUE` тогда и только тогда, когда `str` точно соответствует любому из элементов `list.`.

**Нативный результат:** `int`.

с: Новое в 1.6

**Форма вызова [`apr_cstr_match_list`](../text.lm2#L372):**

```lm2
text\apr\cstr_match_list(input_str input_list)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L107) · [apr_cstr.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_75435625dd422052"></a>
## `apr_cstr_skip_prefix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `prefix` | `const_char_ptr` | Строковый префикс для проверки и пропуска в начале входа. † |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_cstr_skip_prefix ( const char * str , const char * prefix )
```

Пропустите общий префикс `prefix` из string C `str` и верните pointer на следующий символ после префикса. Верните `NULL`, если `str` не начинается с `prefix.`.

**Нативный результат:** `const char *`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_skip_prefix`](../text.lm2#L240):**

```lm2
text\apr\cstr_skip_prefix(input_str input_prefix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L276) · [apr_cstr.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_da04f6f860128155"></a>
## `apr_cstr_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_char_ptr` | Входной текст для разбиения на строковые поля. † |
| `sep_chars` | `const_char_ptr` | Набор символов-разделителей, разграничивающих поля. † |
| `chop_whitespace` | `int` | Признак удаления начальных и конечных пробельных символов каждого поля. † |
| `pool` | `@apr_pool_t` | Пул памяти APR, владеющий выделениями и зарегистрированными действиями очистки этой операции. † |

**Тип результата LMX:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_cstr_split ( const char * input , const char * sep_chars , int chop_whitespace , apr_pool_t * pool )
```

Разделите `input` на подстроки, интерпретируя любой char из `sep` как разделитель token.

Возвращает array копий этих подстрок (простая константа char*), выделяя как array, так и копии в `pool.`.

Ни один из элементов, добавленных в array, не содержит символов `sep_chars`, и ни один из новых элементов не является пустым (таким образом, возможно, что возвращаемый array будет иметь нулевую длину).

Если `chop_whitespace` равен TRUE, удалите начальные и конечные пробелы из возвращаемых string.

**Нативный результат:** `apr_array_header_t *`.

с: Новое в 1.6

**Форма вызова [`apr_cstr_split`](../text.lm2#L335):**

```lm2
text\apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L65) · [apr_cstr.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fb196e7cfc44af2c"></a>
## `apr_cstr_split_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `array` | `@apr_array_header_t` | Существующий массив строк APR, к которому добавляются полученные поля. † |
| `input` | `const_char_ptr` | Входной текст для разбиения на строковые поля. † |
| `sep_chars` | `const_char_ptr` | Набор символов-разделителей, разграничивающих поля. † |
| `chop_whitespace` | `int` | Признак удаления начальных и конечных пробельных символов каждого поля. † |
| `pool` | `@apr_pool_t` | Пул памяти APR, владеющий выделениями и зарегистрированными действиями очистки этой операции. † |

```c
APR_DECLARE ( void ) apr_cstr_split_append ( apr_array_header_t * array , const char * input , const char * sep_chars , int chop_whitespace , apr_pool_t * pool )
```

Аналогично apr_cstr_split(), но добавляется к существующему `array` вместо создания нового. Выделите скопированные подстроки в `pool` (т. е. вызывающая сторона решает, передавать ли `array`->pool как `pool` или нет).

**Нативный результат:** `void`.

с: Новое в 1.6

**Форма вызова [`apr_cstr_split_append`](../text.lm2#L480):**

```lm2
text\apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L86) · [apr_cstr.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67a569395887c8c2"></a>
## `apr_cstr_strtoi64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@apr_int64_t` | Принимает целое, разобранное из входной строки после проверки диапазона. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `minval` | `apr_int64_t` | Минимальное допустимое значение разобранного целого. † |
| `maxval` | `apr_int64_t` | Максимальное допустимое значение разобранного целого. † |
| `base` | `int` | Основание системы счисления для интерпретации входного текста целого. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_strtoi64 ( apr_int64_t * n , const char * str , apr_int64_t minval , apr_int64_t maxval , int base )
```

Разберите string C `str` в битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

Ведущие пробелы в `str` пропускаются в зависимости от локали.
После этого string может содержать необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе.
Если после числовых цифр есть еще символы, возвращается ошибка.

Если `base` равен нулю, то ведущий префикс «0x» или «0X» означает шестнадцатеричное число, в противном случае ведущий префикс '0' означает восьмеричное (реализовано, хотя и не документировано, в apr_strtoi64() в APR 0.9.0  через 1.5.0), , иначе используется десятичная система счисления.

**Нативный результат:** `apr_status_t`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_strtoi64`](../text.lm2#L563):**

```lm2
text\apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L179) · [apr_cstr.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_edd19154dbe31d33"></a>
## `apr_cstr_strtoui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `@apr_uint64_t` | Принимает целое, разобранное из входной строки после проверки диапазона. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `minval` | `apr_uint64_t` | Минимальное допустимое значение разобранного целого. † |
| `maxval` | `apr_uint64_t` | Максимальное допустимое значение разобранного целого. † |
| `base` | `int` | Основание системы счисления для интерпретации входного текста целого. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_strtoui64 ( apr_uint64_t * n , const char * str , apr_uint64_t minval , apr_uint64_t maxval , int base )
```

Разберите string C `str` в unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

Ведущие пробелы в `str` пропускаются в зависимости от локали.
После этого string может содержать необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе.
Если после числовых цифр есть еще символы, возвращается ошибка.

Если `base` равен нулю, то ведущий префикс «0x» или «0X» означает шестнадцатеричное число, в противном случае ведущий '0' означает восьмеричное число (как это реализовано, хотя и не документировано, в apr_strtoi64(), в противном случае используйте десятичную систему счисления.

**Нативный результат:** `apr_status_t`.

предупреждение: реализация возвращает APR_ERANGE, если проанализированное число больше APR_INT64_MAX, даже если оно не больше `maxval.`.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_strtoui64`](../text.lm2#L931):**

```lm2
text\apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L225) · [apr_cstr.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a61220feb4e1dbd6"></a>
## `apr_cstr_tokenize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sep` | `const_char_ptr` | Набор символов-разделителей для поиска последовательных токенов. † |
| `str` | `@@char` | Адрес изменяемого указателя текста, продвигаемого при выделении токенов на месте. † |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_cstr_tokenize ( const char * sep , char * * str )
```

Получите следующий token из `*str`, интерпретируя любой char из `sep` как разделитель token. Разделители в начале `str` будут пропущены. Возвращает pointer на начало первого token в `*str` или NULL, если token не осталось. Изменяет `str` таким образом, что следующий вызов вернет следующий token.

**Нативный результат:** `char *`.

примечание: содержимое `*str` может быть изменено с помощью этой function.

с: Новое в 1.6.

**Форма вызова [`apr_cstr_tokenize`](../text.lm2#L406):**

```lm2
text\apr\cstr_tokenize(input_sep input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cstr.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L114) · [apr_cstr.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb65e57320ae16da"></a>
## `apr_ctime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date_str` | `@char` | string для записи. |
| `t` | `apr_time_t` | время конвертировать |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_ctime ( char * date_str , apr_time_t t )
```

apr_ctime эффективно форматирует даты в format ctime(). Это format фиксированной длины, для которого требуется APR_CTIME_LEN byte памяти, включая завершающий терминатор NUL. В отличие от ANSI/ISO C ctime(), apr_ctime() не включает \\n в конце string.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_ctime`](../os.lm2#L13892):**

```lm2
os\time\apr\ctime(input_date_str input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L199) · [apr_time.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3165a34b7313dd81"></a>
## `apr_decode_base16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для декодирования. |
| `src` | `const_char_ptr` | string base16 может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина string в кодировке base16 или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разрешите разделение token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, сюда записывается длина buffer, необходимого для декодирования (включая завершающий NUL), когда `dest` равен NULL, либо фактическая длина результата декодирования (без завершающего NUL), когда `dest` не равен NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base16 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразование base16 (шестнадцатеричного) в текстовые данные.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

**Форма вызова [`apr_decode_base16`](../document.lm2#L297):**

```lm2
document\binary\apr\decode_base16(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L561) · [apr_encode.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L582)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4c9205777c369a1b"></a>
## `apr_decode_base16_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для декодирования. |
| `src` | `const_char_ptr` | string base16 может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина string в кодировке base16 или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разрешите разделение token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, сюда записывается длина buffer, необходимого для декодирования (включая завершающий NUL), когда `dest` равен NULL, либо фактическая длина результата декодирования (без завершающего NUL), когда `dest` не равен NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base16_binary ( unsigned char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразуйте base16 (шестнадцатеричный) в двоичные данные.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base16 или APR_BADCH, если присутствует символ, отличный от base16, и APR_ENCODE_RELAXED не указан.

**Форма вызова [`apr_decode_base16_binary`](../document.lm2#L474):**

```lm2
document\binary\apr\decode_base16_binary(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L585) · [apr_encode.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L606)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b5c1ce9bec8bffb5"></a>
## `apr_decode_base32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для декодирования. |
| `src` | `const_char_ptr` | string base32 может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина string base32 или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 32 Encoding. Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, сюда записывается длина buffer, необходимого для декодирования (включая завершающий NUL), когда `dest` равен NULL, либо фактическая длина результата декодирования (без завершающего NUL), когда `dest` не равен NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base32 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразование base32 или base32hex с заполнением или без него в текстовые данные.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

**Форма вызова [`apr_decode_base32`](../document.lm2#L316):**

```lm2
document\binary\apr\decode_base32(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L397) · [apr_encode.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_caef99ffcca2ed3c"></a>
## `apr_decode_base32_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для декодирования. |
| `src` | `const_char_ptr` | string base32 может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина string base32 или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 32 Encoding. Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, сюда записывается длина buffer, необходимого для декодирования (включая завершающий NUL), когда `dest` равен NULL, либо фактическая длина результата декодирования (без завершающего NUL), когда `dest` не равен NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base32_binary ( unsigned char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base32 или APR_BADCH, если присутствует символ, отличный от base32, и APR_ENCODE_RELAXED не указан.

**Форма вызова [`apr_decode_base32_binary`](../document.lm2#L494):**

```lm2
document\binary\apr\decode_base32_binary(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L421) · [apr_encode.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L442)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_688b34c38afc3349"></a>
## `apr_decode_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для декодирования. |
| `src` | `const_char_ptr` | string base64 может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина string base64 или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, попытайтесь декодировать полную string base64 и верните NULL, если обнаружен какой-либо неверный символ. Если APR_ENCODE_RELAXED, декодируйте до первого символа, отличного от base64/base64url. |
| `len` | `@apr_size_t` | Если не NULL, сюда записывается длина buffer, необходимого для декодирования (включая завершающий NUL), когда `dest` равен NULL, либо фактическая длина результата декодирования (без завершающего NUL), когда `dest` не равен NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base64 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразуйте base64 или base64url с заполнением или без него в текстовые данные.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

**Форма вызова [`apr_decode_base64`](../document.lm2#L335):**

```lm2
document\binary\apr\decode_base64(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L228) · [apr_encode.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L250)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_83e08e9cb4cb5d5d"></a>
## `apr_decode_base64_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@uchar` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для декодирования. |
| `src` | `const_char_ptr` | string base64 может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина string base64 или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, попытайтесь декодировать полную string base64 и верните NULL, если обнаружен какой-либо неверный символ. Если APR_ENCODE_RELAXED, декодируйте до первого символа, отличного от base64/base64url. |
| `len` | `@apr_size_t` | Если не NULL, сюда записывается длина buffer, необходимого для декодирования (включая завершающий NUL), когда `dest` равен NULL, либо фактическая длина результата декодирования (без завершающего NUL), когда `dest` не равен NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base64_binary ( unsigned char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразуйте base64 или base64url с заполнением или без него в двоичные данные.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` равен NULL, или APR_ENOSPC, если `dest` равен NULL и исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для декодирования, или APR_EINCOMPLETE, если исходная длина (на основе `slen` или APR_ENCODE_STRING) недействительна. для кодировки base64 или APR_BADCH, если присутствует символ, отличный от base64, и APR_ENCODE_RELAXED не указан.

**Форма вызова [`apr_decode_base64_binary`](../document.lm2#L514):**

```lm2
document\binary\apr\decode_base64_binary(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L253) · [apr_encode.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L275)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_520432253d0f410c"></a>
## `apr_dir_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thedir` | `@apr_dir_t` | descriptor каталога, который нужно закрыть. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_close ( apr_dir_t * thedir )
```

закрыть указанный каталог.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dir_close`](../fs.lm2#L1042):**

```lm2
fs\apr\dir_close(input_thedir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L248) · [apr_file_info.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d0740ae945ca9a98"></a>
## `apr_dir_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | путь к создаваемому каталогу. (используйте / на всех системах) |
| `perm` | `apr_fileperms_t` | Разрешения для нового каталога. |
| `pool` | `@apr_pool_t` | бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_make ( const char * path , apr_fileperms_t perm , apr_pool_t * pool )
```

Создайте новый каталог в файловой системе.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dir_make`](../fs.lm2#L262):**

```lm2
fs\apr\dir_make(input_path input_perm input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L895) · [apr_file_io.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L901)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9f33f97e584c1b1a"></a>
## `apr_dir_make_recursive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | путь к создаваемому каталогу. (используйте / на всех системах) |
| `perm` | `apr_fileperms_t` | Разрешения для нового каталога. |
| `pool` | `@apr_pool_t` | бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_make_recursive ( const char * path , apr_fileperms_t perm , apr_pool_t * pool )
```

Создает новый каталог в файловой системе, но ведет себя как «mkdir -p». Создает промежуточные каталоги по мере необходимости. Об ошибке не будет сообщено, если PATH уже существует.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dir_make_recursive`](../fs.lm2#L271):**

```lm2
fs\apr\dir_make_recursive(input_path input_perm input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L904) · [apr_file_io.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L911)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_58d3f8992031c0ae"></a>
## `apr_dir_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_dir` | `@@apr_dir_t` | descriptor открытого каталога. |
| `dirname` | `const_char_ptr` | Полный путь к каталогу (используйте / во всех системах) |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_open ( apr_dir_t * * new_dir , const char * dirname , apr_pool_t * pool )
```

Откройте указанный каталог.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dir_open`](../fs.lm2#L790):**

```lm2
fs\apr\dir_open(input_new_dir input_dirname input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L238) · [apr_file_info.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L244)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4ed769e871310094"></a>
## `apr_dir_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `finfo` | `@apr_finfo_t` | информационная structure файла, заполненная apr_dir_read |
| `wanted` | `apr_int32_t` | Желаемые field apr_finfo_t в качестве битового flag значений APR_FINFO_. |
| `thedir` | `@apr_dir_t` | descriptor каталога, возвращенный из apr_dir_open |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_read ( apr_finfo_t * finfo , apr_int32_t wanted , apr_dir_t * thedir )
```

Прочитайте следующую запись из указанного каталога. Никакой порядок прочитанных записей не гарантируется.

**Нативный результат:** `apr_status_t`.

Примечание. Если возвращается `APR_INCOMPLETE`, все field в `finfo` могут быть не заполнены, и вам необходимо проверить bitmask `finfo`->valid, чтобы убедиться, что там есть то, что вы ищете. Если больше нет доступных записей, возвращается APR_ENOENT.

**Форма вызова [`apr_dir_read`](../fs.lm2#L668):**

```lm2
fs\apr\dir_read(input_finfo input_wanted input_thedir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L254) · [apr_file_info.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_be557cc404fa2da8"></a>
## `apr_dir_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | путь к каталогу, который нужно удалить. (используйте / на всех системах) |
| `pool` | `@apr_pool_t` | бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_remove ( const char * path , apr_pool_t * pool )
```

Удалить каталог из файловой системы. Удаление используемого каталога (например, текущего рабочего каталога, или во время apr_dir_read, или с открытым файлом) не является переносимым.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dir_remove`](../fs.lm2#L419):**

```lm2
fs\apr\dir_remove(input_path input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L915) · [apr_file_io.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L922)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8e52ae2a98e41d7b"></a>
## `apr_dir_rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thedir` | `@apr_dir_t` | descriptor каталога для перемотки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_rewind ( apr_dir_t * thedir )
```

Перемотка каталога к первой записи.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dir_rewind`](../fs.lm2#L1048):**

```lm2
fs\apr\dir_rewind(input_thedir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L270) · [apr_file_info.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L274)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67188f2b45dcc57e"></a>
## `apr_dso_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dso` | `@apr_dso_handle_t` | handle dso, который был открыт |
| `buf` | `@char` | Место для хранения ошибки dso |
| `bufsize` | `apr_size_t` | Размер предоставленного buffer |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_dso_error ( apr_dso_handle_t * dso , char * buf , apr_size_t bufsize )
```

Сообщайте дополнительную информацию в случае сбоя function DSO.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_dso_error`](../os.lm2#L541):**

```lm2
os\apr\dso_error(input_dso input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dso.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L78) · [apr_dso.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L84)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ff55f1bc0152a70c"></a>
## `apr_dso_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res_handle` | `@@apr_dso_handle_t` | Место для хранения новой ручки для DSO. |
| `path` | `const_char_ptr` | Путь к библиотеке DSO |
| `ctx` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dso_load ( apr_dso_handle_t * * res_handle , const char * path , apr_pool_t * ctx )
```

Загрузите библиотеку DSO. Нам необходимо предоставить альтернативу RTLD_GLOBAL, которая на сегодняшний день является единственным поддерживаемым method загрузки DSO.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dso_load`](../os.lm2#L1097):**

```lm2
os\apr\dso_load(input_res_handle input_path input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dso.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L51) · [apr_dso.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L59)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_536eed7b2f3a1871"></a>
## `apr_dso_sym`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ressym` | `@apr_dso_handle_sym_t` | Место для хранения загруженного символа |
| `handle` | `@apr_dso_handle_t` | handle для загрузки символа. |
| `symname` | `const_char_ptr` | Имя символа для загрузки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dso_sym ( apr_dso_handle_sym_t * ressym , apr_dso_handle_t * handle , const char * symname )
```

Загрузите символ из handle DSO.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dso_sym`](../os.lm2#L526):**

```lm2
os\apr\dso_sym(input_ressym input_handle input_symname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dso.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L68) · [apr_dso.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6bb665cf0f04d669"></a>
## `apr_dso_unload`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handle` | `@apr_dso_handle_t` | ручка для закрытия. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dso_unload ( apr_dso_handle_t * handle )
```

Закройте библиотеку DSO.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_dso_unload`](../os.lm2#L1466):**

```lm2
os\apr\dso_unload(input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_dso.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L62) · [apr_dso.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9db2edfa2a75cd61"></a>
## `apr_encode_base16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для кодирования. |
| `src` | `const_char_ptr` | Исходная string может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разделяйте каждый token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, выводит длину buffer, необходимую для кодирования (включая завершающий NUL), если `dest` равен NULL, или фактическую длину кодирования (исключая завершающий NUL), если `dest` не NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base16 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразование текстовых данных в формат base16 (шестнадцатеричный).

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

**Форма вызова [`apr_encode_base16`](../document.lm2#L352):**

```lm2
document\binary\apr\encode_base16(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L483) · [apr_encode.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L501)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_707f4b5ed133e322"></a>
## `apr_encode_base16_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для кодирования. |
| `src` | `const_uchar_ptr` | Исходный buffer может быть NULL, если `dest` равен NULL. |
| `slen` | `apr_ssize_t` | Длина исходного buffer. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разделяйте каждый token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, выводит длину buffer, необходимую для кодирования (включая завершающий NUL), если `dest` равен NULL, или фактическую длину кодирования (исключая завершающий NUL), если `dest` не NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base16_binary ( char * dest , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразуйте двоичные данные в base16 (шестнадцатеричный).

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

**Форма вызова [`apr_encode_base16_binary`](../document.lm2#L412):**

```lm2
document\binary\apr\encode_base16_binary(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L504) · [apr_encode.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L520)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d72d6aac7a7af5e2"></a>
## `apr_encode_base32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для кодирования. |
| `src` | `const_char_ptr` | Исходная string может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 32 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, выводит длину buffer, необходимую для кодирования (включая завершающий NUL), если `dest` равен NULL, или фактическую длину кодирования (исключая завершающий NUL), если `dest` не NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base32 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразование текстовых данных в base32.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

**Форма вызова [`apr_encode_base32`](../document.lm2#L369):**

```lm2
document\binary\apr\encode_base32(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L318) · [apr_encode.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L337)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_05475446fd031b31"></a>
## `apr_encode_base32_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для кодирования. |
| `src` | `const_uchar_ptr` | Исходный buffer может быть NULL, если `dest` равен NULL. |
| `slen` | `apr_ssize_t` | Длина исходного buffer. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 32 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, выводит длину buffer, необходимую для кодирования (включая завершающий NUL), если `dest` равен NULL, или фактическую длину кодирования (исключая завершающий NUL), если `dest` не NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base32_binary ( char * dest , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразование двоичных данных в base32.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

**Форма вызова [`apr_encode_base32_binary`](../document.lm2#L428):**

```lm2
document\binary\apr\encode_base32_binary(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L340) · [apr_encode.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L357)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c6abc19fc9e0d94b"></a>
## `apr_encode_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для кодирования. |
| `src` | `const_char_ptr` | Исходная string может быть NULL, если `dest` — это NULL, а `slen` — положительное или нулевое значение. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 64 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_URL, используйте базовую кодировку RFC4648 64 с URL и безопасным алфавитом имени файла. Если APR_ENCODE_BASE64URL, используйте кодировку RFC7515 base64url. |
| `len` | `@apr_size_t` | Если не NULL, выводит длину buffer, необходимую для кодирования (включая завершающий NUL), если `dest` равен NULL, или фактическую длину кодирования (исключая завершающий NUL), если `dest` не NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base64 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразование текстовых данных в base64.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` не APR_ENCODE_STRING и отрицательный, или APR_NOTFOUND, если `dest` не NULL и `src` не NULL, или APR_ENOSPC, если `dest` — это NULL, а исходная длина (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

**Форма вызова [`apr_encode_base64`](../document.lm2#L387):**

```lm2
document\binary\apr\encode_base64(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L147) · [apr_encode.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L167)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bddd0d97753e159"></a>
## `apr_encode_base64_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | string назначения может быть NULL для вывода в `len` необходимой длины buffer для кодирования. |
| `src` | `const_uchar_ptr` | Исходный buffer может быть NULL, если `dest` равен NULL. |
| `slen` | `apr_ssize_t` | Длина исходного buffer. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 64 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_URL, используйте базовую кодировку RFC4648 64 с URL и безопасным алфавитом имени файла. Если APR_ENCODE_BASE64URL, используйте кодировку RFC7515 base64url. |
| `len` | `@apr_size_t` | Если не NULL, выводит длину buffer, необходимую для кодирования (включая завершающий NUL), если `dest` равен NULL, или фактическую длину кодирования (исключая завершающий NUL), если `dest` не NULL. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base64_binary ( char * dest , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Преобразуйте двоичные данные в base64.

**Результат:** APR_SUCCESS или APR_EINVAL, если `slen` отрицательный, или APR_NOTFOUND, если `dest` не NULL, а `src` равен NULL, или APR_ENOSPC, если `dest` — это NULL, а длина источника (на основе `slen` или APR_ENCODE_STRING) слишком велика для кодирования.

**Форма вызова [`apr_encode_base64_binary`](../document.lm2#L445):**

```lm2
document\binary\apr\encode_base64_binary(input_dest input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L170) · [apr_encode.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L188)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_07eebfbbe25f6baf"></a>
## `apr_env_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `envvar` | `const_char_ptr` | имя переменной среды |
| `pool` | `@apr_pool_t` | откуда выделить временное storage |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_env_delete ( const char * envvar , apr_pool_t * pool )
```

Удаление переменной из среды

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_env_delete`](../os.lm2#L496):**

```lm2
os\apr\env_delete(input_envvar input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_env.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L54) · [apr_env.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L59)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ba986ba3495420e2"></a>
## `apr_env_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `@@char` | возвращаемое значение, выделенное из `pool` |
| `envvar` | `const_char_ptr` | имя переменной среды |
| `pool` | `@apr_pool_t` | где разместить `value` и любое временное storage из |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_env_get ( char * * value , const char * envvar , apr_pool_t * pool )
```

Получить значение переменной среды

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_env_get`](../os.lm2#L1392):**

```lm2
os\apr\env_get(input_value input_envvar input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_env.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L36) · [apr_env.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L42)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a171191e79501ac3"></a>
## `apr_env_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `envvar` | `const_char_ptr` | имя переменной среды |
| `value` | `const_char_ptr` | значение, которое нужно установить |
| `pool` | `@apr_pool_t` | откуда выделить временное storage |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_env_set ( const char * envvar , const char * value , apr_pool_t * pool )
```

Установите значение переменной среды

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_env_set`](../os.lm2#L469):**

```lm2
os\apr\env_set(input_envvar input_value input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_env.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L45) · [apr_env.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c75ccc117ee11c48"></a>
## `apr_escape_echo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `str` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `quote` | `int` | Если не ноль, закодируйте кавычки double. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_echo ( char * escaped , const char * str , apr_ssize_t slen , int quote , apr_size_t * len )
```

Экранирование управляющих символов в строке, как это выполняется командой оболочки 'echo'. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

Любой символ, отличный от ascii, будет закодирован как «\\xHH», где HH — шестнадцатеричный код символа.

Если кавычка не равна нулю, символ кавычки double также будет экранирован.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

**Форма вызова [`apr_escape_echo`](../text.lm2#L1049):**

```lm2
text\apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L303) · [apr_escape.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f75cd60bbac14859"></a>
## `apr_escape_entity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `str` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `toasc` | `int` | Если не ноль, кодируйте символы, отличные от ascii. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_entity ( char * escaped , const char * str , apr_ssize_t slen , int toasc , apr_size_t * len )
```

Примените кодировку объекта к string. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

Если toasc не равен нулю, любой символ, отличный от ascii, будет закодирован как «%\#ddd;», где ddd — десятичный код символа.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

**Форма вызова [`apr_escape_entity`](../text.lm2#L1069):**

```lm2
text\apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L237) · [apr_escape.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9feb97c3afad6cd3"></a>
## `apr_escape_hex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | buffer назначения может быть NULL. |
| `src` | `const_void_ptr` | Исходный buffer |
| `srclen` | `apr_size_t` | Длина исходного buffer |
| `colon` | `int` | Если не ноль, вставьте двоеточия между шестнадцатеричными цифрами. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_hex ( char * dest , const void * src , apr_size_t srclen , int colon , apr_size_t * len )
```

Преобразование двоичных данных в шестнадцатеричную кодировку.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

**Форма вызова [`apr_escape_hex`](../text.lm2#L1165):**

```lm2
text\apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L345) · [apr_escape.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ce0dbe7f794cfc9d"></a>
## `apr_escape_ldap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@char` | buffer назначения может быть NULL. |
| `src` | `const_void_ptr` | Исходный buffer |
| `srclen` | `apr_ssize_t` | Длина исходного buffer |
| `flags` | `int` | APR_ESCAPE_LDAP_DN для RFC4514, APR_ESCAPE_LDAP_FILTER  для RFC4515, APR_ESCAPE_LDAP_ALL  для обоих |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_ldap ( char * dest , const void * src , apr_ssize_t srclen , int flags , apr_size_t * len )
```

Примените экранирование LDAP к двоичным данным. Символы из RFC4514 и RFC4515 экранируются своими шестнадцатеричными эквивалентами.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

**Форма вызова [`apr_escape_ldap`](../text.lm2#L1185):**

```lm2
text\apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L397) · [apr_escape.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1776000e12102593"></a>
## `apr_escape_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `path` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `partial` | `int` | Если не ноль, подавляется добавление "./". |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_path ( char * escaped , const char * path , apr_ssize_t slen , int partial , apr_size_t * len )
```

Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808. Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

Если установлен партиал, os_escape_path() предполагает, что путь будет добавлен к чему-то, содержащему '/' (и, следовательно, не имеет префикса "./").

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

**Форма вызова [`apr_escape_path`](../text.lm2#L1028):**

```lm2
text\apr\escape_path(input_escaped input_path input_slen input_partial input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L168) · [apr_escape.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_72e952d197f1cf64"></a>
## `apr_escape_path_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `str` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_path_segment ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Выход из сегмента пути, как определено в RFC1808.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

**Форма вызова [`apr_escape_path_segment`](../text.lm2#L1087):**

```lm2
text\apr\escape_path_segment(input_escaped input_str input_slen input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L144) · [apr_escape.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0460221c9d7632a6"></a>
## `apr_escape_shell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `str` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_shell ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Выполните экранирование оболочки для предоставленной string.

Экранирование оболочки приводит к тому, что перед символами ставится префикс «\».

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

**Форма вызова [`apr_escape_shell`](../text.lm2#L1097):**

```lm2
text\apr\escape_shell(input_escaped input_str input_slen input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L73) · [apr_escape.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bab85f5ed6b14f12"></a>
## `apr_escape_urlencoded`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `str` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_urlencoded ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Урленкодируйте string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1..

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или если движение было NULL.

**Форма вызова [`apr_escape_urlencoded`](../text.lm2#L1107):**

```lm2
text\apr\escape_urlencoded(input_escaped input_str input_slen input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L211) · [apr_escape.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_81ded4b79e7ab9c0"></a>
## `apr_file_append`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from_path` | `const_char_ptr` | Полный путь к исходному файлу (используйте / во всех системах) |
| `to_path` | `const_char_ptr` | Полный путь к файлу назначения (используйте / во всех системах) |
| `perms` | `apr_fileperms_t` | Разрешения на доступ к файлу назначения, если он создан. Вместо обычной комбинации прав доступа к файлу можно указать значение #APR_FPROT_FILE_SOURCE_PERMS, и в этом случае копируются разрешения исходного файла. |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_append ( const char * from_path , const char * to_path , apr_fileperms_t perms , apr_pool_t * pool )
```

Добавить указанный файл в другой файл. Новый файл не обязательно должен существовать, он будет создан при необходимости. Обратите внимание, что расширенные разрешения файловой системы, такие как списки ACL, не дублируются этим API. Целевые разрешения (включая дублирование разрешений исходного файла) назначаются только в том случае, если целевой файл еще не существует.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_append`](../fs.lm2#L307):**

```lm2
fs\apr\file_append(input_from_path input_to_path input_perms input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L308) · [apr_file_io.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L323)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b082afbc4ce7eb92"></a>
## `apr_file_attrs_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const_char_ptr` | Полный путь к файлу (используя / во всех системах) |
| `attributes` | `apr_fileattrs_t` | Или комбинация |
| `attr_mask` | `apr_fileattrs_t` | mask допустимых bit в атрибутах. |
| `pool` | `@apr_pool_t` | бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_attrs_set ( const char * fname , apr_fileattrs_t attributes , apr_fileattrs_t attr_mask , apr_pool_t * pool )
```

Установить атрибуты указанного файла. #APR_FILE_ATTR_READONLY — сделать файл доступным только для чтения. #APR_FILE_ATTR_EXECUTABLE — сделать файл исполняемым. #APR_FILE_ATTR_HIDDEN — сделать файл скрытым. Эту function следует использовать вместо явного манипулирования разрешениями файла, поскольку операции по предоставлению этих атрибутов зависят от платформы и могут включать в себя нечто большее, чем просто установку bit разрешений.

**Нативный результат:** `apr_status_t`.

предупреждение: платформы, которые не реализуют эту функцию, вернутся
#APR_ENOTIMPL.

**Форма вызова [`apr_file_attrs_set`](../fs.lm2#L220):**

```lm2
fs\apr\file_attrs_set(input_fname input_attributes input_attr_mask input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L862) · [apr_file_io.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L878)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ac9e30e222cf1ef1"></a>
## `apr_file_buffer_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file handle, который необходимо изменить |
| `buffer` | `@char` | buffer |
| `bufsize` | `apr_size_t` | Размер buffer |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_buffer_set ( apr_file_t * thefile , char * buffer , apr_size_t bufsize )
```

Дать указанному file handle apr новый buffer. Можно добавить buffer к ранее небуферизованным file handle, flag #APR_FOPEN_BUFFERED будет добавлен к flag file handle. Аналогично, с argument buffer=NULL и bufsize=0 можно сделать ранее буферизованный file handle небуферизованным.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_buffer_set`](../fs.lm2#L623):**

```lm2
fs\apr\file_buffer_set(input_thefile input_buffer input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L655) · [apr_file_io.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L666)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2e8365ad0dce8f9f"></a>
## `apr_file_buffer_size_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file handle |

**Тип результата LMX:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_file_buffer_size_get ( apr_file_t * thefile )
```

Получить размер любого buffer для указанного file handle apr.

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_file_buffer_size_get`](../fs.lm2#L1090):**

```lm2
fs\apr\file_buffer_size_get(input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L670) · [apr_file_io.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L674)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4fc11637ae78cc36"></a>
## `apr_file_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@apr_file_t` | file descriptor, который нужно закрыть. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_close ( apr_file_t * file )
```

Закройте указанный файл.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_close`](../fs.lm2#L1070):**

```lm2
fs\apr\file_close(input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L254) · [apr_file_io.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L258)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_622f6a0911a2975c"></a>
## `apr_file_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from_path` | `const_char_ptr` | Полный путь к исходному файлу (с использованием / во всех системах) |
| `to_path` | `const_char_ptr` | Полный путь к новому файлу (используя / во всех системах) |
| `perms` | `apr_fileperms_t` | Права доступа для нового файла, если он создан. Вместо обычной комбинации прав доступа к файлу можно указать значение #APR_FPROT_FILE_SOURCE_PERMS, и в этом случае копируются разрешения исходного файла. |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_copy ( const char * from_path , const char * to_path , apr_fileperms_t perms , apr_pool_t * pool )
```

Скопируйте указанный файл в другой файл. Новый файл не обязательно должен существовать, он будет создан при необходимости.

**Нативный результат:** `apr_status_t`.

предупреждение: если новый файл уже существует, его содержимое будет перезаписано.

**Форма вызова [`apr_file_copy`](../fs.lm2#L318):**

```lm2
fs\apr\file_copy(input_from_path input_to_path input_perms input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L291) · [apr_file_io.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L303)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9492d6c0968a0290"></a>
## `apr_file_data_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@@` | Пользовательские данные, связанные с файлом. |
| `key` | `const_char_ptr` | Ключ, используемый для получения данных, связанных с этим файлом. |
| `file` | `@apr_file_t` | Открытый в данный момент файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_data_get ( void * * data , const char * key , apr_file_t * file )
```

Возвращает данные, связанные с текущим файлом.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_data_get`](../fs.lm2#L759):**

```lm2
fs\apr\file_data_get(input_data input_key input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L816) · [apr_file_io.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L822)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1b34cac6d3ac8dda"></a>
## `apr_file_data_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@apr_file_t` | Открытый в данный момент файл. |
| `data` | `@` | Пользовательские данные, которые необходимо связать с файлом. |
| `key` | `const_char_ptr` | Ключ, используемый для связи данных с файлом. |
| `cleanup` | `apr_file_data_set_cleanup_callback` | Процедура очистки, используемая при уничтожении файла. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_data_set ( apr_file_t * file , void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) )
```

Установите данные, связанные с текущим файлом.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_data_set`](../fs.lm2#L559):**

```lm2
fs\apr\file_data_set(input_file input_data input_key input_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L825) · [apr_file_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L832)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0a844364560d5893"></a>
## `apr_file_datasync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor для синхронизации |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_datasync ( apr_file_t * thefile )
```

Перенесите все измененные данные файла на диск.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_datasync`](../fs.lm2#L1100):**

```lm2
fs\apr\file_datasync(input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L611) · [apr_file_io.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L615)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c0b7800318bdd098"></a>
## `apr_file_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_file` | `@@apr_file_t` | structure для дублирования. |
| `old_file` | `@apr_file_t` | Файл для дублирования. |
| `p` | `@apr_pool_t` | Пул, который будет использоваться для нового файла. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_dup ( apr_file_t * * new_file , apr_file_t * old_file , apr_pool_t * p )
```

Дублируйте указанный file descriptor. *new_file должен указывать на действительный apr_file_t или указывать на NULL.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_dup`](../fs.lm2#L861):**

```lm2
fs\apr\file_dup(input_new_file input_old_file input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L617) · [apr_file_io.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L624)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec633c45883679ca"></a>
## `apr_file_dup2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_file` | `@apr_file_t` | Старый файл, который необходимо закрыть и использовать повторно. |
| `old_file` | `@apr_file_t` | Файл для дублирования |
| `p` | `@apr_pool_t` | Пул, который будет использоваться для нового файла |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_dup2 ( apr_file_t * new_file , apr_file_t * old_file , apr_pool_t * p )
```

Дублируйте указанный file descriptor и закройте исходный new_file, который должен указывать на действительный apr_file_t. Это не может быть NULL.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_dup2`](../fs.lm2#L593):**

```lm2
fs\apr\file_dup2(input_new_file input_old_file input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L628) · [apr_file_io.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L636)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ac8f030924868b5c"></a>
## `apr_file_eof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fptr` | `@apr_file_t` | Файл APR, который мы тестируем. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_eof ( apr_file_t * fptr )
```

Мы находимся в конце файла. Возвращает #APR_EOF, если мы находимся в конце файла, в противном случае — #APR_SUCCESS.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_eof`](../fs.lm2#L1080):**

```lm2
fs\apr\file_eof(input_fptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L328) · [apr_file_io.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L333)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1046752e221e8a0b"></a>
## `apr_file_flags_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@apr_file_t` | Открытый файловый объект APR с нативным дескриптором, флагами доступа, буферизацией и связью с пулом. † |

**Тип результата LMX:** `apr_int32_t`.

```c
APR_DECLARE ( apr_int32_t ) apr_file_flags_get ( apr_file_t * f )
```

Получите flag, которые были переданы в apr_file_open() при открытии файла.

**Результат:** apr_int32_t flag

**Форма вызова [`apr_file_flags_get`](../fs.lm2#L1060):**

```lm2
fs\apr\file_flags_get(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L943) · [apr_file_io.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L948)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_16b398c43792622f"></a>
## `apr_file_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor для сброса |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_flush ( apr_file_t * thefile )
```

Очистите buffer файла.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_flush`](../fs.lm2#L1106):**

```lm2
fs\apr\file_flush(input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L599) · [apr_file_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L603)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_19695abc2f106907"></a>
## `apr_file_getc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `@char` | Персонаж для чтения |
| `thefile` | `@apr_file_t` | file descriptor для чтения |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_getc ( char * ch , apr_file_t * thefile )
```

Прочитать символ из указанного файла.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_getc`](../fs.lm2#L730):**

```lm2
fs\apr\file_getc(input_ch input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L567) · [apr_file_io.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L572)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d47bd9b96bb6d82a"></a>
## `apr_file_gets`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | buffer для хранения string. |
| `len` | `int` | Длина string |
| `thefile` | `@apr_file_t` | file descriptor для чтения |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_gets ( char * str , int len , apr_file_t * thefile )
```

Прочитать строку из указанного файла. buffer будет завершен NUL, если в нем сохранены какие-либо символы. Новая строка в конце строки не будет удалена.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_gets`](../fs.lm2#L717):**

```lm2
fs\apr\file_gets(input_str input_len input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L581) · [apr_file_io.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L589)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_52bf3629dbf4a40b"></a>
## `apr_file_info_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `finfo` | `@apr_finfo_t` | Где хранить информацию о файле. |
| `wanted` | `apr_int32_t` | Желаемые field apr_finfo_t в виде битового flag значений APR_FINFO_*. |
| `thefile` | `@apr_file_t` | Файл, о котором нужно получить информацию. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_info_get ( apr_finfo_t * finfo , apr_int32_t wanted , apr_file_t * thefile )
```

получить статистику указанного файла.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_info_get`](../fs.lm2#L683):**

```lm2
fs\apr\file_info_get(input_finfo input_wanted input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L924) · [apr_file_io.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L930)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7a67f89a6fdcaa8e"></a>
## `apr_file_link`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from_path` | `const_char_ptr` | Полный путь к исходному файлу (с использованием / во всех системах) |
| `to_path` | `const_char_ptr` | Полный путь к новому файлу (используя / во всех системах) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_link ( const char * from_path , const char * to_path )
```

Создайте жесткую ссылку на указанный файл. Оба файла должны находиться на одном устройстве.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_link`](../fs.lm2#L170):**

```lm2
fs\apr\file_link(input_from_path input_to_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L282) · [apr_file_io.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L288)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a143e04bc1047cbc"></a>
## `apr_file_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | Файл для lock. |
| `type` | `int` | type lock, устанавливаемой на файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_lock ( apr_file_t * thefile , int type )
```

Установить lock указанного открытого файла. lock может быть рекомендательной или принудительной, по усмотрению платформы. lock применяется к файлу в целом, а не к определенному диапазону. lock устанавливаются для каждого thread/процесса; вторая lock того же thread не будет блокироваться.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_lock`](../fs.lm2#L522):**

```lm2
fs\apr\file_lock(input_thefile input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L789) · [apr_file_io.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L798)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d52131b97f4ac852"></a>
## `apr_file_mktemp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@@apr_file_t` | Файл apr, который будет использоваться в качестве временного файла. |
| `templ` | `@char` | Шаблон, используемый при создании временного файла. |
| `flags` | `apr_int32_t` | flag для открытия файла. Если это значение равно нулю, файл открывается с помощью #APR_FOPEN_CREATE \| #APR_FOPEN_READ \| #APR_FOPEN_WRITE \| #APR_FOPEN_EXCL \| #APR_FOPEN_DELONCLOSE |
| `p` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_mktemp ( apr_file_t * * fp , char * templ , apr_int32_t flags , apr_pool_t * p )
```

Открыть временный файл

Эта function генерирует уникальное имя временного файла из шаблона.
Последние шесть символов шаблона должны быть XXXXXX, и они заменяются string, которая делает имя файла уникальным. Поскольку шаблон будет изменен, он не должен быть строковой константой, а должен быть объявлен как array символов.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_mktemp`](../fs.lm2#L918):**

```lm2
fs\apr\file_mktemp(input_fp input_templ input_flags input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L966) · [apr_file_io.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L983)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bdefca3781d3a09d"></a>
## `apr_file_mtime_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const_char_ptr` | Полный путь к файлу (используя / во всех системах) |
| `mtime` | `apr_time_t` | Время применения к файлу. |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_mtime_set ( const char * fname , apr_time_t mtime , apr_pool_t * pool )
```

Установите время указанного файла.

**Нативный результат:** `apr_status_t`.

предупреждение: платформы, которые не реализуют эту функцию, вернутся
#APR_ENOTIMPL.

**Форма вызова [`apr_file_mtime_set`](../fs.lm2#L286):**

```lm2
fs\apr\file_mtime_set(input_fname input_mtime input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L883) · [apr_file_io.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L891)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5bd3395cb8ed3871"></a>
## `apr_file_name_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_path` | `const_char_ptr_ptr` | Путь к файлу. |
| `thefile` | `@apr_file_t` | Открытый в данный момент файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_name_get ( const char * * new_path , apr_file_t * thefile )
```

вернуть имя текущего файла.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_name_get`](../fs.lm2#L367):**

```lm2
fs\apr\file_name_get(input_new_path input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L808) · [apr_file_io.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L813)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62db23e9835d74ca"></a>
## `apr_file_namedpipe_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Имя файла именованного канала |
| `perm` | `apr_fileperms_t` | Разрешения для вновь созданного канала. |
| `pool` | `@apr_pool_t` | Бассейн для работы. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_namedpipe_create ( const char * filename , apr_fileperms_t perm , apr_pool_t * pool )
```

Создайте именованный канал.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_namedpipe_create`](../fs.lm2#L248):**

```lm2
fs\apr\file_namedpipe_create(input_filename input_perm input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L760) · [apr_file_io.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L766)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d1827ef6050e00ff"></a>
## `apr_file_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newf` | `@@apr_file_t` | descriptor открытого файла. |
| `fname` | `const_char_ptr` | Полный путь к файлу (используя / во всех системах) |
| `flag` | `apr_int32_t` | Ored-значение: |
| `perm` | `apr_fileperms_t` | Права доступа к файлу. |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open ( apr_file_t * * newf , const char * fname , apr_int32_t flag , apr_fileperms_t perm , apr_pool_t * pool )
```

Откройте указанный файл. #APR_FOPEN_READ открыт для чтения #APR_FOPEN_WRITE открыт для записи #APR_FOPEN_CREATE создать файл, если его нет #APR_FOPEN_APPEND ptr файла устанавливается на конец перед всеми операциями записи #APR_FOPEN_TRUNCATE установить длину в ноль, если файл существует #APR_FOPEN_BINARY не текстовый файл #APR_FOPEN_BUFFERED буферизируйте данные. По умолчанию — без буферизации #APR_FOPEN_EXCL возвращает ошибку, если #APR_FOPEN_CREATE и файл существует #APR_FOPEN_DELONCLOSE удалить файл после закрытия #APR_FOPEN_XTHREAD Платформо-зависимый тег для открытия файла для использования в нескольких thread #APR_FOPEN_SHARELOCK Платформо-зависимая поддержка для блокировки чтения/записи более высокого уровня для поддержки записи между процессом/машинами #APR_FOPEN_NOCLEANUP Не регистрировать очистку с пулом, переданным в argument `pool` (см. ниже). #APR_FOPEN_SENDFILE_ENABLED Открыть с соответствующей семантикой платформы для операции отправки файла. Только рекомендация, apr_socket_sendfile не проверяет этот flag #APR_FOPEN_LARGEFILE flag зависимости от платформы для включения поддержки больших файлов, см. предупреждение ниже #APR_FOPEN_SPARSE flag зависимости от платформы для включения поддержки разреженных файлов, см. предупреждение ниже #APR_FOPEN_NONBLOCK flag зависимости от платформы для включения неблокирующего файла io Если параметр #APR_FPROT_OS_DEFAULT и файл создается, соответствующий будут использоваться разрешения по умолчанию. По умолчанию возвращаемый file descriptor не будет наследоваться дочерними процессами, созданными apr_proc_create(). Это можно изменить с помощью apr_file_inherit_set().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open`](../fs.lm2#L846):**

```lm2
fs\apr\file_open(input_newf input_fname input_flag input_perm input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L212) · [apr_file_io.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L250)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_60246772f8fee89f"></a>
## `apr_file_open_flags_stderr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@@apr_file_t` | Файл APR, который будет использоваться в качестве stderr. |
| `flags` | `apr_int32_t` | flag для открытия файла. Только |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_flags_stderr ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )
```

открыть стандартную ошибку в виде pointer файла APR с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

следует использовать flag. flag #APR_FOPEN_WRITE будет установлен безоговорочно.
См. примечания к apr_file_open_stderr().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open_flags_stderr`](../fs.lm2#L806):**

```lm2
fs\apr\file_open_flags_stderr(input_thefile input_flags input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L373) · [apr_file_io.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L390)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e9c73078a15e3a1"></a>
## `apr_file_open_flags_stdin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@@apr_file_t` | Файл APR, который будет использоваться в качестве стандартного ввода. |
| `flags` | `apr_int32_t` | flag для открытия файла. Только |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_flags_stdin ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )
```

откройте стандартный ввод как pointer файла apr с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

следует использовать flag. flag #APR_FOPEN_WRITE будет установлен безоговорочно.
См. примечания к apr_file_open_stderr().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open_flags_stdin`](../fs.lm2#L815):**

```lm2
fs\apr\file_open_flags_stdin(input_thefile input_flags input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L415) · [apr_file_io.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L432)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4690aacf9a0e88a0"></a>
## `apr_file_open_flags_stdout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@@apr_file_t` | Файл APR, который будет использоваться в качестве стандартного вывода. |
| `flags` | `apr_int32_t` | flag для открытия файла. Только |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_flags_stdout ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )
```

откройте стандартный вывод как pointer файла apr с flag. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

следует использовать flag. flag #APR_FOPEN_WRITE будет установлен безоговорочно.
См. примечания к apr_file_open_stderr().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open_flags_stdout`](../fs.lm2#L824):**

```lm2
fs\apr\file_open_flags_stdout(input_thefile input_flags input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L394) · [apr_file_io.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L411)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_31b5660a33f5ad6b"></a>
## `apr_file_open_stderr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@@apr_file_t` | Файл APR, который будет использоваться в качестве stderr. |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_stderr ( apr_file_t * * thefile , apr_pool_t * pool )
```

Открыть стандартную ошибку как pointer файла apr. Единственная причина существования function apr_file_open_std* заключается в том, что в Windows не всегда есть stderr/out/in. Обычно это проблема новых версий Windows и служб.

Другая проблема заключается в том, что function библиотеки C обычно работают по-разному в Windows и Unix.  Таким образом, используя function apr_file_open_std*, вы можете получить handle структуры APR, которая работает с function APR, которые должны работать одинаково на всех платформах.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open_stderr`](../fs.lm2#L886):**

```lm2
fs\apr\file_open_stderr(input_thefile input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L335) · [apr_file_io.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L350)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9ad779bc6b9d0370"></a>
## `apr_file_open_stdin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@@apr_file_t` | Файл APR, который будет использоваться в качестве стандартного ввода. |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_stdin ( apr_file_t * * thefile , apr_pool_t * pool )
```

откройте стандартный ввод как pointer файла apr. См. примечания к apr_file_open_stderr().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open_stdin`](../fs.lm2#L893):**

```lm2
fs\apr\file_open_stdin(input_thefile input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L363) · [apr_file_io.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L370)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fb0dab6eaaeb4e6c"></a>
## `apr_file_open_stdout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@@apr_file_t` | Файл APR, который будет использоваться в качестве стандартного вывода. |
| `pool` | `@apr_pool_t` | Пул, из которого будет выделен файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_stdout ( apr_file_t * * thefile , apr_pool_t * pool )
```

откройте стандартный вывод как pointer файла apr. См. примечания к apr_file_open_stderr().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_open_stdout`](../fs.lm2#L900):**

```lm2
fs\apr\file_open_stdout(input_thefile input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L353) · [apr_file_io.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L360)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_57f929965ebd4766"></a>
## `apr_file_perms_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const_char_ptr` | Файл (имя), к которому применяются разрешения. |
| `perms` | `apr_fileperms_t` | bit разрешения, применяемые к файлу. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_perms_set ( const char * fname , apr_fileperms_t perms )
```

установить bit разрешения указанного файла.

**Нативный результат:** `apr_status_t`.

предупреждение: некоторые платформы могут быть не в состоянии применить все доступные bit разрешений; #APR_INCOMPLETE будет возвращен, если указаны некоторые разрешения, которые невозможно установить.

предупреждение: платформы, которые не реализуют эту функцию, вернутся
#APR_ENOTIMPL.

**Форма вызова [`apr_file_perms_set`](../fs.lm2#L233):**

```lm2
fs\apr\file_perms_set(input_fname input_perms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L847) · [apr_file_io.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L859)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7a96ecbcbc374075"></a>
## `apr_file_pipe_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@@apr_file_t` | Файл вновь созданного канала для чтения. |
| `out` | `@@apr_file_t` | Файл вновь созданного канала для записи. |
| `pool` | `@apr_pool_t` | Бассейн для работы. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_create ( apr_file_t * * in , apr_file_t * * out , apr_pool_t * pool )
```

Создайте анонимный канал. По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение.

**Нативный результат:** `apr_status_t`.

устарел: @see apr_file_pipe_create_pools()

**Форма вызова [`apr_file_pipe_create`](../fs.lm2#L978):**

```lm2
fs\apr\file_pipe_create(input_in input_out input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L691) · [apr_file_io.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L704)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cc8a7d22733b4991"></a>
## `apr_file_pipe_create_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@@apr_file_t` | Файл вновь созданного канала для чтения. |
| `out` | `@@apr_file_t` | Файл вновь созданного канала для записи. |
| `blocking` | `apr_int32_t` | одно из этих значений определено в apr_thread_proc.h; |
| `pool` | `@apr_pool_t` | Бассейн для работы. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_create_ex ( apr_file_t * * in , apr_file_t * * out , apr_int32_t blocking , apr_pool_t * pool )
```

Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение. Используйте эту function вместо apr_file_pipe_create() для создания каналов, в которых на одном или обоих концах требуется неблокирующая семантика.

**Нативный результат:** `apr_status_t`.

устарел: @see apr_file_pipe_create_pools()

**Форма вызова [`apr_file_pipe_create_ex`](../fs.lm2#L938):**

```lm2
fs\apr\file_pipe_create_ex(input_in input_out input_blocking input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L708) · [apr_file_io.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L728)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0901a5455c854fd6"></a>
## `apr_file_pipe_create_pools`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@@apr_file_t` | Файл вновь созданного канала для чтения. |
| `out` | `@@apr_file_t` | Файл вновь созданного канала для записи. |
| `blocking` | `apr_int32_t` | одно из этих значений определено в apr_thread_proc.h; |
| `pool_in` | `@apr_pool_t` | Бассейн для чтения трубки. |
| `pool_out` | `@apr_pool_t` | Бассейн для пишущей трубки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_create_pools ( apr_file_t * * in , apr_file_t * * out , apr_int32_t blocking , apr_pool_t * pool_in , apr_pool_t * pool_out )
```

Создайте анонимный канал, который переносимо поддерживает параметры асинхронного timeout, помещая каждую сторону канала в отдельный пул. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK По умолчанию возвращаемые file descriptor будут наследоваться дочерними процессами, созданными с помощью apr_proc_create(). Это можно изменить с помощью apr_file_inherit_unset(). Некоторые платформы не могут переключаться между блокировкой и неблокировкой, и при передаче канала в качестве стандартного дескриптора приложению, которое его не ожидает, неблокирующий stream будет сбивать клиентское приложение. Используйте эту function вместо apr_file_pipe_create() для создания каналов, в которых на одном или обоих концах требуется неблокирующая семантика.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_pipe_create_pools`](../fs.lm2#L960):**

```lm2
fs\apr\file_pipe_create_pools(input_in input_out input_blocking input_pool_in input_pool_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L733) · [apr_file_io.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L754)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12df88ef2f19ba88"></a>
## `apr_file_pipe_timeout_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thepipe` | `@apr_file_t` | Труба, для которой мы получаем timeout. |
| `timeout` | `@apr_interval_time_t` | Текущее значение timeout в микросекундах. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_timeout_get ( apr_file_t * thepipe , apr_interval_time_t * timeout )
```

Получите значение timeout для канала или управляйте состоянием блокировки.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_pipe_timeout_get`](../fs.lm2#L606):**

```lm2
fs\apr\file_pipe_timeout_get(input_thepipe input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L770) · [apr_file_io.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L775)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dab7da466f853bde"></a>
## `apr_file_pipe_timeout_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thepipe` | `@apr_file_t` | Канал, для которого мы устанавливаем timeout. |
| `timeout` | `apr_interval_time_t` | Значение timeout в микросекундах.  Значения < 0 означают вечное ожидание, 0 означает отсутствие ожидания вообще. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_timeout_set ( apr_file_t * thepipe , apr_interval_time_t timeout )
```

Установите значение timeout для канала или управляйте состоянием блокировки.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_pipe_timeout_set`](../fs.lm2#L440):**

```lm2
fs\apr\file_pipe_timeout_set(input_thepipe input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L778) · [apr_file_io.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L784)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6556b8497bfb4ee7"></a>
## `apr_file_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fptr` | `@apr_file_t` | Файл для записи. |
| `format` | `const_char_ptr` | string format |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APR_DECLARE_NONSTD ( int ) apr_file_printf ( apr_file_t * fptr , const char * format , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

Запишите string в файл, используя format printf. ... Значения, подставляемые в string format

**Результат:** Количество записанных byte

**Форма вызова `apr_file_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_file_io.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L836) · [apr_file_io.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L843)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dabc8e32d904d8aa"></a>
## `apr_file_putc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `char` | Персонаж, который нужно написать. |
| `thefile` | `@apr_file_t` | file descriptor для записи |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_putc ( char ch , apr_file_t * thefile )
```

Записать символ в указанный файл.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_putc`](../fs.lm2#L193):**

```lm2
fs\apr\file_putc(input_ch input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L560) · [apr_file_io.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L565)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8b179abc63941d00"></a>
## `apr_file_puts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | string для записи. |
| `thefile` | `@apr_file_t` | file descriptor для записи |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_puts ( const char * str , apr_file_t * thefile )
```

Запишите string в указанный файл.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_puts`](../fs.lm2#L393):**

```lm2
fs\apr\file_puts(input_str input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L592) · [apr_file_io.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L597)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7316e6875aa50689"></a>
## `apr_file_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor для чтения. |
| `buf` | `@` | buffer, в котором будут храниться данные. |
| `nbytes` | `@apr_size_t` | При вводе количество byte для чтения; при выходе — количество прочитанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_read ( apr_file_t * thefile , void * buf , apr_size_t * nbytes )
```

Считать данные из указанного файла. apr_file_read() прочитает указанное количество byte, но не больше. Если данных недостаточно для заполнения этого количества byte, считываются все доступные данные. Третий argument изменен, чтобы отразить количество прочитанных byte. Если char был возвращен в stream через ungetc, это будет первый возвращенный символ.

Невозможно прочитать оба byte и вернуть #APR_EOF или другую ошибку.  #APR_EINTR никогда не возвращается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_read`](../fs.lm2#L577):**

```lm2
fs\apr\file_read(input_thefile input_buf input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L436) · [apr_file_io.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L453)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_df6e4d6aaea5281c"></a>
## `apr_file_read_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor для чтения. |
| `buf` | `@` | buffer, в котором будут храниться данные. |
| `nbytes` | `apr_size_t` | Количество byte для чтения. |
| `bytes_read` | `@apr_size_t` | Если значение отличается от NULL, оно будет содержать количество прочитанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_read_full ( apr_file_t * thefile , void * buf , apr_size_t nbytes , apr_size_t * bytes_read )
```

Считайте данные из указанного файла, гарантируя, что buffer заполнен перед возвратом. apr_file_read_full() прочитает указанное количество byte, но не больше. Если данных недостаточно для заполнения этого количества byte, процесс/поток будет заблокирован до тех пор, пока они не станут доступны или не будет достигнут EOF. Если char был возвращен в поток через ungetc, это будет первый возвращенный символ.

Возможно чтение обоих byte и возврат ошибки.  А если *bytes_read меньше нбайт, возвращается сопутствующая ошибка _always_.

#APR_EINTR никогда не возвращается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_read_full`](../fs.lm2#L542):**

```lm2
fs\apr\file_read_full(input_thefile input_buf input_nbytes input_bytes_read)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L493) · [apr_file_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L513)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_70800fd3450d4b86"></a>
## `apr_file_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Полный путь к файлу (используя / во всех системах) |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_remove ( const char * path , apr_pool_t * pool )
```

Удалить указанный файл. Если файл открыт, он не будет удален, пока не будут закрыты все instance.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_remove`](../fs.lm2#L426):**

```lm2
fs\apr\file_remove(input_path input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L260) · [apr_file_io.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L267)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_03437c3735bb5f9b"></a>
## `apr_file_rename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from_path` | `const_char_ptr` | Полный путь к исходному файлу (с использованием / во всех системах) |
| `to_path` | `const_char_ptr` | Полный путь к новому файлу (используя / во всех системах) |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_rename ( const char * from_path , const char * to_path , apr_pool_t * pool )
```

Переименуйте указанный файл.

**Нативный результат:** `apr_status_t`.

предупреждение: если файл существует в новом месте, он будет перезаписан.  Перемещение файлов или каталогов между устройствами может оказаться невозможным.

**Форма вызова [`apr_file_rename`](../fs.lm2#L333):**

```lm2
fs\apr\file_rename(input_from_path input_to_path input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L269) · [apr_file_io.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L278)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12cbfb044421a2ec"></a>
## `apr_file_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor |
| `where` | `apr_seek_where_t` | Как переместить pointer, один из: |
| `offset` | `@apr_off_t` | offset, на которое перемещается pointer. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_seek ( apr_file_t * thefile , apr_seek_where_t where , apr_off_t * offset )
```

Переместить offset файла чтения/записи на указанный byte внутри файла. #APR_SET — установить offset на offset #APR_CUR — добавить offset к текущей позиции #APR_END — добавить offset к текущему размеру файла Третий argument изменяется и становится offset, на которое фактически переместился pointer.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_seek`](../fs.lm2#L470):**

```lm2
fs\apr\file_seek(input_thefile input_where input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L676) · [apr_file_io.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L687)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_27b8c0e3e4ff41ed"></a>
## `apr_file_setaside`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_file` | `@@apr_file_t` | pointer, в который нужно вернуть новый apr_file_t |
| `old_file` | `@apr_file_t` | Файл, который нужно переместить |
| `p` | `@apr_pool_t` | Пул, в который необходимо переместить descriptor |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_setaside ( apr_file_t * * new_file , apr_file_t * old_file , apr_pool_t * p )
```

Переместить указанный file descriptor в новый пул. В отличие от apr_file_dup2(), эта function не выполняет операцию OS dup() над базовым descriptor; он просто перемещает оболочку descriptor apr_file_t в новый пул. Новый пул не обязательно должен быть предком пула old_file. После вызова этой function old_file использовать нельзя.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_setaside`](../fs.lm2#L871):**

```lm2
fs\apr\file_setaside(input_new_file input_old_file input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L640) · [apr_file_io.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L651)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2eba101bfc2753c6"></a>
## `apr_file_sync`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor для синхронизации |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_sync ( apr_file_t * thefile )
```

Перенесите все измененные данные и метаданные файла на диск.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_sync`](../fs.lm2#L1112):**

```lm2
fs\apr\file_sync(input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L605) · [apr_file_io.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L609)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c74c947e0c5d767e"></a>
## `apr_file_trunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fp` | `@apr_file_t` | Файл, который нужно обрезать |
| `offset` | `apr_off_t` | offset, до которого необходимо выполнить усечение. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_trunc ( apr_file_t * fp , apr_off_t offset )
```

Усечь длину файла до указанного offset. offset файла для чтения/записи изменяется на offset.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_trunc`](../fs.lm2#L453):**

```lm2
fs\apr\file_trunc(input_fp input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L935) · [apr_file_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L941)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_077f3893eb90d63e"></a>
## `apr_file_ungetc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `char` | Персонаж, который нужно написать. |
| `thefile` | `@apr_file_t` | file descriptor для записи |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_ungetc ( char ch , apr_file_t * thefile )
```

Поместите символ обратно в указанный stream.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_ungetc`](../fs.lm2#L200):**

```lm2
fs\apr\file_ungetc(input_ch input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L574) · [apr_file_io.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L579)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bb8e3cd0d573fbdb"></a>
## `apr_file_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | Файл для разблокировки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_unlock ( apr_file_t * thefile )
```

Удалите все недействующие lock файла.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_unlock`](../fs.lm2#L1118):**

```lm2
fs\apr\file_unlock(input_thefile)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L800) · [apr_file_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L804)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bb33ed27d5708a6e"></a>
## `apr_file_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor, в который осуществляется запись. |
| `buf` | `const_void_ptr` | buffer, содержащий данные. |
| `nbytes` | `@apr_size_t` | При вводе количество записываемых byte; при выходе — количество записанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_write ( apr_file_t * thefile , const void * buf , apr_size_t * nbytes )
```

Записать данные в указанный файл. apr_file_write() будет записывать указанное количество byte, но не больше. Если OS не может записать столько byte, он запишет столько, сколько сможет. Третий argument изменен, чтобы отразить * количество записанных byte.

Возможна запись как byte, так и возврат ошибки.  #APR_EINTR никогда не возвращается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_write`](../fs.lm2#L507):**

```lm2
fs\apr\file_write(input_thefile input_buf input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L456) · [apr_file_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L471)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_defbdecafd6ab312"></a>
## `apr_file_write_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor, в который осуществляется запись. |
| `buf` | `const_void_ptr` | buffer, содержащий данные. |
| `nbytes` | `apr_size_t` | Количество byte для записи. |
| `bytes_written` | `@apr_size_t` | Если не NULL, установите количество записанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_write_full ( apr_file_t * thefile , const void * buf , apr_size_t nbytes , apr_size_t * bytes_written )
```

Запишите данные в указанный файл, гарантируя, что все данные записаны перед возвратом. apr_file_write_full() будет записывать указанное количество byte, но не больше. Если OS не может записать такое количество byte, процесс/thread будет заблокирован до тех пор, пока они не смогут быть записаны. Исключительная ошибка, такая как "out of space" или "pipe closed", завершится ошибкой.

Возможна запись как byte, так и возврат ошибки.  А если *bytes_written меньше нбайт, возвращается сопутствующая ошибка _always_.

#APR_EINTR никогда не возвращается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_write_full`](../fs.lm2#L490):**

```lm2
fs\apr\file_write_full(input_thefile input_buf input_nbytes input_bytes_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L517) · [apr_file_io.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L537)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3886f11bc50ef52a"></a>
## `apr_file_writev`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor, в который осуществляется запись. |
| `vec` | `@const_struct_iovec` | array, из которого берутся данные для записи в файл. |
| `nvec` | `apr_size_t` | Количество элементов в array struct iovec. Оно должно быть меньше #APR_MAX_IOVEC_SIZE.  В противном случае function завершится с ошибкой #APR_EINVAL. |
| `nbytes` | `@apr_size_t` | Количество записанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_writev ( apr_file_t * thefile , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )
```

Записать данные из array iovec в указанный файл. Возможна запись как byte, так и возврат ошибки. #APR_EINTR никогда не возвращается.

apr_file_writev() доступен, даже если базовая операционная система не поддерживает writev().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_writev`](../fs.lm2#L642):**

```lm2
fs\apr\file_writev(input_thefile input_vec input_nvec input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L474) · [apr_file_io.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L489)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_263aea955ed78401"></a>
## `apr_file_writev_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_file_t` | file descriptor, в который осуществляется запись. |
| `vec` | `@const_struct_iovec` | array, из которого берутся данные для записи в файл. |
| `nvec` | `apr_size_t` | Количество элементов в array struct iovec. Оно должно быть меньше #APR_MAX_IOVEC_SIZE.  В противном случае function завершится с ошибкой #APR_EINVAL. |
| `nbytes` | `@apr_size_t` | Количество записанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_writev_full ( apr_file_t * thefile , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )
```

Запишите данные из array iovec в указанный файл, гарантируя, что все данные записаны перед возвратом. apr_file_writev_full() доступен, даже если базовая операционная система не поддерживает writev().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_file_writev_full`](../fs.lm2#L653):**

```lm2
fs\apr\file_writev_full(input_thefile input_vec input_nvec input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L543) · [apr_file_io.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L556)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b1a5a55affbcff30"></a>
## `apr_filepath_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `@int` | указывает на переменную, которая получает flag стиля кодирования |
| `p` | `@apr_pool_t` | пул для выделения любого рабочего storage |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_encoding ( int * style , apr_pool_t * p )
```

Определите кодировку, используемую внутри function FilePath. Используйте apr_os_locale_encoding() и/или apr_os_default_encoding(), чтобы получить имя кодировки пути, если оно не UTF-8..

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_encoding`](../fs.lm2#L744):**

```lm2
fs\apr\filepath_encoding(input_style input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L412) · [apr_file_info.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L419)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f433b74409a52857"></a>
## `apr_filepath_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `@@char` | возвращена string пути по умолчанию |
| `flags` | `apr_int32_t` | необязательный flag APR_FILEPATH_NATIVE для получения пути к файлу по умолчанию в собственном format ОС. |
| `p` | `@apr_pool_t` | пул для выделения string пути по умолчанию из |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_get ( char * * path , apr_int32_t flags , apr_pool_t * p )
```

Вернуть путь к файлу по умолчанию (для относительных имен файлов)

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_get`](../fs.lm2#L993):**

```lm2
fs\apr\filepath_get(input_path input_flags input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L386) · [apr_file_info.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L393)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ffb64ba2016ab025"></a>
## `apr_filepath_list_merge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `liststr` | `@@char` | возвращенный путь поиска; может быть NULL, если `pathelts` пуст |
| `pathelts` | `@apr_array_header_t` | компоненты пути поиска |
| `p` | `@apr_pool_t` | пул для выделения пути поиска из |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_list_merge ( char * * liststr , apr_array_header_t * pathelts , apr_pool_t * p )
```

Объединить список компонентов пути поиска в один путь поиска. string emtpy в исходном array игнорируются. разделитель путей в `liststr` зависит от системы; например, ':' в Unix, ';' в Windows и т. д.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_list_merge`](../fs.lm2#L1031):**

```lm2
fs\apr\filepath_list_merge(input_liststr input_pathelts input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L373) · [apr_file_info.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L382)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9095b6d45911e65b"></a>
## `apr_filepath_list_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathelts` | `@@apr_array_header_t` | возвращаемые компоненты пути поиска |
| `liststr` | `const_char_ptr` | путь поиска (например, <tt>getenv("PATH")</tt>) |
| `p` | `@apr_pool_t` | пул для выделения компонентов array и пути из |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_list_split ( apr_array_header_t * * pathelts , const char * liststr , apr_pool_t * p )
```

Разделение пути поиска на отдельные компоненты. Пустые компоненты пути не становятся частью `pathelts.`. Разделитель путей в `liststr` зависит от системы; например, ':' в Unix, ';' в Windows и т. д.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_list_split`](../fs.lm2#L775):**

```lm2
fs\apr\filepath_list_split(input_pathelts input_liststr input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L360) · [apr_file_info.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L369)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d5706720145d03e1"></a>
## `apr_filepath_merge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpath` | `@@char` | объединенные пути вернулись |
| `rootpath` | `const_char_ptr` | путь к корневому файлу (NULL использует текущий рабочий путь) |
| `addpath` | `const_char_ptr` | путь, который нужно добавить к корневому пути |
| `flags` | `apr_int32_t` | желаемые правила APR_FILEPATH_, которые будут применяться при слиянии |
| `p` | `@apr_pool_t` | пул для выделения новой string пути |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_merge ( char * * newpath , const char * rootpath , const char * addpath , apr_int32_t flags , apr_pool_t * p )
```

Объедините дополнительный путь к файлу с ранее обработанным корневым путем, если задан flag APR_FILEPATH_TRUENAME, а путь добавления содержит подстановочные знаки ('*', '?') на платформах, которые не поддерживают такие символы в именах файлов, пути будут объединены, но код результата будет APR_EPATHWILD, и все последующие сегменты не будут отражать истинные имена файлов, включая подстановочные знаки и последующие сегменты.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_merge`](../fs.lm2#L1015):**

```lm2
fs\apr\filepath_merge(input_newpath input_rootpath input_addpath input_flags input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L341) · [apr_file_info.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L354)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f37ebe768a936a24"></a>
## `apr_filepath_name_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pathname` | `const_char_ptr` | Путь к получению последнего элемента |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_filepath_name_get ( const char * pathname )
```

вернуть последний элемент пути

Например:
"/foo/bar/gum"    -> "gum"
"/foo/bar/gum/"   -> ""
"gum"             -> "gum"
"bs\\path\\stuff" -> "stuff"

**Результат:** последний элемент пути

**Форма вызова [`apr_filepath_name_get`](../text.lm2#L202):**

```lm2
text\apr\filepath_name_get(input_pathname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_lib.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L71) · [apr_lib.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fe4c4aa63578b8c6"></a>
## `apr_filepath_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rootpath` | `const_char_ptr_ptr` | путь к корневому файлу, возвращенный с помощью APR_SUCCESS или APR_EINCOMPLETE |
| `filepath` | `const_char_ptr_ptr` | путь для анализа его корневого компонента |
| `flags` | `apr_int32_t` | желаемые правила для применения, от  APR_FILEPATH_NATIVE Использовать собственные разделители путей (например, '\' в Win32) APR_FILEPATH_TRUENAME Проверяет наличие корня и делает его правильным. |
| `p` | `@apr_pool_t` | пул для выделения новой string пути |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_root ( const char * * rootpath , const char * * filepath , apr_int32_t flags , apr_pool_t * p )
```

Извлеките корневой путь из заданного пути к файлу при возврате, путь к файлу указывает на первый некорневой символ в данном пути к файлу. В простейшем примере при заданном пути к файлу "/foo" возвращается корневой путь "/", а путь к файлу указывает на "foo". Это гораздо сложнее на других платформах, которые канонизируют корневую форму до согласованного format с учетом flag APR_FILEPATH_TRUENAME, а также проверяют достоверность этого корня (например, что диск d:/ или сетевой ресурс //machine/foovol/). function возвращает APR_ERELATIVE, если путь к файлу не является корневым (ошибка), APR_EINCOMPLETE, если корневой путь неоднозначен (но потенциально законен, например, "/" в Windows является неполным, поскольку не указана буква диска), или APR_EBADPATH, если корень просто недействителен. APR_SUCCESS возвращается, если путь к файлу является абсолютным.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_root`](../fs.lm2#L354):**

```lm2
fs\apr\filepath_root(input_rootpath input_filepath input_flags input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L313) · [apr_file_info.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L336)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1ec7bf2314b39b02"></a>
## `apr_filepath_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | возвращен путь по умолчанию |
| `p` | `@apr_pool_t` | пул для выделения любого рабочего storage |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_set ( const char * path , apr_pool_t * p )
```

Установите путь к файлу по умолчанию (для относительных имен файлов)

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_filepath_set`](../fs.lm2#L406):**

```lm2
fs\apr\filepath_set(input_path input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L396) · [apr_file_info.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L401)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c503ed2843a35086"></a>
## `apr_fnmatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const_char_ptr` | Образец, которому соответствует |
| `strings` | `const_char_ptr` | string, которую мы пытаемся сопоставить |
| `flags` | `int` | flag для использования в матче.  Побитовый OR из:  APR_FNM_NOESCAPE Отключить экранирование обратной косой черты APR_FNM_PATHNAME Косая черта должна соответствовать косой черте APR_FNM_PERIOD Точка должна соответствовать точке APR_FNM_CASE_BLIND Сравнивать символы без учета регистра. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_fnmatch ( const char * pattern , const char * strings , int flags )
```

Попробуйте сопоставить string с заданным шаблоном, верните APR_SUCCESS, если соответствует, иначе верните APR_FNM_NOMATCH. Обратите внимание, что не существует такого понятия, как незаконный шаблон.

Если все flag не установлены, шаблон интерпретируется следующим образом:

PATTERN: обратная косая черта, за которой следует любой символ, включая еще одну обратную косую черту.
MATCHES: Именно этот персонаж.

PATTERN: ?
MATCHES: Любой одиночный символ.

PATTERN: *
MATCHES: Любая последовательность из нуля или более символов. (Обратите внимание, что несколько
*s в строке эквивалентны единице.)

PATTERN: Любой символ, кроме \?*[ или \ в конце шаблона. MATCHES: Именно этот символ. (С учетом регистра.)

PATTERN: [за которым следует описание class, а затем ] MATCHES: один символ, описываемый описанием class.
(Никогда не совпадает, если описание class доходит до конца строки без символа ].) Если первым символом описания class является ^ или !, смысл описания меняется на противоположный.  Остальная часть описания class представляет собой список отдельных символов или пар символов, разделенных знаком -. Перед любым из этих символов может стоять обратная косая черта, которая игнорируется; это позволяет вам использовать символы ] и - в class символов, а также ^ и ! в начале.  Шаблон соответствует одному символу, если он является одним из перечисленных символов или попадает в один из перечисленных диапазонов (включительно, с учетом регистра).  Диапазоны, в которых первый символ больше второго, допустимы, но никогда не совпадают. Краевые случаи: [] никогда не соответствует, а [^] и [!] всегда совпадают, не потребляя символ.

Обратите внимание, что эти шаблоны пытаются найти всю строку, а не просто найти подстроку, соответствующую шаблону.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_fnmatch`](../text.lm2#L318):**

```lm2
text\apr\fnmatch(input_pattern input_strings input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_fnmatch.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L65) · [apr_fnmatch.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_02268407ea42fabc"></a>
## `apr_fnmatch_test`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const_char_ptr` | Шаблон для поиска глобальных символов. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_fnmatch_test ( const char * pattern )
```

Определите, является ли данный шаблон регулярным выражением.

**Результат:** ненулевое значение, если в шаблоне есть какие-либо символы-шарики

**Форма вызова [`apr_fnmatch_test`](../text.lm2#L213):**

```lm2
text\apr\fnmatch_test(input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_fnmatch.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L123) · [apr_fnmatch.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_83f41cb3509e3af4"></a>
## `apr_generate_random_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@uchar` | buffer для заполнения случайными byte |
| `length` | `apr_size_t` | Длина buffer в byte |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_generate_random_bytes ( unsigned char * buf , apr_size_t length )
```

Генерировать случайные byte.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_generate_random_bytes`](../os.lm2#L1405):**

```lm2
os\apr\generate_random_bytes(input_buf input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_general.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L236) · [apr_general.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L241)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e8566fa2a5ac576"></a>
## `apr_gethostname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | buffer для хранения имени хоста. |
| `len` | `int` | Максимальная длина имени хоста, которая может быть сохранена в предоставленном buffer.  Рекомендуемая длина: APRMAXHOSTLEN + 1.. |
| `cont` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gethostname ( char * buf , int len , apr_pool_t * cont )
```

Получить имя текущей машины. Если buffer недостаточно велик, будет возвращена ошибка.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_gethostname`](../net.lm2#L670):**

```lm2
net\apr\gethostname(input_buf input_len input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L519) · [apr_network_io.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e2d93950766f3614"></a>
## `apr_getnameinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hostname` | `@@char` | Имя хоста. |
| `sa` | `@apr_sockaddr_t` | apr_sockaddr_t. |
| `flags` | `apr_int32_t` | Специальные flag обработки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getnameinfo ( char * * hostname , apr_sockaddr_t * sa , apr_int32_t flags )
```

Найдите имя хоста по apr_sockaddr_t. Результаты могут значительно различаться на разных платформах при обработке address socket с подстановочными знаками.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_getnameinfo`](../net.lm2#L844):**

```lm2
net\apr\getnameinfo(input_hostname input_sa input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L471) · [apr_network_io.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb3298ea05feb940"></a>
## `apr_getopt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `os` | `@apr_getopt_t` | structure apr_opt_t, возвращаемая функцией apr_getopt_init(). |
| `opts` | `const_char_ptr` | string символов, являющаяся допустимыми параметрами программы.  Символы, за которыми следует ":", должны иметь связанную опцию. |
| `option_ch` | `@char` | Следующий вариант символа проанализирован |
| `option_arg` | `const_char_ptr_ptr` | argument, следующий за символом опции: |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getopt ( apr_getopt_t * os , const char * opts , char * option_ch , const char * * option_arg )
```

Разберите параметры, инициализированные apr_getopt_init().

**Результат:** При выходе есть четыре потенциальных значения статуса. Они:

APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

**Форма вызова [`apr_getopt`](../text.lm2#L501):**

```lm2
text\apr\getopt(input_os input_opts input_option_ch input_option_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_getopt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L106) · [apr_getopt.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2d9d7b53a30c3592"></a>
## `apr_getopt_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `os` | `@@apr_getopt_t` | structure параметров, созданная для apr_getopt(). |
| `cont` | `@apr_pool_t` | Бассейн для работы |
| `argc` | `int` | Количество argument для анализа |
| `argv` | `const_char_ptr_const_ptr` | array argument для анализа |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getopt_init ( apr_getopt_t * * os , apr_pool_t * cont , int argc , const char * const * argv )
```

Инициализируйте argument для анализа с помощью apr_getopt(). argument 3 и 4 чаще всего представляют собой argc и argv из main(argc, argv). Параметр (*os)->errfn инициализируется значением fprintf(stderr..., но может быть переопределен.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_getopt_init`](../text.lm2#L1217):**

```lm2
text\apr\getopt_init(input_os input_cont input_argc input_argv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_getopt.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L94) · [apr_getopt.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0c1366c721fc4af2"></a>
## `apr_getopt_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `os` | `@apr_getopt_t` | structure apr_getopt_t, созданная apr_getopt_init(). |
| `opts` | `@const_apr_getopt_option_t` | pointer на список structure apr_getopt_option_t, который можно инициализировать с помощью { "name", optch, has_args }.  has_args не равен нулю, если опция требует argument.  structure со значением optch 0 завершает список. |
| `option_ch` | `@int` | Получает значение "optch" из structure apr_getopt_option_t, соответствующей следующему сопоставленному параметру. |
| `option_arg` | `const_char_ptr_ptr` | Получает argument, следующий за опцией, если таковая имеется. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getopt_long ( apr_getopt_t * os , const apr_getopt_option_t * opts , int * option_ch , const char * * option_arg )
```

Анализируйте параметры, инициализированные функцией apr_getopt_init(), принимая длинные параметры, начинающиеся с "--", в дополнение к односимвольным параметрам, начинающимся с "-".

**Результат:** При выходе есть четыре потенциальных значения статуса.   Они:

APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

Когда возвращается APR_SUCCESS, os->ind возвращает index первого argument, не являющегося опцией.  В случае ошибки сообщение будет выведено на стандартный вывод, если для параметра os->err установлено значение 0.  Если для os->interleave установлено ненулевое значение, параметры могут идти после argument, а os->argv будет переставлен так, чтобы в конце оставались argument, не являющиеся параметрами (исходный argv не затрагивается).

**Форма вызова [`apr_getopt_long`](../text.lm2#L528):**

```lm2
text\apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_getopt.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L125) · [apr_getopt.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ff63549b30fa3571"></a>
## `apr_getservbyname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sockaddr` | `@apr_sockaddr_t` | apr_sockaddr_t, для которого будет установлен порт. |
| `servname` | `const_char_ptr` | Название услуги, которую вы хотите использовать |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getservbyname ( apr_sockaddr_t * sockaddr , const char * servname )
```

Учитывая apr_sockaddr_t и имя службы, установите порт для службы.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_getservbyname`](../net.lm2#L247):**

```lm2
net\apr\getservbyname(input_sockaddr input_servname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L812) · [apr_network_io.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L817)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_af828884b3263df4"></a>
## `apr_gid_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `apr_gid_t` | Один гид для тестирования |
| `right` | `apr_gid_t` | Еще один гид для тестирования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gid_compare ( apr_gid_t left , apr_gid_t right )
```

Сравните два идентификатора группы на предмет равенства. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Результат:** APR_SUCCESS, если structure apr_gid_t идентифицируют одну и ту же группу, APR_EMISMATCH, если нет, APR_BADARG, если apr_gid_t недействителен.

**Форма вызова [`apr_gid_compare`](../os.lm2#L77):**

```lm2
os\apr\gid_compare(input_left input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L136) · [apr_user.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bed8b3e6db7ab4d"></a>
## `apr_gid_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `groupid` | `@apr_gid_t` | pointer на идентификатор группы (на выходе) |
| `groupname` | `const_char_ptr` | Название группы для поиска |
| `p` | `@apr_pool_t` | Пул, из которого можно выделить string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gid_get ( apr_gid_t * groupid , const char * groupname , apr_pool_t * p )
```

Получить идентификатор группы для указанного имени группы. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_gid_get`](../os.lm2#L556):**

```lm2
os\apr\gid_get(input_groupid input_groupname input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L126) · [apr_user.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dac79a01a564236f"></a>
## `apr_gid_name_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `groupname` | `@@char` | pointer на новую string, содержащую имя группы (на выходе) |
| `groupid` | `apr_gid_t` | Идентификатор группы |
| `p` | `@apr_pool_t` | Пул, из которого можно выделить string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gid_name_get ( char * * groupname , apr_gid_t groupid , apr_pool_t * p )
```

Получить имя группы для указанного идентификатора группы. Эта function доступна, только если определен APR_HAS_USER.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_gid_name_get`](../os.lm2#L1348):**

```lm2
os\apr\gid_name_get(input_groupname input_groupid input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L116) · [apr_user.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L123)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f694402fb04517e4"></a>
## `apr_global_mutex_child_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@@apr_global_mutex_t` | Недавно вновь открытая structure mutex. |
| `fname` | `const_char_ptr` | Имя файла, которое будет использоваться, если этого требует механизм mutex.  Этот argument всегда должен быть предоставлен.  Код mutex сам определит, следует ли его использовать.  Это имя файла должно быть тем же, которое было передано в apr_global_mutex_create(). |
| `pool` | `@apr_pool_t` | Бассейн для работы. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_child_init ( apr_global_mutex_t * * mutex , const char * fname , apr_pool_t * pool )
```

Повторно откройте mutex в дочернем процессе. Эту function необходимо вызывать для обеспечения переносимости, даже если базовый механизм lock этого не требует.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_global_mutex_child_init`](../os.lm2#L9312):**

```lm2
os\thread\apr\global_mutex_child_init(input_mutex input_fname input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L81) · [apr_global_mutex.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L92)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_24327330ee56849b"></a>
## `apr_global_mutex_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@@apr_global_mutex_t` | адрес memory, где будет храниться вновь созданный mutex. |
| `fname` | `const_char_ptr` | Имя файла, которое будет использоваться, если этого требует механизм lock.  Этот argument всегда должен быть предоставлен.  Код lock сам определит, следует ли его использовать. |
| `mech` | `apr_lockmech_e` | Механизм, используемый для межпроцессной lock, если таковая имеется; один из  APR_LOCK_FCNTL APR_LOCK_FLOCK APR_LOCK_SYSVSEM APR_LOCK_POSIXSEM APR_LOCK_PROC_PTHREAD APR_LOCK_DEFAULT     выберите механизм по умолчанию для платформы. APR_LOCK_DEFAULT_TIMED выберите механизм синхронизации по умолчанию. |
| `pool` | `@apr_pool_t` | пул, из которого следует выделить mutex. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_create ( apr_global_mutex_t * * mutex , const char * fname , apr_lockmech_e mech , apr_pool_t * pool )
```

Создайте и инициализируйте mutex, который можно использовать для синхронизации процессов и thread. Примечание. Использование этого API требует значительных накладных расходов, если требуется только взаимное исключение между процессами или thread. См. apr_proc_mutex.h и apr_thread_mutex.h для более специализированных процедур lock.

**Нативный результат:** `apr_status_t`.

предупреждение: проверьте, что APR_HAS_foo_SERIALIZE определяет, поддерживает ли платформа APR_LOCK_foo.  Портативным является только APR_LOCK_DEFAULT.

**Форма вызова [`apr_global_mutex_create`](../os.lm2#L9294):**

```lm2
os\thread\apr\global_mutex_create(input_mutex input_fname input_mech input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L51) · [apr_global_mutex.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L76)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_adc78b75b2e28bfe"></a>
## `apr_global_mutex_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex для уничтожения. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_destroy ( apr_global_mutex_t * mutex )
```

Уничтожьте mutex и освободите memory, связанную с lock.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_global_mutex_destroy`](../os.lm2#L9728):**

```lm2
os\thread\apr\global_mutex_destroy(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L130) · [apr_global_mutex.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L134)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_effb615d036cda06"></a>
## `apr_global_mutex_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex, на котором необходимо получить lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_lock ( apr_global_mutex_t * mutex )
```

Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_global_mutex_lock`](../os.lm2#L9735):**

```lm2
os\thread\apr\global_mutex_lock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L97) · [apr_global_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L102)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0dca1ba254f0e266"></a>
## `apr_global_mutex_lockfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | Объект межпроцессного или глобального мьютекса APR, нативная блокировка либо файл блокировки которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_global_mutex_lockfile ( apr_global_mutex_t * mutex )
```

Возвращает имя файла lock для mutex или NULL, если mutex не использует файл lock.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_global_mutex_lockfile`](../os.lm2#L9759):**

```lm2
os\thread\apr\global_mutex_lockfile(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L136) · [apr_global_mutex.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L140)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67d5333986d167b6"></a>
## `apr_global_mutex_mech`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex, из которого нужно получить механизм. |

**Тип результата LMX:** `apr_lockmech_e`.

```c
APR_DECLARE ( apr_lockmech_e ) apr_global_mutex_mech ( apr_global_mutex_t * mutex )
```

Получите механизм mutex, связанный с фактическим method, используемым для базового apr_proc_mutex_t.

**Нативный результат:** `apr_lockmech_e`.

**Форма вызова [`apr_global_mutex_mech`](../os.lm2#L9718):**

```lm2
os\thread\apr\global_mutex_mech(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L142) · [apr_global_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L147)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e700231df22454ca"></a>
## `apr_global_mutex_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex, из которого нужно получить имя механизма. |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_global_mutex_name ( apr_global_mutex_t * mutex )
```

Получите имя механизма mutex, поскольку оно относится к фактическому method, используемому для базового apr_proc_mutex_t.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_global_mutex_name`](../os.lm2#L9766):**

```lm2
os\thread\apr\global_mutex_name(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L149) · [apr_global_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L154)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_11510d4af85e2399"></a>
## `apr_global_mutex_timedlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex, на котором необходимо попытаться получить lock. |
| `timeout` | `apr_interval_time_t` | относительный timeout (микросекунды). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_timedlock ( apr_global_mutex_t * mutex , apr_interval_time_t timeout )
```

Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

**Нативный результат:** `apr_status_t`.

Примечание. Отрицательный или нулевой timeout означает немедленную попытку, возвращающую APR_TIMEUP без lock, если lock уже получена.

**Форма вызова [`apr_global_mutex_timedlock`](../os.lm2#L8754):**

```lm2
os\thread\apr\global_mutex_timedlock(input_mutex input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L113) · [apr_global_mutex.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L121)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_71e3667a6b2b301f"></a>
## `apr_global_mutex_trylock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex, на котором необходимо попытаться получить lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_trylock ( apr_global_mutex_t * mutex )
```

Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_global_mutex_trylock`](../os.lm2#L9743):**

```lm2
os\thread\apr\global_mutex_trylock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L104) · [apr_global_mutex.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L111)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e94506c0fe66291d"></a>
## `apr_global_mutex_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | mutex, из которого снимается lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_unlock ( apr_global_mutex_t * mutex )
```

Снимите lock данного mutex.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_global_mutex_unlock`](../os.lm2#L9749):**

```lm2
os\thread\apr\global_mutex_unlock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_global_mutex.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L124) · [apr_global_mutex.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L128)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ae0e1cb0f7483546"></a>
## `apr_hash_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@apr_hash_t` | hash table |

```c
APR_DECLARE ( void ) apr_hash_clear ( apr_hash_t * ht )
```

Очистите все пары ключ/значение в hash table.

**Нативный результат:** `void`.

**Форма вызова [`apr_hash_clear`](../seq.lm2#L697):**

```lm2
seq\apr\hash_clear(input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L198) · [apr_hash.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L202)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8040cde72831c5c5"></a>
## `apr_hash_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул, из которого будет выделена новая hash table |
| `h` | `@const_apr_hash_t` | hash table для клонирования |

**Тип результата LMX:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_copy ( apr_pool_t * pool , const apr_hash_t * h )
```

Сделать копию hash table. Делает неглубокую копию.

**Результат:** Только что созданная hash table

**Форма вызова [`apr_hash_copy`](../seq.lm2#L365):**

```lm2
seq\apr\hash_copy(input_pool input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L89) · [apr_hash.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L96)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3abbbeae1e474cb4"></a>
## `apr_hash_count`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@apr_hash_t` | hash table |

**Тип результата LMX:** `uint`.

```c
APR_DECLARE ( unsigned int ) apr_hash_count ( apr_hash_t * ht )
```

Получите количество пар ключ/значение в hash table.

**Результат:** Количество пар ключ/значение в hash table.

**Форма вызова [`apr_hash_count`](../seq.lm2#L688):**

```lm2
seq\apr\hash_count(input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L191) · [apr_hash.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_72cffc27c1115af5"></a>
## `apr_hash_do`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `comp` | `@apr_hash_do_callback_fn_t` | function для запуска |
| `rec` | `@` | Данные, которые необходимо передать в качестве первого argument function. |
| `ht` | `@const_apr_hash_t` | hash table для перебора |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_hash_do ( apr_hash_do_callback_fn_t * comp , void * rec , const apr_hash_t * ht )
```

Выполните итерацию по hash table, запустив предоставленную function один раз для каждого элемента hash table. function `comp` будет вызываться для каждого элемента hash table.

**Результат:** FALSE, если одна из итераций comp() вернула ноль; TRUE, если все итерации вернули ненулевое значение.

см.: apr_hash_do_callback_fn_t

**Форма вызова [`apr_hash_do`](../seq.lm2#L182):**

```lm2
seq\apr\hash_do(input_comp input_rec input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L257) · [apr_hash.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L269)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4d92d2fd83c6a60e"></a>
## `apr_hash_first`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для размещения iterator apr_hash_index_t. Если этот пул — NULL, то используется внутренний непотокобезопасный iterator. |
| `ht` | `@apr_hash_t` | hash table |

**Тип результата LMX:** `@apr_hash_index_t`.

```c
APR_DECLARE ( apr_hash_index_t * ) apr_hash_first ( apr_pool_t * p , apr_hash_t * ht )
```

Начните перебирать записи в hash table. Нет ограничений на добавление или удаление записей хеша во время итерации (хотя результаты могут быть непредсказуемыми, если только вы не удалите текущую запись), и одновременно может выполняться несколько итераций.

Пример:

**Результат:** Состояние итерации

**Пример из документации:**

```c
int sum_values(apr_pool_t *p, apr_hash_t *ht)
{
    apr_hash_index_t *hi;
    void *val;
    int sum = 0;
    for (hi = apr_hash_first(p, ht); hi; hi = apr_hash_next(hi)) {
        apr_hash_this(hi, NULL, NULL, &val);
        sum += *(int *)val;
    }
    return sum;
}
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`apr_hash_first`](../seq.lm2#L293):**

```lm2
seq\apr\hash_first(input_p input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L121) · [apr_hash.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L148)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ca121922ef57bf4f"></a>
## `apr_hash_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@apr_hash_t` | hash table |
| `key` | `const_void_ptr` | pointer на ключ |
| `klen` | `apr_ssize_t` | Длина ключа. Может быть APR_HASH_KEY_STRING, чтобы использовать длину string. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_hash_get ( apr_hash_t * ht , const void * key , apr_ssize_t klen )
```

Найдите значение, связанное с ключом, в hash table.

**Результат:** Возвращает NULL, если ключ отсутствует.

**Форма вызова [`apr_hash_get`](../seq.lm2#L215):**

```lm2
seq\apr\hash_get(input_ht input_key input_klen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L111) · [apr_hash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_beac14c3a147531e"></a>
## `apr_hash_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул, из которого будет выделена hash table |

**Тип результата LMX:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_make ( apr_pool_t * pool )
```

Создайте hash table.

**Результат:** Только что созданная hash table

**Форма вызова [`apr_hash_make`](../seq.lm2#L709):**

```lm2
seq\apr\hash_make(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L73) · [apr_hash.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L78)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f5b411137a6b1ad1"></a>
## `apr_hash_make_custom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул, из которого будет выделена hash table |
| `hash_func` | `apr_hashfunc_t` | Пользовательская хэш-function. |

**Тип результата LMX:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_make_custom ( apr_pool_t * pool , apr_hashfunc_t hash_func )
```

Создайте hash table с собственной хеш-function.

**Результат:** Только что созданная hash table

**Форма вызова [`apr_hash_make_custom`](../seq.lm2#L246):**

```lm2
seq\apr\hash_make_custom(input_pool input_hash_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L80) · [apr_hash.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L86)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_54ec0da7d783f923"></a>
## `apr_hash_merge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, который будет использоваться для новой hash table. |
| `h1` | `@const_apr_hash_t` | Первая из таблиц для слияния |
| `h2` | `@const_apr_hash_t` | Вторая из таблиц для объединения |
| `merger` | `apr_hash_merge_merger_callback` | callback для объединения значений или NULL для переопределения значений из h1 значений из h2 (та же семантика, что и у apr_hash_overlay()). |
| `data` | `const_void_ptr` | Данные клиента для передачи в function слияния |

**Тип результата LMX:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_merge ( apr_pool_t * p , const apr_hash_t * h1 , const apr_hash_t * h2 , void * ( * merger ) ( apr_pool_t * p , const void * key , apr_ssize_t klen , const void * h1_val , const void * h2_val , const void * data ) , const void * data )
```

Объедините две hash table в одну новую hash table. Если один и тот же ключ присутствует в обеих таблицах, вызовите предоставленную function слияния, чтобы создать объединенное значение для ключа в новой таблице. Обе hash table должны использовать одну и ту же хеш-function.

**Результат:** Новая hash table, содержащая все данные из двух переданных

**Форма вызова [`apr_hash_merge`](../seq.lm2#L406):**

```lm2
seq\apr\hash_merge(input_p input_h1 input_h2 input_merger input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L217) · [apr_hash.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L231)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ed19e17ca820ddc0"></a>
## `apr_hash_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hi` | `@apr_hash_index_t` | Состояние итерации |

**Тип результата LMX:** `@apr_hash_index_t`.

```c
APR_DECLARE ( apr_hash_index_t * ) apr_hash_next ( apr_hash_index_t * hi )
```

Продолжайте перебирать записи в hash table.

**Результат:** pointer на обновленное состояние итерации.  NULL, если записей больше нет.

**Форма вызова [`apr_hash_next`](../seq.lm2#L643):**

```lm2
seq\apr\hash_next(input_hi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L150) · [apr_hash.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L156)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f9f4864d3b10d2f9"></a>
## `apr_hash_overlay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, который будет использоваться для новой hash table. |
| `overlay` | `@const_apr_hash_t` | Таблица, добавляемая к исходной таблице |
| `base` | `@const_apr_hash_t` | Таблица, представляющая начальные значения новой таблицы. |

**Тип результата LMX:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_overlay ( apr_pool_t * p , const apr_hash_t * overlay , const apr_hash_t * base )
```

Объедините две hash table в одну новую hash table. Значения наложенного хеша переопределяют значения базового, если оба имеют один и тот же ключ. Обе hash table должны использовать одну и ту же хеш-function.

**Результат:** Новая hash table, содержащая все данные из двух переданных

**Форма вызова [`apr_hash_overlay`](../seq.lm2#L382):**

```lm2
seq\apr\hash_overlay(input_p input_overlay input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L204) · [apr_hash.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L213)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7b5b408b917fc627"></a>
## `apr_hash_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ht` | `@apr_hash_t` | hash table |
| `key` | `const_void_ptr` | pointer на ключ |
| `klen` | `apr_ssize_t` | Длина ключа. Может быть APR_HASH_KEY_STRING, чтобы использовать длину string. |
| `val` | `const_void_ptr` | Значение, связанное с ключом |

```c
APR_DECLARE ( void ) apr_hash_set ( apr_hash_t * ht , const void * key , apr_ssize_t klen , const void * val )
```

Свяжите значение с ключом в hash table. Если значение равно NULL, запись хеша удаляется. Ключ хранится как есть, поэтому срок его действия должен быть не меньше срока действия пула hash table.

**Нативный результат:** `void`.

**Форма вызова [`apr_hash_set`](../seq.lm2#L232):**

```lm2
seq\apr\hash_set(input_ht input_key input_klen input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L99) · [apr_hash.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L108)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_169e0646294fbf4d"></a>
## `apr_hash_this`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hi` | `@apr_hash_index_t` | Состояние итерации |
| `key` | `const_void_ptr_ptr` | Возвращает pointer на pointer на ключ. |
| `klen` | `@apr_ssize_t` | Возвращаемый pointer длины ключа. |
| `val` | `@@` | pointer возврата для связанного значения. |

```c
APR_DECLARE ( void ) apr_hash_this ( apr_hash_index_t * hi , const void * * key , apr_ssize_t * klen , void * * val )
```

Получите сведения о текущей записи из состояния итерации. pointer возврата должны указывать на переменную, которой будут присвоены соответствующие данные, или они могут иметь вид NULL, если данные не представляют интереса.

**Нативный результат:** `void`.

**Форма вызова [`apr_hash_this`](../seq.lm2#L199):**

```lm2
seq\apr\hash_this(input_hi input_key input_klen input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L158) · [apr_hash.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_45b03df6b0cd8b54"></a>
## `apr_hash_this_key`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hi` | `@apr_hash_index_t` | Состояние итерации |

**Тип результата LMX:** `const_void_ptr`.

```c
APR_DECLARE ( const void * ) apr_hash_this_key ( apr_hash_index_t * hi )
```

Получите ключ текущей записи из состояния итерации.

**Результат:** pointer на ключ

**Форма вызова [`apr_hash_this_key`](../seq.lm2#L665):**

```lm2
seq\apr\hash_this_key(input_hi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L170) · [apr_hash.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7c0ae68a74e0cf63"></a>
## `apr_hash_this_key_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hi` | `@apr_hash_index_t` | Состояние итерации |

**Тип результата LMX:** `apr_ssize_t`.

```c
APR_DECLARE ( apr_ssize_t ) apr_hash_this_key_len ( apr_hash_index_t * hi )
```

Получите длину ключа текущей записи из состояния итерации.

**Результат:** Длина ключа

**Форма вызова [`apr_hash_this_key_len`](../seq.lm2#L654):**

```lm2
seq\apr\hash_this_key_len(input_hi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L177) · [apr_hash.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e08e2974b22f92b6"></a>
## `apr_hash_this_val`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hi` | `@apr_hash_index_t` | Состояние итерации |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_hash_this_val ( apr_hash_index_t * hi )
```

Получите значение текущей записи из состояния итерации.

**Результат:** pointer на значение

**Форма вызова [`apr_hash_this_val`](../seq.lm2#L676):**

```lm2
seq\apr\hash_this_val(input_hi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L184) · [apr_hash.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d934674398779f9b"></a>
## `apr_hashfunc_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const_char_ptr` | Байты ключа для вычисления стандартного хеша APR. † |
| `klen` | `@apr_ssize_t` | Длина ключа в байтах; APR_HASH_KEY_STRING запрашивает определение длины строки и заменяется найденной длиной. † |

**Тип результата LMX:** `uint`.

```c
APR_DECLARE_NONSTD ( unsigned int ) apr_hashfunc_default ( const char * key , apr_ssize_t * klen )
```

Хэш-function по умолчанию.

**Нативный результат:** `unsigned int`.

**Форма вызова [`apr_hashfunc_default`](../seq.lm2#L153):**

```lm2
seq\apr\hashfunc_default(input_key input_klen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_hash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L67) · [apr_hash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L70)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec6699cedc87f849"></a>
## `apr_initialize`

### Аргументы

Без аргументов.

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_initialize ( void )
```

Настройте любые внутренние structure данных APR. Это должна быть первая function, вызываемая для любой библиотеки APR. Безопасно вызывать apr_initialize несколько раз, пока apr_terminate() вызывается одинаковое количество раз. См. apr_app_initialize(), если это приложение, а не потребитель библиотеки апреля.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_initialize`](../os.lm2#L1426):**

```lm2
os\apr\initialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_general.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L177) · [apr_general.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L184)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ca6dfa9394dae105"></a>
## `apr_ipsubnet_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipsub` | `@@apr_ipsubnet_t` | Новое представление IP-подсети |
| `ipstr` | `const_char_ptr` | Входная адресная string IP. |
| `mask_or_numbits` | `const_char_ptr` | Входная сетевая маска или string количества bit или NULL. |
| `p` | `@apr_pool_t` | Пул для выделения |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_ipsubnet_create ( apr_ipsubnet_t * * ipsub , const char * ipstr , const char * mask_or_numbits , apr_pool_t * p )
```

Создайте представление IP-подсети из адреса IP и дополнительной сетевой маски или количества bit.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_ipsubnet_create`](../net.lm2#L722):**

```lm2
net\apr\ipsubnet_create(input_ipsub input_ipstr input_mask_or_numbits input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L819) · [apr_network_io.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L827)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_401e2c0c4bc33c57"></a>
## `apr_ipsubnet_test`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ipsub` | `@apr_ipsubnet_t` | Представление IP-подсети |
| `sa` | `@apr_sockaddr_t` | Адрес socket для проверки |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_ipsubnet_test ( apr_ipsubnet_t * ipsub , apr_sockaddr_t * sa )
```

Проверьте адрес IP в apr_sockaddr_t на соответствие предварительно созданному представлению IP-подсети.

**Результат:** ненулевое значение, если адрес socket находится внутри подсети, 0 в противном случае

**Форма вызова [`apr_ipsubnet_test`](../net.lm2#L221):**

```lm2
net\apr\ipsubnet_test(input_ipsub input_sa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L832) · [apr_network_io.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L839)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_694533da2ba3c66f"></a>
## `apr_is_empty_array`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_apr_array_header_t` | array для проверки |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_is_empty_array ( const apr_array_header_t * a )
```

Определите, пуст ли array (NULL или не содержит элементов).

**Результат:** True, если пусто, False в противном случае

**Форма вызова [`apr_is_empty_array`](../seq.lm2#L731):**

```lm2
seq\apr\is_empty_array(input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L107) · [apr_tables.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L112)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4a9e6d7a999572b9"></a>
## `apr_is_empty_table`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@const_apr_table_t` | Таблица для проверки |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_is_empty_table ( const apr_table_t * t )
```

Определите, пуста ли таблица (NULL или не содержит элементов).

**Результат:** True, если пусто, False в противном случае

**Форма вызова [`apr_is_empty_table`](../seq.lm2#L743):**

```lm2
seq\apr\is_empty_table(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L100) · [apr_tables.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L105)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_169b2b30c2c15c0e"></a>
## `apr_itoa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого можно выделить |
| `n` | `int` | Число для форматирования |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_itoa ( apr_pool_t * p , int n )
```

создать строковое представление int, выделенное из пула

**Результат:** Строковое представление числа

**Форма вызова [`apr_itoa`](../text.lm2#L864):**

```lm2
text\apr\itoa(input_p input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L295) · [apr_strings.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ba5a73ada0e04b16"></a>
## `apr_ltoa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого можно выделить |
| `n` | `long` | Число для форматирования |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_ltoa ( apr_pool_t * p , long n )
```

создать строковое представление длинного объекта, выделенного из пула

**Результат:** Строковое представление числа

**Форма вызова [`apr_ltoa`](../text.lm2#L878):**

```lm2
text\apr\ltoa(input_p input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L303) · [apr_strings.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1b1e1cff6f6941f6"></a>
## `apr_match_glob`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir_pattern` | `const_char_ptr` | Шаблон, используемый для поиска файлов, добавленный в каталог поиска.  Шаблон – это все, что следует за последней прямой или обратной косой чертой в parameter.  Если косая черта не найдена, выполняется поиск в текущем каталоге. |
| `result` | `@@apr_array_header_t` | array, используемый при сохранении результатов |
| `p` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_match_glob ( const char * dir_pattern , apr_array_header_t * * result , apr_pool_t * p )
```

Найдите в каталоге все файлы, соответствующие указанному шаблону. Возвращенный array может быть пустым, даже если был возвращен APR_SUCCESS.

**Результат:** APR_SUCCESS, если ошибок обработки не произошло, в противном случае error code APR.

**Форма вызова [`apr_match_glob`](../text.lm2#L391):**

```lm2
text\apr\match_glob(input_dir_pattern input_result input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_fnmatch.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L130) · [apr_fnmatch.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_48b2b3ca93f52e41"></a>
## `apr_mcast_hops`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для установки многоадресного ttl |
| `ttl` | `apr_byte_t` | Время жить, чтобы назначать. 0-255, по умолчанию=1 |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_hops ( apr_socket_t * sock , apr_byte_t ttl )
```

Установите время жизни многоадресной рассылки (ttl) для многоадресной передачи. Если TTL равен 0, packet будут видны только socket на локальном компьютере и только тогда, когда включена многоадресная обратная связь.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mcast_hops`](../net.lm2#L293):**

```lm2
net\apr\mcast_hops(input_sock input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L917) · [apr_network_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L924)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dae6b0fe645c8d5b"></a>
## `apr_mcast_interface`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для настройки многоадресного интерфейса |
| `iface` | `@apr_sockaddr_t` | Адрес интерфейса, который будет использоваться для многоадресной рассылки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_interface ( apr_socket_t * sock , apr_sockaddr_t * iface )
```

Установите интерфейс, который будет использоваться для исходящих многоадресных передач.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mcast_interface`](../net.lm2#L462):**

```lm2
net\apr\mcast_interface(input_sock input_iface)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L936) · [apr_network_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L941)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8c5fc94e10bc8139"></a>
## `apr_mcast_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для присоединения к группе многоадресной рассылки |
| `join` | `@apr_sockaddr_t` | Адрес многоадресной группы, к которой нужно присоединиться. |
| `iface` | `@apr_sockaddr_t` | Адрес используемого интерфейса.  Если передан NULL, будет использоваться интерфейс многоадресной рассылки по умолчанию. (Зависит от OS) |
| `source` | `@apr_sockaddr_t` | Адрес источника для приема передач (отличный от NULL подразумевает многоадресную рассылку с учетом источника) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_join ( apr_socket_t * sock , apr_sockaddr_t * join , apr_sockaddr_t * iface , apr_sockaddr_t * source )
```

Присоединяйтесь к группе многоадресной рассылки

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mcast_join`](../net.lm2#L537):**

```lm2
net\apr\mcast_join(input_sock input_join input_iface input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L888) · [apr_network_io.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L897)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_98b532e76cbbeb59"></a>
## `apr_mcast_leave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для выхода из многоадресной группы |
| `addr` | `@apr_sockaddr_t` | Адрес многоадресной группы, которую нужно оставить |
| `iface` | `@apr_sockaddr_t` | Адрес используемого интерфейса.  Если передан NULL, будет использоваться интерфейс многоадресной рассылки по умолчанию. (Зависит от OS) |
| `source` | `@apr_sockaddr_t` | Адрес источника для приема передач (отличный от NULL подразумевает многоадресную рассылку с учетом источника) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_leave ( apr_socket_t * sock , apr_sockaddr_t * addr , apr_sockaddr_t * iface , apr_sockaddr_t * source )
```

Выйдите из многоадресной группы. Все argument должны быть такими же, как apr_mcast_join.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mcast_leave`](../net.lm2#L519):**

```lm2
net\apr\mcast_leave(input_sock input_addr input_iface input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L902) · [apr_network_io.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ba2ca022e9b87077"></a>
## `apr_mcast_loopback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для установки многоадресной петли |
| `opt` | `apr_byte_t` | 0=выключить, 1=включить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_loopback ( apr_socket_t * sock , apr_byte_t opt )
```

Toggle IP Многоадресная петля

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mcast_loopback`](../net.lm2#L280):**

```lm2
net\apr\mcast_loopback(input_sock input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L927) · [apr_network_io.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L932)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bcbf43e70d2837b3"></a>
## `apr_mmap_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newmmap` | `@@apr_mmap_t` | Недавно созданный файл mmap. |
| `file` | `@apr_file_t` | Файл, который нужно превратить в mmap. |
| `offset` | `apr_off_t` | offset в файле, с которого начинается pointer данных. |
| `size` | `apr_size_t` | Размер файла |
| `flag` | `apr_int32_t` | побитно или из:  APR_MMAP_READ MMap открыт для чтения APR_MMAP_WRITE MMap открыт для записи |
| `cntxt` | `@apr_pool_t` | Пул, который будет использоваться при создании mmap. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_create ( apr_mmap_t * * newmmap , apr_file_t * file , apr_off_t offset , apr_size_t size , apr_int32_t flag , apr_pool_t * cntxt )
```

Создайте новый файл mmap из существующего файла APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mmap_create`](../os.lm2#L3791):**

```lm2
os\memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_mmap.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L120) · [apr_mmap.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e551359168b3cee5"></a>
## `apr_mmap_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mm` | `@apr_mmap_t` | Отображенный файл mmap. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_delete ( apr_mmap_t * mm )
```

Удалить mmap'ed.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mmap_delete`](../os.lm2#L4076):**

```lm2
os\memory\apr\mmap_delete(input_mm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_mmap.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L148) · [apr_mmap.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L152)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c72ae732ffed8e59"></a>
## `apr_mmap_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_mmap` | `@@apr_mmap_t` | structure для дублирования. |
| `old_mmap` | `@apr_mmap_t` | mmap для дублирования. |
| `p` | `@apr_pool_t` | Пул, который будет использоваться для new_mmap. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_dup ( apr_mmap_t * * new_mmap , apr_mmap_t * old_mmap , apr_pool_t * p )
```

Дублируйте указанный MMAP.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mmap_dup`](../os.lm2#L3806):**

```lm2
os\memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_mmap.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L138) · [apr_mmap.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L144)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62eede0a35b0dac0"></a>
## `apr_mmap_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `@@` | pointer на указанное offset. |
| `mm` | `@apr_mmap_t` | Отображенный файл mmap. |
| `offset` | `apr_off_t` | offset, к которому нужно перейти. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_offset ( void * * addr , apr_mmap_t * mm , apr_off_t offset )
```

Переместите pointer в файл, обработанный mmap, на указанное offset.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_mmap_offset`](../os.lm2#L3769):**

```lm2
os\memory\apr\mmap_offset(input_addr input_mm input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_mmap.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L154) · [apr_mmap.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2ef87a3e55c4c66f"></a>
## `apr_off_t_toa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого можно выделить |
| `n` | `apr_off_t` | Число для форматирования |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_off_t_toa ( apr_pool_t * p , apr_off_t n )
```

создать строковое представление apr_off_t, выделенное из пула

**Результат:** Строковое представление числа

**Форма вызова [`apr_off_t_toa`](../text.lm2#L599):**

```lm2
text\apr\off_t_toa(input_p input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L311) · [apr_strings.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bcb529e3576d5b1"></a>
## `apr_os_default_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | пул, из которого можно выделить имя, если необходимо |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_os_default_encoding ( apr_pool_t * pool )
```

Получите имя системного набора символов по умолчанию.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_os_default_encoding`](../os.lm2#L1477):**

```lm2
os\apr\os_default_encoding(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L528) · [apr_portable.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L532)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_da2abbbe615049f4"></a>
## `apr_os_dir_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thedir` | `@@apr_os_dir_t` | Конкретный каталог ОС, в который мы конвертируем |
| `dir` | `@apr_dir_t` | Апрельский каталог для преобразования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dir_get ( apr_os_dir_t * * thedir , apr_dir_t * dir )
```

преобразовать каталог из type apr в type, специфичный для ОС.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_dir_get`](../os.lm2#L1162):**

```lm2
os\apr\os_dir_get(input_thedir input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L234) · [apr_portable.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L239)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_21b2a10c25aad6b2"></a>
## `apr_os_dir_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dir` | `@@apr_dir_t` | Апрельский каталог, в который мы конвертируем. |
| `thedir` | `@apr_os_dir_t` | Конкретный каталог ОС для преобразования |
| `cont` | `@apr_pool_t` | Пул, который будет использоваться при создании каталога apr. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dir_put ( apr_dir_t * * dir , apr_os_dir_t * thedir , apr_pool_t * cont )
```

преобразовать каталог из type, специфичного для ОС, в type APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_dir_put`](../os.lm2#L1066):**

```lm2
os\apr\os_dir_put(input_dir input_thedir input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L392) · [apr_portable.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L398)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a73adf254f0a530a"></a>
## `apr_os_dso_handle_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dso` | `@apr_os_dso_handle_t` | DSO для конкретной ОС, который нужно вернуть |
| `aprdso` | `@apr_dso_handle_t` | handle apr dso для преобразования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dso_handle_get ( apr_os_dso_handle_t * dso , apr_dso_handle_t * aprdso )
```

преобразовать handle apr dso в специфичный для ОС

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_dso_handle_get`](../os.lm2#L569):**

```lm2
os\apr\os_dso_handle_get(input_dso input_aprdso)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L508) · [apr_portable.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L513)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e5f269d6ae4657e4"></a>
## `apr_os_dso_handle_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dso` | `@@apr_dso_handle_t` | handle apr, в который мы преобразуем |
| `thedso` | `apr_os_dso_handle_t` | специальный handle ОС для преобразования |
| `pool` | `@apr_pool_t` | бассейн, который можно использовать, если это необходимо |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dso_handle_put ( apr_dso_handle_t * * dso , apr_os_dso_handle_t thedso , apr_pool_t * pool )
```

преобразовать handle dso из ОС, специфичной для апреля

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_dso_handle_put`](../os.lm2#L1081):**

```lm2
os\apr\os_dso_handle_put(input_dso input_thedso input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L498) · [apr_portable.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L504)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2e1c40dc84105770"></a>
## `apr_os_exp_time_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ostime` | `@@apr_os_exp_time_t` | родной format времени |
| `aprtime` | `@apr_time_exp_t` | время конвертировать |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_exp_time_get ( apr_os_exp_time_t * * ostime , apr_time_exp_t * aprtime )
```

Получите развернутое время в собственном format платформы.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_exp_time_get`](../os.lm2#L1175):**

```lm2
os\apr\os_exp_time_get(input_ostime input_aprtime)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L271) · [apr_portable.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L276)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2646947f72102820"></a>
## `apr_os_exp_time_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aprtime` | `@apr_time_exp_t` | format времени APR |
| `ostime` | `@@apr_os_exp_time_t` | время конвертировать |
| `cont` | `@apr_pool_t` | бассейн, которым можно воспользоваться при необходимости |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_exp_time_put ( apr_time_exp_t * aprtime , apr_os_exp_time_t * * ostime , apr_pool_t * cont )
```

Поместите время в разобранном виде в format APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_exp_time_put`](../os.lm2#L986):**

```lm2
os\apr\os_exp_time_put(input_aprtime input_ostime input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L469) · [apr_portable.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L475)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_63495d02455c9e5a"></a>
## `apr_os_file_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thefile` | `@apr_os_file_t` | Файл конкретной ОС, в который мы конвертируем |
| `file` | `@apr_file_t` | Файл APR, который необходимо преобразовать. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_file_get ( apr_os_file_t * thefile , apr_file_t * file )
```

преобразовать файл из type APR в type, специфичный для ОС. В Unix можно получить file descriptor только из type файла apr.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_file_get`](../os.lm2#L583):**

```lm2
os\apr\os_file_get(input_thefile input_file)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L224) · [apr_portable.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L231)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7dc2d0b9efe37212"></a>
## `apr_os_file_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@@apr_file_t` | Файл apr, в который мы конвертируем. |
| `thefile` | `@apr_os_file_t` | Конкретный файл ОС для конвертации |
| `flags` | `apr_int32_t` | flag, которые использовались для открытия этого файла. |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_file_put ( apr_file_t * * file , apr_os_file_t * thefile , apr_int32_t flags , apr_pool_t * cont )
```

преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_file_put`](../os.lm2#L1115):**

```lm2
os\apr\os_file_put(input_file input_thefile input_flags input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L352) · [apr_portable.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L361)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ca489cd225ebd756"></a>
## `apr_os_global_mutex_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ospmutex` | `@apr_os_global_mutex_t` | Принимает нативное представление глобального мьютекса APR в ОС. † |
| `pmutex` | `@apr_global_mutex_t` | Объект межпроцессного или глобального мьютекса APR, нативная блокировка либо файл блокировки которого запрашивается. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_global_mutex_get ( apr_os_global_mutex_t * ospmutex , apr_global_mutex_t * pmutex )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_global_mutex_get`](../os.lm2#L595):**

```lm2
os\apr\os_global_mutex_get(input_ospmutex input_pmutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L219)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a016da5902164ea8"></a>
## `apr_os_imp_time_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ostime` | `@@apr_os_imp_time_t` | родной format времени |
| `aprtime` | `@apr_time_t` | время конвертировать |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_imp_time_get ( apr_os_imp_time_t * * ostime , apr_time_t * aprtime )
```

Получите сжатое время в собственном format платформы.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_imp_time_get`](../os.lm2#L1188):**

```lm2
os\apr\os_imp_time_get(input_ostime input_aprtime)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L279) · [apr_portable.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L284)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1069d2a0e99e7c16"></a>
## `apr_os_imp_time_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aprtime` | `@apr_time_t` | format времени APR |
| `ostime` | `@@apr_os_imp_time_t` | время конвертировать |
| `cont` | `@apr_pool_t` | бассейн, которым можно воспользоваться при необходимости |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_imp_time_put ( apr_time_t * aprtime , apr_os_imp_time_t * * ostime , apr_pool_t * cont )
```

Поместите сжатое время в format APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_imp_time_put`](../os.lm2#L1001):**

```lm2
os\apr\os_imp_time_put(input_aprtime input_ostime input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L459) · [apr_portable.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L465)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a3844acb91487cb2"></a>
## `apr_os_locale_encoding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | пул, из которого можно выделить имя, если необходимо |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_os_locale_encoding ( apr_pool_t * pool )
```

Получите имя текущего набора символов локали. Отправляется к apr_os_default_encoding(), если данные текущей локали не могут быть получены в этой системе.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_os_locale_encoding`](../os.lm2#L1484):**

```lm2
os\apr\os_locale_encoding(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L535) · [apr_portable.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L541)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_70414c2b6a6f2fd4"></a>
## `apr_os_pipe_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@@apr_file_t` | Файл apr, в который мы конвертируем. |
| `thefile` | `@apr_os_file_t` | Конкретный канал ОС для преобразования |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_pipe_put ( apr_file_t * * file , apr_os_file_t * thefile , apr_pool_t * cont )
```

преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_pipe_put`](../os.lm2#L1149):**

```lm2
os\apr\os_pipe_put(input_file input_thefile input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L365) · [apr_portable.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1ce656e6b232e2fc"></a>
## `apr_os_pipe_put_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `@@apr_file_t` | Файл apr, в который мы конвертируем. |
| `thefile` | `@apr_os_file_t` | Конкретный канал ОС для преобразования |
| `register_cleanup` | `int` | Очистка будет зарегистрирована в apr_file_t для выполнения apr_file_close(). |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_pipe_put_ex ( apr_file_t * * file , apr_os_file_t * thefile , int register_cleanup , apr_pool_t * cont )
```

преобразовать файл из type, специфичного для ОС, в type APR. В Unix можно поместить file descriptor только в type файла apr.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_pipe_put_ex`](../os.lm2#L1133):**

```lm2
os\apr\os_pipe_put_ex(input_file input_thefile input_register_cleanup input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L377) · [apr_portable.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L387)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f73beff92e8eee36"></a>
## `apr_os_proc_mutex_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ospmutex` | `@apr_os_proc_mutex_t` | mutex процесса, специфичный для конкретной ОС, в который мы конвертируем. |
| `pmutex` | `@apr_proc_mutex_t` | mutex процедуры apr для преобразования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_get ( apr_os_proc_mutex_t * ospmutex , apr_proc_mutex_t * pmutex )
```

Преобразование mutex proc из type apr в type, специфичный для ОС.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_proc_mutex_get`](../os.lm2#L608):**

```lm2
os\apr\os_proc_mutex_get(input_ospmutex input_pmutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L250) · [apr_portable.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L255)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_103e1f21caace1ff"></a>
## `apr_os_proc_mutex_get_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ospmutex` | `@apr_os_proc_mutex_t` | mutex процесса, специфичный для конкретной ОС, в который мы конвертируем. |
| `pmutex` | `@apr_proc_mutex_t` | mutex процедуры apr для преобразования. |
| `mech` | `@apr_lockmech_e` | Механизм, используемый mutex apr proc (если не NULL). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_get_ex ( apr_os_proc_mutex_t * ospmutex , apr_proc_mutex_t * pmutex , apr_lockmech_e * mech )
```

Преобразование mutex proc из type apr в type, специфичный для ОС, а также предоставление механизма, используемого mutex apr. Позволяет устранить неоднозначность для платформ с несколькими доступными механизмами.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_proc_mutex_get_ex`](../os.lm2#L624):**

```lm2
os\apr\os_proc_mutex_get_ex(input_ospmutex input_pmutex input_mech)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L258) · [apr_portable.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L267)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_380e841a4697e681"></a>
## `apr_os_proc_mutex_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pmutex` | `@@apr_proc_mutex_t` | mutex apr proc, в который мы конвертируем. |
| `ospmutex` | `@apr_os_proc_mutex_t` | mutex процесса, специфичный для конкретной ОС, для преобразования. |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_put ( apr_proc_mutex_t * * pmutex , apr_os_proc_mutex_t * ospmutex , apr_pool_t * cont )
```

Преобразование mutex proc из type, специфичного для ОС, в type APR

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_proc_mutex_put`](../os.lm2#L1237):**

```lm2
os\apr\os_proc_mutex_put(input_pmutex input_ospmutex input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L431) · [apr_portable.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L437)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_daf00ada496a008e"></a>
## `apr_os_proc_mutex_put_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pmutex` | `@@apr_proc_mutex_t` | mutex apr proc, в который мы конвертируем. |
| `ospmutex` | `@apr_os_proc_mutex_t` | mutex процесса, специфичный для конкретной ОС, для преобразования. |
| `mech` | `apr_lockmech_e` | Механизм блокировки mutex apr |
| `register_cleanup` | `int` | Уничтожать ли mutex ОС с помощью apr (либо при явном уничтожении, либо при очистке пула). |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_put_ex ( apr_proc_mutex_t * * pmutex , apr_os_proc_mutex_t * ospmutex , apr_lockmech_e mech , int register_cleanup , apr_pool_t * cont )
```

Преобразуйте mutex proc из type, специфичного для операционной системы, в type apr, используя указанный механизм. Позволяет устранить неоднозначность для платформ с несколькими доступными механизмами.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_proc_mutex_put_ex`](../os.lm2#L1222):**

```lm2
os\apr\os_proc_mutex_put_ex(input_pmutex input_ospmutex input_mech input_register_cleanup input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L441) · [apr_portable.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L453)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_79b6ac03ba25b738"></a>
## `apr_os_shm_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `osshm` | `@apr_os_shm_t` | Представление shm для конкретной ОС |
| `shm` | `@apr_shm_t` | Апрельский шм для конвертации. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_shm_get ( apr_os_shm_t * osshm , apr_shm_t * shm )
```

преобразовать shm из type apr в type, специфичный для ОС.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_shm_get`](../os.lm2#L637):**

```lm2
os\apr\os_shm_get(input_osshm input_shm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L287) · [apr_portable.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L292)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b3088b1c0338e653"></a>
## `apr_os_shm_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shm` | `@@apr_shm_t` | Представление osshm в апреле |
| `osshm` | `@apr_os_shm_t` | Идентификатор shm для конкретной ОС |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_shm_put ( apr_shm_t * * shm , apr_os_shm_t * osshm , apr_pool_t * cont )
```

преобразовать общую memory из type, специфичного для ОС, в type APR. В архитектурах с разветвлением () это обычно не что иное, как сопоставленный блок memory. В архитектурах без разветвлений это обычно некий внутренний handle для передачи сопоставления от процесса к процессу.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_shm_put`](../os.lm2#L1254):**

```lm2
os\apr\os_shm_put(input_shm input_osshm input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L479) · [apr_portable.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L488)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2d6b9c56693173de"></a>
## `apr_os_sock_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thesock` | `@apr_os_sock_t` | socket для преобразования. |
| `sock` | `@apr_socket_t` | Эквивалент socket apr, специфичный для ОС. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_sock_get ( apr_os_sock_t * thesock , apr_socket_t * sock )
```

Преобразование socket из type apr в специальный socket OS.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_sock_get`](../os.lm2#L650):**

```lm2
os\apr\os_sock_get(input_thesock input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L242) · [apr_portable.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0f878120e3651d19"></a>
## `apr_os_sock_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `apr_sock` | `@@apr_socket_t` | Новый socket, который был настроен |
| `os_sock_info` | `@apr_os_sock_info_t` | Представление handle socket в ОС и другие характеристики socket |
| `cont` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_sock_make ( apr_socket_t * * apr_sock , apr_os_sock_info_t * os_sock_info , apr_pool_t * cont )
```

Создайте socket из существующего дескриптора, а также локальных и удаленных address socket. Если вы знаете только дескриптор/дескриптор или если это не настоящий socket, используйте вместо него apr_os_sock_put().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_sock_make`](../os.lm2#L1285):**

```lm2
os\apr\os_sock_make(input_apr_sock input_os_sock_info input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L417) · [apr_portable.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L427)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_addce4698f2509eb"></a>
## `apr_os_sock_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@@apr_socket_t` | Бассейн для использования. |
| `thesock` | `@apr_os_sock_t` | socket, в который требуется преобразовать. |
| `cont` | `@apr_pool_t` | socket, который мы преобразуем в type apr. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_sock_put ( apr_socket_t * * sock , apr_os_sock_t * thesock , apr_pool_t * cont )
```

Преобразуйте socket из type, специфичного для конкретной ОС, в type APR. Если sock указывает на NULL, socket будет создан из предоставленного пула. Если **sock не указывает на NULL, structure, на которую указывает sock, будет повторно использоваться и обновляться с использованием данного socket. Если это настоящий socket, лучше всего вызвать apr_os_sock_make() и предоставить APR дополнительную информацию о socket.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_sock_put`](../os.lm2#L1303):**

```lm2
os\apr\os_sock_put(input_sock input_thesock input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L402) · [apr_portable.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L413)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c986fd177943dca4"></a>
## `apr_os_thread_current`

### Аргументы

Без аргументов.

**Тип результата LMX:** `apr_os_thread_t`.

```c
APR_DECLARE ( apr_os_thread_t ) apr_os_thread_current ( void )
```

Получить тему ID

**Нативный результат:** `apr_os_thread_t`.

**Форма вызова [`apr_os_thread_current`](../os.lm2#L1415):**

```lm2
os\apr\os_thread_current()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_portable.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L335) · [apr_portable.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L338)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fe3003a3f58e26b1"></a>
## `apr_os_thread_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tid1` | `apr_os_thread_t` | 1-я тема ID для сравнения |
| `tid2` | `apr_os_thread_t` | 2-я тема ID для сравнения |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_os_thread_equal ( apr_os_thread_t tid1 , apr_os_thread_t tid2 )
```

Сравните два идентификатора thread

**Результат:** ненулевое значение, если два thread равны, ноль в противном случае

**Форма вызова [`apr_os_thread_equal`](../os.lm2#L231):**

```lm2
os\apr\os_thread_equal(input_tid1 input_tid2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L340) · [apr_portable.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L346)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_56457c4e03d0c586"></a>
## `apr_os_thread_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thethd` | `@@apr_os_thread_t` | Апрельский thread для конвертации |
| `thd` | `@apr_thread_t` | thread, специфичный для ОС, в который мы конвертируем |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_thread_get ( apr_os_thread_t * * thethd , apr_thread_t * thd )
```

преобразовать thread в type ОС из type APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_thread_get`](../os.lm2#L1201):**

```lm2
os\apr\os_thread_get(input_thethd input_thd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L300) · [apr_portable.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L305)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7e833a27ba316837"></a>
## `apr_os_thread_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thd` | `@@apr_thread_t` | Апрельский thread, в который мы конвертируемся. |
| `thethd` | `@apr_os_thread_t` | Конкретный thread ОС для преобразования |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_thread_put ( apr_thread_t * * thd , apr_os_thread_t * thethd , apr_pool_t * cont )
```

преобразовать thread из type, специфичного для ОС, в type APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_thread_put`](../os.lm2#L1318):**

```lm2
os\apr\os_thread_put(input_thd input_thethd input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L316) · [apr_portable.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L322)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3aebe013c1f5ae7c"></a>
## `apr_os_threadkey_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thekey` | `@apr_os_threadkey_t` | handle apr, из которого мы конвертируем. |
| `key` | `@apr_threadkey_t` | Специальный handle ОС, в который мы конвертируем. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_threadkey_get ( apr_os_threadkey_t * thekey , apr_threadkey_t * key )
```

преобразовать ключ частной memory thread в type, специфичный для ОС, из type APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_threadkey_get`](../os.lm2#L663):**

```lm2
os\apr\os_threadkey_get(input_thekey input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L308) · [apr_portable.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L313)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_49cdbfa2a44f2147"></a>
## `apr_os_threadkey_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@@apr_threadkey_t` | handle apr, в который мы конвертируемся. |
| `thekey` | `@apr_os_threadkey_t` | Специальный handle ОС для преобразования |
| `cont` | `@apr_pool_t` | Бассейн, который можно использовать, если это необходимо. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_threadkey_put ( apr_threadkey_t * * key , apr_os_threadkey_t * thekey , apr_pool_t * cont )
```

преобразовать ключ частной memory thread из type, специфичного для ОС, в type APR.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_threadkey_put`](../os.lm2#L1333):**

```lm2
os\apr\os_threadkey_put(input_key input_thekey input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L326) · [apr_portable.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_07485b534ce4c6c1"></a>
## `apr_os_uuid_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uuid_data` | `@uchar` | Место записи 16-байтового UUID, полученного от операционной системы. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_uuid_get ( unsigned char * uuid_data )
```

Частное: модуль apr_uuid от apr-util, если он поддерживается платформой.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_os_uuid_get`](../os.lm2#L1577):**

```lm2
os\apr\os_uuid_get(input_uuid_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_portable.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L521) · [apr_portable.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L524)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4da0de8c89ad291c"></a>
## `apr_palloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `size` | `apr_size_t` | Объем memory, который необходимо выделить |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_palloc ( apr_pool_t * p , apr_size_t size ) __attribute__ ( ( alloc_size ( 2 ) ) ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Выделить блок memory из пула

**Результат:** Выделенная memory

**Форма вызова [`apr_palloc`](../os.lm2#L3569):**

```lm2
os\memory\apr\palloc(input_p input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L424) · [apr_pools.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L430)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e919df55963b99fa"></a>
## `apr_palloc_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | См.: apr_palloc. |
| `size` | `apr_size_t` | См.: apr_palloc. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_palloc_debug ( apr_pool_t * p , apr_size_t size , const char * file_line ) __attribute__ ( ( alloc_size ( 2 ) ) ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отладочная версия apr_palloc

**Результат:** См.: apr_palloc.

**Форма вызова [`apr_palloc_debug`](../os.lm2#L3593):**

```lm2
os\memory\apr\palloc_debug(input_p input_size input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L436) · [apr_pools.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L444)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3560b40ebcad44fd"></a>
## `apr_parse_addr_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `@@char` | Новый buffer, содержащий только имя хоста.  На выходе *addr будет NULL, если не указано имя хоста или адрес IP. |
| `scope_id` | `@@char` | Новый buffer, содержащий только идентификатор области.  На выходе, *scope_id будет NULL, если идентификатор области не указан. |
| `port` | `@apr_port_t` | Номер порта.  На выходе *port будет 0, если порт не указан. ### FIXME: 0  — это легальный порт (согласно RFC 1700). , это должно ### вернет что-то кроме нуля, если порт отсутствует. |
| `str` | `const_char_ptr` | Входная string для анализа. |
| `p` | `@apr_pool_t` | Пул, из которого выделяются *addr и *scope_id. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_parse_addr_port ( char * * addr , char * * scope_id , apr_port_t * port , const char * str , apr_pool_t * p )
```

Проанализируйте имя хоста/адрес IP с идентификатором области и портом.

Принимаются любые из следующих string:
8080 (только номер порта) www.apache.org (только имя хоста) www.apache.org:8080 (имя хоста и номер порта) [fe80::1]:80          (IPv6 только числовая string адреса) [fe80::1%eth0] (числовая string адреса IPv6 и идентификатор области)

Неверные string:
(пустая string) [abc] (недопустимая string числового адреса IPv6)
abc:65536 (неверный номер порта)

Если идентификатор области не должен быть разрешен, проверьте наличие scope_id != NULL в дополнение к проверке кода возврата.  Если необходимо указать адрес/имя хоста, помимо проверки кода возврата проверьте наличие адреса == NULL.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_parse_addr_port`](../net.lm2#L866):**

```lm2
net\apr\parse_addr_port(input_addr input_scope_id input_port input_str input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L483) · [apr_network_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L513)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_08b2fd8c4cf62db8"></a>
## `apr_password_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt` | `const_char_ptr` | Подсказка к отображению |
| `pwbuf` | `@char` | buffer для хранения пароля |
| `bufsize` | `@apr_size_t` | Длина buffer паролей. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_password_get ( const char * prompt , char * pwbuf , apr_size_t * bufsize )
```

Отобразите приглашение и прочитайте пароль со стандартного ввода. Если введенный пароль необходимо обрезать, чтобы он поместился в предоставленный buffer, будет возвращен APR_ENAMETOOLONG. Обратите внимание, что параметр bufsize передается по ссылке без причины; его значение никогда не будет изменено function apr_password_get().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_password_get`](../text.lm2#L352):**

```lm2
text\apr\password_get(input_prompt input_pwbuf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_lib.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L178) · [apr_lib.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ef2fd7c12939a8ae"></a>
## `apr_pcalloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `size` | `apr_size_t` | Объем memory, который необходимо выделить |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_pcalloc ( apr_pool_t * p , apr_size_t size )
```

Выделите блок memory из пула и установите для всей memory значение 0.

**Результат:** Выделенная memory

**Форма вызова [`apr_pcalloc`](../os.lm2#L3577):**

```lm2
os\memory\apr\pcalloc(input_p input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L456) · [apr_pools.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L463)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_721b6d3df265bbf9"></a>
## `apr_pcalloc_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | См.: apr_pcalloc. |
| `size` | `apr_size_t` | См.: apr_pcalloc. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_pcalloc_debug ( apr_pool_t * p , apr_size_t size , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отладочная версия apr_pcalloc

**Результат:** См.: apr_pcalloc.

**Форма вызова [`apr_pcalloc_debug`](../os.lm2#L3602):**

```lm2
os\memory\apr\pcalloc_debug(input_p input_size input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L468) · [apr_pools.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L476)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_226196d816cff592"></a>
## `apr_pdecode_base16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | string base16 для декодирования. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разрешите разделение token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pdecode_base16 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте base16 (шестнадцатеричный) и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16).

**Форма вызова [`apr_pdecode_base16`](../document.lm2#L99):**

```lm2
document\binary\apr\pdecode_base16(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L609) · [apr_encode.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L623)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cca1eb2b12f2f6c2"></a>
## `apr_pdecode_base16_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | string base16 для декодирования. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разрешите разделение token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_uchar_ptr`.

```c
APR_DECLARE ( const unsigned char * ) apr_pdecode_base16_binary ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте base16 (шестнадцатеричный) в двоичные данные и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base16_binary).

**Форма вызова [`apr_pdecode_base16_binary`](../document.lm2#L192):**

```lm2
document\binary\apr\pdecode_base16_binary(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L627) · [apr_encode.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_297ece0fd111b1f5"></a>
## `apr_pdecode_base32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | string base32 для декодирования. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 32 Encoding. Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pdecode_base32 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте base32 или base32hex с заполнением или без него в текстовые данные и возвращайте результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32).

**Форма вызова [`apr_pdecode_base32`](../document.lm2#L113):**

```lm2
document\binary\apr\pdecode_base32(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L445) · [apr_encode.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L460)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4c71e00d05c83701"></a>
## `apr_pdecode_base32_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | string base32 для декодирования. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, проанализируйте RFC4648 Base 32 Encoding. Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_uchar_ptr`.

```c
APR_DECLARE ( const unsigned char * ) apr_pdecode_base32_binary ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте base32 или base32hex с заполнением или без него в двоичные данные и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base32_binary).

**Форма вызова [`apr_pdecode_base32_binary`](../document.lm2#L206):**

```lm2
document\binary\apr\pdecode_base32_binary(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L464) · [apr_encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d51f3374bdae55f3"></a>
## `apr_pdecode_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | string base64 для декодирования. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, попытайтесь декодировать весь исходный buffer и верните NULL, если обнаружен какой-либо неверный символ. Если APR_ENCODE_RELAXED, декодируйте до первого символа, отличного от base64/base64url. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина декодирования (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pdecode_base64 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте base64 или base64url с заполнением или без него в текстовые данные и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

**Форма вызова [`apr_pdecode_base64`](../document.lm2#L127):**

```lm2
document\binary\apr\pdecode_base64(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L278) · [apr_encode.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ce384f583f23f9e5"></a>
## `apr_pdecode_base64_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | string base64 для декодирования. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, попытайтесь декодировать весь исходный buffer и верните NULL, если обнаружен какой-либо неверный символ. Если APR_ENCODE_RELAXED, декодируйте до первого символа, отличного от base64/base64url. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина декодирования (исключая завершающий NUL). |

**Тип результата LMX:** `const_uchar_ptr`.

```c
APR_DECLARE ( const unsigned char * ) apr_pdecode_base64_binary ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте base64 или base64url с заполнением или без него в двоичные данные и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или декодирование невозможно (см. ошибки apr_decode_base64_binary).

**Форма вызова [`apr_pdecode_base64_binary`](../document.lm2#L220):**

```lm2
document\binary\apr\pdecode_base64_binary(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L298) · [apr_encode.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6faed1cb2468169b"></a>
## `apr_pencode_base16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | Исходная string. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разделяйте каждый token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base16 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте текстовые данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16).

**Форма вызова [`apr_pencode_base16`](../document.lm2#L141):**

```lm2
document\binary\apr\pencode_base16(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L524) · [apr_encode.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e8dd1c9282f3be7"></a>
## `apr_pencode_base16_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_uchar_ptr` | Исходный buffer. |
| `slen` | `apr_ssize_t` | Длина исходного buffer. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 16 Encoding. Если APR_ENCODE_COLON, разделяйте каждый token двоеточием. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base16_binary ( apr_pool_t * p , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте двоичные данные в формат base16 (шестнадцатеричный) и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base16_binary).

**Форма вызова [`apr_pencode_base16_binary`](../document.lm2#L242):**

```lm2
document\binary\apr\pencode_base16_binary(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L543) · [apr_encode.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L557)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8425c9b9605718ba"></a>
## `apr_pencode_base32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | Исходная string. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 32 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base32 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте текстовые данные в формат base32 и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32).

**Форма вызова [`apr_pencode_base32`](../document.lm2#L155):**

```lm2
document\binary\apr\pencode_base32(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L360) · [apr_encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_df90b5125e8ec03f"></a>
## `apr_pencode_base32_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_uchar_ptr` | Исходный buffer. |
| `slen` | `apr_ssize_t` | Длина исходного buffer. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 32 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_BASE32HEX, используйте кодировку RFC4648 base32hex. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base32_binary ( apr_pool_t * p , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте двоичные данные в base32 и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base32_binary).

**Форма вызова [`apr_pencode_base32_binary`](../document.lm2#L255):**

```lm2
document\binary\apr\pencode_base32_binary(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L379) · [apr_encode.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L393)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_68b889904b38692e"></a>
## `apr_pencode_base64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_char_ptr` | Исходная string. |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ENCODE_STRING, если фактическая длина должна вычисляться на основе завершения NUL. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 64 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_URL, используйте базовую кодировку RFC4648 64 с URL и безопасным алфавитом имени файла. Если APR_ENCODE_BASE64URL, используйте кодировку RFC7515 base64url. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base64 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте текстовые данные в формат base64 и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64).

**Форма вызова [`apr_pencode_base64`](../document.lm2#L170):**

```lm2
document\binary\apr\pencode_base64(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L191) · [apr_encode.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8403892f34d54a45"></a>
## `apr_pencode_base64_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения. |
| `src` | `const_uchar_ptr` | Исходный buffer. |
| `slen` | `apr_ssize_t` | Длина исходного buffer. |
| `flags` | `int` | Если APR_ENCODE_NONE, выдайте RFC4648 Base 64 Encoding. Если APR_ENCODE_NOPADDING, опустите символ =.	Если APR_ENCODE_URL, используйте базовую кодировку RFC4648 64 с URL и безопасным алфавитом имени файла. Если APR_ENCODE_BASE64URL, используйте кодировку RFC7515 base64url. |
| `len` | `@apr_size_t` | Если не NULL, выводится длина кодировки (исключая завершающий NUL). |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base64_binary ( apr_pool_t * p , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте двоичные данные в base64 и верните результаты из пула.

**Результат:** Завершающаяся string NUL, выделенная из пула в случае успеха, или NULL, если src равен NULL, выделение не удалось или кодирование невозможно (см. ошибки apr_encode_base64_binary).

**Форма вызова [`apr_pencode_base64_binary`](../document.lm2#L269):**

```lm2
document\binary\apr\pencode_base64_binary(input_p input_src input_slen input_flags input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_encode.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L210) · [apr_encode.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_439c88530ec57253"></a>
## `apr_pescape_echo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | Исходная string |
| `quote` | `int` | Если не ноль, закодируйте кавычки double. |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_echo ( apr_pool_t * p , const char * str , int quote )
```

Экранируйте управляющие символы в строке, как это выполняется командой оболочки 'echo', и возвращайте результаты из пула. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

Любой символ, отличный от ascii, будет закодирован как «\\xHH», где HH — шестнадцатеричный код символа.

Если кавычка не равна нулю, символ кавычки double также будет экранирован.

**Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

**Форма вызова [`apr_pescape_echo`](../text.lm2#L744):**

```lm2
text\apr\pescape_echo(input_p input_str input_quote)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L325) · [apr_escape.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ef04623a076492de"></a>
## `apr_pescape_entity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | Исходная string |
| `toasc` | `int` | Если не ноль, кодируйте символы, отличные от ascii. |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_entity ( apr_pool_t * p , const char * str , int toasc ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Примените кодировку объекта к string, возвращая результат из пула. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

**Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

**Форма вызова [`apr_pescape_entity`](../text.lm2#L762):**

```lm2
text\apr\pescape_entity(input_p input_str input_toasc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L256) · [apr_escape.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8026b71bc847ee57"></a>
## `apr_pescape_hex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `src` | `const_void_ptr` | Исходный buffer |
| `slen` | `apr_size_t` | Длина исходного buffer |
| `colon` | `int` | Если не ноль, вставьте двоеточия между шестнадцатеричными цифрами. |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_hex ( apr_pool_t * p , const void * src , apr_size_t slen , int colon ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразуйте двоичные данные в шестнадцатеричную кодировку и возвращайте результаты из пула.

**Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

**Форма вызова [`apr_pescape_hex`](../text.lm2#L831):**

```lm2
text\apr\pescape_hex(input_p input_src input_slen input_colon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L357) · [apr_escape.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_98649d336583e089"></a>
## `apr_pescape_ldap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `src` | `const_void_ptr` | Исходный buffer |
| `slen` | `apr_ssize_t` | Длина исходного buffer |
| `flags` | `int` | APR_ESCAPE_LDAP_DN для RFC4514, APR_ESCAPE_LDAP_FILTER  для RFC4515, APR_ESCAPE_LDAP_ALL  для обоих |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_ldap ( apr_pool_t * p , const void * src , apr_ssize_t slen , int flags ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Примените экранирование LDAP к двоичным данным и верните результаты из пула. Символы из RFC4514 и RFC4515 экранируются их шестнадцатеричными эквивалентами.

**Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

**Форма вызова [`apr_pescape_ldap`](../text.lm2#L850):**

```lm2
text\apr\pescape_ldap(input_p input_src input_slen input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L411) · [apr_escape.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67f6e595732efb9f"></a>
## `apr_pescape_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | Исходная string |
| `partial` | `int` | Если не ноль, подавляется добавление "./". |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_path ( apr_pool_t * p , const char * str , int partial ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808, возвращая результат из пула.

Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

Если установлен партиал, os_escape_path() предполагает, что путь будет добавлен к чему-то, содержащему '/' (и, следовательно, не имеет префикса "./").

**Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

**Форма вызова [`apr_pescape_path`](../text.lm2#L726):**

```lm2
text\apr\pescape_path(input_p input_str input_partial)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L190) · [apr_escape.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5ec4c2fc29c4905b"></a>
## `apr_pescape_path_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | string, которую нужно экранировать |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_path_segment ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Выход из сегмента пути, как определено в RFC1808, с возвратом результата из пула.

**Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

**Форма вызова [`apr_pescape_path_segment`](../text.lm2#L614):**

```lm2
text\apr\pescape_path_segment(input_p input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L157) · [apr_escape.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e3f5be933867d5a9"></a>
## `apr_pescape_shell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | Исходная string |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_shell ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Выполните экранирование оболочки для предоставленной string, вернув результат из пула.

Экранирование оболочки приводит к тому, что перед символами ставится префикс «\».

Если ни один символ не был экранирован, возвращается исходная string.

**Результат:** закодированная string, выделенная из пула, или исходная string, если не было экранирования или string была NULL.

**Форма вызова [`apr_pescape_shell`](../text.lm2#L623):**

```lm2
text\apr\pescape_shell(input_p input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L88) · [apr_escape.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2f4f6874bb5ca484"></a>
## `apr_pescape_urlencoded`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | string, которую нужно экранировать |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_urlencoded ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Urlencode — string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1,, возвращающая результат из пула.

**Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

**Форма вызова [`apr_pescape_urlencoded`](../text.lm2#L633):**

```lm2
text\apr\pescape_urlencoded(input_p input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L225) · [apr_escape.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f54519932b76938a"></a>
## `apr_pmemdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `m` | `const_void_ptr` | memory для дублирования |
| `n` | `apr_size_t` | Количество byte для дублирования |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_pmemdup ( apr_pool_t * p , const void * m , apr_size_t n ) __attribute__ ( ( alloc_size ( 3 ) ) )
```

Дублировать блок memory.

**Результат:** Новый блок memory или NULL, если m == NULL.

**Форма вызова [`apr_pmemdup`](../text.lm2#L813):**

```lm2
text\apr\pmemdup(input_p input_m input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L127) · [apr_strings.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fbbcb3cf99ab7549"></a>
## `apr_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aprset` | `@apr_pollfd_t` | structure опроса, которую мы будем использовать. |
| `numsock` | `apr_int32_t` | Количество descriptor, которые мы опрашиваем |
| `nsds` | `@apr_int32_t` | Количество сигнализированных descriptor (выходной parameter) |
| `timeout` | `apr_interval_time_t` | timeout в микросекундах.  Это максимум, а не минимум.  Если descriptor сигнализируется, function вернется раньше этого времени.  Если timeout отрицательный, function будет блокироваться до тех пор, пока не будет сигнализирован descriptor или пока не будет вызвана apr_pollset_wakeup(). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_poll ( apr_pollfd_t * aprset , apr_int32_t numsock , apr_int32_t * nsds , apr_interval_time_t timeout )
```

Опрос descriptor в structure опроса. Число сигнализированных descriptor возвращается в третьем argument. Это блокирующий вызов, и он не вернется до тех пор, пока не будет сигнализирован descriptor или не истечет timeout. field rtnevents в array apr_pollfd_t будет заполнено только в том случае, если return value равно APR_SUCCESS.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_poll`](../net.lm2#L9713):**

```lm2
net\event\apr\poll(input_aprset input_numsock input_nsds input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L284) · [apr_poll.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_565872ba9edffc6f"></a>
## `apr_poll_method_defname`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_poll_method_defname ( void )
```

Верните печатное представление method опроса по умолчанию (APR_POLLSET_DEFAULT).

**Нативный результат:** `const char *`.

**Форма вызова [`apr_poll_method_defname`](../net.lm2#L9856):**

```lm2
net\event\apr\poll_method_defname()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_poll.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L310) · [apr_poll.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5d33fd3aa0ac3aba"></a>
## `apr_pollcb_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | pollcb, к которому нужно добавить descriptor. |
| `descriptor` | `@apr_pollfd_t` | descriptor, который нужно добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_add ( apr_pollcb_t * pollcb , apr_pollfd_t * descriptor )
```

Добавьте descriptor socket или файла в pollcb. Если вы установили client_data в descriptor, это значение будет возвращаться в field client_data всякий раз, когда этот descriptor сигнализируется в apr_pollcb_poll(). В отличие от apr_pollset API, , descriptor не копируется, и пользователи должны сохранить memory, используемую descriptor, так как из apr_pollcb_poll им будет возвращен тот же pointer. Не добавляйте один и тот же descriptor socket или файла в один и тот же pollcb несколько раз, даже если запрошенные события различаются для разных вызовов apr_pollcb_add(). Если события, представляющие интерес для descriptor, изменяются, необходимо сначала удалить descriptor из pollcb с помощью apr_pollcb_remove(), а затем добавить его снова, указав все запрошенные события.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollcb_add`](../net.lm2#L9682):**

```lm2
net\event\apr\pollcb_add(input_pollcb input_descriptor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L361) · [apr_poll.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L378)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_848f4f22b877663a"></a>
## `apr_pollcb_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@@apr_pollcb_t` | pointer, в который нужно вернуть вновь созданный object. |
| `size` | `apr_uint32_t` | Максимальное количество descriptor, которые может вернуть один _poll. |
| `p` | `@apr_pool_t` | Пул, из которого следует выделить pollcb |
| `flags` | `apr_uint32_t` | Необязательные flag для изменения работы pollcb. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_create ( apr_pollcb_t * * pollcb , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags )
```

Настройка object pollcb Если flags содержит APR_POLLSET_WAKEABLE, тогда создается pollcb с дополнительным внутренним object канала, используемым для вызова apr_pollcb_wakeup(). Фактический размер pollcb в этом случае равен `size` + 1. Pollcb и поддерживается только на некоторых платформах; вызов apr_pollcb_create() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollcb_create`](../net.lm2#L9781):**

```lm2
net\event\apr\pollcb_create(input_pollcb input_size input_p input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L319) · [apr_poll.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0185c22b8fd3ccd9"></a>
## `apr_pollcb_create_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@@apr_pollcb_t` | pointer, в который нужно вернуть вновь созданный object. |
| `size` | `apr_uint32_t` | Максимальное количество descriptor, которые может вернуть один _poll. |
| `p` | `@apr_pool_t` | Пул, из которого следует выделить pollcb |
| `flags` | `apr_uint32_t` | Необязательные flag для изменения работы pollcb. |
| `method` | `apr_pollset_method_e` | Используемый method опроса. См. #apr_pollset_method_e.  Если этот method невозможно использовать, будет использоваться method по умолчанию, если не указан flag APR_POLLSET_NODEFAULT. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_create_ex ( apr_pollcb_t * * pollcb , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags , apr_pollset_method_e method )
```

Настройка object pollcb Если flags содержит APR_POLLSET_WAKEABLE, тогда создается pollcb с дополнительным внутренним object канала, используемым для вызова apr_pollcb_wakeup(). Фактический размер pollcb в этом случае равен `size` + 1. Pollcb и поддерживается только на некоторых платформах; вызов apr_pollcb_create_ex() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollcb_create_ex`](../net.lm2#L9803):**

```lm2
net\event\apr\pollcb_create_ex(input_pollcb input_size input_p input_flags input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L338) · [apr_poll.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1cec3b7b8348c78f"></a>
## `apr_pollcb_method_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | Polcb для использования |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pollcb_method_name ( apr_pollcb_t * pollcb )
```

Верните печатное представление method pollcb.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_pollcb_method_name`](../net.lm2#L9878):**

```lm2
net\event\apr\pollcb_method_name(input_pollcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L433) · [apr_poll.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L437)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a890da2b8f3e6d30"></a>
## `apr_pollcb_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | Polcb для использования |
| `timeout` | `apr_interval_time_t` | timeout в микросекундах.  Это максимум, а не минимум.  Если descriptor сигнализируется, function вернется раньше этого времени.  Если timeout отрицательный, function будет блокироваться до тех пор, пока не будет сигнализирован descriptor или пока не будет вызвана apr_pollcb_wakeup(). |
| `func` | `apr_pollcb_cb_t` | callback для вызова каждого активного descriptor. |
| `baton` | `@` | Непрозрачная эстафета передана callback. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_poll ( apr_pollcb_t * pollcb , apr_interval_time_t timeout , apr_pollcb_cb_t func , void * baton )
```

Блокировка активности descriptor(ов) в pollcb. О нескольких сигнализированных условиях для одного и того же descriptor можно сообщить в одном или нескольких вызовах callback, в зависимости от реализации. APR_EINTR будет возвращен, если набор опросов был создан с помощью APR_POLLSET_WAKEABLE и apr_pollcb_wakeup() был вызван во время ожидания активности.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollcb_poll`](../net.lm2#L9666):**

```lm2
net\event\apr\pollcb_poll(input_pollcb input_timeout input_func input_baton)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L403) · [apr_poll.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L420)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_612dda35d37ee29b"></a>
## `apr_pollcb_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | pollcb, из которого нужно удалить descriptor. |
| `descriptor` | `@apr_pollfd_t` | descriptor, который нужно удалить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_remove ( apr_pollcb_t * pollcb , apr_pollfd_t * descriptor )
```

Удалить descriptor из pollcb. Если descriptor не найден, возвращается APR_NOTFOUND. apr_pollcb_remove() нельзя использовать для удаления подмножества запрошенных событий для descriptor. field reqevents в parameter apr_pollfd_t должно содержать то же значение при удалении, что и при добавлении.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollcb_remove`](../net.lm2#L9691):**

```lm2
net\event\apr\pollcb_remove(input_pollcb input_descriptor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L380) · [apr_poll.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L389)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8693b60fab130aa4"></a>
## `apr_pollcb_wakeup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | Polcb для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_wakeup ( apr_pollcb_t * pollcb )
```

Прервите заблокированный вызов apr_pollcb_poll(). Если pollcb не был создан с помощью APR_POLLSET_WAKEABLE, return value — APR_EINIT.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollcb_wakeup`](../net.lm2#L9868):**

```lm2
net\event\apr\pollcb_wakeup(input_pollcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L425) · [apr_poll.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L431)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_404ae28788c9ec88"></a>
## `apr_pollset_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@apr_pollset_t` | Набор опросов, в который нужно добавить descriptor |
| `descriptor` | `@const_apr_pollfd_t` | descriptor, который нужно добавить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_add ( apr_pollset_t * pollset , const apr_pollfd_t * descriptor )
```

Добавьте descriptor socket или файла в набор опросов. Если вы установили client_data в descriptor, это значение будет возвращаться в field client_data каждый раз, когда этот descriptor сигнализируется в apr_pollset_poll(). Если набор опросов был создан с помощью APR_POLLSET_THREADSAFE и thread T1 заблокирован при вызове apr_pollset_poll() для этого же набора опросов, который модифицируется с помощью apr_pollset_add() в thread T2, текущий выполняющийся вызов apr_pollset_poll() в T1 либо: (1) автоматически включит вновь добавленный descriptor в набор просматриваемых descriptor, либо (2) немедленно вернется с APR_EINTR. Опция (1) рекомендуется, но опция (2) разрешена для реализаций, где опция (1) невозможна или непрактична. Если набор опросов был создан с помощью APR_POLLSET_NOCOPY, structure apr_pollfd_t, на которую ссылается descriptor, не будет скопирована и должна иметь lifetime, по крайней мере, такое же, как и набор опросов. Не добавляйте один и тот же descriptor socket или файла в один и тот же набор опросов несколько раз, даже если запрошенные события различаются для разных вызовов apr_pollset_add(). Если события, представляющие интерес для descriptor, изменяются, необходимо сначала удалить descriptor из набора опросов с помощью apr_pollset_remove(), а затем добавить его снова, указав все запрошенные события.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_add`](../net.lm2#L9751):**

```lm2
net\event\apr\pollset_add(input_pollset input_descriptor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L203) · [apr_poll.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c6f73288fc413dbb"></a>
## `apr_pollset_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@@apr_pollset_t` | pointer, в который нужно вернуть вновь созданный object. |
| `size` | `apr_uint32_t` | Максимальное количество descriptor, которые может содержать этот набор опросов. |
| `p` | `@apr_pool_t` | Пул, из которого следует выделить набор опросов |
| `flags` | `apr_uint32_t` | Необязательные flag для изменения работы набора опросов. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_create ( apr_pollset_t * * pollset , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags )
```

Настройка object набора опросов. Если flags содержит APR_POLLSET_THREADSAFE, то создается набор опросов, в котором можно безопасно выполнять одновременные вызовы apr_pollset_add(), apr_pollset_remove()  и apr_pollset_poll() из отдельных thread. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается. Если flags содержит APR_POLLSET_WAKEABLE, то создается набор опросов с дополнительным внутренним object канала, используемым для вызова apr_pollset_wakeup(). Фактический размер набора опросов в этом случае равен `size` + 1. . Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create() завершится ошибкой с APR_ENOTIMPL на платформах, где он не поддерживается. Если flags содержит APR_POLLSET_NOCOPY, то structure apr_pollfd_t, переданные в apr_pollset_add(), не копируются и должны иметь lifetime, по крайней мере, такое же, как и набор опросов. Некоторые method опроса (включая APR_POLLSET_KQUEUE, APR_POLLSET_PORT,  и APR_POLLSET_EPOLL) не имеют фиксированного ограничения на размер набора опросов. Для этих method parameter size управляет максимальным количеством descriptor, которые будут возвращены одним вызовом apr_pollset_poll().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_create`](../net.lm2#L9823):**

```lm2
net\event\apr\pollset_create(input_pollset input_size input_p input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L125) · [apr_poll.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L154)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7543601591e1a4f9"></a>
## `apr_pollset_create_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@@apr_pollset_t` | pointer, в который нужно вернуть вновь созданный object. |
| `size` | `apr_uint32_t` | Максимальное количество descriptor, которые может содержать этот набор опросов. |
| `p` | `@apr_pool_t` | Пул, из которого следует выделить набор опросов |
| `flags` | `apr_uint32_t` | Необязательные flag для изменения работы набора опросов. |
| `method` | `apr_pollset_method_e` | Используемый method опроса. См. #apr_pollset_method_e.  Если этот method невозможно использовать, будет использоваться method по умолчанию, если не указан flag APR_POLLSET_NODEFAULT. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_create_ex ( apr_pollset_t * * pollset , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags , apr_pollset_method_e method )
```

Настройка object набора опросов. Если flags содержит APR_POLLSET_THREADSAFE, то создается набор опросов, в котором можно безопасно выполнять одновременные вызовы apr_pollset_add(), apr_pollset_remove()  и apr_pollset_poll() из отдельных thread. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create_ex() завершится с ошибкой APR_ENOTIMPL на платформах, где он не поддерживается. Если flags содержит APR_POLLSET_WAKEABLE, то создается набор опросов с дополнительным внутренним object канала, используемым для вызова apr_pollset_wakeup(). Фактический размер набора опросов в этом случае равен размеру + 1. Эта функция поддерживается только на некоторых платформах; вызов apr_pollset_create_ex() завершится ошибкой с APR_ENOTIMPL на платформах, где он не поддерживается. Если flags содержит APR_POLLSET_NOCOPY, то structure apr_pollfd_t, переданные в apr_pollset_add(), не копируются и должны иметь lifetime, по крайней мере, такое же, как и набор опросов. Некоторые method опроса (включая APR_POLLSET_KQUEUE, APR_POLLSET_PORT,  и APR_POLLSET_EPOLL) не имеют фиксированного ограничения на размер набора опросов. Для этих method parameter размера контролирует максимальное количество descriptor, которые будут возвращены одним вызовом apr_pollset_poll().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_create_ex`](../net.lm2#L9846):**

```lm2
net\event\apr\pollset_create_ex(input_pollset input_size input_p input_flags input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L159) · [apr_poll.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L191)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2943a4e815559b68"></a>
## `apr_pollset_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@apr_pollset_t` | Набор опросов, который нужно уничтожить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_destroy ( apr_pollset_t * pollset )
```

Уничтожить object опроса

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_destroy`](../net.lm2#L9889):**

```lm2
net\event\apr\pollset_destroy(input_pollset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L197) · [apr_poll.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L201)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_93bf8456bc63757f"></a>
## `apr_pollset_method_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@apr_pollset_t` | Набор опросов для использования |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pollset_method_name ( apr_pollset_t * pollset )
```

Возвращает печатное представление method опроса.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_pollset_method_name`](../net.lm2#L9906):**

```lm2
net\event\apr\pollset_method_name(input_pollset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L304) · [apr_poll.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L308)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_860d9c2027098f28"></a>
## `apr_pollset_poll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@apr_pollset_t` | Набор опросов для использования |
| `timeout` | `apr_interval_time_t` | timeout в микросекундах.  Это максимум, а не минимум.  Если descriptor сигнализируется, function вернется раньше этого времени.  Если timeout отрицательный, function будет блокироваться до тех пор, пока не будет сигнализирован descriptor или пока не будет вызвана apr_pollset_wakeup(). |
| `num` | `@apr_int32_t` | Количество сигнальных descriptor (выходной parameter) |
| `descriptors` | `@@const_apr_pollfd_t` | array сигнальных descriptor (выходной parameter) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_poll ( apr_pollset_t * pollset , apr_interval_time_t timeout , apr_int32_t * num , const apr_pollfd_t * * descriptors )
```

Блокировка активности descriptor(ов) в наборе опросов APR_EINTR будет возвращена, если набор опросов был создан с помощью APR_POLLSET_WAKEABLE, apr_pollset_wakeup() , был вызван во время ожидания активности, и во время пробуждающего вызова не было никаких сигнальных descriptor. О нескольких сигнализированных условиях для одного и того же descriptor можно сообщить в одной или нескольких возвращаемых structure apr_pollfd_t, в зависимости от реализации.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_poll`](../net.lm2#L9735):**

```lm2
net\event\apr\pollset_poll(input_pollset input_timeout input_num input_descriptors)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L253) · [apr_poll.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_66ebe91fdc60e200"></a>
## `apr_pollset_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@apr_pollset_t` | Набор опросов, из которого нужно удалить descriptor |
| `descriptor` | `@const_apr_pollfd_t` | descriptor, который нужно удалить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_remove ( apr_pollset_t * pollset , const apr_pollfd_t * descriptor )
```

Удаление descriptor из набора опросов. Если descriptor не найден, возвращается APR_NOTFOUND. Если набор опросов был создан с помощью APR_POLLSET_THREADSAFE и thread T1 заблокирован при вызове apr_pollset_poll() для этого же набора опросов, который модифицируется с помощью apr_pollset_remove() в thread T2, текущий выполняющийся вызов apr_pollset_poll() в T1 либо: (1) автоматически исключит вновь добавленный descriptor из набора descriptor, которые он просматривает, либо (2) немедленно вернется с APR_EINTR. Опция (1) рекомендуется, но опция (2) разрешена для реализаций, где опция (1) невозможна или непрактична. apr_pollset_remove() нельзя использовать для удаления подмножества запрошенных событий для descriptor. field reqevents в parameter apr_pollfd_t должно содержать то же значение при удалении, что и при добавлении.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_remove`](../net.lm2#L9761):**

```lm2
net\event\apr\pollset_remove(input_pollset input_descriptor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L232) · [apr_poll.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L250)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e2cd60cd48fc85d7"></a>
## `apr_pollset_wakeup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pollset` | `@apr_pollset_t` | Набор опросов для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_wakeup ( apr_pollset_t * pollset )
```

Прервите заблокированный вызов apr_pollset_poll(). Если набор опросов не был создан с помощью APR_POLLSET_WAKEABLE, return value — APR_EINIT.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pollset_wakeup`](../net.lm2#L9896):**

```lm2
net\event\apr\pollset_wakeup(input_pollset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_poll.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L276) · [apr_poll.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L282)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b070189d90fa1695"></a>
## `apr_pool_abort_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для получения function прерывания. |

**Тип результата LMX:** `apr_abortfunc_t`.

```c
APR_DECLARE ( apr_abortfunc_t ) apr_pool_abort_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получите function прерывания, связанную с указанным пулом.

**Результат:** function прерывания для данного пула.

**Форма вызова [`apr_pool_abort_get`](../os.lm2#L4142):**

```lm2
os\memory\apr\pool_abort_get(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L502) · [apr_pools.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L507)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_db2ca0eee6fd6981"></a>
## `apr_pool_abort_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `abortfunc` | `apr_abortfunc_t` | Обработчик, вызываемый при неудачном выделении памяти из пула. † |
| `pool` | `@apr_pool_t` | Пул памяти APR, владеющий выделениями и зарегистрированными действиями очистки этой операции. † |

```c
APR_DECLARE ( void ) apr_pool_abort_set ( apr_abortfunc_t abortfunc , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 ) ) )
```

Установите function, которая будет вызываться при возникновении ошибки выделения. Если программа хочет, чтобы APR завершил работу при ошибке memory allocation, то можно вызвать эту function, чтобы установить используемый callback (для выполнения очистки и последующего выхода). Если эта function не вызывается, то APR вернет ошибку и ожидает, что вызывающая программа обработает ее соответствующим образом.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_abort_set`](../os.lm2#L3431):**

```lm2
os\memory\apr\pool_abort_set(input_abortfunc input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L490) · [apr_pools.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L498)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_639abca20c8ad815"></a>
## `apr_pool_allocator_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул, из которого нужно получить allocator. |

**Тип результата LMX:** `@apr_allocator_t`.

```c
APR_DECLARE ( apr_allocator_t * ) apr_pool_allocator_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Найдите allocator пула

**Нативный результат:** `apr_allocator_t *`.

**Форма вызова [`apr_pool_allocator_get`](../os.lm2#L4152):**

```lm2
os\memory\apr\pool_allocator_get(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L350) · [apr_pools.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L354)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_580a134934c66df9"></a>
## `apr_pool_child_cleanup_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул зарегистрированной очистки |
| `data` | `const_void_ptr` | Данные зарегистрированной уборки |
| `plain_cleanup` | `apr_pool_child_cleanup_set_plain_cleanup_callback` | Простая function очистки зарегистрированной очистки |
| `child_cleanup` | `apr_pool_child_cleanup_set_child_cleanup_callback` | function регистрации в качестве дочерней очистки |

```c
APR_DECLARE ( void ) apr_pool_child_cleanup_set ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) , apr_status_t ( * child_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 , 4 ) ) )
```

Замените дочернюю function очистки ранее зарегистрированной очистки.

В последней зарегистрированной очистке с `p`, имеющей те же значения данных и `plain_cleanup`, зарегистрированная дочерняя function очистки будет заменена на `child_cleanup.`.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_child_cleanup_set`](../os.lm2#L3654):**

```lm2
os\memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L667) · [apr_pools.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L679)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c24379bca1948eb0"></a>
## `apr_pool_cleanup_for_exec`

### Аргументы

Без аргументов.

```c
APR_DECLARE ( void ) apr_pool_cleanup_for_exec ( void )
```

Запустите все зарегистрированные дочерние процессы очистки для подготовки к вызову exec() в разветвленном дочернем элементе - закройте файлы и т. д., но *не* очищайте buffer ввода-вывода, *не* ждите подпроцессов и *не* освобождайте memory.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_cleanup_for_exec`](../os.lm2#L4017):**

```lm2
os\memory\apr\pool_cleanup_for_exec()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_pools.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L709) · [apr_pools.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L715)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4116059f17dec9ea"></a>
## `apr_pool_cleanup_kill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн, из которого удаляется очистка |
| `data` | `const_void_ptr` | Данные зарегистрированной уборки |
| `cleanup` | `apr_pool_cleanup_kill_cleanup_callback` | function удаления из очистки |

```c
APR_DECLARE ( void ) apr_pool_cleanup_kill ( apr_pool_t * p , const void * data , apr_status_t ( * cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )
```

Удалите ранее зарегистрированную function очистки.

Последняя зарегистрированная очистка с `p`, имеющая те же значения данных и `cleanup`, будет удалена.

По какой-то странной причине этой function обрабатывается только plain_cleanup.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_cleanup_kill`](../os.lm2#L3668):**

```lm2
os\memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L651) · [apr_pools.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L663)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_386e1f35338c8740"></a>
## `apr_pool_cleanup_null`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Данные, подлежащие очистке, не будут использоваться этой function. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE_NONSTD ( apr_status_t ) apr_pool_cleanup_null ( void * data )
```

Пустая function очистки.

Передается в apr_pool_cleanup_register(), когда очистка не требуется.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_cleanup_null`](../os.lm2#L4035):**

```lm2
os\memory\apr\pool_cleanup_null(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L700) · [apr_pools.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L707)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2f79ced5aab73f05"></a>
## `apr_pool_cleanup_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, в котором будет зарегистрирована очистка |
| `data` | `const_void_ptr` | Данные для передачи в function очистки. |
| `plain_cleanup` | `apr_pool_cleanup_register_plain_cleanup_callback` | function, вызываемая при очистке или уничтожении пула |
| `child_cleanup` | `apr_pool_cleanup_register_child_cleanup_callback` | function, вызываемая при запуске дочернего процесса — очевидно, эта function вызывается в дочернем процессе! |

```c
APR_DECLARE ( void ) apr_pool_cleanup_register ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) , apr_status_t ( * child_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 , 4 ) ) )
```

Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_cleanup_register`](../os.lm2#L3685):**

```lm2
os\memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L619) · [apr_pools.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L628)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0a859421a8778e76"></a>
## `apr_pool_cleanup_run`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн, из которого удаляется очистка |
| `data` | `@` | Данные, которые нужно удалить из очистки |
| `cleanup` | `apr_pool_cleanup_run_cleanup_callback` | function удаления из очистки |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_cleanup_run ( apr_pool_t * p , void * data , apr_status_t ( * cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )
```

Немедленно запустите указанную function очистки и отмените ее регистрацию.

Последняя зарегистрированная очистка `p`, имеющая те же значения данных и `cleanup`, будет удалена, а `cleanup` будет вызван с `data` в качестве argument.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_cleanup_run`](../os.lm2#L3739):**

```lm2
os\memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L685) · [apr_pools.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_145dfedb678bf212"></a>
## `apr_pool_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн, который нужно очистить |

```c
APR_DECLARE ( void ) apr_pool_clear ( apr_pool_t * p ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Очистите всю memory в пуле и запустите все очистки. Это также уничтожает все подпулы. На самом деле это не освобождает memory, а просто позволяет пулу повторно использовать эту memory для следующего выделения.

**Нативный результат:** `void`.

см.: apr_pool_destroy()

**Форма вызова [`apr_pool_clear`](../os.lm2#L4113):**

```lm2
os\memory\apr\pool_clear(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L357) · [apr_pools.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L365)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e3dd53daabcb4e6d"></a>
## `apr_pool_clear_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | См.: apr_pool_clear. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

```c
APR_DECLARE ( void ) apr_pool_clear_debug ( apr_pool_t * p , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отладочная версия apr_pool_clear. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_clear в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_clear в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_clear напрямую.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_clear_debug`](../os.lm2#L3617):**

```lm2
os\memory\apr\pool_clear_debug(input_p input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L367) · [apr_pools.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L380)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4e896e8777faf2b5"></a>
## `apr_pool_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Бассейн, который мы только что создали. |
| `parent` | `@apr_pool_t` | Родительский пул.  Если это NULL, новый пул является корневым.  Если это не NULL, новый пул унаследует все атрибуты родительского пула, за исключением того, что apr_pool_t будет подпулом. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create ( apr_pool_t * * newpool , apr_pool_t * parent )
```

Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_create`](../os.lm2#L3878):**

```lm2
os\memory\apr\pool_create(input_newpool input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L301) · [apr_pools.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L314)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_033469b03fb18737"></a>
## `apr_pool_create_core`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Бассейн, который мы только что создали. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_core ( apr_pool_t * * newpool )
```

Создайте новый неуправляемый пул.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_create_core`](../os.lm2#L4224):**

```lm2
os\memory\apr\pool_create_core(input_newpool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L327) · [apr_pools.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fd68067c798b54f6"></a>
## `apr_pool_create_core_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Бассейн, который мы только что создали. |
| `abort_fn` | `apr_abortfunc_t` | function, которую следует использовать, если пул не может выделить больше memory. |
| `allocator` | `@apr_allocator_t` | allocator, который будет использоваться с новым пулом.  Если NULL, будет создан новый allocator с новым пулом в качестве владельца. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_core_ex ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator )
```

Создайте новый пул.

**Нативный результат:** `apr_status_t`.

устарел: @see apr_pool_create_unmanaged_ex.

**Форма вызова [`apr_pool_create_core_ex`](../os.lm2#L3822):**

```lm2
os\memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L202) · [apr_pools.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L206) · [apr_pools.c:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/memory/unix/apr_pools.c#L1131) · [apr_pools.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L210)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d9fcf5692234bffe"></a>
## `apr_pool_create_core_ex_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | @ см. apr_pool_create_unmanaged. |
| `abort_fn` | `apr_abortfunc_t` | @ см. apr_pool_create_unmanaged. |
| `allocator` | `@apr_allocator_t` | @ см. apr_pool_create_unmanaged. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_core_ex_debug ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line )
```

Отладочная версия apr_pool_create_core_ex.

**Нативный результат:** `apr_status_t`.

устарел: @see apr_pool_create_unmanaged_ex_debug.

**Форма вызова [`apr_pool_create_core_ex_debug`](../os.lm2#L3850):**

```lm2
os\memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L260) · [apr_pools.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L264) · [apr_pools.c:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/memory/unix/apr_pools.c#L2086) · [apr_pools.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L269)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4c29962c25cfc890"></a>
## `apr_pool_create_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Бассейн, который мы только что создали. |
| `parent` | `@apr_pool_t` | Родительский пул.  Если это NULL, новый пул является корневым.  Если это не NULL, новый пул унаследует все атрибуты родительского пула, за исключением того, что apr_pool_t будет подпулом. |
| `abort_fn` | `apr_abortfunc_t` | function, которую следует использовать, если пул не может выделить больше memory. |
| `allocator` | `@apr_allocator_t` | allocator, который будет использоваться с новым пулом.  Если NULL, будет использоваться allocator родительского пула. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_ex ( apr_pool_t * * newpool , apr_pool_t * parent , apr_abortfunc_t abort_fn , apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Создайте новый пул. Эта function является thread-safe в том смысле, что несколько thread могут безопасно создавать подпулы одного и того же родительского пула одновременно. Аналогично, подпул может быть создан одним thread в то время, когда другой thread обращается к родительскому пулу.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_create_ex`](../os.lm2#L3921):**

```lm2
os\memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L181) · [apr_pools.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f4c521c3410a9d05"></a>
## `apr_pool_create_ex_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | @ см. apr_pool_create. |
| `parent` | `@apr_pool_t` | @ см. apr_pool_create. |
| `abort_fn` | `apr_abortfunc_t` | @ см. apr_pool_create. |
| `allocator` | `@apr_allocator_t` | @ см. apr_pool_create. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_ex_debug ( apr_pool_t * * newpool , apr_pool_t * parent , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отладочная версия apr_pool_create_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_ex_debug напрямую.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_create_ex_debug`](../os.lm2#L3900):**

```lm2
os\memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L231) · [apr_pools.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a2345c5ec91a6c1f"></a>
## `apr_pool_create_unmanaged`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Принимает заново созданный неуправляемый пул APR. † |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged ( apr_pool_t * * newpool )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_create_unmanaged`](../os.lm2#L4229):**

```lm2
os\memory\apr\pool_create_unmanaged(input_newpool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6b48a0a89d83f65c"></a>
## `apr_pool_create_unmanaged_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Бассейн, который мы только что создали. |
| `abort_fn` | `apr_abortfunc_t` | function, которую следует использовать, если пул не может выделить больше memory. |
| `allocator` | `@apr_allocator_t` | allocator, который будет использоваться с новым пулом.  Если NULL, будет создан новый allocator с новым пулом в качестве владельца. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged_ex ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Создайте новый неуправляемый пул. Неуправляемый пул — это специальный пул без родительского элемента; он не будет уничтожен при apr_terminate. Его необходимо явно уничтожить, вызвав apr_pool_destroy, чтобы предотвратить утечку memory. Использование этой function не рекомендуется, подумайте дважды, действительно ли она вам нужна.

**Нативный результат:** `apr_status_t`.

предупреждение: любые дочерние очистки, зарегистрированные в новом пуле или в его подпулах, не будут выполняться во время вызова apr_proc_create(), поэтому ресурсы, созданные в иерархии пула "unmanaged", будут передаваться дочерним процессам.

**Форма вызова [`apr_pool_create_unmanaged_ex`](../os.lm2#L3833):**

```lm2
os\memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L210) · [apr_pools.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L226)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ef36af741f11d7eb"></a>
## `apr_pool_create_unmanaged_ex_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `newpool` | `@@apr_pool_t` | @ см. apr_pool_create_unmanaged. |
| `abort_fn` | `apr_abortfunc_t` | @ см. apr_pool_create_unmanaged. |
| `allocator` | `@apr_allocator_t` | @ см. apr_pool_create_unmanaged. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged_ex_debug ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отладочная версия apr_pool_create_unmanaged_ex. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_create_unmanaged_ex в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_create_core_ex в оболочке, доверьтесь макросу и не вызывайте apr_pool_create_core_ex_debug напрямую.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_create_unmanaged_ex_debug`](../os.lm2#L3862):**

```lm2
os\memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L269) · [apr_pools.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L284)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_228191a45a91b2fd"></a>
## `apr_pool_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн, который нужно уничтожить |

```c
APR_DECLARE ( void ) apr_pool_destroy ( apr_pool_t * p ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Уничтожьте бассейн. Это действие аналогично apr_pool_clear(), а затем освобождает всю memory. Это действительно освободит memory

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_destroy`](../os.lm2#L4120):**

```lm2
os\memory\apr\pool_destroy(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L389) · [apr_pools.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L395)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bcd8bf9a73c6c582"></a>
## `apr_pool_destroy_debug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | См.: apr_pool_destroy. |
| `file_line` | `const_char_ptr` | Откуда вызывается function. Обычно это APR_POOL__FILE_LINE__. |

```c
APR_DECLARE ( void ) apr_pool_destroy_debug ( apr_pool_t * p , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отладочная версия apr_pool_destroy. Доступно только в том случае, если определен APR_POOL_DEBUG. Вызовите это напрямую, если у вас есть вызовы apr_pool_destroy в function-оболочке и вы хотите переопределить argument file_line, чтобы отразить вызывающую сторону вашей function-оболочки. Если у вас нет apr_pool_destroy в оболочке, доверьтесь макросу и не вызывайте apr_pool_destroy_debug напрямую.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_destroy_debug`](../os.lm2#L3627):**

```lm2
os\memory\apr\pool_destroy_debug(input_p input_file_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L397) · [apr_pools.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L410)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_66fe0561c79c44b1"></a>
## `apr_pool_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mem` | `const_void_ptr` | Вещь, выделенная в пуле |

**Тип результата LMX:** `@apr_pool_t`.

```c
APR_DECLARE ( apr_pool_t * ) apr_pool_find ( const void * mem )
```

Найдите пул из чего-то выделенного в нем.

**Результат:** Пул, в котором он размещен

**Форма вызова [`apr_pool_find`](../os.lm2#L3416):**

```lm2
os\memory\apr\pool_find(input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L770) · [apr_pools.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L775)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c90d9119c769e4a8"></a>
## `apr_pool_initialize`

### Аргументы

Без аргументов.

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_initialize ( void )
```

Настройте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_initialize.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_initialize`](../os.lm2#L4008):**

```lm2
os\memory\apr\pool_initialize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_pools.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L158) · [apr_pools.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3dff6f432232e09d"></a>
## `apr_pool_is_ancestor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_pool_t` | Бассейн для поиска |
| `b` | `@apr_pool_t` | Бассейн для поиска |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_pool_is_ancestor ( apr_pool_t * a , apr_pool_t * b )
```

Определите, является ли пул a предком пула b. при компиляции с APR_POOL_DEBUG эта function также вернет true, если A является пулом, для которого вызывающая сторона (с использованием apr_pool_join) гарантировала, что lifetime будет не меньше, чем у некоторого предка пула B.

**Результат:** Истинно, если a является предком b, NULL считается предком всех пулов.

**Форма вызова [`apr_pool_is_ancestor`](../os.lm2#L4092):**

```lm2
os\memory\apr\pool_is_ancestor(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L518) · [apr_pools.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L529)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a48199a06c350de9"></a>
## `apr_pool_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Родительский пул |
| `sub` | `@apr_pool_t` | Подпул |

```c
APR_DECLARE ( void ) apr_pool_join ( apr_pool_t * p , apr_pool_t * sub ) __attribute__ ( ( nonnull ( 2 ) ) )
```

Гарантируйте, что подпул имеет то же lifetime, что и родительский.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_join`](../os.lm2#L4103):**

```lm2
os\memory\apr\pool_join(input_p input_sub)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L762) · [apr_pools.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L767)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cd866911a67e0599"></a>
## `apr_pool_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн, который нужно запереть |
| `flag` | `int` | flag |

```c
APR_DECLARE ( void ) apr_pool_lock ( apr_pool_t * pool , int flag )
```

Заблокировать пул

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_lock`](../os.lm2#L3724):**

```lm2
os\memory\apr\pool_lock(input_pool input_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L786) · [apr_pools.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L791)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_64768c8245805e25"></a>
## `apr_pool_note_subprocess`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_pool_t` | Пул, который будет использоваться для определения lifetime процессов. |
| `proc` | `@apr_proc_t` | Процесс регистрации |
| `how` | `apr_kill_conditions_e` | Как убить процесс, один из:  APR_KILL_NEVER -- процесс никогда не отправляет никаких сигналов APR_KILL_ALWAYS -- процесс отправляется SIGKILL при очистке apr_pool_t APR_KILL_AFTER_TIMEOUT -- SIGTERM, подождать 3 секунд, SIGKILL APR_JUST_WAIT          --  ждать вечно, пока процесс завершится APR_KILL_ONLY_ONCE -- отправить SIGTERM, а затем подождите |

```c
APR_DECLARE ( void ) apr_pool_note_subprocess ( apr_pool_t * a , apr_proc_t * proc , apr_kill_conditions_e how )
```

Зарегистрируйте процесс, который будет завершен при выходе из строя пула.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_note_subprocess`](../os.lm2#L8784):**

```lm2
os\thread\apr\pool_note_subprocess(input_a input_proc input_how)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L787) · [apr_thread_proc.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L800)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_75531af439b99605"></a>
## `apr_pool_num_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Бассейн для проверки |
| `recurse` | `int` | Рекурсия/включение размеров подпулов |

**Тип результата LMX:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_pool_num_bytes ( apr_pool_t * p , int recurse ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Сообщить о количестве byte, находящихся в настоящее время в пуле

**Результат:** Количество byte

**Форма вызова [`apr_pool_num_bytes`](../os.lm2#L3713):**

```lm2
os\memory\apr\pool_num_bytes(input_p input_recurse)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L777) · [apr_pools.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L783)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3ef48c53a5b202c0"></a>
## `apr_pool_parent_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Пул для получения родительского пула. |

**Тип результата LMX:** `@apr_pool_t`.

```c
APR_DECLARE ( apr_pool_t * ) apr_pool_parent_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Получить родительский пул указанного пула.

**Результат:** Родитель данного пула.

**Форма вызова [`apr_pool_parent_get`](../os.lm2#L4131):**

```lm2
os\memory\apr\pool_parent_get(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L510) · [apr_pools.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L515)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d982e928f1b828e1"></a>
## `apr_pool_pre_cleanup_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, в котором будет зарегистрирована очистка |
| `data` | `const_void_ptr` | Данные для передачи в function очистки. |
| `plain_cleanup` | `apr_pool_pre_cleanup_register_plain_cleanup_callback` | function, вызываемая при очистке или уничтожении пула |

```c
APR_DECLARE ( void ) apr_pool_pre_cleanup_register ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )
```

Зарегистрируйте function, которая будет вызываться при очистке или уничтожении пула.

В отличие от apr_pool_cleanup_register, который регистрирует очистку, вызываемую после уничтожения всех подпулов, эта function регистрирует function, которая будет вызываться перед уничтожением любого из подпулов.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_pre_cleanup_register`](../os.lm2#L3699):**

```lm2
os\memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L634) · [apr_pools.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L646)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9696868f98f7de64"></a>
## `apr_pool_tag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@apr_pool_t` | Бассейн для тегирования |
| `tag` | `const_char_ptr` | Тег |

```c
APR_DECLARE ( void ) apr_pool_tag ( apr_pool_t * pool , const char * tag ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Пометить пул (дать ему имя)

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_tag`](../os.lm2#L3638):**

```lm2
os\memory\apr\pool_tag(input_pool input_tag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L531) · [apr_pools.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L536)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b8b357993637937f"></a>
## `apr_pool_terminate`

### Аргументы

Без аргументов.

```c
APR_DECLARE ( void ) apr_pool_terminate ( void )
```

Уничтожьте все внутренние structure, необходимые для использования пулов. Программам не нужно вызывать это напрямую. APR автоматически вызовет это из apr_terminate.

**Нативный результат:** `void`.

**Форма вызова [`apr_pool_terminate`](../os.lm2#L4024):**

```lm2
os\memory\apr\pool_terminate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_pools.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L166) · [apr_pools.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d94cf1f5aa14f77b"></a>
## `apr_pool_userdata_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@@` | Пользовательские данные, связанные с пулом. |
| `key` | `const_char_ptr` | Ключ для получения данных |
| `pool` | `@apr_pool_t` | Текущий пул. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_userdata_get ( void * * data , const char * key , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

Верните данные, связанные с текущим пулом.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_pool_userdata_get`](../os.lm2#L3754):**

```lm2
os\memory\apr\pool_userdata_get(input_data input_key input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L594) · [apr_pools.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_37424d303ceb7aa2"></a>
## `apr_pool_userdata_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Пользовательские данные, связанные с пулом. |
| `key` | `const_char_ptr` | Ключ для использования для ассоциации |
| `cleanup` | `apr_pool_userdata_set_cleanup_callback` | Программа очистки, которую следует использовать для очистки данных (NULL, если ее нет). |
| `pool` | `@apr_pool_t` | Текущий пул |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_userdata_set ( const void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 , 4 ) ) )
```

Установите данные, связанные с текущим пулом

**Нативный результат:** `apr_status_t`.

предупреждение: данные, которые будут прикреплены к пулу, должны иметь срок жизни, по крайней мере, до тех пор, пока пул, к которому они прикреплены.

Пользователи APR должны проявлять осторожность при выборе EXTREME при выборе ключа для своих данных.  Можно случайно перезаписать данные, выбрав ключ, который использует другая часть программы.
Поэтому рекомендуется принять меры для обеспечения постоянного использования уникальных ключей для всех object пользовательских данных в определенном пуле (один и тот же ключ в двух разных пулах или в пуле и одном из его подпулов допускается).  Тщательное добавление префиксов в namespace к именам ключей — типичный способ обеспечить эту уникальность.

**Форма вызова [`apr_pool_userdata_set`](../os.lm2#L3463):**

```lm2
os\memory\apr\pool_userdata_set(input_data input_key input_cleanup input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L544) · [apr_pools.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L563)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e2d1f7c8137ac563"></a>
## `apr_pool_userdata_setn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_void_ptr` | Пользовательские данные, связанные с пулом. |
| `key` | `const_char_ptr` | Ключ для использования для ассоциации |
| `cleanup` | `apr_pool_userdata_setn_cleanup_callback` | Программа очистки, которую следует использовать для очистки данных (NULL, если ее нет). |
| `pool` | `@apr_pool_t` | Текущий пул |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_userdata_setn ( const void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 , 4 ) ) )
```

Установите данные, связанные с текущим пулом

**Нативный результат:** `apr_status_t`.

примечание: то же, что и apr_pool_userdata_set(), за исключением того, что эта версия не создает копию ключа (эта function полезна, например, когда ключ является строковым литералом)
предупреждение: это не следует использовать, если ключ может каким-либо образом изменить address между вызовом apr_pool_userdata_setn() и последующим apr_pool_userdata_get() для этого ключа, например, если статическая string используется в качестве ключа пользовательских данных в DSO, а DSO может быть выгружен и перезагружен между _setn() и _get().  Ты
в таких случаях необходимо использовать apr_pool_userdata_set().
предупреждение: в более общем плане ключ и данные, которые будут прикреплены к пулу, должны иметь срок службы, по крайней мере, такой же, как и сам пул.

**Форма вызова [`apr_pool_userdata_setn`](../os.lm2#L3480):**

```lm2
os\memory\apr\pool_userdata_setn(input_data input_key input_cleanup input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_pools.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L569) · [apr_pools.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L588)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8082b29d759e385d"></a>
## `apr_proc_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_proc` | `@apr_proc_t` | Полученный handle процесса. |
| `progname` | `const_char_ptr` | Программа для запуска |
| `args` | `const_char_ptr_const_ptr` | argument для передачи в новую программу.  Первым должно быть название программы. |
| `env` | `const_char_ptr_const_ptr` | Новая таблица среды для нового процесса.  Это должен быть список string, заканчивающихся NULL. Этот argument игнорируется для команд type APR_PROGRAM_ENV, APR_PROGRAM_PATH,  и APR_SHELLCMD_ENV. |
| `attr` | `@apr_procattr_t` | procattr, который мы должны использовать, чтобы определить, как создать новый процесс |
| `pool` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_create ( apr_proc_t * new_proc , const char * progname , const char * const * args , const char * const * env , apr_procattr_t * attr , apr_pool_t * pool )
```

Создайте новый процесс и выполните новую программу внутри этого процесса.

**Нативный результат:** `apr_status_t`.

примечание: эта function возвращается, не дожидаясь завершения нового процесса; используйте для этого apr_proc_wait.

**Форма вызова [`apr_proc_create`](../os.lm2#L8845):**

```lm2
os\thread\apr\proc_create(input_new_proc input_progname input_args input_env input_attr input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L607) · [apr_thread_proc.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L623)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6393b7e1c6aa72b4"></a>
## `apr_proc_detach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `daemonize` | `int` | установите ненулевое значение, если процесс должен демонизироваться и стать фоновым процессом, иначе он останется на переднем плане. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_detach ( int daemonize )
```

Отсоедините процесс от управляющего терминала.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_detach`](../os.lm2#L8641):**

```lm2
os\thread\apr\proc_detach(input_daemonize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L695) · [apr_thread_proc.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L701)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_abfc3e230f98aaba"></a>
## `apr_proc_fork`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | Полученный handle процесса. |
| `cont` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_fork ( apr_proc_t * proc , apr_pool_t * cont )
```

На данный момент это единственный непереносимый вызов в APR. Это выполняет стандартную вилку Unix. возвращает APR_INCHILD для дочернего элемента и APR_INPARENT для родительского элемента или ошибку.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_fork`](../os.lm2#L8888):**

```lm2
os\thread\apr\proc_fork(input_proc input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L596) · [apr_thread_proc.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L604)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2bdce5611f79d8a4"></a>
## `apr_proc_kill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | Процесс завершения. |
| `sig` | `int` | Как убить процесс. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_kill ( apr_proc_t * proc , int sig )
```

Завершить процесс.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_kill`](../os.lm2#L8858):**

```lm2
os\thread\apr\proc_kill(input_proc input_sig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L780) · [apr_thread_proc.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L785)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a228df205062c310"></a>
## `apr_proc_mutex_child_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@@apr_proc_mutex_t` | Недавно вновь открытая structure mutex. |
| `fname` | `const_char_ptr` | Имя файла, которое будет использоваться, если этого требует механизм mutex.  Этот argument всегда должен быть предоставлен.  Код mutex сам определит, следует ли его использовать.  Это имя файла должно быть тем же, которое было передано в apr_proc_mutex_create(). |
| `pool` | `@apr_pool_t` | Бассейн для работы. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_child_init ( apr_proc_mutex_t * * mutex , const char * fname , apr_pool_t * pool )
```

Повторно откройте mutex в дочернем процессе. Эту function необходимо вызывать для обеспечения переносимости, даже если базовый механизм lock этого не требует.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_mutex_child_init`](../os.lm2#L9350):**

```lm2
os\thread\apr\proc_mutex_child_init(input_mutex input_fname input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L87) · [apr_proc_mutex.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L98)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4dac23351169cce9"></a>
## `apr_proc_mutex_cleanup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@` | mutex для уничтожения. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_cleanup ( void * mutex )
```

Уничтожьте mutex и освободите memory, связанную с lock.

**Нативный результат:** `apr_status_t`.

Примечание. Эта function обычно используется для прекращения очистки уже созданного mutex.

**Форма вызова [`apr_proc_mutex_cleanup`](../os.lm2#L9707):**

```lm2
os\thread\apr\proc_mutex_cleanup(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L141) · [apr_proc_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L147)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c08bfc73b1d4dd26"></a>
## `apr_proc_mutex_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@@apr_proc_mutex_t` | адрес memory, где будет храниться вновь созданный mutex. |
| `fname` | `const_char_ptr` | Имя файла, которое будет использоваться, если этого требует механизм lock.  Этот argument всегда должен быть предоставлен.  Код lock сам определит, следует ли его использовать. |
| `mech` | `apr_lockmech_e` | Механизм, используемый для межпроцессной lock, если таковая имеется; один из  APR_LOCK_FCNTL APR_LOCK_FLOCK APR_LOCK_SYSVSEM APR_LOCK_POSIXSEM APR_LOCK_PROC_PTHREAD APR_LOCK_DEFAULT     выберите механизм по умолчанию для платформы. |
| `pool` | `@apr_pool_t` | пул, из которого следует выделить mutex. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_create ( apr_proc_mutex_t * * mutex , const char * fname , apr_lockmech_e mech , apr_pool_t * pool )
```

Создайте и инициализируйте mutex, который можно использовать для синхронизации процессов.

**Нативный результат:** `apr_status_t`.

см.: apr_lockmech_e
предупреждение: проверьте, что APR_HAS_foo_SERIALIZE определяет, поддерживает ли платформа APR_LOCK_foo.  Портативным является только APR_LOCK_DEFAULT.

**Форма вызова [`apr_proc_mutex_create`](../os.lm2#L9332):**

```lm2
os\thread\apr\proc_mutex_create(input_mutex input_fname input_mech input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L61) · [apr_proc_mutex.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L82)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0d736cb8fc874bcc"></a>
## `apr_proc_mutex_defname`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_proc_mutex_defname ( void )
```

Отображение имени mutex по умолчанию: APR_LOCK_DEFAULT.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_proc_mutex_defname`](../os.lm2#L9679):**

```lm2
os\thread\apr\proc_mutex_defname()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_proc_mutex.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L170) · [apr_proc_mutex.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L173)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5183c36b875fc808"></a>
## `apr_proc_mutex_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex для уничтожения. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_destroy ( apr_proc_mutex_t * mutex )
```

Уничтожьте mutex и освободите memory, связанную с lock.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_mutex_destroy`](../os.lm2#L9809):**

```lm2
os\thread\apr\proc_mutex_destroy(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L135) · [apr_proc_mutex.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L139)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f3b484c45f5f183c"></a>
## `apr_proc_mutex_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex, на котором необходимо получить lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_lock ( apr_proc_mutex_t * mutex )
```

Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_mutex_lock`](../os.lm2#L9816):**

```lm2
os\thread\apr\proc_mutex_lock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L102) · [apr_proc_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L107)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e0bacd822e283019"></a>
## `apr_proc_mutex_lockfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | Объект межпроцессного или глобального мьютекса APR, нативная блокировка либо файл блокировки которого запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_proc_mutex_lockfile ( apr_proc_mutex_t * mutex )
```

Возвращает имя файла lock для mutex или NULL, если mutex не использует файл lock.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_proc_mutex_lockfile`](../os.lm2#L9840):**

```lm2
os\thread\apr\proc_mutex_lockfile(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L149) · [apr_proc_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L154)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c87de296cd827bea"></a>
## `apr_proc_mutex_mech`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex, из которого нужно получить механизм. |

**Тип результата LMX:** `apr_lockmech_e`.

```c
APR_DECLARE ( apr_lockmech_e ) apr_proc_mutex_mech ( apr_proc_mutex_t * mutex )
```

Получите механизм mutex, связанный с фактическим method, используемым для базового apr_proc_mutex_t.

**Нативный результат:** `apr_lockmech_e`.

**Форма вызова [`apr_proc_mutex_mech`](../os.lm2#L9799):**

```lm2
os\thread\apr\proc_mutex_mech(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L156) · [apr_proc_mutex.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L161)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7def6ba9a5a09d98"></a>
## `apr_proc_mutex_name`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex, из которого нужно получить имя механизма. |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_proc_mutex_name ( apr_proc_mutex_t * mutex )
```

Получите имя механизма mutex, поскольку оно относится к фактическому method, используемому для базового apr_proc_mutex_t.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_proc_mutex_name`](../os.lm2#L9847):**

```lm2
os\thread\apr\proc_mutex_name(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L163) · [apr_proc_mutex.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L168)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5fc86599d92fc5ca"></a>
## `apr_proc_mutex_timedlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex, на котором необходимо попытаться получить lock. |
| `timeout` | `apr_interval_time_t` | относительный timeout (микросекунды). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_timedlock ( apr_proc_mutex_t * mutex , apr_interval_time_t timeout )
```

Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

**Нативный результат:** `apr_status_t`.

Примечание. Отрицательный или нулевой timeout означает немедленную попытку, возвращающую APR_TIMEUP без lock, если lock уже получена.

**Форма вызова [`apr_proc_mutex_timedlock`](../os.lm2#L8798):**

```lm2
os\thread\apr\proc_mutex_timedlock(input_mutex input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L118) · [apr_proc_mutex.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L126)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a1299c8ead96ee28"></a>
## `apr_proc_mutex_trylock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex, на котором необходимо попытаться получить lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_trylock ( apr_proc_mutex_t * mutex )
```

Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_mutex_trylock`](../os.lm2#L9824):**

```lm2
os\thread\apr\proc_mutex_trylock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L109) · [apr_proc_mutex.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L116)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_96be46d91cb2f282"></a>
## `apr_proc_mutex_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | mutex, из которого снимается lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_unlock ( apr_proc_mutex_t * mutex )
```

Снимите lock данного mutex.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_mutex_unlock`](../os.lm2#L9830):**

```lm2
os\thread\apr\proc_mutex_unlock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_proc_mutex.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L129) · [apr_proc_mutex.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L133)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a0f99c20c20ebb3f"></a>
## `apr_proc_other_child_alert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | Процесс проверки |
| `reason` | `int` | Код причины для передачи в function обслуживания |
| `status` | `int` | Статус для передачи в function обслуживания |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_other_child_alert ( apr_proc_t * proc , int reason , int status )
```

Сообщите callback обслуживания зарегистрированного другого дочернего процесса о том, что приложение обнаружило событие, например смерть. Пример кода, использующего такое поведение;

rv = apr_proc_wait_all_procs(&proc, &код выхода, &статус, APR_WAIT, p); if (APR_STATUS_IS_CHILD_DONE(rv)) { \#if APR_HAS_OTHER_CHILD if (apr_proc_other_child_alert(&proc, APR_OC_REASON_DEATH, status) == APR_SUCCESS) { ;  (уже обработано) } else \#endif [... обработка смерти процессов, не являющихся другими дочерними процессами...]

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_other_child_alert`](../os.lm2#L8874):**

```lm2
os\thread\apr\proc_other_child_alert(input_proc input_reason input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L738) · [apr_thread_proc.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L758)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b8a86d42524ca2eb"></a>
## `apr_proc_other_child_refresh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ocr` | `@apr_other_child_rec_t` | Зарегистрированный другой ребенок |
| `reason` | `int` | Код причины (например, APR_OC_REASON_RESTART), если все еще работает. |

```c
APR_DECLARE ( void ) apr_proc_other_child_refresh ( apr_other_child_rec_t * ocr , int reason )
```

Протестируйте один конкретный другой дочерний процесс и вызовите callback обслуживания с соответствующим кодом причины, если он все еще работает, или с соответствующим кодом причины, если процесс больше не работоспособен.

**Нативный результат:** `void`.

**Форма вызова [`apr_proc_other_child_refresh`](../os.lm2#L8767):**

```lm2
os\thread\apr\proc_other_child_refresh(input_ocr input_reason)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L762) · [apr_thread_proc.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L769)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2bdb404b47081028"></a>
## `apr_proc_other_child_refresh_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `reason` | `int` | Код причины (например, APR_OC_REASON_RESTART) для запуска процессов. |

```c
APR_DECLARE ( void ) apr_proc_other_child_refresh_all ( int reason )
```

Протестируйте все зарегистрированные другие дочерние процессы и вызовите callback обслуживания с соответствующим кодом причины, если он все еще работает, или соответствующим кодом причины, если процесс больше не работоспособен.

**Нативный результат:** `void`.

**Форма вызова [`apr_proc_other_child_refresh_all`](../os.lm2#L8651):**

```lm2
os\thread\apr\proc_other_child_refresh_all(input_reason)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L772) · [apr_thread_proc.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L778)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9e25d0cf0feb594e"></a>
## `apr_proc_other_child_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | Дочерний процесс регистрации. |
| `maintenance` | `apr_proc_other_child_register_maintenance_callback` | обслуживание — это function, которая вызывается с указанием причины и передаваемого здесь pointer данных. |
| `data` | `@` | Непрозрачные контекстные данные, передаваемые в function обслуживания. |
| `write_fd` | `@apr_file_t` | ФД, проверенный на запись.  Если он никогда не будет недоступен для записи, то запускается обслуживание с причиной OC_REASON_UNWRITABLE. |
| `p` | `@apr_pool_t` | Пул, используемый для выделения memory. |

```c
APR_DECLARE ( void ) apr_proc_other_child_register ( apr_proc_t * proc , void ( * maintenance ) ( int reason , void * , int status ) , void * data , apr_file_t * write_fd , apr_pool_t * p )
```

Зарегистрируйте other_child — дочерний элемент, связанный с зарегистрированным callback обслуживания. Этот callback вызывается, когда процесс умирает, отключается или исчезает. write_fd дублирует stream proc->out, он действительно избыточен и должен быть заменен в APR 1.0 API  битовым флагом того, какие handle proc->in/out/err должны быть проверены на работоспособность. ни одна платформа в настоящее время не проверяет работоспособность каналов.

**Нативный результат:** `void`.

**Форма вызова [`apr_proc_other_child_register`](../os.lm2#L8821):**

```lm2
os\thread\apr\proc_other_child_register(input_proc input_maintenance input_data input_write_fd input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L703) · [apr_thread_proc.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L720)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6e5a622c84fbf213"></a>
## `apr_proc_other_child_unregister`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Данные для передачи в function обслуживания.  Это используется для поиска процесса отмены регистрации. |

```c
APR_DECLARE ( void ) apr_proc_other_child_unregister ( void * data )
```

Прекратите наблюдать за указанным другим ребенком.

**Нативный результат:** `void`.

предупреждение: поскольку это может быть вызвано function обслуживания во время сканирования списка other_children, все сканеры должны защитить себя, загрузив ocr->next перед вызовом любой function обслуживания.

**Форма вызова [`apr_proc_other_child_unregister`](../os.lm2#L9697):**

```lm2
os\thread\apr\proc_other_child_unregister(input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L727) · [apr_thread_proc.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L736)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d68365ba7ac6d9cc"></a>
## `apr_proc_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | handle процесса, соответствующий желаемому дочернему процессу. |
| `exitcode` | `@int` | Возвращаемый статус завершения дочернего процесса, если дочерний процесс умирает, или сигнал, вызвавший смерть дочернего процесса. На платформах, которые не поддерживают получение этой информации, parameter статуса будет возвращен как APR_ENOTIMPL. |
| `exitwhy` | `@apr_exit_why_e` | Почему ребенок умер, побитно или от:  APR_PROC_EXIT — процесс завершился нормально APR_PROC_SIGNAL — процесс был завершен по сигналу APR_PROC_SIGNAL_CORE — процесс был завершен по сигналу и сгенерирован дамп ядра. |
| `waithow` | `apr_wait_how_e` | Как нам ждать.  Один из:  APR_WAIT — блокировать до тех пор, пока дочерний процесс не завершится. APR_NOWAIT — вернуться немедленно, независимо от того, мертв ребенок или нет. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_wait ( apr_proc_t * proc , int * exitcode , apr_exit_why_e * exitwhy , apr_wait_how_e waithow )
```

Подождите, пока дочерний процесс завершится. Статус дочернего процесса указан в коде возврата этого процесса. Это один из:

APR_CHILD_DONE — дочерний элемент больше не работает.
APR_CHILD_NOTDONE -- дочерний элемент все еще работает.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_wait`](../os.lm2#L8910):**

```lm2
os\thread\apr\proc_wait(input_proc input_exitcode input_exitwhy input_waithow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L630) · [apr_thread_proc.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L656)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_98595f99f92a2c81"></a>
## `apr_proc_wait_all_procs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | pointer на NULL при входе будет заполнен информацией о ребенке. |
| `exitcode` | `@int` | Возвращаемый статус завершения дочернего процесса, если дочерний процесс умирает, или сигнал, вызвавший смерть дочернего процесса. На платформах, которые не поддерживают получение этой информации, parameter статуса будет возвращен как APR_ENOTIMPL. |
| `exitwhy` | `@apr_exit_why_e` | Почему ребенок умер, побитно или от:  APR_PROC_EXIT — процесс завершился нормально APR_PROC_SIGNAL — процесс был завершен по сигналу APR_PROC_SIGNAL_CORE — процесс был завершен по сигналу и сгенерирован дамп ядра. |
| `waithow` | `apr_wait_how_e` | Как нам ждать.  Один из:  APR_WAIT — блокировать до тех пор, пока дочерний процесс не завершится. APR_NOWAIT — вернуться немедленно, независимо от того, мертв ребенок или нет. |
| `p` | `@apr_pool_t` | Пул, из которого будет выделена дочерняя информация. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_wait_all_procs ( apr_proc_t * proc , int * exitcode , apr_exit_why_e * exitwhy , apr_wait_how_e waithow , apr_pool_t * p )
```

Подождите, пока любой текущий дочерний процесс завершится, и верните информацию об этом дочернем процессе. Передача proc как *proc, а не **proc была странным выбором для некоторых платформ... к этому следует вернуться в 1.0.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_proc_wait_all_procs`](../os.lm2#L8935):**

```lm2
os\thread\apr\proc_wait_all_procs(input_proc input_exitcode input_exitwhy input_waithow input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L660) · [apr_thread_proc.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L686)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c5a55bd9366b6a6a"></a>
## `apr_procattr_addrspace_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `addrspace` | `apr_int32_t` | Должен ли ребенок начинать работу со своим address space?  По умолчанию «нет» на NetWare и «да» на других платформах. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_addrspace_set ( apr_procattr_t * attr , apr_int32_t addrspace )
```

Определите, должен ли дочерний элемент начинать работу в собственном address space или использовать текущее address space своего родителя.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_addrspace_set`](../os.lm2#L8964):**

```lm2
os\thread\apr\procattr_addrspace_set(input_attr input_addrspace)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L552) · [apr_thread_proc.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L559)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_74302cb3fcc9cad2"></a>
## `apr_procattr_child_err_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_apr_procattr_t` | Прокаттр, который нас волнует. |
| `child_err` | `@apr_file_t` | Значение apr_file_t для использования в качестве child_err. Должен быть действительный файл. |
| `parent_err` | `@apr_file_t` | Значение apr_file_t для использования в качестве parent_err. Должен быть действительный файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_err_set ( struct apr_procattr_t * attr , apr_file_t * child_err , apr_file_t * parent_err )
```

Установите для значений child_err и parent_err существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_child_err_set`](../os.lm2#L9484):**

```lm2
os\thread\apr\procattr_child_err_set(input_attr input_child_err input_parent_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L456) · [apr_thread_proc.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L469)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_49dc93b444814606"></a>
## `apr_procattr_child_errfn_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | procattr, описывающий создаваемый дочерний процесс. |
| `errfn` | `@apr_child_errfn_t` | function для вызова в дочернем процессе. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_errfn_set ( apr_procattr_t * attr , apr_child_errfn_t * errfn )
```

Укажите function ошибки, которая будет вызываться в дочернем процессе, если APR обнаружит ошибку в дочернем процессе перед запуском указанной программы. В настоящее время он будет вызываться только из apr_proc_create() на платформах, где используется fork(). Он никогда не будет вызываться на других платформах, на этих платформах apr_proc_create() вернет ошибку в родительском процессе, а не вызовет callback в теперь разветвленном дочернем процессе.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_child_errfn_set`](../os.lm2#L9082):**

```lm2
os\thread\apr\procattr_child_errfn_set(input_attr input_errfn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L523) · [apr_thread_proc.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L534)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_aaa739b070aad5d0"></a>
## `apr_procattr_child_in_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_apr_procattr_t` | Прокаттр, который нас волнует. |
| `child_in` | `@apr_file_t` | Значение apr_file_t для использования в качестве child_in. Должен быть действительный файл. |
| `parent_in` | `@apr_file_t` | Значение apr_file_t для использования в качестве parent_in. Должен быть действительный файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_in_set ( struct apr_procattr_t * attr , apr_file_t * child_in , apr_file_t * parent_in )
```

Установите для значений child_in и/или parent_in существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Вы можете сэкономить некоторые дополнительные вызовы function, не создавая собственный канал, поскольку при этом он создается для вас в пространстве процесса. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_child_in_set`](../os.lm2#L9501):**

```lm2
os\thread\apr\procattr_child_in_set(input_attr input_child_in input_parent_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L420) · [apr_thread_proc.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L435)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0a5385c48d26640d"></a>
## `apr_procattr_child_out_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@struct_apr_procattr_t` | Прокаттр, который нас волнует. |
| `child_out` | `@apr_file_t` | Значение apr_file_t для использования в качестве child_out. Должен быть действительный файл. |
| `parent_out` | `@apr_file_t` | Значение apr_file_t для использования в качестве parent_out. Должен быть действительный файл. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_out_set ( struct apr_procattr_t * attr , apr_file_t * child_out , apr_file_t * parent_out )
```

Установите для значений child_out и parent_out существующие значения apr_file_t. Это не обязательная function инициализатора. Это полезно, если вы уже открыли канал (или несколько файлов), который хотите использовать, возможно, постоянно при нескольких вызовах процесса, например файл журнала. Обратите внимание, что вызов этой function с двумя файлами NULL на некоторых платформах создает канал APR_FULL_BLOCK, но такое поведение не является переносимым и не поддерживается. Вместо этого для простых труб см. apr_procattr_io_set.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_child_out_set`](../os.lm2#L9518):**

```lm2
os\thread\apr\procattr_child_out_set(input_attr input_child_out input_parent_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L439) · [apr_thread_proc.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L452)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_269e91fef18b4dbb"></a>
## `apr_procattr_cmdtype_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `cmd` | `apr_cmdtype_e` | type команды.  Один из:  APR_SHELLCMD -- Все, что может обрабатывать оболочка APR_PROGRAM -- Исполняемая программа (по умолчанию) APR_PROGRAM_ENV -- Исполняемая программа, среда копирования APR_PROGRAM_PATH -- Исполняемая программа на PATH, копируем env |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_cmdtype_set ( apr_procattr_t * attr , apr_cmdtype_e cmd )
```

Установите type команды, которую будет вызывать дочерний процесс.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_cmdtype_set`](../os.lm2#L8950):**

```lm2
os\thread\apr\procattr_cmdtype_set(input_attr input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L483) · [apr_thread_proc.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L494)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_73c23d7931ea7f08"></a>
## `apr_procattr_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_attr` | `@@apr_procattr_t` | Недавно созданный файл procattr. |
| `cont` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_create ( apr_procattr_t * * new_attr , apr_pool_t * cont )
```

Создайте и инициализируйте новую переменную procattr.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_create`](../os.lm2#L9363):**

```lm2
os\thread\apr\procattr_create(input_new_attr input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L394) · [apr_thread_proc.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L399)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_04d669c849cce5ce"></a>
## `apr_procattr_detach_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `detach` | `apr_int32_t` | Должен ли ребенок начинать в отстраненном состоянии?  По умолчанию нет. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_detach_set ( apr_procattr_t * attr , apr_int32_t detach )
```

Определите, следует ли ребенку начинать в отсоединенном состоянии.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_detach_set`](../os.lm2#L8992):**

```lm2
os\thread\apr\procattr_detach_set(input_attr input_detach)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L497) · [apr_thread_proc.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L502)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a599a995339db2c0"></a>
## `apr_procattr_dir_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `dir` | `const_char_ptr` | В каком каталоге начинать. По умолчанию это тот же каталог, в котором в данный момент находится родительский процесс, когда выполняется вызов createprocess. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_dir_set ( apr_procattr_t * attr , const char * dir )
```

Установите, в каком каталоге должен начать выполнение дочерний процесс.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_dir_set`](../os.lm2#L9038):**

```lm2
os\thread\apr\procattr_dir_set(input_attr input_dir)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L473) · [apr_thread_proc.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5f97ecd763560aac"></a>
## `apr_procattr_error_check_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | procattr, описывающий создаваемый дочерний процесс. |
| `chk` | `apr_int32_t` | flag, указывающий, следует ли выполнить дополнительную работу, чтобы попытаться сообщить об ошибках вызывающей стороне. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_error_check_set ( apr_procattr_t * attr , apr_int32_t chk )
```

Укажите, что apr_proc_create() должен делать все возможное, чтобы сообщать об ошибках вызывающей стороне apr_proc_create(), а не выяснять это у дочернего процесса. Этот flag влияет только на apr_proc_create() на платформах, где используется fork(). Это приводит к дополнительным издержкам в вызывающем процессе, но может помочь приложению более корректно обрабатывать такие ошибки.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_error_check_set`](../os.lm2#L8980):**

```lm2
os\thread\apr\procattr_error_check_set(input_attr input_chk)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L537) · [apr_thread_proc.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L549)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_929599908ab0d436"></a>
## `apr_procattr_group_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `groupname` | `const_char_ptr` | Используемое имя группы |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_group_set ( apr_procattr_t * attr , const char * groupname )
```

Установите группу, используемую для запуска процесса

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_group_set`](../os.lm2#L9050):**

```lm2
os\thread\apr\procattr_group_set(input_attr input_groupname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L574) · [apr_thread_proc.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L579)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2aca5ad89811b014"></a>
## `apr_procattr_io_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `in` | `apr_int32_t` | Должен ли стандартный ввод быть обратным каналом к родителю? |
| `out` | `apr_int32_t` | Должен ли стандартный вывод быть обратным каналом к родителю? |
| `err` | `apr_int32_t` | Должен ли stderr быть обратным каналом к родителю? |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_io_set ( apr_procattr_t * attr , apr_int32_t in , apr_int32_t out , apr_int32_t err )
```

Определите, должны ли какие-либо из stdin, stdout или stderr быть связаны с каналами при запуске дочернего процесса.

**Нативный результат:** `apr_status_t`.

Примечание. Если APR_NO_PIPE, специального канала не будет, дочерний элемент наследует соответствующий stream stdio родителя.  Если указан APR_NO_FILE, соответствующий stream закрывается в дочернем элементе (и будет INVALID_HANDLE_VALUE при проверке в Win32). Это может иметь неприятные побочные эффекты, поскольку следующий файл, открытый в дочернем элементе в Unix, попадет в слот fd stream stdio!

**Форма вызова [`apr_procattr_io_set`](../os.lm2#L9009):**

```lm2
os\thread\apr\procattr_io_set(input_attr input_in input_out input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L402) · [apr_thread_proc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L416)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7dfe5d7c867548fd"></a>
## `apr_procattr_limit_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `what` | `apr_int32_t` | Какой лимит установить, один из:  APR_LIMIT_CPU APR_LIMIT_MEM APR_LIMIT_NPROC APR_LIMIT_NOFILE |
| `limit` | `@struct_rlimit` | Значение, для которого нужно установить предел. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_limit_set ( apr_procattr_t * attr , apr_int32_t what , struct rlimit * limit )
```

Установите ограничения использования ресурсов при запуске нового процесса.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_limit_set`](../os.lm2#L9024):**

```lm2
os\thread\apr\procattr_limit_set(input_attr input_what input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L506) · [apr_thread_proc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L518)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fdfc8af80a29aed3"></a>
## `apr_procattr_perms_set_register`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `perms_set_fn` | `@apr_perms_setfn_t` | callback набора разрешений |
| `data` | `@` | Данные для передачи в callback разрешения |
| `perms` | `apr_fileperms_t` | Разрешения на установку |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_perms_set_register ( apr_procattr_t * attr , apr_perms_setfn_t * perms_set_fn , void * data , apr_fileperms_t perms )
```

Регистрация function установки разрешений

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_perms_set_register`](../os.lm2#L9099):**

```lm2
os\thread\apr\procattr_perms_set_register(input_attr input_perms_set_fn input_data input_perms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L583) · [apr_thread_proc.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L590)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6b2dc9fc33ec48df"></a>
## `apr_procattr_user_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_procattr_t` | Прокаттр, который нас волнует. |
| `username` | `const_char_ptr` | Используемое имя пользователя |
| `password` | `const_char_ptr` | Пароль пользователя, если необходимо. Пароль необходим на WIN32 или любой другой платформе, на которой установлен APR_PROCATTR_USER_SET_REQUIRES_PASSWORD. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_user_set ( apr_procattr_t * attr , const char * username , const char * password )
```

Установите имя пользователя, используемое для запуска процесса

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_procattr_user_set`](../os.lm2#L9066):**

```lm2
os\thread\apr\procattr_user_set(input_attr input_username input_password)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L562) · [apr_thread_proc.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L570)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b95e6bb5770b2c3d"></a>
## `apr_psprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `fmt` | `const_char_ptr` | format string |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
APR_DECLARE_NONSTD ( char * ) apr_psprintf ( apr_pool_t * p , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула... argument, используемые при печати данных

**Результат:** Новая string

**Форма вызова `apr_psprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_strings.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L174) · [apr_strings.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_57214cabfddf0ade"></a>
## `apr_pstrcat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `@char`.

```c
APR_DECLARE_NONSTD ( char * ) apr_pstrcat ( apr_pool_t * p , ... ) __attribute__ ( ( sentinel ) )
```

Объединение нескольких string с выделением memory из пула... string для объединения. Последняя string должна быть NULL.

**Результат:** Новая string

**Форма вызова `apr_pstrcat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_strings.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L141) · [apr_strings.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5d4ac8c23534e143"></a>
## `apr_pstrcatv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого можно выделить |
| `vec` | `@const_struct_iovec` | string для объединения |
| `nvec` | `apr_size_t` | Количество string для объединения |
| `nbytes` | `@apr_size_t` | (вывод) strlen новой string (для пропуска введите NULL) |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrcatv ( apr_pool_t * p , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )
```

Объединить несколько string, указанных в векторе в стиле writev.

**Результат:** Новая string

**Форма вызова [`apr_pstrcatv`](../text.lm2#L896):**

```lm2
text\apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L153) · [apr_strings.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_10bbc57a0873c1a0"></a>
## `apr_pstrdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `s` | `const_char_ptr` | string для дублирования |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrdup ( apr_pool_t * p , const char * s )
```

дублировать string в memory, выделенную из пула

**Результат:** Новая string или NULL, если s == NULL.

**Форма вызова [`apr_pstrdup`](../text.lm2#L658):**

```lm2
text\apr\pstrdup(input_p input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L89) · [apr_strings.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_70c18b1ef91f5938"></a>
## `apr_pstrmemdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `s` | `const_char_ptr` | Блок символов для дублирования |
| `n` | `apr_size_t` | Количество символов для дублирования |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrmemdup ( apr_pool_t * p , const char * s , apr_size_t n ) __attribute__ ( ( alloc_size ( 3 ) ) )
```

Создайте string с нулевым завершением, скопировав последовательность символов и добавив нулевой byte. Это более быстрая альтернатива apr_pstrndup(), которую можно использовать, когда вы знаете, что дублируемая string действительно содержит 'n' или более символов. Если string может содержать меньше символов, используйте apr_pstrndup().

**Результат:** Новая string или NULL, если s == NULL.

**Форма вызова [`apr_pstrmemdup`](../text.lm2#L676):**

```lm2
text\apr\pstrmemdup(input_p input_s input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L97) · [apr_strings.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3fc2951dc009fa86"></a>
## `apr_pstrndup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `s` | `const_char_ptr` | string для дублирования |
| `n` | `apr_size_t` | Максимальное количество символов для дублирования |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrndup ( apr_pool_t * p , const char * s , apr_size_t n )
```

Дублировать не более n символов string в memory, выделенную из пула; новая string будет завершаться NUL. Объем memory, выделенной из пула, равен длине возвращаемой string, включая терминатор NUL.

**Результат:** Новая string или NULL, если s == NULL.

**Форма вызова [`apr_pstrndup`](../text.lm2#L687):**

```lm2
text\apr\pstrndup(input_p input_s input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L115) · [apr_strings.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dfd8f651bff7f9bf"></a>
## `apr_punescape_entity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | Исходная string |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_punescape_entity ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

**Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

**Форма вызова [`apr_punescape_entity`](../text.lm2#L645):**

```lm2
text\apr\punescape_entity(input_p input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L288) · [apr_escape.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4b6935b0cc14a460"></a>
## `apr_punescape_hex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `str` | `const_char_ptr` | Исходная string |
| `colon` | `int` | Если не ноль, игнорируйте символы двоеточия между шестнадцатеричными цифрами. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину конечного buffer. |

**Тип результата LMX:** `const_void_ptr`.

```c
APR_DECLARE ( const void * ) apr_punescape_hex ( apr_pool_t * p , const char * str , int colon , apr_size_t * len )
```

Преобразуйте шестнадцатеричную кодировку в двоичные данные и верните результаты из пула. Если между парами шестнадцатеричных цифр появляется символ двоеточия, он будет проигнорирован.

**Результат:** buffer, выделенный из пула в случае успеха, или NULL, если src был NULL, или присутствовал неверный символ.

**Форма вызова [`apr_punescape_hex`](../text.lm2#L781):**

```lm2
text\apr\punescape_hex(input_p input_str input_colon input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L383) · [apr_escape.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8911c3512dc69be3"></a>
## `apr_punescape_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `url` | `const_char_ptr` | string, которая должна быть неэкранирована на месте |
| `forbid` | `const_char_ptr` | Необязательный список запрещенных символов, помимо 0x00. |
| `reserved` | `const_char_ptr` | Необязательный список зарезервированных символов, которые не будут экранированы. |
| `plus` | `int` | Если не ноль, '+' преобразуется в ' ' в соответствии с кодировкой application/x-www-form-urlencoded. |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_punescape_url ( apr_pool_t * p , const char * url , const char * forbid , const char * reserved , int plus ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Отменяет экранирование URL, оставляя зарезервированные символы нетронутыми и возвращая результат из пула.

**Результат:** string, выделенная из пула в случае успеха, исходная string, если никакие символы не декодированы, или NULL, если найдена неверная escape-последовательность или если найден символ в запрещенном списке, или если исходная string была NULL.

**Форма вызова [`apr_punescape_url`](../text.lm2#L709):**

```lm2
text\apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L124) · [apr_escape.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b2950deafd0f3167"></a>
## `apr_pvsprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |
| `fmt` | `const_char_ptr` | format string |
| `ap` | `va_list` | argument, используемые при печати данных |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_pvsprintf ( apr_pool_t * p , const char * fmt , va_list ap )
```

Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула.

**Результат:** Новая string

**Форма вызова [`apr_pvsprintf`](../text.lm2#L797):**

```lm2
text\apr\pvsprintf(input_p input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L164) · [apr_strings.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4a8a1d1159d364bb"></a>
## `apr_random_add_entropy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@apr_random_t` | Состояние PRNG |
| `entropy_` | `const_void_ptr` | Энтропийный buffer |
| `bytes` | `apr_size_t` | Длина entropy_ в byte |

```c
APR_DECLARE ( void ) apr_random_add_entropy ( apr_random_t * g , const void * entropy_ , apr_size_t bytes )
```

Смешайте пулы случайностей.

**Нативный результат:** `void`.

**Форма вызова [`apr_random_add_entropy`](../random.lm2#L85):**

```lm2
random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L83) · [apr_random.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2a4868e783cf5acd"></a>
## `apr_random_after_fork`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `proc` | `@apr_proc_t` | Результирующий handle процесса из apr_proc_fork(). |

```c
APR_DECLARE ( void ) apr_random_after_fork ( apr_proc_t * proc )
```

Смешайте пулы случайностей после разветвления. Вызовите это в дочернем элементе после разветвления, чтобы смешать пулы случайности. Обратите внимание, что, как правило, плохая идея разветвлять процесс с настоящим PRNG — лучше иметь PRNG снаружи и получать случайность оттуда. Однако, если вам действительно необходимо это сделать, вам следует передать всю свою энтропию всем PRNG — не волнуйтесь, они не будут давать одинаковый результат. Обратите внимание, что apr_proc_fork() вызывает это за вас, поэтому только странные приложения могут вызывать его сами.

**Нативный результат:** `void`.

**Форма вызова [`apr_random_after_fork`](../random.lm2#L160):**

```lm2
random\apr\random_after_fork(input_proc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L132) · [apr_random.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L145)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8359bf13a12286fe"></a>
## `apr_random_barrier`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@apr_random_t` | Состояние RNG |

```c
APR_DECLARE ( void ) apr_random_barrier ( apr_random_t * g )
```

Гарантирует, что E bit условной энтропии смешиваются с PRNG перед извлечением дальнейшей случайности.

**Нативный результат:** `void`.

**Форма вызова [`apr_random_barrier`](../random.lm2#L170):**

```lm2
random\apr\random_barrier(input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L111) · [apr_random.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L116)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9d1d43dd36251ef3"></a>
## `apr_random_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@apr_random_t` | Состояние PRNG |
| `p` | `@apr_pool_t` | Пул для выделения |
| `pool_hash` | `@apr_crypto_hash_t` | Хеш-function пула |
| `key_hash` | `@apr_crypto_hash_t` | Ключевые хэш-function |
| `prng_hash` | `@apr_crypto_hash_t` | PRNG хеш-function |

```c
APR_DECLARE ( void ) apr_random_init ( apr_random_t * g , apr_pool_t * p , apr_crypto_hash_t * pool_hash , apr_crypto_hash_t * key_hash , apr_crypto_hash_t * prng_hash )
```

Инициализируйте состояние PRNG.

**Нативный результат:** `void`.

**Форма вызова [`apr_random_init`](../random.lm2#L126):**

```lm2
random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L65) · [apr_random.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_943dbc67fa2274c0"></a>
## `apr_random_insecure_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@apr_random_t` | Состояние RNG |
| `random` | `@` | buffer для заполнения случайными byte |
| `bytes` | `apr_size_t` | Длина buffer в byte |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_insecure_bytes ( apr_random_t * g , void * random , apr_size_t bytes )
```

Генерировать криптографически небезопасные случайные byte.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_random_insecure_bytes`](../random.lm2#L100):**

```lm2
random\apr\random_insecure_bytes(input_g input_random input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L92) · [apr_random.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L98)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7097c4b924104409"></a>
## `apr_random_insecure_ready`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@apr_random_t` | Состояние PRNG |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_insecure_ready ( apr_random_t * r )
```

Верните APR_SUCCESS, если PRNG заполнен достаточным количеством данных, и APR_ENOTENOUGHENTROPY в противном случае.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_random_insecure_ready`](../random.lm2#L180):**

```lm2
random\apr\random_insecure_ready(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L125) · [apr_random.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7326c957fecf2a12"></a>
## `apr_random_secure_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@apr_random_t` | Состояние RNG |
| `random` | `@` | buffer для заполнения случайными byte |
| `bytes` | `apr_size_t` | Длина buffer в byte |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_secure_bytes ( apr_random_t * g , void * random , apr_size_t bytes )
```

Генерируйте криптографически безопасные случайные byte.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_random_secure_bytes`](../random.lm2#L108):**

```lm2
random\apr\random_secure_bytes(input_g input_random input_bytes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L102) · [apr_random.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L108)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_17be0c1ef0ac75b6"></a>
## `apr_random_secure_ready`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@apr_random_t` | Состояние RNG |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_secure_ready ( apr_random_t * r )
```

Верните APR_SUCCESS, если криптографический PRNG заполнен достаточным количеством данных, в противном случае — APR_ENOTENOUGHENTROPY.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_random_secure_ready`](../random.lm2#L186):**

```lm2
random\apr\random_secure_ready(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L118) · [apr_random.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L123)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f4ea98b6c7ecb778"></a>
## `apr_random_standard_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для выделения |

**Тип результата LMX:** `@apr_random_t`.

```c
APR_DECLARE ( apr_random_t * ) apr_random_standard_new ( apr_pool_t * p )
```

Выделите и инициализируйте (apr_crypto_sha256_new) новое состояние PRNG.

**Нативный результат:** `apr_random_t *`.

**Форма вызова [`apr_random_standard_new`](../random.lm2#L147):**

```lm2
random\apr\random_standard_new(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_random.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L77) · [apr_random.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L81)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3376efedcb637eec"></a>
## `apr_rfc822_date`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date_str` | `@char` | string для записи. |
| `t` | `apr_time_t` | время конвертировать |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_rfc822_date ( char * date_str , apr_time_t t )
```

apr_rfc822_date эффективно форматирует даты в format RFC822. Это format фиксированной длины, для которого требуется APR_RFC822_DATA_LEN byte памяти, включая завершающий терминатор NUL.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_rfc822_date`](../os.lm2#L13900):**

```lm2
os\time\apr\rfc822_date(input_date_str input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L187) · [apr_time.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L195)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b3b9b225b1d9f692"></a>
## `apr_setup_signal_thread`

### Аргументы

Без аргументов.

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_setup_signal_thread ( void )
```

Настройте процесс для одного thread, который будет использоваться для всей обработки сигналов.

**Нативный результат:** `apr_status_t`.

предупреждение: это должно быть вызвано до создания каких-либо thread

**Форма вызова [`apr_setup_signal_thread`](../os.lm2#L9670):**

```lm2
os\thread\apr\setup_signal_thread()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_thread_proc.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L807) · [apr_thread_proc.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L811)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_748a7819af53c4c0"></a>
## `apr_shm_attach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@@apr_shm_t` | Создаваемая structure общей memory. |
| `filename` | `const_char_ptr` | Файл, используемый для создания исходного сегмента. (Оно должно совпадать с исходным именем файла.) |
| `pool` | `@apr_pool_t` | пул, из которого будет выделена structure общей memory для этого процесса. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_attach ( apr_shm_t * * m , const char * filename , apr_pool_t * pool )
```

Присоединитесь к сегменту общей memory, созданному другим процессом.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_attach`](../os.lm2#L3979):**

```lm2
os\memory\apr\shm_attach(input_m input_filename input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L160) · [apr_shm.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L169)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_08dba13bfc0dc8c0"></a>
## `apr_shm_attach_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@@apr_shm_t` | Создаваемая structure общей memory. |
| `filename` | `const_char_ptr` | Файл, используемый для создания исходного сегмента. (Оно должно совпадать с исходным именем файла.) |
| `pool` | `@apr_pool_t` | пул, из которого будет выделена structure общей memory для этого процесса. |
| `flags` | `apr_int32_t` | mask APR_SHM_* (определена выше) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_attach_ex ( apr_shm_t * * m , const char * filename , apr_pool_t * pool , apr_int32_t flags )
```

Присоединитесь к сегменту общей memory, созданному другим процессом, с обработкой, зависящей от платформы.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_attach_ex`](../os.lm2#L3997):**

```lm2
os\memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L173) · [apr_shm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_10a659799c0540d3"></a>
## `apr_shm_baseaddr_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@const_apr_shm_t` | Сегмент общей memory, из которого извлекается базовый адрес. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_shm_baseaddr_get ( const apr_shm_t * m )
```

Получите базовый адрес сегмента общей memory. Примечание. Этот адрес можно использовать только в address space вызывающего абонента, поскольку этот API не гарантирует, что другие процессы подключения будут поддерживать такое же сопоставление адресов.

**Результат:** адрес, выровненный по APR_ALIGN_DEFAULT.

**Форма вызова [`apr_shm_baseaddr_get`](../os.lm2#L4202):**

```lm2
os\memory\apr\shm_baseaddr_get(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L195) · [apr_shm.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L204)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b0448267e7a093da"></a>
## `apr_shm_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@@apr_shm_t` | Создаваемая structure общей memory. |
| `reqsize` | `apr_size_t` | Желаемый размер сегмента. |
| `filename` | `const_char_ptr` | Файл, который будет использоваться для общей memory на платформах, которым это требуется. |
| `pool` | `@apr_pool_t` | пул, из которого будет выделена structure общей memory. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_create ( apr_shm_t * * m , apr_size_t reqsize , const char * filename , apr_pool_t * pool )
```

Создайте и сделайте доступным сегмент общей memory со свойствами по умолчанию. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory. Если такой системы нет, возвращается APR_ENOTIMPL. Примечание о размерах выделения: на некоторых платформах необходимо хранить некоторую метаинформацию о сегменте внутри фактического сегмента. Чтобы предоставить вызывающему объекту запрошенный размер, реализации может потребоваться запросить у подсистемы сегмент немного большей длины. Во всех случаях function apr_shm_baseaddr_get() вернет первый пригодный для использования byte memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_create`](../os.lm2#L3941):**

```lm2
os\memory\apr\shm_create(input_m input_reqsize input_filename input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L46) · [apr_shm.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L70)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0d92c691e5e3bb4d"></a>
## `apr_shm_create_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@@apr_shm_t` | Создаваемая structure общей memory. |
| `reqsize` | `apr_size_t` | Желаемый размер сегмента. |
| `filename` | `const_char_ptr` | Файл, который будет использоваться для общей memory на платформах, которым это требуется. |
| `pool` | `@apr_pool_t` | пул, из которого будет выделена structure общей memory. |
| `flags` | `apr_int32_t` | mask APR_SHM_* (определена выше) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_create_ex ( apr_shm_t * * m , apr_size_t reqsize , const char * filename , apr_pool_t * pool , apr_int32_t flags )
```

Создайте и сделайте доступным сегмент общей memory с обработкой, зависящей от платформы. Примечание об анонимных и именованных сегментах общей memory: не все платформы поддерживают анонимные сегменты общей memory, но в некоторых случаях они предпочтительнее других type реализаций общей memory. Передача parameter NULL 'file'  в эту function приведет к тому, что подсистема будет использовать анонимные сегменты общей memory. Если такой системы нет, возвращается APR_ENOTIMPL. Примечание о размерах выделения: на некоторых платформах необходимо хранить некоторую метаинформацию о сегменте внутри фактического сегмента. Чтобы предоставить вызывающему объекту запрошенный размер, реализации может потребоваться запросить у подсистемы сегмент немного большей длины. Во всех случаях function apr_shm_baseaddr_get() вернет первый пригодный для использования byte memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_create_ex`](../os.lm2#L3963):**

```lm2
os\memory\apr\shm_create_ex(input_m input_reqsize input_filename input_pool input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L90) · [apr_shm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L115)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_435f3c6374cb57ba"></a>
## `apr_shm_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@apr_shm_t` | structure сегмента общей memory, которую необходимо удалить. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_delete ( apr_shm_t * m )
```

Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_delete`](../os.lm2#L4166):**

```lm2
os\memory\apr\shm_delete(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L139) · [apr_shm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L152)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_57d7292358fa4c0a"></a>
## `apr_shm_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@apr_shm_t` | structure сегмента общей memory, которую необходимо уничтожить. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_destroy ( apr_shm_t * m )
```

Уничтожить сегмент общей memory и связанную с ним memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_destroy`](../os.lm2#L4172):**

```lm2
os\memory\apr\shm_destroy(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L154) · [apr_shm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L158)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b0ef60bbcc4775e6"></a>
## `apr_shm_detach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@apr_shm_t` | structure общей memory, представляющая сегмент, от которого требуется отсоединиться. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_detach ( apr_shm_t * m )
```

Отсоединиться от сегмента общей memory, не уничтожая его.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_detach`](../os.lm2#L4178):**

```lm2
os\memory\apr\shm_detach(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L188) · [apr_shm.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_336c214381fd8f9c"></a>
## `apr_shm_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Имя файла, связанное с сегментом общей memory, который необходимо удалить. |
| `pool` | `@apr_pool_t` | Пул, используемый для файловых операций |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_remove ( const char * filename , apr_pool_t * pool )
```

Удалить именованный ресурс, связанный с сегментом общей memory, предотвращая присоединения к ресурсу, но не уничтожая его. Эта function поддерживается только на платформах, которые поддерживают сегменты общей memory на основе имен, и возвращает APR_ENOTIMPL на платформах без такой поддержки. Удаление файла во время использования shm не является полностью переносимым, вызывающая сторона может использовать это для повышения неясности ресурса, но будьте готовы к сбою вызова и к тому, что одновременные попытки создать ресурс с тем же именем также завершатся неудачей. Очистка пула apr_shm_create (apr_shm_destroy)  также удаляет указанный ресурс.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_shm_remove`](../os.lm2#L3446):**

```lm2
os\memory\apr\shm_remove(input_filename input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L121) · [apr_shm.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L136)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_09b93b9ae4b68927"></a>
## `apr_shm_size_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `@const_apr_shm_t` | Сегмент общей memory, из которого можно получить длину сегмента. |

**Тип результата LMX:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_shm_size_get ( const apr_shm_t * m )
```

Получить длину сегмента общей memory в byte.

**Нативный результат:** `apr_size_t`.

**Форма вызова [`apr_shm_size_get`](../os.lm2#L4189):**

```lm2
os\memory\apr\shm_size_get(input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_shm.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L206) · [apr_shm.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L211)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4f0e92b8d9167b02"></a>
## `apr_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signo` | `int` | Сигнал (например... SIGWINCH) |
| `func` | `@apr_sigfunc_t` | function, которую нужно вызвать |

**Тип результата LMX:** `@apr_sigfunc_t`.

```c
APR_DECLARE ( apr_sigfunc_t * ) apr_signal ( int signo , apr_sigfunc_t * func )
```

Установите function обработчика сигнала для данного сигнала

**Нативный результат:** `apr_sigfunc_t *`.

**Форма вызова [`apr_signal`](../os.lm2#L8693):**

```lm2
os\thread\apr\signal(input_signo input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_signal.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L59) · [apr_signal.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L64)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7c2f7cddeb7efffa"></a>
## `apr_signal_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signum` | `int` | Номер сигнала |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_signal_block ( int signum )
```

Блокировать доставку определенного сигнала

**Результат:** статус

**Форма вызова [`apr_signal_block`](../os.lm2#L8662):**

```lm2
os\thread\apr\signal_block(input_signum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_signal.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L89) · [apr_signal.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d40215d10b5e8da7"></a>
## `apr_signal_description_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signum` | `int` | Номер сигнала |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_signal_description_get ( int signum )
```

Получить описание для конкретного номера сигнала

**Результат:** Описание сигнала

**Форма вызова [`apr_signal_description_get`](../os.lm2#L8680):**

```lm2
os\thread\apr\signal_description_get(input_signum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_signal.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L75) · [apr_signal.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L80)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3353b4a9098d206f"></a>
## `apr_signal_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pglobal` | `@apr_pool_t` | Внутренний глобальный пул |

```c
void apr_signal_init ( apr_pool_t * pglobal )
```

APR-приватная function для инициализации пакета сигналов

AC_DECL_SYS_SIGLIST определяет любой из этих символов в зависимости от используемой версии autoconf.

**Нативный результат:** `void`.

**Форма вызова [`apr_signal_init`](../os.lm2#L9788):**

```lm2
os\thread\apr\signal_init(input_pglobal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [signals.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/threadproc/unix/signals.c#L110) · [apr_signal.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L82) · [apr_signal.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1d4abd801065e6ef"></a>
## `apr_signal_thread`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signal_handler` | `apr_signal_thread_signal_handler_callback` | function вызова при получении сигнала apr_status_t apr_signal_thread((int)(*signal_handler)(int signum)) |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_signal_thread ( int ( * signal_handler ) ( int signum ) )
```

Заставьте текущий thread прослушивать сигналы. Этот thread будет работать вечно, вызывая предоставленную function всякий раз, когда получает сигнал. Эти function должны возвращать 1, если сигнал был обработан, и 0 в противном случае. В версии APR 1.6 и более ранних версиях SIGUSR2 был частью этих игнорируемых сигналов и поэтому никогда не передавался в signal_handler. Начиная с APR 1.7 , это уже не так, поэтому SIGUSR2 можно обрабатывать в signal_handler и действовать так же, как и другие асинхронные сигналы.

**Нативный результат:** `apr_status_t`.

Примечание. Синхронные сигналы, такие как SIGABRT/SIGSEGV/SIGBUS/... a, игнорируются function apr_signal_thread() и, следовательно, не могут ожидаться этой function (они продолжают обрабатываться операционной системой или ее собственным интерфейсом сигналов).

**Форма вызова [`apr_signal_thread`](../os.lm2#L8459):**

```lm2
os\thread\apr\signal_thread(input_signal_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L813) · [apr_thread_proc.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L827)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_78d2cfce5229a4ab"></a>
## `apr_signal_unblock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `signum` | `int` | Номер сигнала |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_signal_unblock ( int signum )
```

Включить доставку определенного сигнала

**Результат:** статус

**Форма вызова [`apr_signal_unblock`](../os.lm2#L8669):**

```lm2
os\thread\apr\signal_unblock(input_signum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_signal.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L96) · [apr_signal.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fc2536677cfcbb5d"></a>
## `apr_skiplist_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент для вставки |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_add ( apr_skiplist * sl , void * data )
```

Добавьте элемент в список пропуска, используя существующую function сравнения, допускающую дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен и будет возвращен NULL.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_add`](../os.lm2#L747):**

```lm2
os\apr\skiplist_add(input_sl input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L233) · [apr_skiplist.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L241)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_df2b4e2888d2fcb5"></a>
## `apr_skiplist_add_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент, который нужно добавить |
| `comp` | `apr_skiplist_compare` | function сравнения, используемая для размещения в списке пропуска. |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_add_compare ( apr_skiplist * sl , void * data , apr_skiplist_compare comp )
```

Добавьте элемент в список пропуска, используя указанную function сравнения, допускающую дубликаты.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_add_compare`](../os.lm2#L784):**

```lm2
os\apr\skiplist_add_compare(input_sl input_data input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L223) · [apr_skiplist.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L230)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0bac282c926a8a72"></a>
## `apr_skiplist_add_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `XXX1` | `apr_skiplist_compare` | FIXME |
| `XXX2` | `apr_skiplist_compare` | FIXME |

```c
APR_DECLARE ( void ) apr_skiplist_add_index ( apr_skiplist * sl , apr_skiplist_compare XXX1 , apr_skiplist_compare XXX2 )
```

Установите в качестве function индексирования указанные function сравнения и перестройте index. Если index уже существует, он не будет заменен и function сравнения не будут изменены.

**Нативный результат:** `void`.

**Форма вызова [`apr_skiplist_add_index`](../os.lm2#L678):**

```lm2
os\apr\skiplist_add_index(input_sl input_XXX1 input_XXX2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L112) · [apr_skiplist.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_24e99b44c16298b5"></a>
## `apr_skiplist_alloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `size` | `size_t` | Сумма, которую нужно выделить |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_alloc ( apr_skiplist * sl , size_t size )
```

Выделите memory, используя тот же механизм, что и для списка пропуска. Если для apr_skiplist_init() был предоставлен пул, memory будет выделена из пула или из списка свободных ресурсов, поддерживаемого списком пропуска. В противном случае memory будет выделена с использованием function heap стандартной библиотеки C.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_alloc`](../os.lm2#L971):**

```lm2
os\apr\skiplist_alloc(input_sl input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L67) · [apr_skiplist.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L76)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a05e3436021b76ad"></a>
## `apr_skiplist_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `myfree` | `apr_skiplist_freefunc` | function, вызываемая для каждого удаленного элемента |

```c
APR_DECLARE ( void ) apr_skiplist_destroy ( apr_skiplist * sl , apr_skiplist_freefunc myfree )
```

Удалите каждый элемент из списка пропуска.

**Нативный результат:** `void`.

**Форма вызова [`apr_skiplist_destroy`](../os.lm2#L712):**

```lm2
os\apr\skiplist_destroy(input_sl input_myfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L312) · [apr_skiplist.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L317)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ee80e28f8c4b5c15"></a>
## `apr_skiplist_element`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `iter` | `@apr_skiplistnode` | Узел списка пропусков |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_element ( apr_skiplistnode * iter )
```

Вернуть элемент узла списка пропуска

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_element`](../os.lm2#L1529):**

```lm2
os\apr\skiplist_element(input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L197) · [apr_skiplist.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f869fdb583a2d3b1"></a>
## `apr_skiplist_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Значение для поиска |
| `iter` | `@@apr_skiplistnode` | pointer на возвращенный узел списка пропуска, представляющий найденный элемент. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_find ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter )
```

Верните следующий соответствующий элемент в списке пропуска, используя текущую function сравнения.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_find`](../os.lm2#L878):**

```lm2
os\apr\skiplist_find(input_sl input_data input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L145) · [apr_skiplist.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L153)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_817768bcb84df6eb"></a>
## `apr_skiplist_find_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Значение для поиска |
| `iter` | `@@apr_skiplistnode` | pointer на возвращенный узел списка пропуска, представляющий найденный элемент. |
| `func` | `apr_skiplist_compare` | function сравнения, которую нужно использовать |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_find_compare ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter , apr_skiplist_compare func )
```

Верните следующий соответствующий элемент в списке пропуска, используя указанную function сравнения.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_find_compare`](../os.lm2#L919):**

```lm2
os\apr\skiplist_find_compare(input_sl input_data input_iter input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L131) · [apr_skiplist.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb8814c0e4c1d123"></a>
## `apr_skiplist_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `mem` | `@` | object для освобождения |

```c
APR_DECLARE ( void ) apr_skiplist_free ( apr_skiplist * sl , void * mem )
```

Освободите memory, используя тот же механизм, что и список пропуска. Если для apr_skiplist_init() был предоставлен пул, memory будет добавлена ​​в свободный список, поддерживаемый списком пропуска, и будет доступна для операций в списке пропуска или для других вызовов apr_skiplist_alloc(). В противном случае memory будет освобождена с помощью function heap стандартной библиотеки C.

**Нативный результат:** `void`.

**Форма вызова [`apr_skiplist_free`](../os.lm2#L769):**

```lm2
os\apr\skiplist_free(input_sl input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L78) · [apr_skiplist.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L88)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e3d2b0d4304015e"></a>
## `apr_skiplist_getlist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_getlist ( apr_skiplist * sl )
```

Возвращает список, поддерживаемый абстракцией списка пропуска.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_getlist`](../os.lm2#L1518):**

```lm2
os\apr\skiplist_getlist(input_sl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L125) · [apr_skiplist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L129)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5c8b710c41614701"></a>
## `apr_skiplist_height`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@const_apr_skiplist` | Список пропуска |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_height ( const apr_skiplist * sl )
```

Возвращает высоту списка (количество путей пропуска) в O(1).

**Нативный результат:** `int`.

**Форма вызова [`apr_skiplist_height`](../os.lm2#L1550):**

```lm2
os\apr\skiplist_height(input_sl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L340) · [apr_skiplist.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L344)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_21ca28a32df250ae"></a>
## `apr_skiplist_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@@apr_skiplist` | pointer, в котором нужно вернуть вновь созданный список пропуска. |
| `p` | `@apr_pool_t` | Пул, из которого будет выделен список пропуска (optional). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_skiplist_init ( apr_skiplist * * sl , apr_pool_t * p )
```

Выделение нового списка пропуска. В отличие от большинства function APR, пул не является обязательным. Если пул не указан, вместо него будут использоваться function heap стандартной библиотеки C.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_skiplist_init`](../os.lm2#L1268):**

```lm2
os\apr\skiplist_init(input_sl input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L90) · [apr_skiplist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L97)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6a9b950114caf5c0"></a>
## `apr_skiplist_insert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент для вставки |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_insert ( apr_skiplist * sl , void * data )
```

Вставить элемент в skip list, если такого элемента в нём ещё нет, используя существующую function сравнения. Если function сравнения для списка не задана, элемент не вставляется и возвращается NULL.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_insert`](../os.lm2#L755):**

```lm2
os\apr\skiplist_insert(input_sl input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L213) · [apr_skiplist.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L221)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_620e1ef06441c747"></a>
## `apr_skiplist_insert_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент для вставки |
| `comp` | `apr_skiplist_compare` | function сравнения, используемая для размещения в списке пропуска. |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_insert_compare ( apr_skiplist * sl , void * data , apr_skiplist_compare comp )
```

Вставьте элемент в список пропуска, используя указанную function сравнения, если он еще не существует.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_insert_compare`](../os.lm2#L792):**

```lm2
os\apr\skiplist_insert_compare(input_sl input_data input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L203) · [apr_skiplist.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L210)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_92d72ea72b5439b8"></a>
## `apr_skiplist_last`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Значение для поиска |
| `iter` | `@@apr_skiplistnode` | pointer на возвращенный узел списка пропуска, представляющий найденный элемент. |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_last ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter )
```

Верните последний соответствующий элемент в списке пропуска, используя текущую function сравнения.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_last`](../os.lm2#L886):**

```lm2
os\apr\skiplist_last(input_sl input_data input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L168) · [apr_skiplist.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_80a7b3bf158061a3"></a>
## `apr_skiplist_last_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Значение для поиска |
| `iter` | `@@apr_skiplistnode` | pointer на возвращенный узел списка пропуска, представляющий найденный элемент. |
| `comp` | `apr_skiplist_compare` | function сравнения, которую нужно использовать |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_last_compare ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter , apr_skiplist_compare comp )
```

Верните последний соответствующий элемент в списке пропуска, используя указанную function сравнения.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_last_compare`](../os.lm2#L903):**

```lm2
os\apr\skiplist_last_compare(input_sl input_data input_iter input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L155) · [apr_skiplist.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L164)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_64102e55fd811d81"></a>
## `apr_skiplist_merge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl1` | `@apr_skiplist` | Один из двух списков пропуска, которые необходимо объединить |
| `sl2` | `@apr_skiplist` | Другой из двух списков пропуска, которые необходимо объединить |

**Тип результата LMX:** `@apr_skiplist`.

```c
APR_DECLARE ( apr_skiplist * ) apr_skiplist_merge ( apr_skiplist * sl1 , apr_skiplist * sl2 )
```

Объедините два списка пропуска. XXX SEMANTICS

**Нативный результат:** `apr_skiplist *`.

**Форма вызова [`apr_skiplist_merge`](../os.lm2#L1497):**

```lm2
os\apr\skiplist_merge(input_sl1 input_sl2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L368) · [apr_skiplist.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L373)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f648c139ab3a4f71"></a>
## `apr_skiplist_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `iter` | `@@apr_skiplistnode` | При вводе pointer на узел списка пропуска, с которого нужно начать; при возврате pointer на узел списка пропуска, представляющий возвращаемый элемент |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_next ( apr_skiplist * sl , apr_skiplistnode * * iter )
```

Возвращает следующий элемент в списке пропуска. Если iter указывает на значение NULL при записи, будет возвращен NULL.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_next`](../os.lm2#L948):**

```lm2
os\apr\skiplist_next(input_sl input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L179) · [apr_skiplist.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L186)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_51fba7ba690bfc8a"></a>
## `apr_skiplist_peek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_peek ( apr_skiplist * sl )
```

Верните первый элемент в списке пропуска, оставив элемент в списке пропуска. NULL будет возвращен, если элементов нет.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_peek`](../os.lm2#L1508):**

```lm2
os\apr\skiplist_peek(input_sl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L327) · [apr_skiplist.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L332)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_043797c40684c978"></a>
## `apr_skiplist_pop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `myfree` | `apr_skiplist_freefunc` | function, которая будет вызвана для удаленного элемента |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_pop ( apr_skiplist * sl , apr_skiplist_freefunc myfree )
```

Возвращает первый элемент в списке пропуска, удаляя элемент из списка пропуска. NULL будет возвращен, если элементов нет.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_pop`](../os.lm2#L701):**

```lm2
os\apr\skiplist_pop(input_sl input_myfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L319) · [apr_skiplist.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L325)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2c93d4ebb5b045b7"></a>
## `apr_skiplist_preheight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@const_apr_skiplist` | Список пропуска |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_preheight ( const apr_skiplist * sl )
```

Возвращает предопределенную максимальную высоту списка пропуска.

**Нативный результат:** `int`.

**Форма вызова [`apr_skiplist_preheight`](../os.lm2#L1556):**

```lm2
os\apr\skiplist_preheight(input_sl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L346) · [apr_skiplist.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L350)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fe42934ba09fcd6c"></a>
## `apr_skiplist_previous`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `iter` | `@@apr_skiplistnode` | При вводе pointer на узел списка пропуска, с которого нужно начать; при возврате pointer на узел списка пропуска, представляющий возвращаемый элемент |

**Тип результата LMX:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_previous ( apr_skiplist * sl , apr_skiplistnode * * iter )
```

Вернуть предыдущий элемент в списке пропуска. Если iter указывает на значение NULL при записи, будет возвращен NULL.

**Нативный результат:** `void *`.

**Форма вызова [`apr_skiplist_previous`](../os.lm2#L956):**

```lm2
os\apr\skiplist_previous(input_sl input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L188) · [apr_skiplist.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L195)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2c834201de754cbc"></a>
## `apr_skiplist_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент, который нужно удалить |
| `myfree` | `apr_skiplist_freefunc` | function, вызываемая для каждого удаленного элемента |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_remove ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree )
```

Удалите элемент из списка пропуска, используя существующую function сравнения для поиска элемента. В случае дубликатов первая запись будет удалена. Если элемент не найден, будет возвращен 0. В противном случае будет возвращен heightXXX. Если для списка пропуска не задана function сравнения, элемент не будет удален и будет возвращен 0.

**Нативный результат:** `int`.

**Форма вызова [`apr_skiplist_remove`](../os.lm2#L810):**

```lm2
os\apr\skiplist_remove(input_sl input_data input_myfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L292) · [apr_skiplist.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L303)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c00c04170f05d87a"></a>
## `apr_skiplist_remove_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `myfree` | `apr_skiplist_freefunc` | function, вызываемая для каждого удаленного элемента |

```c
APR_DECLARE ( void ) apr_skiplist_remove_all ( apr_skiplist * sl , apr_skiplist_freefunc myfree )
```

Удалите все элементы из списка пропуска.

**Нативный результат:** `void`.

**Форма вызова [`apr_skiplist_remove_all`](../os.lm2#L719):**

```lm2
os\apr\skiplist_remove_all(input_sl input_myfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L305) · [apr_skiplist.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L310)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_50c47cb3e95e2f9a"></a>
## `apr_skiplist_remove_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент, который нужно удалить |
| `myfree` | `apr_skiplist_freefunc` | function, вызываемая для каждого удаленного элемента |
| `comp` | `apr_skiplist_compare` | function сравнения, используемая для размещения в списке пропуска. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_remove_compare ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree , apr_skiplist_compare comp )
```

Удалите элемент из списка пропуска, используя указанную function сравнения для поиска элемента. В случае дубликатов первая запись будет удалена. Если элемент не найден, будет возвращен 0. В противном случае будет возвращен heightXXX.

**Нативный результат:** `int`.

**Форма вызова [`apr_skiplist_remove_compare`](../os.lm2#L845):**

```lm2
os\apr\skiplist_remove_compare(input_sl input_data input_myfree input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L279) · [apr_skiplist.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L289)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_801e2b4b717d26fa"></a>
## `apr_skiplist_remove_node`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `iter` | `@apr_skiplistnode` | Узел списка пропуска, который нужно удалить |
| `myfree` | `apr_skiplist_freefunc` | function, которая будет вызвана для удаленного элемента |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_remove_node ( apr_skiplist * sl , apr_skiplistnode * iter , apr_skiplist_freefunc myfree )
```

Удалить узел из списка пропуска.

**Нативный результат:** `int`.

**Форма вызова [`apr_skiplist_remove_node`](../os.lm2#L934):**

```lm2
os\apr\skiplist_remove_node(input_sl input_iter input_myfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L269) · [apr_skiplist.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L275)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7ffec6ccde8ab614"></a>
## `apr_skiplist_replace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент для вставки |
| `myfree` | `apr_skiplist_freefunc` | function, вызываемая для каждого удаленного дубликата. |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_replace ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree )
```

Добавьте элемент в список пропуска, используя существующую function сравнения, удалив существующие дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен, не будет заменен и будет возвращен NULL.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_replace`](../os.lm2#L826):**

```lm2
os\apr\skiplist_replace(input_sl input_data input_myfree)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L257) · [apr_skiplist.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L266)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b18dff08a1e78bca"></a>
## `apr_skiplist_replace_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `data` | `@` | Элемент для вставки |
| `myfree` | `apr_skiplist_freefunc` | function, вызываемая для каждого удаленного дубликата. |
| `comp` | `apr_skiplist_compare` | function сравнения, используемая для размещения в списке пропуска. |

**Тип результата LMX:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_replace_compare ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree , apr_skiplist_compare comp )
```

Добавьте элемент в список пропуска, используя указанную function сравнения, удалив существующие дубликаты. Если для списка пропуска не задана function сравнения, элемент не будет вставлен, не будет заменен и будет возвращен NULL.

**Нативный результат:** `apr_skiplistnode *`.

**Форма вызова [`apr_skiplist_replace_compare`](../os.lm2#L863):**

```lm2
os\apr\skiplist_replace_compare(input_sl input_data input_myfree input_comp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L243) · [apr_skiplist.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L253)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d4d62e9ce62635d9"></a>
## `apr_skiplist_set_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `XXX1` | `apr_skiplist_compare` | FIXME |
| `XXX2` | `apr_skiplist_compare` | FIXME |

```c
APR_DECLARE ( void ) apr_skiplist_set_compare ( apr_skiplist * sl , apr_skiplist_compare XXX1 , apr_skiplist_compare XXX2 )
```

Установите function сравнения, которые будут использоваться для поиска в списке пропуска. Если заменяются существующие function сравнения, index будет заменен во время этого вызова. Это потенциально дорогостоящая операция.

**Нативный результат:** `void`.

**Форма вызова [`apr_skiplist_set_compare`](../os.lm2#L687):**

```lm2
os\apr\skiplist_set_compare(input_sl input_XXX1 input_XXX2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L99) · [apr_skiplist.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L109)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b22f932a198d4d51"></a>
## `apr_skiplist_set_preheight`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@apr_skiplist` | Список пропуска |
| `to` | `int` | Предварительная высота, которую нужно установить, или нулевое/отрицательное значение, которое нужно отключить. |

```c
APR_DECLARE ( void ) apr_skiplist_set_preheight ( apr_skiplist * sl , int to )
```

Установите предопределенную максимальную высоту для списка пропуска. Когда используется предварительная высота, высота каждого вставленного элемента вычисляется случайным образом до этой предварительной высоты вместо высоты текущего списка пропуска плюс высоты, используемой реализацией по умолчанию. Использование предварительной высоты, вероятно, может обеспечить большую справедливость с долгоживущими элементами (поскольку при адаптивной высоте предыдущие элементы могли быть созданы с низкой высотой, следовательно, самый длинный путь для достижения их, пока список пропуска растет). С другой стороны, поведение по умолчанию (предварительная высота <= 0) с увеличением и уменьшением максимальной высоты более адаптивно/подходит для значений с коротким сроком службы.

**Нативный результат:** `void`.

Примечание. Должен вызываться перед любой вставкой/добавлением.

**Форма вызова [`apr_skiplist_set_preheight`](../os.lm2#L733):**

```lm2
os\apr\skiplist_set_preheight(input_sl input_to)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L352) · [apr_skiplist.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L366)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_22aaadfb0d4800eb"></a>
## `apr_skiplist_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sl` | `@const_apr_skiplist` | Список пропуска |

**Тип результата LMX:** `size_t`.

```c
APR_DECLARE ( size_t ) apr_skiplist_size ( const apr_skiplist * sl )
```

Возвращает размер списка (количество элементов) в O(1).

**Нативный результат:** `size_t`.

**Форма вызова [`apr_skiplist_size`](../os.lm2#L1566):**

```lm2
os\apr\skiplist_size(input_sl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_skiplist.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L334) · [apr_skiplist.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L338)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_157454e1a40ae3f8"></a>
## `apr_sleep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `apr_interval_time_t` | желаемое количество времени для сна. |

```c
APR_DECLARE ( void ) apr_sleep ( apr_interval_time_t t )
```

Сон на указанное количество микросекунд.

**Нативный результат:** `void`.

предупреждение: может спать дольше указанного времени.

**Форма вызова [`apr_sleep`](../os.lm2#L13759):**

```lm2
os\time\apr\sleep(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L178) · [apr_time.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L183)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_991f4101bce15119"></a>
## `apr_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | buffer для записи |
| `len` | `apr_size_t` | Размер buffer |
| `format` | `const_char_ptr` | string format |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APR_DECLARE_NONSTD ( int ) apr_snprintf ( char * buf , apr_size_t len , const char * format , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

Процедура snprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения. ... argument, используемые для заполнения string format.

**Нативный результат:** `int`.

**Форма вызова `apr_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_strings.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L271) · [apr_strings.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_58e672ff480f8f50"></a>
## `apr_sockaddr_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr1` | `@const_apr_sockaddr_t` | Один из address socket APR. |
| `addr2` | `@const_apr_sockaddr_t` | Другой адрес socket APR. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_sockaddr_equal ( const apr_sockaddr_t * addr1 , const apr_sockaddr_t * addr2 )
```

Посмотрите, эквивалентны ли address IP в двух address socket APR. Имеется соответствующая логика для сравнения address IPv6, сопоставленных с IPv4, с address IPv4.

return value будет отличным от нуля, если address эквивалентны.

**Нативный результат:** `int`.

**Форма вызова [`apr_sockaddr_equal`](../net.lm2#L891):**

```lm2
net\apr\sockaddr_equal(input_addr1 input_addr2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L781) · [apr_network_io.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L791)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d80d960e9f0a04e5"></a>
## `apr_sockaddr_info_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@@apr_sockaddr_t` | Пункт назначения apr_sockaddr_t. |
| `src` | `@const_apr_sockaddr_t` | Исходник apr_sockaddr_t. |
| `p` | `@apr_pool_t` | Пул для apr_sockaddr_t и связанное с ним storage. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_info_copy ( apr_sockaddr_t * * dst , const apr_sockaddr_t * src , apr_pool_t * p )
```

Скопируйте apr_sockaddr_t src в dst в пуле p.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sockaddr_info_copy`](../net.lm2#L779):**

```lm2
net\apr\sockaddr_info_copy(input_dst input_src input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L434) · [apr_network_io.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_96ed36c6d182b4f9"></a>
## `apr_sockaddr_info_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sa` | `@@apr_sockaddr_t` | Новый apr_sockaddr_t. |
| `hostname` | `const_char_ptr` | Имя хоста или числовая string адреса для разрешения/анализа или NULL для создания адреса, соответствующего 0.0.0.0 or:: или в случае семейства APR_UNIX это абсолютное имя файла socket. |
| `family` | `apr_int32_t` | Семейство адресов, которое нужно использовать, или APR_UNSPEC, если система решит. |
| `port` | `apr_port_t` | Номер порта. |
| `flags` | `apr_int32_t` | Специальные flag обработки:  APR_IPV4_ADDR_OK первый запрос address IPv4; ищите address IPv6 только в том случае, если первый запрос не удался; допустимо только в том случае, если семейство — APR_UNSPEC, а имя хоста — не NULL; взаимоисключающий с первым запросом APR_IPV6_ADDR_OK APR_IPV6_ADDR_OK           address IPv6; ищите address IPv4 только в том случае, если первый запрос не удался; допустимо только в том случае, если семейство — APR_UNSPEC, а имя хоста — не NULL и APR_HAVE_IPV6; взаимоисключающий с APR_IPV4_ADDR_OK |
| `p` | `@apr_pool_t` | Пул для apr_sockaddr_t и связанное с ним storage. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_info_get ( apr_sockaddr_t * * sa , const char * hostname , apr_int32_t family , apr_port_t port , apr_int32_t flags , apr_pool_t * p )
```

Создайте apr_sockaddr_t из имени хоста, семейства адресов и порта.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sockaddr_info_get`](../net.lm2#L764):**

```lm2
net\apr\sockaddr_info_get(input_sa input_hostname input_family input_port input_flags input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L403) · [apr_network_io.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L427)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3f1678c992562b53"></a>
## `apr_sockaddr_ip_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `@@char` | Адрес IP. |
| `sockaddr` | `@apr_sockaddr_t` | Адрес socket для ссылки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_ip_get ( char * * addr , apr_sockaddr_t * sockaddr )
```

Верните адрес IP (в format числовой string адреса) в адресе socket APR. APR выделит storage для адресной string IP из пула apr_sockaddr_t.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sockaddr_ip_get`](../net.lm2#L828):**

```lm2
net\apr\sockaddr_ip_get(input_addr input_sockaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L763) · [apr_network_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L770)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6e3e8e77c218b581"></a>
## `apr_sockaddr_ip_getbuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Место записи печатного IP-адреса из адреса сокета. † |
| `buflen` | `apr_size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `sockaddr` | `@apr_sockaddr_t` | Адрес socket для ссылки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_ip_getbuf ( char * buf , apr_size_t buflen , apr_sockaddr_t * sockaddr )
```

Запишите адрес IP (в format числовой string адреса) адреса socket APR `sockaddr` в buffer `buf` (размера `buflen`).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_sockaddr_ip_getbuf`](../net.lm2#L654):**

```lm2
net\apr\sockaddr_ip_getbuf(input_buf input_buflen input_sockaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L773) · [apr_network_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L778)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_97abe7954c805e0b"></a>
## `apr_sockaddr_is_wildcard`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `@const_apr_sockaddr_t` | Адрес socket APR для проверки. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_sockaddr_is_wildcard ( const apr_sockaddr_t * addr )
```

Посмотрите, относится ли адрес IP в адресе socket APR к подстановочному адресу для семейства протоколов (например, INADDR_ANY для IPv4).

return value будет отличным от нуля, если адрес инициализирован и является адресом с подстановочным знаком.

**Нативный результат:** `int`.

**Форма вызова [`apr_sockaddr_is_wildcard`](../net.lm2#L902):**

```lm2
net\apr\sockaddr_is_wildcard(input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L794) · [apr_network_io.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L802)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec8295c4ee12c188"></a>
## `apr_sockaddr_zone_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sa` | `@const_apr_sockaddr_t` | object адреса socket |
| `name` | `const_char_ptr_ptr` | Если это не NULL, установите текстовое представление идентификатора зоны. |
| `id` | `@apr_uint32_t` | Если это не NULL, установите integer идентификатор зоны. |
| `p` | `@apr_pool_t` | Пул, из которого выделяется *name, если он используется. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_zone_get ( const apr_sockaddr_t * sa , const char * * name , apr_uint32_t * id , apr_pool_t * p )
```

Получите зону object локального адреса канала IPv6. И имя, и идентификатор могут быть NULL; в случае ошибок они не изменяются, если они не NULL.

**Результат:** Возвращает APR_EBADIP для socket, отличного от IPv6, или socket без установленного идентификатора зоны, или другой ошибки, если интерфейс не может быть сопоставлен с именем.

**Форма вызова [`apr_sockaddr_zone_get`](../net.lm2#L690):**

```lm2
net\apr\sockaddr_zone_get(input_sa input_name input_id input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L455) · [apr_network_io.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L466)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_472d2d2a84f1dbdf"></a>
## `apr_sockaddr_zone_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sa` | `@apr_sockaddr_t` | object адреса socket |
| `zone_id` | `const_char_ptr` | Зона ID (текстовый "eth0" или цифровой "3"). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_zone_set ( apr_sockaddr_t * sa , const char * zone_id )
```

Установите зону object локального адреса канала IPv6.

**Результат:** Возвращает APR_EBADIP для socket, отличного от IPv6, или адреса IPv6, который не является локальным для канала.

**Форма вызова [`apr_sockaddr_zone_set`](../net.lm2#L235):**

```lm2
net\apr\sockaddr_zone_set(input_sa input_zone_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L444) · [apr_network_io.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L451)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_89aaa2a776f6b29d"></a>
## `apr_socket_accept`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_sock` | `@@apr_socket_t` | Копия socket, подключенного к socket, отправившему запрос на соединение.  Это socket, который следует использовать для всех будущих коммуникаций. |
| `sock` | `@apr_socket_t` | socket, который мы слушаем. |
| `connection_pool` | `@apr_pool_t` | Пул для новой розетки. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_accept ( apr_socket_t * * new_sock , apr_socket_t * sock , apr_pool_t * connection_pool )
```

Принять новый запрос на подключение

**Нативный результат:** `apr_status_t`.

Примечание. Пул будет использоваться различными function, работающими с socket. Вызывающая сторона должна гарантировать, что она не будет использоваться другими thread одновременно.

**Форма вызова [`apr_socket_accept`](../net.lm2#L814):**

```lm2
net\apr\socket_accept(input_new_sock input_sock input_connection_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L364) · [apr_network_io.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5c836d88c621b287"></a>
## `apr_socket_accept_filter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для установки фильтра принятия. |
| `name` | `@char` | Принимающий фильтр |
| `args` | `@char` | Любые дополнительные аргументы для фильтра принятия.  Передача здесь NULL удаляет фильтр принятия. |

**Тип результата LMX:** `apr_status_t`.

```c
apr_status_t apr_socket_accept_filter ( apr_socket_t * sock , char * name , char * args )
```

Установите фильтр приема уровня OS. имя и аргументы должны были быть объявлены как const char *, как в APR 2.0.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_accept_filter`](../net.lm2#L567):**

```lm2
net\apr\socket_accept_filter(input_sock input_name input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L842) · [apr_network_io.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L851)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3953c4beeffce1a6"></a>
## `apr_socket_addr_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sa` | `@@apr_sockaddr_t` | Возвращенный apr_sockaddr_t. |
| `which` | `apr_interface_e` | Получать ли локальный или удаленный адрес |
| `sock` | `@apr_socket_t` | Розетка для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_addr_get ( apr_sockaddr_t * * sa , apr_interface_e which , apr_socket_t * sock )
```

Вернуть адрес, связанный с socket; либо адрес, к которому socket привязан локально, либо адрес узла, к которому подключен socket.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_addr_get`](../net.lm2#L738):**

```lm2
net\apr\socket_addr_get(input_sa input_which input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L751) · [apr_network_io.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L759)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_eeff56ba0531e5a2"></a>
## `apr_socket_atmark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для запроса |
| `atmark` | `@int` | Имеет значение true, если socket находится на отметке OOB/urgent, в противном случае устанавливается значение false. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_atmark ( apr_socket_t * sock , int * atmark )
```

Запросить указанный socket, если он находится на отметке данных OOB/Urgent.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_atmark`](../net.lm2#L597):**

```lm2
net\apr\socket_atmark(input_sock input_atmark)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L742) · [apr_network_io.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L748)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8690cde3668e6083"></a>
## `apr_socket_atreadeof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | Розетка для проверки |
| `atreadeof` | `@int` | Если возвращается APR_SUCCESS, *atreadeof устанавливается в ненулевое значение, если последующее чтение вернет APR_EOF. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_atreadeof ( apr_socket_t * sock , int * atreadeof )
```

Определите, была ли часть приема socket закрыта узлом (таким образом, что последующий вызов apr_socket_read вернет APR_EOF), если buffer приема socket пуст. Эта function не блокирует ожидание ввода-вывода.

**Результат:** ошибка возвращается, если не удалось определить статус, и в этом случае *atreadeof не изменяется.

**Форма вызова [`apr_socket_atreadeof`](../net.lm2#L614):**

```lm2
net\apr\socket_atreadeof(input_sock input_atreadeof)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L388) · [apr_network_io.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L400)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_edbb6a3b227375ae"></a>
## `apr_socket_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для привязки |
| `sa` | `@apr_sockaddr_t` | Адрес socket для привязки |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_bind ( apr_socket_t * sock , apr_sockaddr_t * sa )
```

Привяжите socket к связанному с ним порту. Возможно, именно здесь мы узнаем, есть ли какой-либо другой процесс, использующий выбранный порт.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_bind`](../net.lm2#L475):**

```lm2
net\apr\socket_bind(input_sock input_sa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L344) · [apr_network_io.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L351)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_05d69f9e4ef6480b"></a>
## `apr_socket_close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thesocket` | `@apr_socket_t` | Розетка, которую нужно закрыть |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_close ( apr_socket_t * thesocket )
```

Закройте socket.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_close`](../net.lm2#L877):**

```lm2
net\apr\socket_close(input_thesocket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L338) · [apr_network_io.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L342)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_92aeb9216719bc30"></a>
## `apr_socket_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket, который мы хотим использовать для нашей стороны соединения. |
| `sa` | `@apr_sockaddr_t` | Адрес машины, к которой мы хотим подключиться. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_connect ( apr_socket_t * sock , apr_sockaddr_t * sa )
```

Выполните запрос на подключение к socket на том же или другом компьютере.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_connect`](../net.lm2#L482):**

```lm2
net\apr\socket_connect(input_sock input_sa)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L379) · [apr_network_io.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L385)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_080db3e2d5a1a304"></a>
## `apr_socket_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_sock` | `@@apr_socket_t` | Новый socket, который был настроен. |
| `family` | `int` | Семейство адресов socket (например, APR_INET). |
| `type` | `int` | type socket (например, SOCK_STREAM). |
| `protocol` | `int` | Протокол socket (например, APR_PROTO_TCP). |
| `cont` | `@apr_pool_t` | Пул для apr_socket_t и связанное с ним storage. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_create ( apr_socket_t * * new_sock , int family , int type , int protocol , apr_pool_t * cont )
```

Создайте socket.

**Нативный результат:** `apr_status_t`.

Примечание. Пул будет использоваться различными function, работающими с socket. Вызывающая сторона должна гарантировать, что она не будет использоваться другими thread одновременно.

**Форма вызова [`apr_socket_create`](../net.lm2#L798):**

```lm2
net\apr\socket_create(input_new_sock input_family input_type input_protocol input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L306) · [apr_network_io.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L317)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b8cd4ab9f246e0d7"></a>
## `apr_socket_data_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@@` | Пользовательские данные, связанные с socket. |
| `key` | `const_char_ptr` | Ключ для связи с пользовательскими данными. |
| `sock` | `@apr_socket_t` | Открытый в данный момент socket. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_data_get ( void * * data , const char * key , apr_socket_t * sock )
```

Вернуть данные, связанные с текущим socket

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_data_get`](../net.lm2#L705):**

```lm2
net\apr\socket_data_get(input_data input_key input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L529) · [apr_network_io.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L535)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fddebd00063e1216"></a>
## `apr_socket_data_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | Открытый в данный момент socket. |
| `data` | `@` | Пользовательские данные, которые необходимо связать с socket. |
| `key` | `const_char_ptr` | Ключ для связи с данными. |
| `cleanup` | `apr_socket_data_set_cleanup_callback` | Очистка, вызываемая при уничтожении socket. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_data_set ( apr_socket_t * sock , void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) )
```

Установите данные, связанные с текущим socket.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_data_set`](../net.lm2#L411):**

```lm2
net\apr\socket_data_set(input_sock input_data input_key input_cleanup)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L538) · [apr_network_io.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L545)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_daa49d1e37e35939"></a>
## `apr_socket_listen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | Розетка для прослушивания |
| `backlog` | `apr_int32_t` | Число ожидающих соединений, разрешенных в queue прослушивания socket.  Если это значение меньше нуля, размер queue прослушивания устанавливается равным нулю. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_listen ( apr_socket_t * sock , apr_int32_t backlog )
```

Прослушивайте связанный socket на наличие соединений.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_listen`](../net.lm2#L307):**

```lm2
net\apr\socket_listen(input_sock input_backlog)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L354) · [apr_network_io.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L361)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_402b34f7a18965fc"></a>
## `apr_socket_opt_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для запроса |
| `opt` | `apr_int32_t` | Опция, которую мы хотели бы запросить.  Один из:  APR_SO_DEBUG -- включить отладочную информацию APR_SO_KEEPALIVE -- поддерживать соединения активными APR_SO_LINGER -- задерживается при закрытии, если данные присутствуют APR_SO_NONBLOCK -- Включает/выключает блокировку для socket APR_SO_REUSEADDR -- Правила, используемые при проверке address, предоставленных для привязки, должны разрешать повторное использование локальных address. APR_SO_SNDBUF -- Установите SendBufferSize APR_SO_RCVBUF -- Установите ReceiveBufferSize APR_SO_DISCONNECTED -- Запросите отключенное состояние socket. (В настоящее время используется только в Windows) |
| `on` | `@apr_int32_t` | Опция socket возвращается при вызове. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_opt_get ( apr_socket_t * sock , apr_int32_t opt , apr_int32_t * on )
```

Запрос параметров socket для указанного socket

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_opt_get`](../net.lm2#L348):**

```lm2
net\apr\socket_opt_get(input_sock input_opt input_on)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L712) · [apr_network_io.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L731)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1eaae524a8b2b8ce"></a>
## `apr_socket_opt_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | Розетка для настройки. |
| `opt` | `apr_int32_t` | Опция, которую мы хотели бы настроить.  Один из:  APR_SO_DEBUG — включить отладочную информацию. APR_SO_KEEPALIVE — сохранять соединения активными. APR_SO_LINGER — задерживается при закрытии, если данные присутствуют. APR_SO_NONBLOCK — включает или выключает блокировку socket. Если эта опция включена, используйте макрос APR_STATUS_IS_EAGAIN(), чтобы проверить, не может ли function отправки или получения передать данные без блокировки. APR_SO_REUSEADDR — правила, используемые при проверке address, предоставленных для binding, должны разрешать повторное использование локальных address. APR_SO_SNDBUF -- Установите SendBufferSize APR_SO_RCVBUF -- Установите ReceiveBufferSize APR_SO_FREEBIND -- Разрешить binding к нелокальному address IP. |
| `on` | `apr_int32_t` | Стоимость опции. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_opt_set ( apr_socket_t * sock , apr_int32_t opt , apr_int32_t on )
```

Настройка параметров socket для указанного socket

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_opt_set`](../net.lm2#L328):**

```lm2
net\apr\socket_opt_set(input_sock input_opt input_on)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L672) · [apr_network_io.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L695)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e244bd1ee2991a06"></a>
## `apr_socket_protocol_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для запроса. |
| `protocol` | `@int` | Возвращенный протокол (например, APR_PROTO_TCP). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_protocol_get ( apr_socket_t * sock , int * protocol )
```

Верните протокол socket.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_protocol_get`](../net.lm2#L626):**

```lm2
net\apr\socket_protocol_get(input_sock input_protocol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L855) · [apr_network_io.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L860)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d350334eedb35b07"></a>
## `apr_socket_recv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket, из которого считываются данные. |
| `buf` | `@char` | buffer, в котором будут храниться данные. |
| `len` | `@apr_size_t` | При вводе количество byte, которые необходимо получить; при выходе — количество полученных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_recv ( apr_socket_t * sock , char * buf , apr_size_t * len )
```

Чтение данных из сети.

По умолчанию эта function действует как блокирующее чтение.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.
Фактически полученное количество byte хранится в argument 3.

Возможно получение обоих byte и возврат APR_EOF или другой ошибки.

APR_EINTR никогда не возвращается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_recv`](../net.lm2#L552):**

```lm2
net\apr\socket_recv(input_sock input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L650) · [apr_network_io.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L669)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b4a1b33dbe04722b"></a>
## `apr_socket_recvfrom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `from` | `@apr_sockaddr_t` | Обновлен адрес, с которого были получены данные. |
| `sock` | `@apr_socket_t` | Розетка для использования |
| `flags` | `apr_int32_t` | flag, которые нужно использовать |
| `buf` | `@char` | buffer для использования |
| `len` | `@apr_size_t` | Длина доступного buffer |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_recvfrom ( apr_sockaddr_t * from , apr_socket_t * sock , apr_int32_t flags , char * buf , apr_size_t * len )
```

Чтение данных из socket. В случае успеха адрес узла, от которого были отправлены данные, копируется в parameter `from`, а parameter len обновляется, чтобы указать количество byte, записанных в buf.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_recvfrom`](../net.lm2#L267):**

```lm2
net\apr\socket_recvfrom(input_from input_sock input_flags input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L603) · [apr_network_io.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L616)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c6e0327c06e5dfa3"></a>
## `apr_socket_send`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для отправки данных. |
| `buf` | `const_char_ptr` | buffer, содержащий данные для отправки. |
| `len` | `@apr_size_t` | При вводе количество byte для отправки; при выходе — количество отправленных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_send ( apr_socket_t * sock , const char * buf , apr_size_t * len )
```

Отправка данных по сети.

По умолчанию эта function действует как блокирующая запись.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.

Возможна как отправка byte, так и возврат ошибки.

APR_EINTR никогда не возвращается.

osreldate.h необходим только во FreeBSD для обнаружения файла отправки.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_send`](../net.lm2#L394):**

```lm2
net\apr\socket_send(input_sock input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sendrecv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/network_io/unix/sendrecv.c#L25) · [apr_network_io.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L549) · [apr_network_io.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L566)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6cb21d3b75285246"></a>
## `apr_socket_sendfile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket, в который мы пишем |
| `file` | `@apr_file_t` | Открытый файл, из которого можно читать |
| `hdtr` | `@apr_hdtr_t` | structure, содержащая заголовки и трейлеры для отправки. |
| `offset` | `@apr_off_t` | offset в файл, где мы должны начать запись |
| `len` | `@apr_size_t` | (входные данные) — количество byte для отправки из файла (выходные данные) — количество фактически отправленных byte, включая заголовки, файлы и трейлеры. |
| `flags` | `apr_int32_t` | flag APR, сопоставленные с конкретными flag OS. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_sendfile ( apr_socket_t * sock , apr_file_t * file , apr_hdtr_t * hdtr , apr_off_t * offset , apr_size_t * len , apr_int32_t flags )
```

Отправка файла из открытого file descriptor в socket вместе с необязательными заголовками и трейлерами. Эта function по умолчанию действует как блокирующая запись. Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK. Количество фактически отправленных byte хранится в parameter len. parameter offset передается по ссылке без причины; его значение никогда не будет изменено function apr_socket_sendfile().

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_sendfile`](../net.lm2#L436):**

```lm2
net\apr\socket_sendfile(input_sock input_file input_hdtr input_offset input_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L623) · [apr_network_io.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L641)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_56a72a2ba0239006"></a>
## `apr_socket_sendto`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для отправки |
| `where` | `@apr_sockaddr_t` | apr_sockaddr_t, описывающий, куда отправлять данные. |
| `flags` | `apr_int32_t` | flag, которые нужно использовать |
| `buf` | `const_char_ptr` | Данные для отправки |
| `len` | `@apr_size_t` | Длина данных для отправки |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_sendto ( apr_socket_t * sock , apr_sockaddr_t * where , apr_int32_t flags , const char * buf , apr_size_t * len )
```

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_sendto`](../net.lm2#L500):**

```lm2
net\apr\socket_sendto(input_sock input_where input_flags input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L591) · [apr_network_io.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L598)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dfb1277ddd06ef11"></a>
## `apr_socket_sendv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для отправки данных. |
| `vec` | `@const_struct_iovec` | array структур iovec, содержащий данные для отправки. |
| `nvec` | `apr_int32_t` | Количество структур iovec в array |
| `len` | `@apr_size_t` | Получает количество фактически записанных byte. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_sendv ( apr_socket_t * sock , const struct iovec * vec , apr_int32_t nvec , apr_size_t * len )
```

Отправка нескольких buffer по сети.

По умолчанию эта function действует как блокирующая запись.  Чтобы изменить это поведение, используйте apr_socket_timeout_set() или опцию socket APR_SO_NONBLOCK.
Количество фактически отправленных byte хранится в argument 4.

Возможна как отправка byte, так и возврат ошибки.

APR_EINTR никогда не возвращается.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_sendv`](../net.lm2#L584):**

```lm2
net\apr\socket_sendv(input_sock input_vec input_nvec input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L569) · [apr_network_io.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L587)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a6d37b218a2e3cce"></a>
## `apr_socket_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thesocket` | `@apr_socket_t` | Розетка, которую нужно закрыть |
| `how` | `apr_shutdown_how_e` | Как выключить socket.  Один из:  APR_SHUTDOWN_READ больше не разрешает запросы на чтение. APR_SHUTDOWN_WRITE больше не разрешает запросы на запись. APR_SHUTDOWN_READWRITE больше не разрешает запросы на чтение или запись. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_shutdown ( apr_socket_t * thesocket , apr_shutdown_how_e how )
```

Выключение чтения, записи или обеих сторон socket. На самом деле это не закрывает descriptor socket, а просто контролирует, какие вызовы все еще действительны в socket.

**Нативный результат:** `apr_status_t`.

см.: apr_shutdown_how_e

**Форма вызова [`apr_socket_shutdown`](../net.lm2#L379):**

```lm2
net\apr\socket_shutdown(input_thesocket input_how)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L322) · [apr_network_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_054734347793cbed"></a>
## `apr_socket_timeout_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для запроса |
| `t` | `@apr_interval_time_t` | timeout socket, возвращенный из запроса. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_timeout_get ( apr_socket_t * sock , apr_interval_time_t * t )
```

timeout запроса socket для указанного socket

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_timeout_get`](../net.lm2#L449):**

```lm2
net\apr\socket_timeout_get(input_sock input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L734) · [apr_network_io.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L739)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d2af1d4035e3ba20"></a>
## `apr_socket_timeout_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | Розетка для настройки. |
| `t` | `apr_interval_time_t` | Значение timeout.  t > 0 -- вызовы чтения и записи возвращают APR_TIMEUP, если по истечении указанного времени данные не читаются и не записываются t == 0 -- вызовы чтения и записи никогда не блокируются t < 0 -- вызовы чтения и записи блокируются |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_timeout_set ( apr_socket_t * sock , apr_interval_time_t t )
```

Настройка timeout socket для указанного socket

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_timeout_set`](../net.lm2#L363):**

```lm2
net\apr\socket_timeout_set(input_sock input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L698) · [apr_network_io.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_198a73cb1e943d44"></a>
## `apr_socket_type_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `@apr_socket_t` | socket для запроса. |
| `type` | `@int` | Возвращаемый type (например, SOCK_STREAM). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_type_get ( apr_socket_t * sock , int * type )
```

Возвращает type socket.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_socket_type_get`](../net.lm2#L638):**

```lm2
net\apr\socket_type_get(input_sock input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_network_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L804) · [apr_network_io.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L809)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87070d34a5343c60"></a>
## `apr_stat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `finfo` | `@apr_finfo_t` | Где хранить информацию о файле, который никогда не будет затронут в случае неудачного вызова. |
| `fname` | `const_char_ptr` | Имя файла для статистики. |
| `wanted` | `apr_int32_t` | Желаемые field apr_finfo_t в качестве битового flag значений APR_FINFO_. |
| `pool` | `@apr_pool_t` | пул, который будет использоваться для размещения нового файла. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_stat ( apr_finfo_t * finfo , const char * fname , apr_int32_t wanted , apr_pool_t * pool )
```

получить статистику указанного файла. Файл указывается по имени вместо использования предварительно открытого файла.

**Нативный результат:** `apr_status_t`.

Примечание. Если возвращается `APR_INCOMPLETE`, все field в `finfo` могут быть не заполнены, и вам необходимо проверить bitmask `finfo`->valid, чтобы убедиться, что там есть то, что вы ищете.

**Форма вызова [`apr_stat`](../fs.lm2#L701):**

```lm2
fs\apr\stat(input_finfo input_fname input_wanted input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_info.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L215) · [apr_file_info.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fcd46e3fceb303d0"></a>
## `apr_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statcode` | `apr_status_t` | error code, для которого нужно получить string. |
| `buf` | `@char` | buffer для хранения string ошибки. |
| `bufsize` | `apr_size_t` | Размер buffer для хранения string. |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_strerror ( apr_status_t statcode , char * buf , apr_size_t bufsize )
```

Возвращает удобочитаемую string, описывающую указанную ошибку.

**Нативный результат:** `char *`.

**Форма вызова [`apr_strerror`](../os.lm2#L454):**

```lm2
os\apr\strerror(input_statcode input_buf input_bufsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_errno.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L46) · [apr_errno.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L52)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_179fb7f14ebef23d"></a>
## `apr_strfsize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `apr_off_t` | Размер для форматирования |
| `buf` | `@char` | Байтовый текстовый buffer 5 (с учетом завершающего нуля) |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_strfsize ( apr_off_t size , char * buf )
```

Отформатируйте двоичный размер (величины 2^10, а не 10^3) из apr_off_t, как byte, K, M, T и т. д., в четырехсимвольную сжатую удобочитаемую string. Обо всех отрицательных размерах сообщается '-', apr_strfsize форматирует только положительные значения.

**Результат:** Буф передан в apr_strfsize().

**Форма вызова [`apr_strfsize`](../text.lm2#L266):**

```lm2
text\apr\strfsize(input_size input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L364) · [apr_strings.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6e56d70812d582f8"></a>
## `apr_strftime`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | string для записи |
| `retsize` | `@apr_size_t` | Длина возвращаемой string |
| `max` | `apr_size_t` | Максимальная длина string |
| `format` | `const_char_ptr` | format string времени |
| `tm` | `@apr_time_exp_t` | Время конвертировать |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_strftime ( char * s , apr_size_t * retsize , apr_size_t max , const char * format , apr_time_exp_t * tm )
```

Форматирует развернутое время в соответствии с указанным format.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_strftime`](../os.lm2#L13919):**

```lm2
os\time\apr\strftime(input_s input_retsize input_max input_format input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L211) · [apr_time.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L219)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_632ed7047bb42203"></a>
## `apr_strnatcasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_char_ptr` | Первая string для сравнения |
| `b` | `const_char_ptr` | Вторая string для сравнения |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_strnatcasecmp ( char const * a , char const * b )
```

Выполните сравнение двух string в естественном порядке, игнорируя регистр string.

**Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

**Форма вызова [`apr_strnatcasecmp`](../text.lm2#L160):**

```lm2
text\apr\strnatcasecmp(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L78) · [apr_strings.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f4e856cdebc56894"></a>
## `apr_strnatcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_char_ptr` | Первая string для сравнения |
| `b` | `const_char_ptr` | Вторая string для сравнения |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_strnatcmp ( char const * a , char const * b )
```

Выполните естественное сравнение двух string.

**Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

**Форма вызова [`apr_strnatcmp`](../text.lm2#L169):**

```lm2
text\apr\strnatcmp(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L68) · [apr_strings.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3dd159736f622e34"></a>
## `apr_strtoff`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `offset` | `@apr_off_t` | Значение анализируемой string. |
| `buf` | `const_char_ptr` | string для анализа. Он может содержать необязательный пробел, за которым следует необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе. |
| `end` | `@@char` | pointer на конец допустимого символа в buf. Если не NULL, устанавливается первый недопустимый символ в buf. |
| `base` | `int` | Числовая база в диапазоне от 2 до 36 включительно или 0.  Если основание равно нулю, buf будет рассматриваться как основание десять, если только его цифры не имеют префикса «0x», и в этом случае он будет рассматриваться как основание 16. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_strtoff ( apr_off_t * offset , const char * buf , char * * end , int base )
```

Преобразуйте числовую string в числовое значение apr_off_t. *безопасность type концевых разрывов; где *buf — константа, *end необходимо объявить как const в APR 2.0

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_strtoff`](../text.lm2#L585):**

```lm2
text\apr\strtoff(input_offset input_buf input_end input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L319) · [apr_strings.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_512a8872340ea112"></a>
## `apr_strtoi64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `const_char_ptr` | string для анализа. Он может содержать необязательный пробел, за которым следует необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе. |
| `end` | `@@char` | pointer на конец допустимого символа в buf. Если не NULL, устанавливается первый недопустимый символ в buf. |
| `base` | `int` | Числовая база в диапазоне от 2 до 36 включительно или 0.  Если основание равно нулю, buf будет рассматриваться как основание десять, если только его цифры не имеют префикса «0x», и в этом случае он будет рассматриваться как основание 16. |

**Тип результата LMX:** `apr_int64_t`.

```c
APR_DECLARE ( apr_int64_t ) apr_strtoi64 ( const char * buf , char * * end , int base )
```

проанализировать числовую string в числовое значение 64-bit

**Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

**Форма вызова [`apr_strtoi64`](../text.lm2#L426):**

```lm2
text\apr\strtoi64(input_buf input_end input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L338) · [apr_strings.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d47d5b4be968b85e"></a>
## `apr_strtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | string для разделения; это должно быть указано при первом вызове apr_strtok() для данной string и NULL при последующих вызовах. |
| `sep` | `const_char_ptr` | Набор разделителей |
| `last` | `@@char` | Состояние сохраняется с помощью apr_strtok() между вызовами. |

**Тип результата LMX:** `@char`.

```c
APR_DECLARE ( char * ) apr_strtok ( char * str , const char * sep , char * * last )
```

Разделите string на отдельные token с нулевым завершением. token в string разделяются одним или несколькими символами из argument sep.

**Результат:** Следующий token из string

примечание: состояние 'last' указывает на завершающий NUL char  последнего token, в противном случае оно указывает на символ, следующий за текущим token (все последовательные или пустые вхождения sep пропускаются при последующем вызове apr_strtok).  Поэтому можно избежать определения strlen(), следуя следующей логике; токлен = последний - ретвал; если (*последний) --toklen;

**Форма вызова [`apr_strtok`](../text.lm2#L1145):**

```lm2
text\apr\strtok(input_str input_sep input_last)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L230) · [apr_strings.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0b186a7aa0028107"></a>
## `apr_table_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица, в которую нужно добавить |
| `key` | `const_char_ptr` | Ключ к использованию |
| `val` | `const_char_ptr` | Значение, которое нужно добавить. |

```c
APR_DECLARE ( void ) apr_table_add ( apr_table_t * t , const char * key , const char * val )
```

Добавляйте данные в таблицу независимо от того, существует ли другой элемент с тем же ключом. При добавлении данных эта function создает копию ключа и значения.

**Нативный результат:** `void`.

**Форма вызова [`apr_table_add`](../seq.lm2#L510):**

```lm2
seq\apr\table_add(input_t input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L338) · [apr_tables.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L347)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1d86e2408ff87add"></a>
## `apr_table_addn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица, в которую нужно добавить |
| `key` | `const_char_ptr` | Ключ к использованию |
| `val` | `const_char_ptr` | Значение, которое нужно добавить. |

```c
APR_DECLARE ( void ) apr_table_addn ( apr_table_t * t , const char * key , const char * val )
```

Добавляйте данные в таблицу независимо от того, существует ли другой элемент с тем же ключом. При добавлении данных эта function не создает копию ключа или значения, поэтому следует позаботиться о том, чтобы значения не изменились после их добавления.

**Нативный результат:** `void`.

**Форма вызова [`apr_table_addn`](../seq.lm2#L520):**

```lm2
seq\apr\table_addn(input_t input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L350) · [apr_tables.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L360)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dc7a9d5abbebe46a"></a>
## `apr_table_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица, которую нужно очистить |

```c
APR_DECLARE ( void ) apr_table_clear ( apr_table_t * t )
```

Удалить все элементы из таблицы.

**Нативный результат:** `void`.

**Форма вызова [`apr_table_clear`](../seq.lm2#L719):**

```lm2
seq\apr\table_clear(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L255) · [apr_tables.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L259)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_baf2ce631863eb23"></a>
## `apr_table_clone`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделена новая таблица |
| `t` | `@const_apr_table_t` | Таблица для клонирования |

**Тип результата LMX:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_clone ( apr_pool_t * p , const apr_table_t * t )
```

Создайте новую таблицу, содержимое которой глубоко скопировано из данной таблицы. Операция глубокого копирования копирует все field и создает копии динамически выделенной memory, на которую указывают field.

**Результат:** Передана глубокая копия таблицы

**Форма вызова [`apr_table_clone`](../seq.lm2#L421):**

```lm2
seq\apr\table_clone(input_p input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L244) · [apr_tables.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L252)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c9b8fa503766bb28"></a>
## `apr_table_compress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица. |
| `flags` | `uint` | APR_OVERLAP_TABLES_MERGE для объединения, APR_OVERLAP_TABLES_SET для перезаписи или APR_OVERLAP_TABLES_ADD для добавления. |

```c
APR_DECLARE ( void ) apr_table_compress ( apr_table_t * t , unsigned flags )
```

Удалите избыточные записи в таблице, перезаписав или объединив дубликаты.

При объединении дубликатов два значения объединяются и разделяются string ", ".

**Нативный результат:** `void`.

**Форма вызова [`apr_table_compress`](../seq.lm2#L586):**

```lm2
seq\apr\table_compress(input_t input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L488) · [apr_tables.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L499)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ff482533b6a62fc5"></a>
## `apr_table_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделена новая таблица |
| `t` | `@const_apr_table_t` | Таблица для копирования |

**Тип результата LMX:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_copy ( apr_pool_t * p , const apr_table_t * t )
```

Создайте новую таблицу и скопируйте в нее другую таблицу.

**Результат:** Копия таблицы передана

предупреждение: ключи таблицы и соответствующие значения не копируются

**Форма вызова [`apr_table_copy`](../seq.lm2#L429):**

```lm2
seq\apr\table_copy(input_p input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L234) · [apr_tables.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L241)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bd5e5f28cadf9be7"></a>
## `apr_table_do`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `comp` | `@apr_table_do_callback_fn_t` | function для запуска |
| `rec` | `@` | Данные, которые необходимо передать в качестве первого argument function. |
| `t` | `@const_apr_table_t` | Таблица для перебора |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
APR_DECLARE_NONSTD ( int ) apr_table_do ( apr_table_do_callback_fn_t * comp , void * rec , const apr_table_t * t , ... ) __attribute__ ( ( sentinel ) )
```

Выполните итерацию по таблице, запустив предоставленную function один раз для каждого элемента таблицы. array varargs должен представлять собой список из нуля или более (char *) ключей, за которыми следует pointer NULL. Если задано ноль ключей, function `comp` будет вызываться для каждого элемента таблицы. В противном случае function вызывается только для тех элементов, которые соответствуют указанным ключам.

Если вызов function `comp` возвращает ноль, итерация продолжится с использованием следующего указанного ключа, если таковой имеется.

... array varargs из нуля или более (char *) ключей, за которыми следует NULL.

**Результат:** FALSE, если одна из итераций comp() вернула ноль; TRUE, если все итерации вернули ненулевое значение.

см.: apr_table_do_callback_fn_t @see apr_table_vdo

**Форма вызова `apr_table_do`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [apr_tables.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L388) · [apr_tables.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L407)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_23f6e39c03c5bfdf"></a>
## `apr_table_elts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@const_apr_table_t` | Стол |

**Тип результата LMX:** `@const_apr_array_header_t`.

```c
APR_DECLARE ( const apr_array_header_t * ) apr_table_elts ( const apr_table_t * t )
```

Получить элементы из таблицы.

**Результат:** array, содержащий содержимое таблицы

**Форма вызова [`apr_table_elts`](../seq.lm2#L754):**

```lm2
seq\apr\table_elts(input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L93) · [apr_tables.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L98)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a57c5c75fb227616"></a>
## `apr_table_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@const_apr_table_t` | Таблица для поиска ключа |
| `key` | `const_char_ptr` | Ключ для поиска (регистр не имеет значения) |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_table_get ( const apr_table_t * t , const char * key )
```

Получите значение, связанное с данным ключом, из таблицы. После этого вызова данные все еще находятся в таблице.

**Результат:** Значение, связанное с ключом, или NULL, если ключ не существует.

**Форма вызова [`apr_table_get`](../seq.lm2#L600):**

```lm2
seq\apr\table_get(input_t input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L261) · [apr_tables.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_156197f95e4362cc"></a>
## `apr_table_getm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделено объединенное значение, если это необходимо. |
| `t` | `@const_apr_table_t` | Таблица для поиска ключа |
| `key` | `const_char_ptr` | Ключ для поиска (регистр не имеет значения) |

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_table_getm ( apr_pool_t * p , const apr_table_t * t , const char * key )
```

Получите значения, связанные с данным ключом, из таблицы. Если существует более одного значения, верните список значений, разделенных запятыми. После этого вызова данные все еще находятся в таблице.

**Результат:** Значение, связанное с ключом, или NULL, если ключ не существует.

**Форма вызова [`apr_table_getm`](../seq.lm2#L446):**

```lm2
seq\apr\table_getm(input_p input_t input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L270) · [apr_tables.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L279)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87a7fbc53448997b"></a>
## `apr_table_make`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, из которого будет выделен пул |
| `nelts` | `int` | Количество элементов в исходной таблице. |

**Тип результата LMX:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_make ( apr_pool_t * p , int nelts )
```

Создайте новую таблицу.

**Результат:** Новый стол.

предупреждение: эта таблица может хранить только текстовые данные

**Форма вызова [`apr_table_make`](../seq.lm2#L260):**

```lm2
seq\apr\table_make(input_p input_nelts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L225) · [apr_tables.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_01847e0abbc1806d"></a>
## `apr_table_merge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица для поиска данных |
| `key` | `const_char_ptr` | Ключ для объединения данных (регистр не имеет значения) |
| `val` | `const_char_ptr` | Данные для добавления |

```c
APR_DECLARE ( void ) apr_table_merge ( apr_table_t * t , const char * key , const char * val )
```

Добавьте данные в таблицу, объединив значение с уже сохраненными данными. Слияние осуществляется путем объединения двух значений, разделенных string ", ". Если ключ не найден, то эта function действует как apr_table_add().

**Нативный результат:** `void`.

**Форма вызова [`apr_table_merge`](../seq.lm2#L530):**

```lm2
seq\apr\table_merge(input_t input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L314) · [apr_tables.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L323)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_97036fed819452a9"></a>
## `apr_table_mergen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица для поиска данных |
| `key` | `const_char_ptr` | Ключ для объединения данных (регистр не имеет значения) |
| `val` | `const_char_ptr` | Данные для добавления |

```c
APR_DECLARE ( void ) apr_table_mergen ( apr_table_t * t , const char * key , const char * val )
```

Добавьте данные в таблицу, объединив значение с уже сохраненными данными. Слияние осуществляется путем объединения двух значений, разделенных string ", ". Если ключ не найден, то эта function действует как apr_table_addn().

**Нативный результат:** `void`.

**Форма вызова [`apr_table_mergen`](../seq.lm2#L540):**

```lm2
seq\apr\table_mergen(input_t input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L326) · [apr_tables.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b6d9e668c8bd83cb"></a>
## `apr_table_overlap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@apr_table_t` | Таблица, в которую нужно добавить данные. |
| `b` | `@const_apr_table_t` | Table, по которой выполняется обход с добавлением её данных в table a. |
| `flags` | `uint` | Способ добавления table к table a: APR_OVERLAP_TABLES_SET использует apr_table_setn, APR_OVERLAP_TABLES_MERGE — apr_table_mergen, APR_OVERLAP_TABLES_ADD — apr_table_addn. |

```c
APR_DECLARE ( void ) apr_table_overlap ( apr_table_t * a , const apr_table_t * b , unsigned flags )
```

Концептуально apr_table_overlap делает это:

apr_array_header_t *barr = apr_table_elts(b);
apr_table_entry_t *belt = (apr_table_entry_t *)barr->elts;
int i;

for (i = 0; i < barr->nelts; ++i) {
if (flags & APR_OVERLAP_TABLES_MERGE) {
apr_table_mergen(a, belt[i].key, belt[i].val);
}
else if (flags & APR_OVERLAP_TABLES_ADD) {
apr_table_addn(a, belt[i].key, belt[i].val);
}
else {
apr_table_setn(a, belt[i].key, belt[i].val);
}
}

За исключением того, что он более эффективен (меньше места и процессорного времени), особенно когда b имеет много элементов.

Обратите внимание на предположения относительно ключей и значений в b — они должны находиться в предке пула a.  На практике b и a обычно принадлежат одному и тому же пулу.

**Нативный результат:** `void`.

**Форма вызова [`apr_table_overlap`](../seq.lm2#L573):**

```lm2
seq\apr\table_overlap(input_a input_b input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L456) · [apr_tables.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L485) · [apr_tables.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L445) · [apr_tables.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L446) · [apr_tables.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L447)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3d45fa020f8cf79a"></a>
## `apr_table_overlay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул, который будет использоваться для нового стола |
| `overlay` | `@const_apr_table_t` | Первая таблица, добавляемая в новую таблицу |
| `base` | `@const_apr_table_t` | Таблица, добавляемая в конец новой таблицы |

**Тип результата LMX:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_overlay ( apr_pool_t * p , const apr_table_t * overlay , const apr_table_t * base )
```

Объедините две таблицы в одну новую.

**Результат:** Новая таблица, содержащая все данные из двух переданных

**Форма вызова [`apr_table_overlay`](../seq.lm2#L462):**

```lm2
seq\apr\table_overlay(input_p input_overlay input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L363) · [apr_tables.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_456a6b06fd8aa13f"></a>
## `apr_table_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица, в которую нужно добавить данные. |
| `key` | `const_char_ptr` | Ключ для использования (регистр не имеет значения) |
| `val` | `const_char_ptr` | Ценность, которую нужно добавить |

```c
APR_DECLARE ( void ) apr_table_set ( apr_table_t * t , const char * key , const char * val )
```

Добавьте пару ключ/значение в таблицу. Если другой элемент с таким же ключом уже существует, старые данные будут перезаписаны. При добавлении данных эта function создает копию ключа и значения.

**Нативный результат:** `void`.

**Форма вызова [`apr_table_set`](../seq.lm2#L549):**

```lm2
seq\apr\table_set(input_t input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L282) · [apr_tables.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9ab1abdeab615ef7"></a>
## `apr_table_setn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица, в которую нужно добавить данные. |
| `key` | `const_char_ptr` | Ключ для использования (регистр не имеет значения) |
| `val` | `const_char_ptr` | Ценность, которую нужно добавить |

```c
APR_DECLARE ( void ) apr_table_setn ( apr_table_t * t , const char * key , const char * val )
```

Добавьте пару ключ/значение в таблицу. Если другой элемент с таким же ключом уже существует, старые данные будут перезаписаны.

**Нативный результат:** `void`.

предупреждение: при добавлении данных эта function не создает копию ключа или значения, поэтому следует позаботиться о том, чтобы значения не изменились после их добавления.

**Форма вызова [`apr_table_setn`](../seq.lm2#L558):**

```lm2
seq\apr\table_setn(input_t input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L294) · [apr_tables.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L304)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6464c2e6aeb95325"></a>
## `apr_table_unset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `t` | `@apr_table_t` | Таблица, из которой нужно удалить данные |
| `key` | `const_char_ptr` | Ключ удаляемых данных (регистр не имеет значения) |

```c
APR_DECLARE ( void ) apr_table_unset ( apr_table_t * t , const char * key )
```

Удалить данные из таблицы.

**Нативный результат:** `void`.

**Форма вызова [`apr_table_unset`](../seq.lm2#L495):**

```lm2
seq\apr\table_unset(input_t input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L307) · [apr_tables.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L312)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_743bf60dc1c16323"></a>
## `apr_table_vdo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `comp` | `@apr_table_do_callback_fn_t` | function для запуска |
| `rec` | `@` | Данные, которые необходимо передать в качестве первого argument function. |
| `t` | `@const_apr_table_t` | Таблица для перебора |
| `vp` | `va_list` | Список из нуля или более (char *) ключей, за которыми следует NULL. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_table_vdo ( apr_table_do_callback_fn_t * comp , void * rec , const apr_table_t * t , va_list vp )
```

Выполните итерацию по таблице, запустив предоставленную function один раз для каждого элемента таблицы. parameter `vp` varargs должен представлять собой список из нуля или более (char *) ключей, за которыми следует pointer NULL. Если задано ноль ключей, function `comp` будет вызываться для каждого элемента таблицы. В противном случае function вызывается только для тех элементов, которые соответствуют указанным ключам.

Если вызов function `comp` возвращает ноль, итерация продолжится с использованием следующего указанного ключа, если таковой имеется.

**Результат:** FALSE, если одна из итераций comp() вернула ноль; TRUE, если все итерации вернули ненулевое значение.

см.: apr_table_do_callback_fn_t @see apr_table_do

**Форма вызова [`apr_table_vdo`](../seq.lm2#L483):**

```lm2
seq\apr\table_vdo(input_comp input_rec input_t input_vp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_tables.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L414) · [apr_tables.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L433)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2fc657f8e04622e5"></a>
## `apr_temp_dir_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `temp_dir` | `const_char_ptr_ptr` | Временный каталог. |
| `p` | `@apr_pool_t` | Пул, который будет использоваться для любых необходимых выделений. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_temp_dir_get ( const char * * temp_dir , apr_pool_t * p )
```

Найдите существующий каталог, подходящий в качестве места временного хранения.

Эта function использует алгоритм для поиска каталога, который приложение может использовать для временного хранения.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_temp_dir_get`](../fs.lm2#L380):**

```lm2
fs\apr\temp_dir_get(input_temp_dir input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_file_io.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L987) · [apr_file_io.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L996)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Каталог (файловая система)](https://ru.wikipedia.org/wiki/%D0%9A%D0%B0%D1%82%D0%B0%D0%BB%D0%BE%D0%B3_%28%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e088ee009e819d70"></a>
## `apr_terminate`

### Аргументы

Без аргументов.

```c
APR_DECLARE_NONSTD ( void ) apr_terminate ( void )
```

Уничтожьте все внутренние structure данных APR, которые не были удалены автоматически. apr_terminate необходимо вызывать один раз для каждого вызова apr_initialize() или apr_app_initialize(). Программа APR должна вызвать эту function при завершении работы после прекращения использования служб APR. Разработчики APR предлагают использовать atexit(apr_terminate) для обеспечения этого вызова. При использовании APR из языка, отличного от C, который имеет проблемы с calling convention, вместо этого используйте apr_terminate2().

**Нативный результат:** `void`.

см.: apr_terminate2

**Форма вызова [`apr_terminate`](../os.lm2#L1446):**

```lm2
os\apr\terminate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_general.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L202) · [apr_general.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L213)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0e010497c34f7c33"></a>
## `apr_terminate2`

### Аргументы

Без аргументов.

```c
APR_DECLARE ( void ) apr_terminate2 ( void )
```

Уничтожьте все внутренние structure данных APR, которые не были удалены автоматически, аналогично apr_terminate(). Программа APR должна вызвать function apr_terminate() или apr_terminate2 после завершения использования сервисов APR. Разработчики APR предлагают использовать `atexit`(apr_terminate) , чтобы убедиться в этом. apr_terminate2 существует для того, чтобы разрешить приложениям на языке, отличном от C, удалять apr, а apr_terminate() рекомендуется для приложений на языке C.

**Нативный результат:** `void`.

**Форма вызова [`apr_terminate2`](../os.lm2#L1455):**

```lm2
os\apr\terminate2()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_general.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L215) · [apr_general.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L224)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4a4f0d687a25bb69"></a>
## `apr_thread_cond_broadcast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | переменная условия, на основе которой будет производиться широковещательная рассылка. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_broadcast ( apr_thread_cond_t * cond )
```

Сигнализирует о блокировке всех thread по данной условной переменной. Затем каждый thread, о котором поступил сигнал, должен проснуться и получить соответствующий mutex. Это будет происходить серийно. Если ни один thread не ожидает условной переменной, ничего не происходит.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_cond_broadcast`](../os.lm2#L9860):**

```lm2
os\thread\apr\thread_cond_broadcast(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_cond.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L110) · [apr_thread_cond.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L117)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_658f656c34840ce4"></a>
## `apr_thread_cond_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@@apr_thread_cond_t` | адрес memory, где будет храниться вновь созданная переменная условия. |
| `pool` | `@apr_pool_t` | пул, из которого следует выделить условие. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_create ( apr_thread_cond_t * * cond , apr_pool_t * pool )
```

Создайте и инициализируйте переменную условия, которую можно использовать для сигнализации и планирования thread в одном процессе.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_cond_create`](../os.lm2#L9376):**

```lm2
os\thread\apr\thread_cond_create(input_cond input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_cond.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L52) · [apr_thread_cond.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L59)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9ad0c362b679e0a7"></a>
## `apr_thread_cond_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | переменная условия для уничтожения. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_destroy ( apr_thread_cond_t * cond )
```

Уничтожьте переменную условия и освободите связанную с ней memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_cond_destroy`](../os.lm2#L9866):**

```lm2
os\thread\apr\thread_cond_destroy(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_cond.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L119) · [apr_thread_cond.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L123)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5a0176a86e5dc358"></a>
## `apr_thread_cond_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | переменная условия, на основе которой создается сигнал. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_signal ( apr_thread_cond_t * cond )
```

Сигнализирует об одном thread, если он существует, который блокируется по данной условной переменной. Затем этот thread должен проснуться и получить соответствующий mutex. Хотя это и не обязательно, но если требуется предсказуемое планирование, этот mutex должен быть заблокирован при вызове этой function. Если ни один thread не ожидает условной переменной, ничего не происходит.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_cond_signal`](../os.lm2#L9874):**

```lm2
os\thread\apr\thread_cond_signal(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_cond.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L100) · [apr_thread_cond.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L108)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8dee70d327cfd42e"></a>
## `apr_thread_cond_timedwait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | переменная условия, по которой выполняется блокировка. |
| `mutex` | `@apr_thread_mutex_t` | mutex, который должен быть заблокирован при входе в эту function, освобождается, пока thread спит, и снова захватывается перед возвратом из этой function. |
| `timeout` | `apr_interval_time_t` | Время ожидания в микросекундах. Это максимум, а не минимум. Если условие сигнализировано, мы проснемся раньше этого времени, иначе возвращается ошибка APR_TIMEUP. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_timedwait ( apr_thread_cond_t * cond , apr_thread_mutex_t * mutex , apr_interval_time_t timeout )
```

Переведите активный вызывающий thread в спящий режим до тех пор, пока не будет получен сигнал о пробуждении или не истечет timeout. Каждая переменная условия должна быть связана с mutex, и этот mutex должен быть заблокирован перед вызовом этой function, иначе поведение будет неопределенным. Когда вызывающий thread переводится в режим сна, данный mutex одновременно освобождается; и когда этот thread просыпается, одновременно снова захватывается lock.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_cond_timedwait`](../os.lm2#L9149):**

```lm2
os\thread\apr\thread_cond_timedwait(input_cond input_mutex input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_cond.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L80) · [apr_thread_cond.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L96)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bf894035f4d34ff3"></a>
## `apr_thread_cond_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | переменная условия, по которой выполняется блокировка. |
| `mutex` | `@apr_thread_mutex_t` | mutex, который должен быть заблокирован при входе в эту function, освобождается, пока thread спит, и снова захватывается перед возвратом из этой function. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_wait ( apr_thread_cond_t * cond , apr_thread_mutex_t * mutex )
```

Поместите активный вызывающий thread в спящий режим до тех пор, пока не будет получен сигнал о пробуждении. Каждая переменная условия должна быть связана с mutex, и этот mutex должен быть заблокирован перед вызовом этой function, иначе поведение будет неопределенным. Когда вызывающий thread переводится в режим сна, данный mutex одновременно освобождается; и когда этот thread просыпается, одновременно снова захватывается lock. Могут возникнуть ложные пробуждения. До и после каждого вызова ожидания условной переменной вызывающая сторона должна проверить, выполнено ли уже условие.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_cond_wait`](../os.lm2#L9129):**

```lm2
os\thread\apr\thread_cond_wait(input_cond input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_cond.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L62) · [apr_thread_cond.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L77)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6b17f758e8e883ed"></a>
## `apr_thread_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_thread` | `@@apr_thread_t` | Недавно созданный handle thread. |
| `attr` | `@apr_threadattr_t` | Threadattr, который будет использоваться для определения способа создания thread. |
| `func` | `apr_thread_start_t` | function запуска нового thread в |
| `data` | `@` | Любые данные, которые будут переданы в стартовую function |
| `cont` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_create ( apr_thread_t * * new_thread , apr_threadattr_t * attr , apr_thread_start_t func , void * data , apr_pool_t * cont )
```

Создать новый thread выполнения

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_create`](../os.lm2#L9438):**

```lm2
os\thread\apr\thread_create(input_new_thread input_attr input_func input_data input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L259) · [apr_thread_proc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L267)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5a67951d8b140ad3"></a>
## `apr_thread_data_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@@` | Пользовательские данные, связанные с thread. |
| `key` | `const_char_ptr` | Ключ для связи с данными |
| `thread` | `@apr_thread_t` | Открытая на данный момент ветка. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_data_get ( void * * data , const char * key , apr_thread_t * thread )
```

Возвращает пользовательские данные, связанные с текущим thread.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_data_get`](../os.lm2#L9244):**

```lm2
os\thread\apr\thread_data_get(input_data input_key input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L320) · [apr_thread_proc.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L326)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5c70efbbafb566f7"></a>
## `apr_thread_data_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Пользовательские данные, которые необходимо связать с thread. |
| `key` | `const_char_ptr` | Ключ, используемый для связи данных с thread |
| `cleanup` | `apr_thread_data_set_cleanup_callback` | Процедура очистки, используемая при уничтожении thread. |
| `thread` | `@apr_thread_t` | Открытая на данный момент ветка. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_data_set ( void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_thread_t * thread )
```

Установите пользовательские данные, связанные с текущим thread.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_data_set`](../os.lm2#L8710):**

```lm2
os\thread\apr\thread_data_set(input_data input_key input_cleanup input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L329) · [apr_thread_proc.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L336)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_203b7ce3ab50e361"></a>
## `apr_thread_detach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thd` | `@apr_thread_t` | Нить, которую нужно отсоединить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_detach ( apr_thread_t * thd )
```

отсоединить нить

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_detach`](../os.lm2#L9968):**

```lm2
os\thread\apr\thread_detach(input_thd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L314) · [apr_thread_proc.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L318)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_24d080d7da64b67d"></a>
## `apr_thread_exit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thd` | `@apr_thread_t` | Нить, которую нужно остановить |
| `retval` | `apr_status_t` | return value для передачи обратно в любой thread, который заботится |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_exit ( apr_thread_t * thd , apr_status_t retval )
```

остановить текущий thread

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_exit`](../os.lm2#L9191):**

```lm2
os\thread\apr\thread_exit(input_thd input_retval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L272) · [apr_thread_proc.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L277)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d7b205692d049219"></a>
## `apr_thread_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `retval` | `@apr_status_t` | return value из мертвого thread. |
| `thd` | `@apr_thread_t` | Тема, к которой можно присоединиться |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_join ( apr_status_t * retval , apr_thread_t * thd )
```

блокировать до тех пор, пока нужный thread не перестанет выполняться.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_join`](../os.lm2#L9112):**

```lm2
os\thread\apr\thread_join(input_retval input_thd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L280) · [apr_thread_proc.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L285)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dfc91ed87e6c0e90"></a>
## `apr_thread_mutex_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@@apr_thread_mutex_t` | адрес memory, где будет храниться вновь созданный mutex. |
| `flags` | `uint` | Ored-значение:  APR_THREAD_MUTEX_DEFAULT Оптимальное поведение lock для платформы. APR_THREAD_MUTEX_NESTED включает вложенные (рекурсивные) lock. APR_THREAD_MUTEX_UNNESTED отключает вложенные lock (нерекурсивные). |
| `pool` | `@apr_pool_t` | пул, из которого следует выделить mutex. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_create ( apr_thread_mutex_t * * mutex , unsigned int flags , apr_pool_t * pool )
```

Создайте и инициализируйте mutex, который можно использовать для синхронизации thread.

**Нативный результат:** `apr_status_t`.

предупреждение: будьте осторожны при использовании APR_THREAD_MUTEX_DEFAULT.  Хотя это наиболее оптимальный mutex с учетом характеристик производительности конкретной платформы, он будет вести себя либо как вложенная, либо как невложенная lock.

**Форма вызова [`apr_thread_mutex_create`](../os.lm2#L9393):**

```lm2
os\thread\apr\thread_mutex_create(input_mutex input_flags input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_mutex.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L52) · [apr_thread_mutex.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L67)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b1f44a2b523467e6"></a>
## `apr_thread_mutex_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | mutex для уничтожения. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_destroy ( apr_thread_mutex_t * mutex )
```

Уничтожьте mutex и освободите memory, связанную с lock.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_mutex_destroy`](../os.lm2#L9885):**

```lm2
os\thread\apr\thread_mutex_destroy(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_mutex.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L103) · [apr_thread_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L107)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_00d9f6a1d3377d42"></a>
## `apr_thread_mutex_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | mutex, на котором необходимо получить lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_lock ( apr_thread_mutex_t * mutex )
```

Получите lock для данного mutex. Если mutex уже заблокирован, текущий thread будет переведен в режим сна до тех пор, пока lock не станет доступной.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_mutex_lock`](../os.lm2#L9892):**

```lm2
os\thread\apr\thread_mutex_lock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_mutex.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L70) · [apr_thread_mutex.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L75)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c26720ecf799ffc5"></a>
## `apr_thread_mutex_timedlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | mutex, на котором необходимо попытаться получить lock. |
| `timeout` | `apr_interval_time_t` | относительный timeout (микросекунды). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_timedlock ( apr_thread_mutex_t * mutex , apr_interval_time_t timeout )
```

Попытка получить lock для данного mutex до истечения timeout. Если время сбора данных истекло, вызов возвращается с APR_TIMEUP.

**Нативный результат:** `apr_status_t`.

Примечание. Отрицательный или нулевой timeout означает немедленную попытку, возвращающую APR_TIMEUP без lock, если lock уже получена.

**Форма вызова [`apr_thread_mutex_timedlock`](../os.lm2#L9163):**

```lm2
os\thread\apr\thread_mutex_timedlock(input_mutex input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_mutex.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L86) · [apr_thread_mutex.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L94)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0afb38cf3b106506"></a>
## `apr_thread_mutex_trylock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | mutex, на котором необходимо попытаться получить lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_trylock ( apr_thread_mutex_t * mutex )
```

Попытка получить lock для данного mutex. Если mutex уже получен, вызов немедленно возвращается с APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_mutex_trylock`](../os.lm2#L9900):**

```lm2
os\thread\apr\thread_mutex_trylock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_mutex.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L77) · [apr_thread_mutex.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L84)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0116a22d236ed4c5"></a>
## `apr_thread_mutex_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | mutex, из которого снимается lock. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_unlock ( apr_thread_mutex_t * mutex )
```

Снимите lock данного mutex.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_mutex_unlock`](../os.lm2#L9906):**

```lm2
os\thread\apr\thread_mutex_unlock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L97) · [apr_thread_mutex.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L101)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_553093cfd65cd4d7"></a>
## `apr_thread_once`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `control` | `@apr_thread_once_t` | Управляющая переменная.  Одна и та же переменная должна передаваться каждый раз при попытке вызова function.  Именно так базовые function определяют, вызывалась ли function когда-либо раньше. |
| `func` | `apr_thread_once_func_callback` | function для вызова. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_once ( apr_thread_once_t * control , void ( * func ) ( void ) )
```

Запустите указанную function один раз, независимо от того, сколько thread ее вызывают.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_once`](../os.lm2#L9178):**

```lm2
os\thread\apr\thread_once(input_control input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L302) · [apr_thread_proc.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L311)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3c7cbb51d4bdf87a"></a>
## `apr_thread_once_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `control` | `@@apr_thread_once_t` | Управляющая переменная для инициализации |
| `p` | `@apr_pool_t` | Пул, из которого будут выделены данные. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_once_init ( apr_thread_once_t * * control , apr_pool_t * p )
```

Инициализируйте переменную управления для apr_thread_once. Если это не вызывается, apr_initialize не будет работать.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_once_init`](../os.lm2#L9406):**

```lm2
os\thread\apr\thread_once_init(input_control input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L293) · [apr_thread_proc.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L299)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_437ba53d5061ce11"></a>
## `apr_thread_rwlock_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@@apr_thread_rwlock_t` | адрес memory, где будет храниться вновь созданная lock чтения и записи. |
| `pool` | `@apr_pool_t` | пул, из которого следует выделить mutex. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_create ( apr_thread_rwlock_t * * rwlock , apr_pool_t * pool )
```

Создайте и инициализируйте lock чтения и записи, которую можно использовать для синхронизации thread.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_create`](../os.lm2#L9419):**

```lm2
os\thread\apr\thread_rwlock_create(input_rwlock input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L53) · [apr_thread_rwlock.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L60)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3169cadf575645d8"></a>
## `apr_thread_rwlock_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | рволк, который нужно уничтожить. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_destroy ( apr_thread_rwlock_t * rwlock )
```

Уничтожьте lock чтения и записи и освободите связанную memory.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_destroy`](../os.lm2#L9917):**

```lm2
os\thread\apr\thread_rwlock_destroy(input_rwlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L109) · [apr_thread_rwlock.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L113)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ee94d01ba0b043c7"></a>
## `apr_thread_rwlock_rdlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | lock чтения-записи, на которой можно получить совместное чтение. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_rdlock ( apr_thread_rwlock_t * rwlock )
```

Получите общую lock чтения для данной lock чтения-записи. Это позволит нескольким thread войти в одну и ту же критическую секцию, пока они получили lock чтения.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_rdlock`](../os.lm2#L9924):**

```lm2
os\thread\apr\thread_rwlock_rdlock(input_rwlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L62) · [apr_thread_rwlock.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L68)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2f8f2e4250b44774"></a>
## `apr_thread_rwlock_tryrdlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | rwlock, на котором можно попытаться выполнить совместное чтение. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_tryrdlock ( apr_thread_rwlock_t * rwlock )
```

Попытайтесь получить lock совместного чтения для данной lock чтения и записи. Это то же самое, что и apr_thread_rwlock_rdlock(), только function завершается сбоем, если есть другой thread, удерживающий lock записи, или если есть какие-либо thread записи, блокирующие lock. Если в этом случае function не сработает, будет возвращен APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_tryrdlock`](../os.lm2#L9933):**

```lm2
os\thread\apr\thread_rwlock_tryrdlock(input_rwlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L70) · [apr_thread_rwlock.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L80)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9215c67bb1aa4bc7"></a>
## `apr_thread_rwlock_trywrlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | rwlock, на который можно попытаться выполнить монопольную запись. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_trywrlock ( apr_thread_rwlock_t * rwlock )
```

Попытаться получить lock исключительной записи для данной lock чтения-записи. Это то же самое, что и apr_thread_rwlock_wrlock(), только function завершается с ошибкой, если есть какой-либо другой thread, удерживающий lock (для чтения или записи), и в этом случае function вернет APR_EBUSY. Примечание. Важно, чтобы макрос APR_STATUS_IS_EBUSY(s) использовался для определения того, было ли return value APR_EBUSY, из соображений переносимости.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_trywrlock`](../os.lm2#L9942):**

```lm2
os\thread\apr\thread_rwlock_trywrlock(input_rwlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L91) · [apr_thread_rwlock.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L100)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1f3200c267743e08"></a>
## `apr_thread_rwlock_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | lock чтения-записи должна быть снята (разблокирована). |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_unlock ( apr_thread_rwlock_t * rwlock )
```

Снимите lock чтения или записи, удерживаемую в данный момент вызывающим thread, связанным с данной lock чтения-записи.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_unlock`](../os.lm2#L9949):**

```lm2
os\thread\apr\thread_rwlock_unlock(input_rwlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L102) · [apr_thread_rwlock.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L107)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c92499534570acd4"></a>
## `apr_thread_rwlock_wrlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | lock чтения-записи, позволяющая получить эксклюзивную запись. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_wrlock ( apr_thread_rwlock_t * rwlock )
```

Получите lock исключительной записи для данной lock чтения и записи. Это позволит только одному thread войти в критические секции. Если в данный момент есть какие-либо thread, удерживающие lock чтения, этот thread приостанавливается до тех пор, пока он не получит монопольный доступ к lock.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_thread_rwlock_wrlock`](../os.lm2#L9957):**

```lm2
os\thread\apr\thread_rwlock_wrlock(input_rwlock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_rwlock.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L82) · [apr_thread_rwlock.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L89)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_762411f74a110ec3"></a>
## `apr_thread_yield`

### Аргументы

Без аргументов.

```c
APR_DECLARE ( void ) apr_thread_yield ( void )
```

заставить текущий thread передать процессор

**Нативный результат:** `void`.

**Форма вызова [`apr_thread_yield`](../os.lm2#L9687):**

```lm2
os\thread\apr\thread_yield()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_thread_proc.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L288) · [apr_thread_proc.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L291)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0360965bfc86e0de"></a>
## `apr_threadattr_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_attr` | `@@apr_threadattr_t` | Недавно созданный threadattr. |
| `cont` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_create ( apr_threadattr_t * * new_attr , apr_pool_t * cont )
```

Создайте и инициализируйте новую переменную threadattr.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadattr_create`](../os.lm2#L9451):**

```lm2
os\thread\apr\threadattr_create(input_new_attr input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L214) · [apr_thread_proc.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L219)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4f581a6bcc874e5f"></a>
## `apr_threadattr_detach_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_threadattr_t` | Threadattr для ссылки |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_detach_get ( apr_threadattr_t * attr )
```

Получите состояние отсоединения для этого threadattr.

**Результат:** APR_DETACH, если thread должны быть отсоединены, или APR_NOTDETACH, если thread должны быть объединены.

**Форма вызова [`apr_threadattr_detach_get`](../os.lm2#L9980):**

```lm2
os\thread\apr\threadattr_detach_get(input_attr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L230) · [apr_thread_proc.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L236)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_920e659408179403"></a>
## `apr_threadattr_detach_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_threadattr_t` | Threadattr, на который будет воздействовать |
| `on` | `apr_int32_t` | Ненулевое значение, если необходимо создавать отдельные thread. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_detach_set ( apr_threadattr_t * attr , apr_int32_t on )
```

Установите, если вновь созданные thread должны создаваться в отключенном состоянии.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadattr_detach_set`](../os.lm2#L9204):**

```lm2
os\thread\apr\threadattr_detach_set(input_attr input_on)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L222) · [apr_thread_proc.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L227)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7abd52b8140a5e6c"></a>
## `apr_threadattr_guardsize_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_threadattr_t` | Threadattr, на который будет воздействовать |
| `guardsize` | `apr_size_t` | Размер области защиты stack в byte |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_guardsize_set ( apr_threadattr_t * attr , apr_size_t guardsize )
```

Установите размер области защиты stack для вновь создаваемых thread.

**Нативный результат:** `apr_status_t`.

примечание: реализации библиотеки thread обычно используют "guard area" после stack каждого thread, который не доступен для чтения или записи, так что переполнение stack вызывает ошибку сегмента; это потребляет, например. 4 КБ memory и увеличивает затраты на управление memory.  Установка размера защитной области на ноль, следовательно, снижает надежность поведения при переполнении stack в пользу производительности.

**Форма вызова [`apr_threadattr_guardsize_set`](../os.lm2#L9217):**

```lm2
os\thread\apr\threadattr_guardsize_set(input_attr input_guardsize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L246) · [apr_thread_proc.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L256)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6a03d3c14887632a"></a>
## `apr_threadattr_stacksize_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `attr` | `@apr_threadattr_t` | Threadattr, на который будет воздействовать |
| `stacksize` | `apr_size_t` | Размер stack в byte |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_stacksize_set ( apr_threadattr_t * attr , apr_size_t stacksize )
```

Установите размер stack вновь создаваемых thread.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadattr_stacksize_set`](../os.lm2#L9229):**

```lm2
os\thread\apr\threadattr_stacksize_set(input_attr input_stacksize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L238) · [apr_thread_proc.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L243)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_59f79af9b9425f6b"></a>
## `apr_threadkey_data_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@@` | Пользовательские данные, связанные с ключом потока. |
| `key` | `const_char_ptr` | Ключ, связанный с данными |
| `threadkey` | `@apr_threadkey_t` | Открытый в данный момент ключ потока. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_data_get ( void * * data , const char * key , apr_threadkey_t * threadkey )
```

Верните пул, связанный с текущим ключом потока.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadkey_data_get`](../os.lm2#L9259):**

```lm2
os\thread\apr\threadkey_data_get(input_data input_key input_threadkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L372) · [apr_thread_proc.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L378)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f85de2d81b2fafaf"></a>
## `apr_threadkey_data_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@` | Данные для установки. |
| `key` | `const_char_ptr` | Ключ для связи с данными. |
| `cleanup` | `apr_threadkey_data_set_cleanup_callback` | Процедура очистки, используемая при уничтожении файла. |
| `threadkey` | `@apr_threadkey_t` | Открытый в данный момент ключ потока. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_data_set ( void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_threadkey_t * threadkey )
```

Верните пул, связанный с текущим ключом потока.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadkey_data_set`](../os.lm2#L8727):**

```lm2
os\thread\apr\threadkey_data_set(input_data input_key input_cleanup input_threadkey)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L381) · [apr_thread_proc.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7b179646dba6cb5d"></a>
## `apr_threadkey_private_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@@apr_threadkey_t` | Частный handle thread. |
| `dest` | `apr_threadkey_private_create_dest_callback` | Деструктор, используемый при освобождении частной memory. |
| `cont` | `@apr_pool_t` | Бассейн для использования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_create ( apr_threadkey_t * * key , void ( * dest ) ( void * ) , apr_pool_t * cont )
```

Создайте и инициализируйте частное address space нового thread.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadkey_private_create`](../os.lm2#L9466):**

```lm2
os\thread\apr\threadkey_private_create(input_key input_dest input_cont)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L340) · [apr_thread_proc.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7d1f8af118e375d1"></a>
## `apr_threadkey_private_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@apr_threadkey_t` | handle частной memory желаемого thread. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_delete ( apr_threadkey_t * key )
```

Освободите личную memory thread

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadkey_private_delete`](../os.lm2#L9991):**

```lm2
os\thread\apr\threadkey_private_delete(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L366) · [apr_thread_proc.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L370)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_970c41216e7f1c24"></a>
## `apr_threadkey_private_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `new_mem` | `@@` | Данные хранятся в частной memory |
| `key` | `@apr_threadkey_t` | handle частной memory желаемого thread. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_get ( void * * new_mem , apr_threadkey_t * key )
```

Получить pointer на частную memory thread

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadkey_private_get`](../os.lm2#L9272):**

```lm2
os\thread\apr\threadkey_private_get(input_new_mem input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L350) · [apr_thread_proc.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L355)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1c58d2c71405ed84"></a>
## `apr_threadkey_private_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `priv` | `@` | Данные, которые будут храниться в частной memory |
| `key` | `@apr_threadkey_t` | handle частной memory желаемого thread. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_set ( void * priv , apr_threadkey_t * key )
```

Установите данные, которые будут храниться в частной memory thread

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_threadkey_private_set`](../os.lm2#L8740):**

```lm2
os\thread\apr\threadkey_private_set(input_priv input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_thread_proc.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L358) · [apr_thread_proc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4e36f93219853dcb"></a>
## `apr_time_ansi_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@apr_time_t` | полученный apr_time_t |
| `input` | `time_t` | time_t для конвертации |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_ansi_put ( apr_time_t * result , time_t input )
```

Преобразование ansi time_t в apr_time_t.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_time_ansi_put`](../os.lm2#L13877):**

```lm2
os\time\apr\time_ansi_put(input_result input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L125) · [apr_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L130)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ed2162fe7a0e0f9e"></a>
## `apr_time_clock_hires`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@apr_pool_t` | Пул для сопоставления более точного разрешения часов |

```c
APR_DECLARE ( void ) apr_time_clock_hires ( apr_pool_t * p )
```

Улучшите разрешение часов на время существования данного пула. Обычно это желательно только для бенчмаркинга и других очень чувствительных ко времени приложений и не оказывает никакого влияния на большинство платформ.

**Нативный результат:** `void`.

**Форма вызова [`apr_time_clock_hires`](../os.lm2#L13940):**

```lm2
os\time\apr\time_clock_hires(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L223) · [apr_time.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L229)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fc31fd26b23c19cf"></a>
## `apr_time_exp_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@apr_time_t` | результирующее сжатое время |
| `input` | `@apr_time_exp_t` | время ввода в разобранном виде |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_get ( apr_time_t * result , apr_time_exp_t * input )
```

Преобразование значения времени из удобочитаемого format в числовое значение apr_time_t (микросекунды, прошедшие с эпохи).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_time_exp_get`](../os.lm2#L13857):**

```lm2
os\time\apr\time_exp_get(input_result input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L160) · [apr_time.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_adc89d8f25415d8c"></a>
## `apr_time_exp_gmt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@apr_time_exp_t` | взорванное время |
| `input` | `apr_time_t` | время взорваться |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_gmt ( apr_time_exp_t * result , apr_time_t input )
```

Преобразуйте время в его удобочитаемые компоненты (GMT).

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_time_exp_gmt`](../os.lm2#L13822):**

```lm2
os\time\apr\time_exp_gmt(input_result input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L144) · [apr_time.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0f84c73a934ea3e9"></a>
## `apr_time_exp_gmt_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@apr_time_t` | результирующее сжатое время |
| `input` | `@apr_time_exp_t` | время ввода в разобранном виде |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_gmt_get ( apr_time_t * result , apr_time_exp_t * input )
```

Преобразуйте значение времени из удобочитаемого format в числовое значение apr_time_t, которое всегда представляет GMT.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_time_exp_gmt_get`](../os.lm2#L13864):**

```lm2
os\time\apr\time_exp_gmt_get(input_result input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L169) · [apr_time.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f0d846bd4809ec2f"></a>
## `apr_time_exp_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@apr_time_exp_t` | взорванное время |
| `input` | `apr_time_t` | время взорваться |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_lt ( apr_time_exp_t * result , apr_time_t input )
```

Преобразуйте время в его удобочитаемые компоненты в местном часовом поясе.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_time_exp_lt`](../os.lm2#L13829):**

```lm2
os\time\apr\time_exp_lt(input_result input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L152) · [apr_time.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L157)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_84a38d165422abb1"></a>
## `apr_time_exp_tz`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `result` | `@apr_time_exp_t` | взорванное время |
| `input` | `apr_time_t` | время взорваться |
| `offs` | `apr_int32_t` | количество секунд, которое нужно применить |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_tz ( apr_time_exp_t * result , apr_time_t input , apr_int32_t offs )
```

Преобразуйте время в его удобочитаемые компоненты, используя offset от GMT.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_time_exp_tz`](../os.lm2#L13844):**

```lm2
os\time\apr\time_exp_tz(input_result input_input input_offs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L133) · [apr_time.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L140)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec5bf39100b0e76b"></a>
## `apr_time_now`

### Аргументы

Без аргументов.

**Тип результата LMX:** `apr_time_t`.

```c
APR_DECLARE ( apr_time_t ) apr_time_now ( void )
```

**Результат:** текущее время

**Форма вызова [`apr_time_now`](../os.lm2#L13929):**

```lm2
os\time\apr\time_now()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_time.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L84) · [apr_time.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L87)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3ee8a3f6ef50feaa"></a>
## `apr_tokenize_to_argv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg_str` | `const_char_ptr` | argument в пользу конвертации |
| `argv_out` | `@@@char` | Место вывода.  Это pointer на array string. |
| `token_context` | `@apr_pool_t` | Бассейн для использования. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_tokenize_to_argv ( const char * arg_str , char * * * argv_out , apr_pool_t * token_context )
```

Преобразуйте argument программы из одной string в array string, заканчивающийся pointer NULL.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_tokenize_to_argv`](../text.lm2#L441):**

```lm2
text\apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L219) · [apr_strings.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_54bf12fa39f833ac"></a>
## `apr_uid_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `left` | `apr_uid_t` | Один UID для тестирования |
| `right` | `apr_uid_t` | Еще один интерфейс для тестирования |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_compare ( apr_uid_t left , apr_uid_t right )
```

Сравните два идентификатора пользователя на предмет равенства. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Результат:** APR_SUCCESS, если structure apr_uid_t идентифицируют одного и того же пользователя, APR_EMISMATCH, если нет, APR_BADARG, если apr_uid_t недействителен.

**Форма вызова [`apr_uid_compare`](../os.lm2#L406):**

```lm2
os\apr\uid_compare(input_left input_right)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L102) · [apr_user.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L111)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9c32122c6786e730"></a>
## `apr_uid_current`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userid` | `@apr_uid_t` | Возвращает идентификатор пользователя |
| `groupid` | `@apr_gid_t` | Возвращает идентификатор группы пользователя |
| `p` | `@apr_pool_t` | Пул, из которого выделяется рабочее пространство |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_current ( apr_uid_t * userid , apr_gid_t * groupid , apr_pool_t * p )
```

Получить идентификатор пользователя (и идентификатор группы) вызывающего процесса. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_uid_current`](../os.lm2#L1034):**

```lm2
os\apr\uid_current(input_userid input_groupid input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L59) · [apr_user.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L66)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_16bfe2587ea0333e"></a>
## `apr_uid_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `userid` | `@apr_uid_t` | Возвращает идентификатор пользователя |
| `groupid` | `@apr_gid_t` | Возвращает идентификатор группы пользователя |
| `username` | `const_char_ptr` | Имя пользователя для поиска |
| `p` | `@apr_pool_t` | Пул, из которого выделяется рабочее пространство |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_get ( apr_uid_t * userid , apr_gid_t * groupid , const char * username , apr_pool_t * p )
```

Получить идентификатор пользователя (и идентификатор группы) для указанного имени пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_uid_get`](../os.lm2#L1019):**

```lm2
os\apr\uid_get(input_userid input_groupid input_username input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L80) · [apr_user.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L88)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_66f78dd68d01cb06"></a>
## `apr_uid_homepath_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dirname` | `@@char` | pointer на новую string, содержащую имя каталога (на выходе) |
| `username` | `const_char_ptr` | Именованный пользователь |
| `p` | `@apr_pool_t` | Пул, из которого можно выделить string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_homepath_get ( char * * dirname , const char * username , apr_pool_t * p )
```

Получить домашний каталог указанного пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_uid_homepath_get`](../os.lm2#L1378):**

```lm2
os\apr\uid_homepath_get(input_dirname input_username input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L91) · [apr_user.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L98)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Путь к файлу](https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%BA_%D1%84%D0%B0%D0%B9%D0%BB%D1%83) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3dca7d36c50bc847"></a>
## `apr_uid_name_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `username` | `@@char` | pointer на новую string, содержащую имя пользователя (на выходе) |
| `userid` | `apr_uid_t` | Идентификатор пользователя |
| `p` | `@apr_pool_t` | Пул, из которого можно выделить string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_name_get ( char * * username , apr_uid_t userid , apr_pool_t * p )
```

Получить имя пользователя для указанного идентификатора пользователя. Эта function доступна только в том случае, если определен APR_HAS_USER.

**Нативный результат:** `apr_status_t`.

**Форма вызова [`apr_uid_name_get`](../os.lm2#L1363):**

```lm2
os\apr\uid_name_get(input_username input_userid input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_user.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L70) · [apr_user.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a15ab67580cd2856"></a>
## `apr_unescape_entity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `unescaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `str` | `const_char_ptr` | Исходная string |
| `slen` | `apr_ssize_t` | Длина исходной string или APR_ESCAPE_STRING. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_unescape_entity ( char * unescaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

**Форма вызова [`apr_unescape_entity`](../text.lm2#L1127):**

```lm2
text\apr\unescape_entity(input_unescaped input_str input_slen input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L270) · [apr_escape.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_322dab08ab10f540"></a>
## `apr_unescape_hex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@` | buffer назначения может быть NULL. |
| `str` | `const_char_ptr` | Исходный buffer |
| `slen` | `apr_ssize_t` | Длина исходного buffer |
| `colon` | `int` | Если не ноль, игнорируйте символы двоеточия между шестнадцатеричными цифрами. |
| `len` | `@apr_size_t` | Если присутствует, возвращает длину string |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_unescape_hex ( void * dest , const char * str , apr_ssize_t slen , int colon , apr_size_t * len )
```

Преобразование шестнадцатеричной string в двоичные данные.

**Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL, или APR_BADCH, если присутствует нешестнадцатеричный символ.

**Форма вызова [`apr_unescape_hex`](../text.lm2#L461):**

```lm2
text\apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L370) · [apr_escape.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9a334432cc364e84"></a>
## `apr_unescape_url`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `escaped` | `@char` | Дополнительный buffer для записи закодированной string, может быть NULL. |
| `url` | `const_char_ptr` | string, которую нельзя экранировать |
| `slen` | `apr_ssize_t` | Длина исходного URL-адреса или APR_ESCAPE_STRING. |
| `forbid` | `const_char_ptr` | Необязательный список запрещенных символов, помимо 0x00. |
| `reserved` | `const_char_ptr` | Необязательный список зарезервированных символов, которые не будут экранированы. |
| `plus` | `int` | Если не ноль, '+' преобразуется в ' ' в соответствии с кодировкой application/x-www-form-urlencoded. |
| `len` | `@apr_size_t` | Если установлено, будет возвращена длина экранированной string. |

**Тип результата LMX:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_unescape_url ( char * escaped , const char * url , apr_ssize_t slen , const char * forbid , const char * reserved , int plus , apr_size_t * len )
```

Удаляет экранирование URL, оставляя зарезервированные символы нетронутыми.

**Результат:** APR_SUCCESS в случае успеха, APR_NOTFOUND, если символы не декодированы или string имеет вид NULL, APR_EINVAL , если найдена неверная escape-последовательность, APR_BADCH, если найден символ в запрещенном списке.

**Форма вызова [`apr_unescape_url`](../text.lm2#L1005):**

```lm2
text\apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_escape.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L103) · [apr_escape.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bfc5ebc665dab20"></a>
## `apr_version`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pvsn` | `@apr_version_t` | pointer на structure версии для возврата информации о версии. |

```c
APR_DECLARE ( void ) apr_version ( apr_version_t * pvsn )
```

Возвращает информацию о версии APR в числовой форме.

**Нативный результат:** `void`.

**Форма вызова [`apr_version`](../os.lm2#L1539):**

```lm2
os\apr\version(input_pvsn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_version.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L146) · [apr_version.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L152)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_593dc0c95709b738"></a>
## `apr_version_string`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_version_string ( void )
```

Верните информацию о версии APR в виде string.

**Нативный результат:** `const char *`.

**Форма вызова [`apr_version_string`](../os.lm2#L1435):**

```lm2
os\apr\version_string()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [apr_version.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L154) · [apr_version.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L155)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c4088f2b6183da14"></a>
## `apr_vformatter`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flush_func` | `apr_vformatter_flush_func_callback` | function, вызываемая при заполнении buffer |
| `c` | `@apr_vformatter_buff_t` | buffer для записи |
| `fmt` | `const_char_ptr` | string format |
| `ap` | `va_list` | argument, используемые для заполнения string format. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_vformatter ( int ( * flush_func ) ( apr_vformatter_buff_t * b ) , apr_vformatter_buff_t * c , const char * fmt , va_list ap )
```

apr_vformatter() — это стандартная процедура форматирования в стиле printf с некоторыми расширениями.

Расширения:

- %%pA принимает структуру in_addr * и печатает ее как a.b.c.d
- %%pI принимает apr_sockaddr_t * и печатает его как abcd:port или \[ipv6-address\]:port
- %%pT принимает apr_os_thread_t * и печатает его в десятичном format ('0' печатается, если !APR_HAS_THREADS)
- %%pt принимает apr_os_thread_t * и печатает его в шестнадцатеричном format ('0' печатается, если !APR_HAS_THREADS)
- %%pm принимает apr_status_t * и печатает соответствующую string ошибки (из apr_strerror), соответствующую этому error code.
- %%pp принимает void * и выводит его в шестнадцатеричном виде
- %%pB принимает apr_uint32_t * в качестве byte и выводит apr_strfsize
- %%pF то же, что и выше, но принимает apr_off_t *
- %%pS то же, что и выше, но принимает apr_size_t *

%%pA, %%pI, %%pT, %%pp доступны начиная с APR 1.0.0  и далее (и в 0.9.x).
%%pt доступен только с APR 1.2.0 onwards.
%%pm, %%pB, %%pF и %%pS доступны только начиная с APR 1.3.0 .

Хаки %%p предназначены для того, чтобы заставить код предупреждения printf gcc пропустить argument pointer без жалоб.  Это означает, что %%p в стиле ANSI (вывод void * в шестнадцатеричном format) вообще не будет работать должным образом, но это кажется справедливым компромиссом для повышения надежности работы printf-предупреждений.

Кроме того, apr_vformatter позволяет использовать произвольные method вывода с использованием apr_vformatter_buff и flush_func.

apr_vformatter_buff имеет два элемента curpos и endpos.
curpos — это место, куда apr_vformatter будет записывать следующий byte вывода.
Он продолжает записывать выходные данные в curpos и обновлять curpos до тех пор, пока не будет достигнут конец вывода или пока curpos == endpos (т. е. buffer не заполнится).

Если достигнут конец вывода, apr_vformatter возвращает количество записанных byte.

Когда buffer заполнен, вызывается flush_func.  flush_func
может вернуть -1, чтобы указать, что дальнейший вывод предприниматься не должен, а apr_vformatter немедленно вернет -1.  В противном случае flush_func должен очистить buffer любым подходящим способом, заново apr_pool_t инициализировать curpos и endpos и вернуть 0.

Обратите внимание, что flush_func вызывается только в результате попытки записи другого byte в curpos, когда curpos >= endpos.  Так, например, возможно, что выходные данные точно соответствуют доступному буферному пространству, что curpos == endpos будет истинным при возврате apr_vformatter.

apr_vformatter не вызывает какой-либо другой код, он полностью автономен.  Это позволяет вызывающим сторонам делать вещи, которые в противном случае являются "unsafe".  Например, apr_psprintf использует пространство "scratch" в нераспределенном конце блока и фактически не завершает выделение до тех пор, пока не вернется apr_vformatter.  apr_psprintf был бы полностью сломан, если бы apr_vformatter вызывал что-либо, использующее этот же пул.  Аналогично, http_bprintf() использует пространство "scratch" в конце своего output buffer и фактически не замечает, что это пространство используется, пока ему не придется очистить buffer или пока apr_vformatter не вернется.

**Нативный результат:** `int`.

**Форма вызова [`apr_vformatter`](../text.lm2#L283):**

```lm2
text\apr\vformatter(input_flush_func input_c input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_lib.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L102) · [apr_lib.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_85f9c69ce458b4d0"></a>
## `apr_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | buffer для записи |
| `len` | `apr_size_t` | Размер buffer |
| `format` | `const_char_ptr` | string format |
| `ap` | `va_list` | argument, используемые для заполнения string format. |

**Тип результата LMX:** `int`.

```c
APR_DECLARE ( int ) apr_vsnprintf ( char * buf , apr_size_t len , const char * format , va_list ap )
```

Процедура vsnprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения.

**Нативный результат:** `int`.

**Форма вызова [`apr_vsnprintf`](../text.lm2#L948):**

```lm2
text\apr\vsnprintf(input_buf input_len input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_strings.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L283) · [apr_strings.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7394fa4c6174db2f"></a>
## `apr_wait_for_io_or_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `@apr_file_t` | Файл для ожидания. |
| `s` | `@apr_socket_t` | socket для ожидания, если `f` равен `NULL.` |
| `for_read` | `int` | Если ненулевое значение, дождитесь, пока данные станут доступны для чтения, в противном случае дождитесь, пока данные можно будет записать. |

**Тип результата LMX:** `apr_status_t`.

```c
apr_status_t apr_wait_for_io_or_timeout ( apr_file_t * f , apr_socket_t * s , int for_read )
```

Подождите, пока произойдет IO или истечет timeout.

Единственный случай, когда мы не используем wait_for_io_or_timeout, — это BeOS до BONE, поэтому этой проверки должно быть достаточно и проще.

**Результат:** APR_TIMEUP, если у нас закончится время.

**Форма вызова [`apr_wait_for_io_or_timeout`](../net.lm2#L9644):**

```lm2
net\event\apr\wait_for_io_or_timeout(input_f input_s input_for_read)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [waitio.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/support/unix/waitio.c#L23) · [apr_support.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_support.h#L39) · [apr_support.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_support.h#L48)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2d197b9d1cdc1d36"></a>
## `memchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_void_ptr` | Область памяти для поиска заданного байта. † |
| `c` | `int` | Искомое значение байта после преобразования в unsigned char. † |
| `n` | `size_t` | Число байтов области памяти для поиска. † |

**Тип результата LMX:** `@`.

```c
void * memchr ( const void * s , int c , size_t n )
```

Вспомогательный макрос для APR_STRINGIFY

**Нативный результат:** `void *`.

**Форма вызова [`memchr`](../os.lm2#L511):**

```lm2
os\apr\memchr(input_s input_c input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_general.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L158) · [apr_general.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bb9748c98bd1db26"></a>
## `strcasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |
| `b` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |

**Тип результата LMX:** `int`.

```c
int strcasecmp ( const char * a , const char * b )
```

Пара прототипов function на случай, если на какой-то платформе их нет.

Следующие две процедуры были пожертвованы Андреасом Фогелем для SVR4.

**Нативный результат:** `int`.

**Форма вызова [`strcasecmp`](../os.lm2#L439):**

```lm2
os\apr\strcasecmp(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_cpystrn.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/strings/apr_cpystrn.c#L246) · [apr_general.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L121) · [apr_general.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L127)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2fdef6af28758033"></a>
## `strncasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |
| `b` | `const_char_ptr` | Одна из двух строк, сравниваемых без учёта регистра букв. † |
| `n` | `size_t` | Максимальное число сравниваемых байтов строк. † |

**Тип результата LMX:** `int`.

```c
int strncasecmp ( const char * a , const char * b , size_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`strncasecmp`](../os.lm2#L483):**

```lm2
os\apr\strncasecmp(input_a input_b input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [apr_general.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)
