# Многомерные научные данные

Многомерные научные данные — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L71031) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L80203) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Открытие, создание и завершение](document-netcdf--files.ru.md) | 58 |
| [Типы и составные значения](document-netcdf--types.ru.md) | 58 |
| [Описание переменных](document-netcdf--variables.ru.md) | 71 |
| [Атрибуты](document-netcdf--attributes.ru.md) | 86 |
| [Чтение переменных — 1](document-netcdf--read-01.ru.md) | 300 |
| [Чтение переменных — 2](document-netcdf--read-02.ru.md) | 151 |
| [Запись переменных — 1](document-netcdf--write-01.ru.md) | 300 |
| [Запись переменных — 2](document-netcdf--write-02.ru.md) | 228 |
| [Параллельные операции и запросы](document-netcdf--parallel.ru.md) | 53 |

## Содержание

- [Группы и имена](#purpose-groups)
- [Измерения и размеры](#purpose-dimensions)
- [Хранилище, фильтры и cache](#purpose-storage)
- [Вспомогательные списки, строки и данные](#purpose-support)

<a id="purpose-groups"></a>
## Группы и имена

Группа связывает имена с переменными, измерениями и вложенными группами. Идентификаторы используют в последующих запросах; полное имя и имя относительно родителя различаются.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `parent_ncid`, `grp_ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `path`, `full_name`, `grp_name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `dirs`, `pathlen`, `sep`, `lenp`, `numgrps`, `ncids`, `new_ncid`, `grpid` | Места для идентификаторов групп и их числа или длины полного имени; path/dirs-помощники разбирают компоненты пути с заданным разделителем. |

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72281)

  Не допускается для классической модели.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72281):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_grp(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-175)

  Источник: [dnotnc4.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-164) · [netcdf_dispatch.h.in:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-196) · [Адаптер LMX: document.lm2:72270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_44b1de52e0b98cd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72290)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72290):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grp_full_ncid(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-654)

  Источник: [dnotnc4.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-643) · [netcdf_dispatch.h.in:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-226) · [Адаптер LMX: document.lm2:72270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72270)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_05d74f994fee11ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78140)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78140):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grp_parent(input_arg1 input_arg2)
  ```

  **Реализация C:** [dnotnc4.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-638)

  Источник: [dnotnc4.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-628) · [netcdf_dispatch.h.in:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-225) · [Адаптер LMX: document.lm2:78131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_aedc5d43267e906f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78099)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78099):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grpname(input_arg1 input_arg2)
  ```

  **Реализация C:** [dnotnc4.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-607)

  Источник: [dnotnc4.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-597) · [netcdf_dispatch.h.in:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-223) · [Адаптер LMX: document.lm2:78090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78090)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1f280f2b70f77a9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78508)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78508):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grpname_full(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-623)

  Источник: [dnotnc4.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-612) · [netcdf_dispatch.h.in:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-224) · [Адаптер LMX: document.lm2:78497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78497)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f45c5427ba04ff01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78264)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78264):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grps(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-592)

  Источник: [dnotnc4.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-581) · [netcdf_dispatch.h.in:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-222) · [Адаптер LMX: document.lm2:78254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78254)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7810f125bc9826db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72084)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72084):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_rename_grp(input_arg1 input_arg2)
  ```

  **Реализация C:** [dnotnc4.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-190)

  Источник: [dnotnc4.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-180) · [netcdf_dispatch.h.in:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-197) · [Адаптер LMX: document.lm2:72075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72075)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_480f0ae1e09540e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72396)

  Создайте группу. его ncid возвращается в pointer new_ncid.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_ENOTINDEFINE Не в режиме определения.
  ::NC_ESTRICTNC3 Недопустимо в классическом режиме nc4.
  ::NC_EPERM Запись read-only.
  ::NC_ENOMEM Ошибка memory allocation (malloc).
  ::NC_ENAMEINUSE string, соответствующая используемому имени.

  **Пример из документации:**

  ```c
    #include <netcdf.h>
    ...
    int ncid, grpid, varid, dimid;

    if (nc_create("foo.nc", NC_NETCDF4, &ncid)) ERR;

    if (nc_def_grp(ncid, "my_group", &grpid)) ERR;

    if (nc_def_dim(grpid, "x", 10, &dimid)) ERR;
    if (nc_def_var(grpid, "data", NC_INT, 1, &dimid, &varid)) ERR;

    if (nc_close(ncid)) ERR;
  ```

  **Форма вызова [`nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72396):**

  ```lm2
  document\netcdf\netcdf\nc_def_grp(input_parent_ncid input_name input_new_ncid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_def_grp_example Пример

  Вот пример использования nc_def_grp() для создания новой группы и определения в ней переменной.

  </details>

  **Реализация C:** [dgroup.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-296)

  Источник: [dgroup.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-253) · [netcdf.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-720) · [Адаптер LMX: document.lm2:72383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b7baa4439793bca6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a4e5a4e9ba3f22d)

  Запрос/установка пути фильтра

  **Форма вызова `nc_filter_path_query`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [netcdf_filter.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-113) · [Описание LMX: scientific_formats_netcdf.lmx:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=ru#line-294) · [netcdf_filter.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-114) · [Описание LMX: scientific_formats_netcdf.lmx:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=ru#line-294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9a4e5a4e9ba3f22d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72315)

  По полному имени и ncid найдите группу ncid.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOGRP Группа не найдена.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_EINVAL Требуется имя.

  **Форма вызова [`nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72315):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_full_ncid(input_ncid input_full_name input_grp_ncid)
  ```

  **Реализация C:** [dgroup.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-188)

  Источник: [dgroup.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-175) · [netcdf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-697) · [Адаптер LMX: document.lm2:72303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72303)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_27ff7e229bf19c25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L72331)

  Учитывая имя и родительский ncid, найдите группу ncid.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_ENOGRP Группа не найдена.

  **Форма вызова [`nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L72331):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_ncid(input_ncid input_grp_name input_grp_ncid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: {Это имеет ту же семантику, что и nc_inq_ncid}

  </details>

  **Реализация C:** [dgroup.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-170)

  Источник: [dgroup.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-155) · [netcdf.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-693) · [Адаптер LMX: document.lm2:72319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72319)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_44e1c8ab7609fc43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78221)

  Учитывая ncid, найдите ncid его родительской группы.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOGRP Родительская группа отсутствует (т. е. задана корневая группа).

  **Форма вызова [`nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78221):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_parent(input_ncid input_parent_ncid)
  ```

  **Реализация C:** [dgroup.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-147)

  Источник: [dgroup.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-137) · [netcdf.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-689) · [Адаптер LMX: document.lm2:78212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d9ad510360e74f23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78112)

  Учитывая лоцид, найдите название группы. (Корневая группа называется "/".)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78112):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname(input_ncid input_name)
  ```

  **Реализация C:** [dgroup.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-93)

  Источник: [dgroup.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-84) · [netcdf.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-676) · [Адаптер LMX: document.lm2:78103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ef1978ed25729772).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78523)

  Учитывая ncid, найдите полное имя и длину полного имени. (Корневая группа называется "/" и имеет длину 1.)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOMEM Недостаточно memory.

  **Форма вызова [`nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78523):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname_full(input_ncid input_lenp input_full_name)
  ```

  **Реализация C:** [dgroup.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-113)

  Источник: [dgroup.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-101) · [netcdf.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:78512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b1d5cb444dbbd452).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L78492)

  Учитывая ncid, найдите len полного имени.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOMEM Недостаточно memory.

  **Форма вызова [`nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L78492):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname_len(input_ncid input_lenp)
  ```

  **Реализация C:** [dgroup.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-131)

  Источник: [dgroup.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-121) · [netcdf.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-685) · [Адаптер LMX: document.lm2:78483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78483)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5907fcd5bdcf6aaa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78325)

  Учитывая идентификатор местоположения, верните количество содержащихся в нем групп и array их лоцидов.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78325):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grps(input_ncid input_numgrps input_ncids)
  ```

  **Реализация C:** [dgroup.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-76)

  Источник: [dgroup.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-66) · [netcdf.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:78315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78315)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d5e7218152d80b23).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L78538)

  Узнайте путь, используемый для открытия/создания файла.

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный ncid.

  **Форма вызова [`nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L78538):**

  ```lm2
  document\netcdf\netcdf\nc_inq_path(input_ncid input_pathlen input_path)
  ```

  **Реализация C:** [dfile.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-928)

  Источник: [dfile.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-910) · [netcdf.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:78527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78527)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_29f5874b337031ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L79107)

  Возвращает текущую последовательность каталогов во внутреннем глобальном списке путей плагина. Поскольку эта function не изменяет путь к плагину, ее можно вызвать в любое время.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L79107):**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_get(input_dirs)
  ```

  **Реализация C:** [dplugins.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=ru#line-209)

  Источник: [netcdf_filter.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79099) · [netcdf_filter.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-158) · [Адаптер LMX: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_32e8f265188f9575).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L79211)

  Возвращает длину текущей последовательности каталогов во внутреннем глобальном списке путей плагина.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L79211):**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_ndirs(input_ndirsp)
  ```

  **Реализация C:** [dplugins.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=ru#line-162)

  Источник: [netcdf_filter.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:79204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79204) · [netcdf_filter.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:79204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ddc57a2346b53e77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L79114)

  Очистите текущую последовательность внутренних путей и замените argument последовательности каталогов.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L79114):**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_set(input_dirs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование argument paths NULL или argument npaths 0 очистит набор путей к плагинам.

  Очистите текущую последовательность внутренних путей и замените argument последовательности каталогов.
  Использование argument dirs->ndirs 0 очистит набор каталогов плагинов.

  </details>

  **Реализация C:** [dplugins.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=ru#line-271)

  Источник: [dplugins.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=ru#line-260) · [netcdf_filter.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-160) · [Адаптер LMX: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1de7e09f1ec9d46a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72098)

  Переименование группы

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_EPERM Запись read-only.
  ::NC_EBADNAME Плохое имя.
  ::NC_ENAMEINUSE Имя уже используется.

  **Форма вызова [`nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72098):**

  ```lm2
  document\netcdf\netcdf\nc_rename_grp(input_grpid input_name)
  ```

  **Реализация C:** [dgroup.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-317)

  Источник: [dgroup.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-304) · [netcdf.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-724) · [Адаптер LMX: document.lm2:72088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72088)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fc3a4c535165e382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L78884)

  Измените набор путей плагина, чтобы добавить в конец новый каталог.

  **Результат:** ::NC_NOERR
  ::NC_EINVAL  за незаконные argument

  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L78884):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_append(input_dirs input_dir)
  ```

  **Реализация C:** [daux.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1141)

  Источник: [netcdf_aux.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78874) · [netcdf_aux.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_201c4d43a5a744e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L79236)

  Очистите содержимое object NCPluginList.

  **Результат:** ::NC_NOERR
  ::NC_EINVAL  за незаконные argument

  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L79236):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_clear(input_dirs)
  ```

  **Реализация C:** [daux.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1097)

  Источник: [netcdf_aux.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-166) · [Адаптер LMX: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79228) · [netcdf_aux.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e515e7ece6d394b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L71537)

  Разберите string, завершающуюся нулем, в последовательность каталогов путей.

  **Результат:** ::NC_NOERR | NC_EXXX
  Смотрите также комментарии к ncaux_plugin_path_parsen
  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L71537):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_parse(input_pathlist input_sep input_dirs)
  ```

  **Реализация C:** [daux.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1045)

  Источник: [netcdf_aux.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:71525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71525) · [netcdf_aux.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:71525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71525)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_beffc9ebcf54b58a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L78930)

  Разберите посчитанную string в последовательность каталогов путей.

  **Результат:** ::NC_NOERR | NC_EXXX

  Примечание: Если dirs->dirs не NULL, то эта function выделит место для вектора пути к каталогу.
  Затем пользователь несет ответственность за освобождение этого вектора (или вызовите ncaux_plugin_path_reclaim).

  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L78930):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_parsen(input_pathlen input_pathlist input_sep input_dirs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  argument списка путей имеет следующий синтаксис:
  пути := | список каталогов список каталогов := каталог | разделитель списка каталогов разделитель каталогов := ';' | ':'
  dir := <OS specific directory path>

  </details>

  **Реализация C:** [daux.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-981)

  Источник: [netcdf_aux.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:78914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78914) · [netcdf_aux.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-127) · [Адаптер LMX: document.lm2:78914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_437aad0891875a8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L78894)

  Измените набор путей плагина, чтобы добавить новый каталог вперед.

  **Результат:** ::NC_NOERR
  ::NC_EINVAL за незаконные argument

  Автор: Деннис Хаймбигнер

  ::NC_NOERR
  ::NC_EINVAL  за незаконные argument

  предупреждение: каталоги->каталоги могут быть перераспределены.

  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L78894):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_prepend(input_dirs input_dir)
  ```

  **Реализация C:** [daux.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1171)

  Источник: [daux.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1160) · [netcdf_aux.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78874)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6f5c4a664aa2cc0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L79245)

  Восстановите object NCPluginList, возможно, созданный function ncaux_plugin_parse. предупреждение: не вызывайте статический object или object, выделенный в stack.

  **Результат:** ::NC_NOERR
  ::NC_EINVAL  за незаконные argument

  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L79245):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_reclaim(input_dirs)
  ```

  **Реализация C:** [daux.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1120)

  Источник: [netcdf_aux.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79228) · [netcdf_aux.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c967ac9f980ee3d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L78126)

  Возвращает текущую последовательность каталогов во внутреннем глобальном списке путей плагина, закодированную как строковый путь, используя ';' в качестве разделителя путей.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L78126):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringget(input_pathlen input_path)
  ```

  **Реализация C:** [daux.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1234)

  Источник: [netcdf_aux.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:78116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78116) · [netcdf_aux.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:78116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a77d01cf8e3b8ba1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L79060)

  Возвращает длину (как в strlen) текущих каталогов пути плагина, закодированную в виде string.

  **Результат:** длина пути к плагину в строковом кодировании.

  длина пути к плагину в строковом кодировании или -1 в случае неудачи.

  **Форма вызова [`ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L79060):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringlen()
  ```

  <a id="worked-capi_0a93cb48c4b246cc"></a>
  **Пример на LMX · `ncaux_plugin_path_stringlen`**

  Сверим ответ `ncaux_plugin_path_stringlen` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\netcdf\netcdf\ncaux_plugin_path_stringlen()
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [daux.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1204)

  Источник: [daux.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1196) · [netcdf_aux.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:79039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0a93cb48c4b246cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L72131)

  Установите текущую последовательность каталогов во внутреннем глобальном списке путей плагина на последовательность каталогов, закодированную как строковый путь, используя ';' в качестве разделителя путей.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L72131):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringset(input_pathlen input_path)
  ```

  **Реализация C:** [daux.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1266)

  Источник: [netcdf_aux.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:72121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72121) · [netcdf_aux.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:72121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4ee186aa57537b40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L78854)

  Объедините вектор каталогов с разделителем между ними. Это более или менее обратная function ncaux_plugin_path_parse.

  **Результат:** ::NC_NOERR
  ::NC_EINVAL за незаконные argument

  Примечание. Если dirs->dirs не NULL, эта function выделит место для вектора пути к каталогу.
  Затем пользователь несет ответственность за освобождение этого вектора (или вызовите ncaux_plugin_path_reclaim).

  Автор: Деннис Хаймбигнер

  **Форма вызова [`ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L78854):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_tostring(input_dirs input_sep input_catp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результирующая string имеет следующий синтаксис:
  пути := | список каталогов список каталогов := каталог | разделитель списка каталогов разделитель каталогов := ';' | ':'
  dir := <OS specific directory path>

  </details>

  **Реализация C:** [daux.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1062)

  Источник: [netcdf_aux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:78839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78839) · [netcdf_aux.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:78839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78839)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f3f41bd215d6c6b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L95729)

  **Форма вызова [`ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L95729):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_path(input_ncid input_pathlen input_path)
  ```

  **Реализация C:** [file.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2284)

  Источник: [pnetcdf.h.in:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-930) · [Адаптер LMX: document.lm2:95719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95719) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_38c63cb5ea014fc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L72565)

  **Результат:** varid или -1 в случае сбоя.

  **Форма вызова [`ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L72565):**

  ```lm2
  document\netcdf\netcdf\ncvarrename(input_ncid input_varid input_name)
  ```

  **Реализация C:** [dv2i.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1373)

  Источник: [dv2i.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1359) · [netcdf.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2145) · [Адаптер LMX: document.lm2:72515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7bcfe96656534401).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-dimensions"></a>
## Измерения и размеры

Измерение задаёт имя и длину одной оси. Переменная использует список идентификаторов измерений; неограниченное измерение допускает увеличение длины при записи.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `dimid`, `lenp`, `idp`, `len`, `dimidsp`, `unlimdimidp`, `dimids`, `ndims` | Измерение и его длина; переменная получает массив dimids из ndims элементов. Include_parents включает измерения родительских групп в запрос. |

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78377)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78377):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_dimids(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [dnotnc4.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-687)

  Источник: [dnotnc4.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-675) · [netcdf_dispatch.h.in:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-228) · [Адаптер LMX: document.lm2:78365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_af37fe006abf7a3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72446)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72446):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_dim(input_ncid input_name input_len input_idp)
  ```

  **Реализация C:** [dreadonly.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-79)

  Источник: [dreadonly.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-67) · [netcdf_dispatch.h.in:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-182) · [Адаптер LMX: document.lm2:72433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9447a924fe72ca1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72476)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72476):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_dim(input_ncid input_dimid input_name)
  ```

  **Реализация C:** [dreadonly.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-95)

  Источник: [dreadonly.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-84) · [netcdf_dispatch.h.in:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-183) · [Адаптер LMX: document.lm2:72466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72466)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_507b30d7d43f08ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L95224)

  Возвращает метаданные данного измерения, указанные его ID, 'dimid', , включая его имя и размер. Примечание. Пользователи не должны изменять содержимое string символов, указанной 'name'.

  **Форма вызова [`cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L95224):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_dim(input_hid input_dimid input_name input_size)
  ```

  **Реализация C:** [cdl_header_parser.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-835)

  Источник: [cdl_header_parser.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-831) · [pnetcdf.h.in:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4590) · [Адаптер LMX: document.lm2:95211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d217e7ccc79f85f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72461)

  Начать _dim

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недопустимое имя ID.
  ::NC_EMAXNAME . Имя слишком длинное.
  ::NC_EBADNAME Имя нарушает правила имен netCDF.
  ::NC_EINVAL Неверный ввод.
  ::NC_ENOTINDEFINE Не в режиме определения.
  ::NC_EDIMSIZE Неверный размер.
  ::NC_EUNLIMIT NC_UNLIMITED size уже используется ::NC_EMAXDIMS NC_MAX_DIMS exceeded [не применяется после совпадения 4.5.0]
  ::NC_ENAMEINUSE String с используемым именем ::NC_ENOMEM Ошибка memory allocation (malloc) ::NC_EPERM Запись read-only

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     ...
     status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_def_dim(ncid, "lat", 18L, &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_def_dim(ncid, "rec", NC_UNLIMITED, &recid);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72461):**

  ```lm2
  document\netcdf\netcdf\nc_def_dim(input_ncid input_name input_len input_idp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Определите новое измерение. function nc_def_dim() добавляет новое измерение к открытому dataset netCDF в режиме определения. Он возвращает (в качестве argument) измерение ID, учитывая имя измерения netCDF ID,  и длину измерения. Для каждого классического dataset или dataset с битовым offset 64 netCDF может быть определено не более одного измерения неограниченной длины, называемого измерением record. dataset NetCDF-4 могут иметь несколько неограниченных измерений.

  nc_def_dim_example Пример

  Вот пример использования nc_def_dim() для создания измерения с именем lat длиной 18 и неограниченного измерения с именем Rec в новом dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [ddim.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-121)

  Источник: [ddim.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-67) · [netcdf.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1095) · [Адаптер LMX: document.lm2:72433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8e5e7d16ab9e1475).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L76507)

  Найдите имя и длину измерения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недопустимый ID.
  ::NC_EBADDIM Недопустимый размер ID или имя.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     size_t latlength, recs;
     char recname[NC_MAX_NAME+1];
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_unlimdim(ncid, &recid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimlen(ncid, latid, &latlength);
     if (status != NC_NOERR) handle_error(status);

     status = nc_inq_dim(ncid, recid, recname, &recs);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L76507):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dim(input_ncid input_dimid input_name input_lenp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Длина неограниченного измерения, если таковое имеется, равна количеству записей, записанных на данный момент.

  nc_inq_dim_example Пример

  Вот пример использования nc_inq_dim() для определения длины измерения с именем lat, а также имени и текущей максимальной длины неограниченного измерения для существующего dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [ddim.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-216)

  Источник: [ddim.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-161) · [netcdf.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1104) · [Адаптер LMX: document.lm2:76490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76490)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1ff737fffd18c663).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L72363)

  Найдите ID размера по названию.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недопустимый ID.
  ::NC_EBADDIM Недопустимый размер ID.

  **Форма вызова [`nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L72363):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimid(input_ncid input_name input_idp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function nc_inq_dimid возвращает (в качестве argument) ID измерения netCDF, учитывая имя измерения. Если ndims — это количество измерений, определенных для dataset netCDF, каждое измерение имеет ID между 0 и ndims-1.

  </details>

  **Реализация C:** [ddim.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-152)

  Источник: [ddim.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-130) · [netcdf.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1101) · [Адаптер LMX: document.lm2:72351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f95cea5fd37bbe92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78393)

  Найдите все димиды для локации. При этом будут найдены все измерения в группе или любом из ее родителей.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78393):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimids(input_ncid input_ndims input_dimids input_include_parents)
  ```

  **Реализация C:** [dgroup.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-226)

  Источник: [dgroup.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-215) · [netcdf.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-705) · [Адаптер LMX: document.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_acfc975fd2a3b7f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L76923)

  Найдите длину измерения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недопустимый ID.
  ::NC_EBADDIM Недопустимый размер ID или имя.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     size_t latlength, recs;
     char recname[NC_MAX_NAME+1];
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_unlimdim(ncid, &recid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimlen(ncid, latid, &latlength);
     if (status != NC_NOERR) handle_error(status);

     status = nc_inq_dim(ncid, recid, recname, &recs);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L76923):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimlen(input_ncid input_dimid input_lenp)
  ```

  <a id="worked-capi_23dfbdd1c1a18237"></a>
  **Пример на LMX · `nc_inq_dimlen`**

  Проверим, успешно ли завершился вызов `nc_inq_dimlen`.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_inq_dimlen(ncid dimid lenp)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Длина неограниченного измерения, если таковое имеется, равна количеству записей, записанных на данный момент.

  nc_inq_dim_example3 Пример

  Вот пример использования nc_inq_dim() для определения длины измерения с именем lat, а также имени и текущей максимальной длины неограниченного измерения для существующего dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [ddim.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-467)

  Источник: [ddim.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-419) · [netcdf.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1110) · [Адаптер LMX: document.lm2:76912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_23dfbdd1c1a18237).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L76407)

  Узнайте название измерения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недопустимый ID.
  ::NC_EBADDIM Недопустимый размер ID или имя.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     size_t latlength, recs;
     char recname[NC_MAX_NAME+1];
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_unlimdim(ncid, &recid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimlen(ncid, latid, &latlength);
     if (status != NC_NOERR) handle_error(status);

     status = nc_inq_dim(ncid, recid, recname, &recs);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L76407):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimname(input_ncid input_dimid input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_inq_dim_example2 Пример

  Вот пример использования nc_inq_dim() для определения длины измерения с именем lat, а также имени и текущей максимальной длины неограниченного измерения для существующего dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [ddim.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-409)

  Источник: [ddim.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-359) · [netcdf.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1107) · [Адаптер LMX: document.lm2:76393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b5ac0c795e290872).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L78249)

  Найдите ID неограниченного измерения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недействительный ID.

  **Форма вызова [`nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L78249):**

  ```lm2
  document\netcdf\netcdf\nc_inq_unlimdim(input_ncid input_unlimdimidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function находит ID неограниченного размера. Для файлов netCDF-4/HDF5  (которые могут иметь более одного неограниченного измерения) возвращается ID первого неограниченного измерения. Для этих файлов nc_inq_unlimdims() вернет все неограниченные идентификаторы измерений.

  </details>

  **Реализация C:** [ddim.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-350)

  Источник: [ddim.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-327) · [netcdf.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1081) · [Адаптер LMX: document.lm2:78238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78238)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5a931a36b0346fd9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L78346)

  Следующая function предназначена только для NetCDF-4.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный идентификатор группы.
  ::NC_ENOTNC4 Попытка операции netCDF-4  с файлом netCDF-3
  . Операции NetCDF-4 можно выполнять только с файлами, определенными в режиме создания, который включает flag HDF5. (см. nc_open).
  ::NC_ESTRICTNC3 . Этот файл был создан со строгим flag netcdf-3, поэтому операции netcdf-4 не разрешены. (см. nc_open).
  ::NC_EHDFERR . Уровень HDF5 сообщил об ошибке.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
  #define ROMULUS "Romulus"
  #define REMUS "Remus"
  #define DIMS2 2
     printf("*** Testing file with two unlimited dimensions...");
     {
        int ncid, dimid[DIMS2];
        int unlimdimid_in[DIMS2];
        int nunlimdims_in;

        if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
        if (nc_def_dim(ncid, REMUS, NC_UNLIMITED, &dimid[0])) ERR;
        if (nc_def_dim(ncid, ROMULUS, NC_UNLIMITED, &dimid[1])) ERR;

        ...
        if (nc_inq_unlimdims(ncid, &nunlimdims_in, unlimdimid_in)) ERR;
        if (nunlimdims_in != 2 || unlimdimid_in[0] != 0 || unlimdimid_in[1] != 1) ERR;
  ```

  **Форма вызова [`nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L78346):**

  ```lm2
  document\netcdf\netcdf\nc_inq_unlimdims(input_ncid input_nunlimdimsp input_unlimdimidsp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Номер возврата и список неограниченных размеров.

  В файлах netCDF-4  возможно иметь несколько неограниченных размеров. Эта function возвращает список неограниченных идентификаторов измерений, видимых в группе.

  Измерения видны в группе, если они были определены в этой группе или любой родительской группе.

  nc_inq_unlimdims_example Пример

  Вот пример из nc_test4/tst_dims.c. В этом примере мы создаем файл с двумя неограниченными размерами, а затем вызываем nc_inq_unlimdims(), чтобы проверить, что существуют неограниченные размеры 2 и что у них есть димиды 0 и 1.

  Эта function вернет одно из следующих значений.

  </details>

  **Реализация C:** [dvarinq.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-673)

  Источник: [dvarinq.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-608) · [netcdf.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1083) · [Адаптер LMX: document.lm2:78329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_10452ccd88de5671).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L76578)

  Узнайте dimension IDs, связанные с переменной.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Недопустимая переменная ID.

  **Форма вызова [`nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L76578):**

  ```lm2
  document\netcdf\netcdf\nc_inq_vardimid(input_ncid input_varid input_dimidsp)
  ```

  **Реализация C:** [dvarinq.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-225)

  Источник: [dvarinq.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=ru#line-207) · [netcdf.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1262) · [Адаптер LMX: document.lm2:76567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d7116352207c3952).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72489)

  Переименуйте измерение.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недопустимый ID.
  ::NC_EBADDIM Недопустимый размер ID или имя.
  ::NC_ENAMEINUSE string соответствует используемому имени ::NC_ENOMEM Ошибка memory allocation (malloc) ::NC_EPERM Запись read-only ::NC_ENOTINDEFINE Не в режиме определения, новое имя длиннее старого.

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid;
     ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_rename_dim(ncid, latid, "latitude");
     if (status != NC_NOERR) handle_error(status);
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72489):**

  ```lm2
  document\netcdf\netcdf\nc_rename_dim(input_ncid input_dimid input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function переименовывает существующее измерение в dataset netCDF, открытом для записи. Вы не можете переименовать измерение, чтобы оно имело то же имя, что и другое измерение.

  Для файлов netCDF classic и 64-битового offset, если новое имя длиннее старого имени, которое было записано на диск, dataset netCDF должен находиться в режиме определения.

  Для файлов netCDF-4  длина имени не сверяется с длиной старого имени, даже для файлов классической модели. Это связано со сложностью точного воспроизведения поведения классической библиотеки в данном случае.

  nc_rename_dim_example Пример

  Вот пример использования nc_rename_dim для переименования измерения от широты к широте в существующем dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [ddim.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-285)

  Источник: [ddim.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-225) · [netcdf.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1113) · [Адаптер LMX: document.lm2:72466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72466)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_340875e933582206).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L72163)

  **Результат:** dimid или -1 в случае сбоя.

  **Форма вызова [`ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L72163):**

  ```lm2
  document\netcdf\netcdf\ncdimdef(input_ncid input_name input_len)
  ```

  **Реализация C:** [dv2i.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-726)

  Источник: [dv2i.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-711) · [netcdf.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2069) · [Адаптер LMX: document.lm2:72153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_76001eb823c0d983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdimid`](../../docs/core_catalog/bindings/document.lm2#L72110)

  **Результат:** dimid или -1 в случае сбоя.

  **Форма вызова [`ncdimid`](../../docs/core_catalog/bindings/document.lm2#L72110):**

  ```lm2
  document\netcdf\netcdf\ncdimid(input_ncid input_name)
  ```

  **Реализация C:** [dv2i.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-761)

  Источник: [dv2i.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-748) · [netcdf.h:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2072) · [Адаптер LMX: document.lm2:72102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_da7b0194b430fe69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L76451)

  **Результат:** dimid или -1 в случае сбоя.

  **Форма вызова [`ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L76451):**

  ```lm2
  document\netcdf\netcdf\ncdiminq(input_ncid input_dimid input_name input_lenp)
  ```

  **Реализация C:** [dv2i.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-788)

  Источник: [dv2i.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-773) · [netcdf.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2075) · [Адаптер LMX: document.lm2:76440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76440)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_db0ec307a8912372).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L72497)

  **Результат:** dimid или -1 в случае сбоя.

  **Форма вызова [`ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L72497):**

  ```lm2
  document\netcdf\netcdf\ncdimrename(input_ncid input_dimid input_name)
  ```

  **Реализация C:** [dv2i.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-825)

  Источник: [dv2i.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-811) · [netcdf.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2078) · [Адаптер LMX: document.lm2:72466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72466)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f899902f4a83870e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L80474)

  Начало определения function режима

  **Форма вызова [`ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L80474):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_dim(input_ncid input_name input_len input_idp)
  ```

  **Реализация C:** [dimension.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-23)

  Источник: [pnetcdf.h.in:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-808) · [Адаптер LMX: document.lm2:80462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80462) · [pnetcdf.h.in:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-811) · [Адаптер LMX: document.lm2:80462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80462)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9c4267a96b0062c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L83628)

  **Форма вызова [`ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L83628):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dim(input_ncid input_dimid input_name input_lenp)
  ```

  **Реализация C:** [dimension.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-193)

  Источник: [pnetcdf.h.in:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-866) · [Адаптер LMX: document.lm2:83618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83618) · [pnetcdf.m4:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bac128a63afcf374).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L80509)

  **Форма вызова [`ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L80509):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimid(input_ncid input_name input_idp)
  ```

  **Реализация C:** [dimension.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-171)

  Источник: [pnetcdf.h.in:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-863) · [Адаптер LMX: document.lm2:80500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80500) · [dimension.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d2045b7890a80e19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L83505)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L83505):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimlen(input_ncid input_dimid input_lenp)
  ```

  **Реализация C:** [dimension.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-224)

  Источник: [dimension.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-222) · [pnetcdf.h.in:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-872) · [Адаптер LMX: document.lm2:83496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d735dc383d14dcd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L83582)

  **Форма вызова [`ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L83582):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimname(input_ncid input_dimid input_name)
  ```

  **Реализация C:** [dimension.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-214)

  Источник: [pnetcdf.h.in:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-869) · [Адаптер LMX: document.lm2:83574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-83574) · [pnetcdf.m4:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a9c22d12ff2728bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L95714)

  ----< ncmpi_inq_unlimdim() >-----------------------------------------------

  **Форма вызова [`ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L95714):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_unlimdim(input_ncid input_unlimdimidp)
  ```

  **Реализация C:** [file.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2272)

  Источник: [file.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2270) · [pnetcdf.h.in:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-860) · [Адаптер LMX: document.lm2:95706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-95706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea91c410cd862f36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L90169)

  **Форма вызова [`ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L90169):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_vardimid(input_ncid input_varid input_dimidsp)
  ```

  **Реализация C:** [variable.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-436)

  Источник: [pnetcdf.h.in:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-891) · [Адаптер LMX: document.lm2:90161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-90161) · [variable.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=ru#line-433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed6b17b4bb4922af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L80620)

  **Форма вызова [`ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L80620):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_dim(input_ncid input_dimid input_name)
  ```

  **Реализация C:** [dimension.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=ru#line-234)

  Источник: [pnetcdf.h.in:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-818) · [Адаптер LMX: document.lm2:80612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80612) · [pnetcdf.m4:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d14f76aa6740801d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

<a id="purpose-storage"></a>
## Хранилище, фильтры и cache

Выравнивание, chunk cache и фильтры настраивают хранение и доступ. Параметры файла и параметры отдельной переменной действуют в разных областях.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `size`, `sizep`, `id`, `nelems`, `nelemsp`, `preemption`, `preemptionp`, `threshold` | Ёмкость и число элементов chunk cache, политика вытеснения, выравнивание или фильтр с массивом параметров. Inq получает текущие настройки, set/def задаёт новые. |
| `info`, `thresholdp`, `alignmentp`, `mode`, `ncidp`, `mem` | Места для текущих параметров выравнивания, режим открытия и получаемый ID файла; mem описывает источник в памяти, info — дополнительные параметры параллельного открытия. |

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78652)

  Не работает проверка доступности фильтра. Всегда возвращает NC_ENOFILTER.

  **Результат:** ::NC_ENOFILTER Фильтр отсутствует.

  **Форма вызова [`NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78652):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_filter_avail(input_ncid input_id)
  ```

  **Реализация C:** [dnotnc4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-157)

  Источник: [dnotnc4.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-147) · [netcdf_dispatch.h.in:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-194) · [Адаптер LMX: document.lm2:78643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78643)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_feeadc2aedcec297).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L78085)

  Закройте файл memory и верните окончательное состояние memory.

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный идентификатор.

  ::NC_ENOMEM Недостаточно memory.

  ::NC_EDISKLESS, если файл не был создан как файл в memory.

  ::NC_EBADGRPID ncid не содержал идентификатор корневой группы этого файла. (только NetCDF-4).

  <h1>Пример</h1>

  Вот пример использования nc_close_mem для завершения определения нового dataset netCDF с именем foo.nc, возврата последней memory и освобождения ее netCDF ID:.

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int status = NC_NOERR;
      int ncid;
      NC_memio finalmem;
      size_t initialsize = 65000;
      ...
      status = nc_create_mem("foo.nc", NC_NOCLOBBER, initialsize, &ncid);
      if (status != NC_NOERR) handle_error(status);
      ...   create dimensions, variables, attributes
      status = nc_close_memio(ncid,&finalmem);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L78085):**

  ```lm2
  document\netcdf\netcdf\nc_close_memio(input_ncid input_info)
  ```

  **Реализация C:** [dfile.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1389)

  Источник: [dfile.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1346) · [netcdf_mem.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:78072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78072)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d08bc35e06f48d4e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L79187)

  Получить свойство глобального alignment

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Неверный ввод.

  **Форма вызова [`nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L79187):**

  ```lm2
  document\netcdf\netcdf\nc_get_alignment(input_thresholdp input_alignmentp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставьте function get для получения информации о глобальном alignment данных.

  function nc_get_alignment возвращает последние значения, установленные nc_set_alignment.  Если nc_set_alignment не был вызван, он возвращает значение 0 как для порога, так и для alignment.

  </details>

  **Реализация C:** [ddispatch.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-386)

  Источник: [ddispatch.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-368) · [netcdf.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-636) · [Адаптер LMX: document.lm2:79179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0588944245a3d8da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78869)

  Получите размер cache, нелемы и политику вытеснения.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78869):**

  ```lm2
  document\netcdf\netcdf\nc_get_chunk_cache(input_sizep input_nelemsp input_preemptionp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите текущие настройки cache фрагментов netCDF. Эти настройки можно изменить с помощью nc_set_chunk_cache(). Эта function не получает настройки из HDF5, она просто сообщает текущие настройки cache фрагментов netCDF.

  </details>

  **Реализация C:** [nc4cache.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=ru#line-95)

  Источник: [nc4cache.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=ru#line-77) · [netcdf.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1034) · [Адаптер LMX: document.lm2:78859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2a6fb5f72a644fa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79223)

  Получите глобальное свойство минимального размера блока метаданных HDF5.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79223):**

  ```lm2
  document\netcdf\netcdf\nc_get_meta_block_size(input_sizep)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите текущий глобальный минимальный размер блока метаданных HDF5.

  Возвращает значение, последнее установленное nc_set_meta_block_size. Если nc_set_meta_block_size не вызывался или последний раз вызывался с размером 0, при возврате sizep устанавливается в 0.

  </details>

  **Реализация C:** [ddispatch.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-464)

  Источник: [ddispatch.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-450) · [netcdf.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-644) · [Адаптер LMX: document.lm2:79215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79215)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_509d295909f9df1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L78234)

  Изучите базу PE.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Передан неверный ncid.

  **Форма вызова [`nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L78234):**

  ```lm2
  document\netcdf\netcdf\nc_inq_base_pe(input_ncid input_pe)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Края давно нет, и этот призыв теперь бессмыслен. Значение, возвращаемое для pe, всегда равно 0.

  </details>

  **Реализация C:** [dfile.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1527)

  Источник: [dfile.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1512) · [netcdf.h:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1987) · [Адаптер LMX: document.lm2:78225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78225)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8827463b4d15fc24).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78661)

  Посмотрите, доступен ли фильтр

  **Результат:** NC_NOERR, если фильтр доступен. NC_EBADID, если ncid недействителен. NC_ENOFILTER, если фильтр недоступен.

  **Форма вызова [`nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78661):**

  ```lm2
  document\netcdf\netcdf\nc_inq_filter_avail(input_ncid input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, доступен ли фильтр. Предпочел бы вернуть список всех доступных фильтров, но HDF5 не поддерживает такую ​​возможность.

  </details>

  **Реализация C:** [dfilter.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-209)

  Источник: [dfilter.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=ru#line-195) · [netcdf_filter.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:78643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78643)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_cff2cfe399a5d19a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L71716)

  Альтернатива nc_open_mem с расширенными возможностями См. docs/inmemory.md

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_ENOMEM Недостаточно memory.

  ::NC_EDISKLESS бездисковый ввод-вывод не включен при сбоях.

  ::NC_EINVAL и т. д. Другие ошибки, также возвращаемые nc_open.

  <h1>Examples</h1>

  Вот пример использования nc_open_memio() для открытия существующего dataset netCDF с именем foo.nc для закрытого доступа read-only. Он отличается от примера nc_open_mem() тем, что использует блок parameter.

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      #include <netcdf_mem.h>
      ...
      int status = NC_NOERR;
      int ncid;
      NC_memio params;
      ...
      params.size = <compute file size of foo.nc in bytes>;
      params.memory = malloc(size);
      params.flags = <see netcdf_mem.h>
      ...
      status = nc_open_memio("foo.nc", 0, &params, &ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L71716):**

  ```lm2
  document\netcdf\netcdf\nc_open_memio(input_path input_mode input_info input_ncidp)
  ```

  **Реализация C:** [dfile.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-871)

  Источник: [dfile.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-822) · [netcdf_mem.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:71699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_84d78c272ed4270f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L71520)

  Установите свойство глобального alignment

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Неверный ввод.

  **Форма вызова [`nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L71520):**

  ```lm2
  document\netcdf\netcdf\nc_set_alignment(input_threshold input_alignment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставьте function для хранения информации о глобальном alignment данных.
  Повторные вызовы nc_set_alignment перезапишут любые существующие значения.

  Если определено, то для каждого файла, созданного или открытого после вызова nc_set_alignment, и для каждой новой переменной, добавленной в файл, к этой переменной будут применяться самые последние установленные пороговые значения и значения alignment.

  function nc_set_alignment приводит к тому, что новые данные, записанные в файл netCDF-4 , выравниваются на диске по указанному размеру блока. Чтобы быть эффективным, alignment должно соответствовать размеру блока системного диска или кратному ему. Этот параметр эффективен для MPI ввода-вывода и других параллельных систем.

  Это компромисс между скоростью записи и размером файла. alignment оставляет пробелы между object файла. По умолчанию без alignment object файла записываются последовательно, без дыр. alignment не влияет на читаемость файла.

  Настройки alignment применяются только косвенно, через function открытия файла. Сначала вызовите nc_set_alignment, затем nc_create или nc_open для одного или нескольких файлов. Текущие настройки alignment фиксируются при открытии каждого файла, а затем забываются при закрытии того же файла. Например, можно одновременно записывать разные файлы с разным alignment, чередуя вызовы nc_set_alignment и nc_open.

  alignment применяется ко всем вновь записанным низкоуровневым файловым object порогового размера или выше, включая фрагменты переменных, атрибуты и внутреннюю инфраструктуру. alignment не привязано к переменной данных. Он может меняться между фрагментами данных одной и той же переменной в зависимости от истории файла.

  Обратитесь к H5Pset_alignment в документации HDF5 для получения более подробной информации, взаимодействий и дополнительных правил.

  </details>

  **Реализация C:** [ddispatch.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-359)

  Источник: [ddispatch.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-312) · [netcdf.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-632) · [Адаптер LMX: document.lm2:71512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fac1dc020b16d9c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L71353)

  Устанавливает базовый элемент обработки (игнорируется).

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Передан неверный ncid.

  **Форма вызова [`nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L71353):**

  ```lm2
  document\netcdf\netcdf\nc_set_base_pe(input_ncid input_pe)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Cray уже давно нет, и этот вызов поддерживается только для обратной совместимости.

  </details>

  **Реализация C:** [dfile.c:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1551)

  Источник: [dfile.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1536) · [netcdf.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1984) · [Адаптер LMX: document.lm2:71345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71345)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_24a55a77eead9bfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78989)

  Установите размер cache, нелемы и политику вытеснения.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Плохое упреждение.

  **Форма вызова [`nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78989):**

  ```lm2
  document\netcdf\netcdf\nc_set_chunk_cache(input_size input_nelems input_preemption)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите размер cache фрагментов. Влияет только на файлы netCDF-4/HDF5 , открытые/созданные *после* его вызова.

  cache фрагментов HDF5 для каждого dataset используется HDF5 при чтении и записи файлов. Размер cache фрагментов можно установить с помощью этой function (для всех переменных в файле) или на основе переменных с помощью nc_set_var_chunk_cache().

  Увеличение размера cache помогает только в том случае, если шаблоны доступа к данным поддерживают это. Если данные читаются за один последовательный проход через файл, то cache особо не поможет. Если данные считываются из одного и того же файла несколько раз, cache фрагментов может повысить производительность.

  Текущие настройки cache фрагментов на уровне файла можно получить с помощью nc_get_chunk_cache().

  Дополнительную информацию о кэшировании HDF5 см. в разделе https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetCache..

  </details>

  **Реализация C:** [nc4cache.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=ru#line-66)

  Источник: [nc4cache.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=ru#line-16) · [netcdf.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1030) · [Адаптер LMX: document.lm2:78969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a5e31e3fae1c95fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79267)

  Установите свойство глобального минимального размера блока метаданных HDF5.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79267):**

  ```lm2
  document\netcdf\netcdf\nc_set_meta_block_size(input_size)
  ```

  <a id="worked-capi_9d464f50b7e6f1ea"></a>
  **Пример на LMX · `nc_set_meta_block_size`**

  Проверим, успешно ли завершился вызов `nc_set_meta_block_size`.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_set_meta_block_size(size)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите глобальный минимальный размер блока метаданных HDF5.

  Если определено (размер > 0), это значение передается в качестве argument FAPL meta_block_size
   в H5Pset_meta_block_size для каждого файла netCDF-4/HDF5 , созданного или открытого после этого вызова. Установка размера 0 отключает переопределение и позволяет HDF5 использовать встроенное значение по умолчанию (byte 2048).

  HDF5 записывает метаданные — B-деревья index фрагментов, заголовки атрибутов и другие structure бухгалтерского учета — в непрерывный блок в начале файла. Когда блок исчерпан, HDF5 добавляет новый блок после текущих данных и записывает его адрес в конец предыдущего блока, создавая связанную цепочку. Читатель должен выдать один дополнительный запрос ввода-вывода на каждое звено цепочки, что требует больших затрат по сравнению с удаленным storage. Достаточно большой meta_block_size сохраняет все метаданные в одном месте и устраняет накладные расходы на обход.

  Повторные вызовы перезаписывают предыдущее значение. Эта настройка является глобальной, а не индивидуальной для каждого файла; оно применяется ко всем файлам, созданным или открытым после этого вызова, пока процесс не завершится или настройка не будет изменена.

  Вызовите nc_set_meta_block_size перед nc_create или nc_open. Настройка фиксируется при открытии файла и забывается при его закрытии.
  Несколько файлов с разными значениями могут сосуществовать, чередуя вызовы nc_set_meta_block_size и nc_create/nc_open .

  Обратитесь к H5Pset_meta_block_size в документации HDF5 для получения информации об особенностях реализации, значениях по умолчанию и взаимодействии с другими свойствами FAPL.

  </details>

  **Реализация C:** [ddispatch.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-442)

  Источник: [ddispatch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=ru#line-405) · [netcdf.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-640) · [Адаптер LMX: document.lm2:79260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79260)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9d464f50b7e6f1ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L71279)

  Показать метаданные библиотеки netCDF для файла в memory.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L71279):**

  ```lm2
  document\netcdf\netcdf\nc_show_metadata(input_ncid)
  ```

  **Реализация C:** [dgroup.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-333)

  Источник: [dgroup.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-325) · [netcdf.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1953) · [Адаптер LMX: document.lm2:71225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71225)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c4d7a645dd224365).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L78479)

  **Форма вызова [`ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L78479):**

  ```lm2
  document\netcdf\netcdf\ncaux_class_alignment(input_ncclass input_alignp)
  ```

  **Реализация C:** [daux.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-209)

  Источник: [daux.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-204) · [netcdf_aux.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:78472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78472)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_72273e0825b2e34f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L78909)

  Эта function реализует алгоритмы преобразования byte 8 для HDF5. Перед вызовом *nc_def_var_filter* (если не использовалось *NC_parsefilterspec*) клиент должен вызвать эту function с argument декодирования, установленным в 0. Внутри кода фильтра эту function следует вызывать с argument декодирования, установленным на 1.

  **Форма вызова [`ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L78909):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_fix8(input_mem input_decode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mem8 — это pointer на значение byte 8, которое необходимо исправить.
  decode — 1, если function должна применять алгоритм декодирования byte 8, иначе применяется алгоритм кодирования.

  </details>

  **Реализация C:** [daux.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-401)

  Источник: [daux.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-388) · [netcdf_aux.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:78899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_42104e179737e248).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L79255)

  **Форма вызова [`ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L79255):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_free(input_f)
  ```

  **Реализация C:** [daux.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-643)

  Источник: [netcdf_aux.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:79250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79250)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_738a2f517956e1e0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-support"></a>
## Вспомогательные списки, строки и данные

Вспомогательные массивы, списки и описания полей обслуживают составные данные netCDF. Файловые помощники читают и сохраняют байтовые блоки; их буферы имеют отдельное время жизни.

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename`, `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypeid` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `vs`, `l`, `pos`, `elem`, `index`, `content`, `contents`, `memory` | Вспомогательный список/диапазон, индекс элемента и хранимые данные. Для байтового содержимого передают длину; typed-data helpers дополнительно получают тип и число элементов. |

- [`document\netcdf\nc_advise`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f0e83a88e0a1a8b)

  **Форма вызова `nc_advise`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [dv2i.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-466)

  Источник: [netcdf.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2032) · [Описание LMX: scientific_formats_netcdf.lmx:260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=ru#line-260) · [dv2i.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-461)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3f0e83a88e0a1a8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L78822)

  **Форма вызова [`ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L78822):**

  ```lm2
  document\netcdf\netcdf\ncaux_add_field(input_tag input_name input_field_type input_ndims input_dimsizes)
  ```

  **Реализация C:** [daux.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-126)

  Источник: [netcdf_aux.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:78809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_19e39dddf48a17da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L77820)

  **Форма вызова [`ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L77820):**

  ```lm2
  document\netcdf\netcdf\ncaux_dump_data(input_ncid input_xtypeid input_memory input_count input_buf)
  ```

  **Реализация C:** [daux.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-960)

  Источник: [netcdf_aux.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:77806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77806)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a5f90b7e05bef961).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L72019)

  Обертки для экспорта выбранных function из libnetcdf

  **Форма вызова [`ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L72019):**

  ```lm2
  document\netcdf\netcdf\ncaux_readfile(input_filename input_sizep input_content)
  ```

  **Реализация C:** [daux.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-866)

  Источник: [daux.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-863) · [netcdf_aux.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:72009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_14f2615eb49721b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L72070)

  **Форма вызова [`ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L72070):**

  ```lm2
  document\netcdf\netcdf\ncaux_writefile(input_filename input_size input_content)
  ```

  **Реализация C:** [daux.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-880)

  Источник: [netcdf_aux.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:72061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-72061)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c76db778a1f93c33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L79132)

  **Форма вызова [`vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L79132):**

  ```lm2
  document\netcdf\netcdf\vlistexpand(input_l)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79128)

  Источник: [netcdf_vutils.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5719671dd8dbbeed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L79124)

  **Форма вызова [`vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L79124):**

  ```lm2
  document\netcdf\netcdf\vlistfirst(input_l)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-132) · [Адаптер LMX: document.lm2:79119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79119)

  Источник: [netcdf_vutils.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:79119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79119)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c6c2856cbdb1fcd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistfree`](../../docs/core_catalog/bindings/document.lm2#L79137)

  **Форма вызова [`vlistfree`](../../docs/core_catalog/bindings/document.lm2#L79137):**

  ```lm2
  document\netcdf\netcdf\vlistfree(input_l)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79128)

  Источник: [netcdf_vutils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4b8583f265ae9656).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L79142)

  **Форма вызова [`vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L79142):**

  ```lm2
  document\netcdf\netcdf\vlistfreeall(input_l)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79128)

  Источник: [netcdf_vutils.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b9a04dabbb2dc566).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistget`](../../docs/core_catalog/bindings/document.lm2#L78684)

  **Форма вызова [`vlistget`](../../docs/core_catalog/bindings/document.lm2#L78684):**

  ```lm2
  document\netcdf\netcdf\vlistget(input_l input_index)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:78677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78677)

  Источник: [netcdf_vutils.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:78677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78677)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c3dc5c0526ad8445).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L78708)

  **Форма вызова [`vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L78708):**

  ```lm2
  document\netcdf\netcdf\vlistinsert(input_l input_pos input_elem)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-145) · [Адаптер LMX: document.lm2:78700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78700)

  Источник: [netcdf_vutils.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:78700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78700)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ea16cc0be2a84f21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistnew`](../../docs/core_catalog/bindings/document.lm2#L79069)

  Вперед

  **Форма вызова [`vlistnew`](../../docs/core_catalog/bindings/document.lm2#L79069):**

  ```lm2
  document\netcdf\netcdf\vlistnew()
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:79063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79063)

  Источник: [netcdf_vutils.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:79063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79063) · [netcdf_vutils.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:79063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79063)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_24dd40c8bff6cc62).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistpush`](../../docs/core_catalog/bindings/document.lm2#L78672)

  **Форма вызова [`vlistpush`](../../docs/core_catalog/bindings/document.lm2#L78672):**

  ```lm2
  document\netcdf\netcdf\vlistpush(input_l input_elem)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-123) · [Адаптер LMX: document.lm2:78666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78666)

  Источник: [netcdf_vutils.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:78666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78666)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_926620eb57bfc2e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistremove`](../../docs/core_catalog/bindings/document.lm2#L78695)

  **Форма вызова [`vlistremove`](../../docs/core_catalog/bindings/document.lm2#L78695):**

  ```lm2
  document\netcdf\netcdf\vlistremove(input_l input_pos)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:78688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78688)

  Источник: [netcdf_vutils.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:78688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78688)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_13977f82cee124a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsappend`](../../docs/core_catalog/bindings/document.lm2#L78719)

  **Форма вызова [`vsappend`](../../docs/core_catalog/bindings/document.lm2#L78719):**

  ```lm2
  document\netcdf\netcdf\vsappend(input_vs input_elem)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:78713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78713)

  Источник: [netcdf_vutils.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:78713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78713)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fd9e4e78ff86de1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsappendn`](../../docs/core_catalog/bindings/document.lm2#L78732)

  **Форма вызова [`vsappendn`](../../docs/core_catalog/bindings/document.lm2#L78732):**

  ```lm2
  document\netcdf\netcdf\vsappendn(input_vs input_elem input_n)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-222) · [Адаптер LMX: document.lm2:78724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78724)

  Источник: [netcdf_vutils.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:78724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78724)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_87ea651f35fc039f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsclone`](../../docs/core_catalog/bindings/document.lm2#L79152)

  **Форма вызова [`vsclone`](../../docs/core_catalog/bindings/document.lm2#L79152):**

  ```lm2
  document\netcdf\netcdf\vsclone(input_vs)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:79147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79147)

  Источник: [netcdf_vutils.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:79147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79147)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6270f0a19da664c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsexpand`](../../docs/core_catalog/bindings/document.lm2#L79169)

  **Форма вызова [`vsexpand`](../../docs/core_catalog/bindings/document.lm2#L79169):**

  ```lm2
  document\netcdf\netcdf\vsexpand(input_vs)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79165)

  Источник: [netcdf_vutils.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_882244810747fdac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsextract`](../../docs/core_catalog/bindings/document.lm2#L79161)

  **Форма вызова [`vsextract`](../../docs/core_catalog/bindings/document.lm2#L79161):**

  ```lm2
  document\netcdf\netcdf\vsextract(input_vs)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:79156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79156)

  Источник: [netcdf_vutils.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:79156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2d8a083a160de61b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsfree`](../../docs/core_catalog/bindings/document.lm2#L79174)

  **Форма вызова [`vsfree`](../../docs/core_catalog/bindings/document.lm2#L79174):**

  ```lm2
  document\netcdf\netcdf\vsfree(input_vs)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79165)

  Источник: [netcdf_vutils.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79165)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_180b42b8c2548ae1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsgetp`](../../docs/core_catalog/bindings/document.lm2#L78757)

  **Форма вызова [`vsgetp`](../../docs/core_catalog/bindings/document.lm2#L78757):**

  ```lm2
  document\netcdf\netcdf\vsgetp(input_vs input_index)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:78750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78750)

  Источник: [netcdf_vutils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:78750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_db764dd8d4e55a47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L78792)

  **Форма вызова [`vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L78792):**

  ```lm2
  document\netcdf\netcdf\vsinsertn(input_vs input_pos input_s input_slen)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:78782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78782)

  Источник: [netcdf_vutils.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:78782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78782) · [netcdf_vutils.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:78782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0ac1f4db248178f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsnew`](../../docs/core_catalog/bindings/document.lm2#L79077)

  **Форма вызова [`vsnew`](../../docs/core_catalog/bindings/document.lm2#L79077):**

  ```lm2
  document\netcdf\netcdf\vsnew()
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:79072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79072)

  Источник: [netcdf_vutils.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:79072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79072)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_373ec333ed3118bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsremoven`](../../docs/core_catalog/bindings/document.lm2#L78804)

  **Форма вызова [`vsremoven`](../../docs/core_catalog/bindings/document.lm2#L78804):**

  ```lm2
  document\netcdf\netcdf\vsremoven(input_vs input_pos input_elide)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:78797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78797)

  Источник: [netcdf_vutils.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:78797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78797) · [netcdf_vutils.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:78797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78797)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_bc7e778c59af9dc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L78767)

  **Форма вызова [`vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L78767):**

  ```lm2
  document\netcdf\netcdf\vssetalloc(input_vs input_newalloc)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-339) · [Адаптер LMX: document.lm2:78761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78761)

  Источник: [netcdf_vutils.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:78761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78761) · [netcdf_vutils.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:78761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8f4e0e45c56aebfe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L78745)

  **Форма вызова [`vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L78745):**

  ```lm2
  document\netcdf\netcdf\vssetcontents(input_vs input_contents input_length)
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:78737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78737)

  Источник: [netcdf_vutils.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:78737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78737)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_fb4d22ed06793bf1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vssetlength`](../../docs/core_catalog/bindings/document.lm2#L78777)

  **Форма вызова [`vssetlength`](../../docs/core_catalog/bindings/document.lm2#L78777):**

  ```lm2
  document\netcdf\netcdf\vssetlength(input_vs input_newlen)
  ```

  <a id="worked-capi_b8767810bf7c623a"></a>
  **Пример на LMX · `vssetlength`**

  Вызовем `vssetlength` только при изменении настроек.

  ```lm2
  if: settingsChanged
      document\netcdf\netcdf\vssetlength(vs newlen)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [netcdf_vutils.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:78771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78771)

  Источник: [netcdf_vutils.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:78771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b8767810bf7c623a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

[Все группы операторов](../operators.ru.md)
