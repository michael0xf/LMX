# bundles_extra:cute_aseprite — справка по методам

Закреплённая версия исходников: `1.04`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_eb71cc28916198ee"></a>
## `cute_aseprite_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `aseprite` | `@ase_t` | Загруженный документ Aseprite, владеющий кадрами, слоями, ячейками изображения и метаданными анимации. † |

```c
void cute_aseprite_free ( ase_t * aseprite )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_aseprite_free`](../image.lm2#L76743):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_aseprite.h:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-1294)

Источник: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2567857a78fadec"></a>
## `cute_aseprite_load_from_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика Aseprite. † |

**Тип результата LMX:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_file ( const char * path , void * mem_ctx )
```

**Нативный результат:** `ase_t *`.

**Форма вызова [`cute_aseprite_load_from_file`](../image.lm2#L76720):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_aseprite.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-866)

Источник: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99b452c5565428c3"></a>
## `cute_aseprite_load_from_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memory` | `const_void_ptr` | Закодированные байты файла Aseprite для разбора из памяти. † |
| `size` | `int` | Число входных закодированных байтов Aseprite. † |
| `mem_ctx` | `@` | Контекст приложения, передаваемый обработчикам выделения памяти загрузчика Aseprite. † |

**Тип результата LMX:** `@ase_t`.

```c
ase_t * cute_aseprite_load_from_memory ( const void * memory , int size , void * mem_ctx )
```

**Нативный результат:** `ase_t *`.

**Форма вызова [`cute_aseprite_load_from_memory`](../image.lm2#L76734):**

```lm2
image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_aseprite.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-938)

Источник: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)
