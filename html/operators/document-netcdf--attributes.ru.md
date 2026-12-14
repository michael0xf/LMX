# Атрибуты

Атрибуты — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L69552) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L78687) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут — именованное значение при переменной или файле. Типизированные get/put-варианты задают представление данных в памяти; копирование и переименование сохраняют отдельные операции над метаданными.

### Чтение значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ip`, `value` | Буфер, в который get_att читает значения атрибута; выбранный суффикс функции задаёт тип элементов в памяти. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L71510)

  Чтение атрибута любого type.

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Пример из документации:**

  ```c
  #define FILE_NAME "tst_vl.nc"
  #define VLEN_NAME "vlen_name"
  #define ATT_NAME "att_name"

        int ncid, typeid;
        nc_vlen_t data[DIM_LEN], data_in[DIM_LEN];
        ...

        if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
        if (nc_def_vlen(ncid, VLEN_NAME, NC_INT, &typeid)) ERR;
        ...
        if (nc_put_att(ncid, NC_GLOBAL, ATT_NAME, typeid, DIM_LEN, data)) ERR;
        if (nc_close(ncid)) ERR;

        ...
        if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
        if (nc_get_att(ncid, NC_GLOBAL, ATT_NAME, data_in)) ERR;
        ...
        if (nc_close(ncid)) ERR;
  ```

  **Форма вызова [`nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L71510):**

  ```lm2
  document\netcdf\netcdf\nc_get_att(input_ncid input_varid input_name input_ip)
  ```

  <a id="worked-capi_ec90447970c63479"></a>
  **Пример на LMX · `nc_get_att`**

  Проверим, успешно ли завершился вызов `nc_get_att`.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_get_att(ncid varid name ip)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. См. документацию по nc_get_att_string() для особого случая, когда memory должна быть явно освобождена.

  <h1>Пример</h1>

  Вот пример использования nc_get_att() из nc_test4/tst_vl.c, который создает атрибут VLEN, а затем использует nc_get_att() для его чтения.

  </details>

  **Реализация C:** [dattget.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-133)

  Источник: [dattget.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-73) · [netcdf.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-848) · [Адаптер LMX: document.lm2:71496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec90447970c63479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L71555)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L71555):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-453)

  Источник: [dattget.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-429) · [netcdf.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1206) · [Адаптер LMX: document.lm2:71542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71542)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d0bb6a1b91793fc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L71573)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L71573):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-420)

  Источник: [dattget.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-396) · [netcdf.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1199) · [Адаптер LMX: document.lm2:71560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71560)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3de94b188d5ef7d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L71611)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L71611):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-354)

  Источник: [dattget.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-330) · [netcdf.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1185) · [Адаптер LMX: document.lm2:71598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71598)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f0633a4ea3210327).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L71629)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L71629):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-387)

  Источник: [dattget.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-363) · [netcdf.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1192) · [Адаптер LMX: document.lm2:71616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec36786a402d453f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71647)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71647):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-585)

  Источник: [dattget.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-561) · [netcdf.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1227) · [Адаптер LMX: document.lm2:71634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71634)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_53c73747f21528fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71750)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71750):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-255)

  Источник: [dattget.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-231) · [netcdf.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1171) · [Адаптер LMX: document.lm2:71737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71737)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6328fb1c4aebce5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L71768)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L71768):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-321)

  Источник: [dattget.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-297) · [netcdf.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1178) · [Адаптер LMX: document.lm2:71755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71755)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a99313390cdc41d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L71732)

  nc_get_att_string_example Пример

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Пример из документации:**

  ```c
  #include <stdlib.h>
  #include <stdio.h>
  #include <string.h>

  #include <netcdf.h>

  void check(int stat) {
    if (stat != NC_NOERR) {
      printf("NetCDF error: %s\n", nc_strerror(stat));
      exit(1);
    }
  }

  int main(int argc, char ** argv) {
    int stat = 0;

    int ncid = 0;
    stat = nc_open("test.nc", NC_NOWRITE, &ncid); check(stat);

    int varid = 0;
    stat = nc_inq_varid(ncid, "variable", &varid); check(stat);

    size_t attlen = 0;
    stat = nc_inq_attlen(ncid, varid, "attribute", &attlen); check(stat);

    char **string_attr = (char**)malloc(attlen * sizeof(char*));
    memset(string_attr, 0, attlen * sizeof(char*));

    stat = nc_get_att_string(ncid, varid, "attribute", string_attr); check(stat);

    for (size_t k = 0; k < attlen; ++k) {
      printf("variable:attribute[%d] = %s\n", k, string_attr[k]);
    }

    stat = nc_free_string(attlen, string_attr); check(stat);

    free(string_attr);

    stat = nc_close(ncid); check(stat);

    return 0;
  }
  ```

  **Форма вызова [`nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L71732):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_string(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-711)

  Источник: [dattget.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-627) · [netcdf.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1157) · [Адаптер LMX: document.lm2:71718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71718)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9956775815528f87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L71537)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       int  t_len;
       char *title;

          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_attlen (ncid, NC_GLOBAL, "title", &t_len);
       if (status != NC_NOERR) handle_error(status);

       title = (char *) malloc(t_len + 1);
       status = nc_get_att_text(ncid, NC_GLOBAL, "title", title);
       if (status != NC_NOERR) handle_error(status);
       title[t_len] = '\0';
          ...
  ```

  **Форма вызова [`nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L71537):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Обработка терминаторов NULL не указана в netCDF. Программы C могут записывать атрибуты с терминатором NULL или без него. Читатель должен узнать, использовались ли терминаторы NULL, и, если нет, добавить терминатор NULL при чтении текстовых атрибутов.

  <h1>Пример</h1>

  Вот пример использования nc_get_att_text() для чтения глобального атрибута с именем title в существующем dataset netCDF с именем foo.nc.

  В этом примере мы узнаем длину атрибута, чтобы можно было выделить array, добавив 1 на случай, если потребуется терминатор NULL. Затем мы принимаем меры предосторожности, присваивая последнему элементу array значение 0, чтобы NULL завершил string. Если терминатор NULL был записан с этим атрибутом, strlen(title) покажет правильную длину (количество символов перед первым терминатором NULL).

  </details>

  **Реализация C:** [dattget.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-222)

  Источник: [dattget.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-150) · [netcdf.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1150) · [Адаптер LMX: document.lm2:71524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8ef9a8dbf6087055).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71807)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71807):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-486)

  Источник: [dattget.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-462) · [netcdf.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1906) · [Адаптер LMX: document.lm2:71794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71794)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e698beff0b16c2a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71818)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71818):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-288)

  Источник: [dattget.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-264) · [netcdf.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:71794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71794)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_febe2ac4a6da117b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71836)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71836):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-552)

  Источник: [dattget.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-528) · [netcdf.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1220) · [Адаптер LMX: document.lm2:71823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71823)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8147d1a8226717e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71855)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71855):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-618)

  Источник: [dattget.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-594) · [netcdf.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1234) · [Адаптер LMX: document.lm2:71841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_34b7c3a634759ab0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71873)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71873):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-519)

  Источник: [dattget.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-495) · [netcdf.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1213) · [Адаптер LMX: document.lm2:71860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71860)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_70e5a6c455b0500a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L79440)

  **Форма вызова [`ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L79440):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att(input_ncid input_varid input_name input_value)
  ```

  Источник: [pnetcdf.h.in:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-995) · [Адаптер LMX: document.lm2:79430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79430) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5bf26d665cbf8279).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L79485)

  **Форма вызова [`ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L79485):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1013) · [Адаптер LMX: document.lm2:79475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79475) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d1b6bfac3c6537d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L79500)

  **Форма вызова [`ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L79500):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1010) · [Адаптер LMX: document.lm2:79490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79490) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1740771b0e4394de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L79530)

  **Форма вызова [`ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L79530):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1007) · [Адаптер LMX: document.lm2:79520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79520) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea97b15686a91967).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L79569)

  **Форма вызова [`ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L79569):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1058) · [Адаптер LMX: document.lm2:79559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79559) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_26ed0cbee9afa836).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79584)

  **Форма вызова [`ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79584):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1016) · [Адаптер LMX: document.lm2:79574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79574) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80fd42f2678b8283).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79632)

  **Форма вызова [`ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79632):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1001) · [Адаптер LMX: document.lm2:79622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79622) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7dda4ae3200fccd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L79647)

  **Форма вызова [`ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L79647):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1004) · [Адаптер LMX: document.lm2:79637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79637) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_055d6cd8d81dcf88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L79470)

  **Форма вызова [`ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L79470):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-998) · [Адаптер LMX: document.lm2:79460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79460) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_045b503b18f64a36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79662)

  **Форма вызова [`ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79662):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1049) · [Адаптер LMX: document.lm2:79652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79652) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_875893ba4bb37c80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79670)

  **Форма вызова [`ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79670):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1046) · [Адаптер LMX: document.lm2:79652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79652) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4c898ce0862af804).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79685)

  **Форма вызова [`ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79685):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1055) · [Адаптер LMX: document.lm2:79675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79675) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4707be97a933ca1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79700)

  **Форма вызова [`ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79700):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1061) · [Адаптер LMX: document.lm2:79690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79690) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2447f8c699d27391).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79715)

  **Форма вызова [`ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79715):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1052) · [Адаптер LMX: document.lm2:79705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79705) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ec080dca2424f02a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Запись значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `len`, `op`, `value`, `nelems` | Исходные значения атрибута и их число. Для текстового атрибута длина задаётся в символах типа char, для численного — в элементах выбранного типа. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L71478)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L71478):**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_att(input_ncid input_varid input_name input_datatype input_len input_value input_arg7)
  ```

  **Реализация C:** [dreadonly.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-61)

  Источник: [dreadonly.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-46) · [netcdf_dispatch.h.in:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-174) · [Адаптер LMX: document.lm2:71459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71459)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_959176b3a72a5430).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L71454)

  Напишите атрибут любого type.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       static double rh_range[] = {0.0, 100.0};
       static char title[] = "example netCDF dataset";
          ...
       status = nc_open("foo.nc", NC_WRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_redef(ncid);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_put_att_double (ncid, rh_id, "valid_range",
                                   NC_DOUBLE, 2, rh_range);
       if (status != NC_NOERR) handle_error(status);
       status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                                 strlen(title), title)
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_enddef(ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L71454):**

  ```lm2
  document\netcdf\netcdf\nc_put_att(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_put_att_double_example Пример

  Вот пример использования nc_put_att_double() для добавления атрибута переменной с именем valid_range для переменной netCDF с именем rh и nc_put_att_text() для добавления глобального атрибута с именем title в существующий dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dattput.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-222)

  Источник: [dattput.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-163) · [netcdf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-843) · [Адаптер LMX: document.lm2:71436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_eebf060127c71c90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L71197)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L71197):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-460)

  Источник: [dattput.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-436) · [netcdf.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1202) · [Адаптер LMX: document.lm2:71180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71180)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dfbd7069f7a99e8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L71219)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L71219):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-426)

  Источник: [dattput.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-402) · [netcdf.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:71202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71202)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_66a0407552c51613).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L71241)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L71241):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-358)

  Источник: [dattput.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-334) · [netcdf.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1181) · [Адаптер LMX: document.lm2:71224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ee46ba28cc7dcb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L71263)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L71263):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-392)

  Источник: [dattput.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-368) · [netcdf.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1188) · [Адаптер LMX: document.lm2:71246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71246)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_605c14f0ea21384e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71285)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71285):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-596)

  Источник: [dattput.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-572) · [netcdf.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1223) · [Адаптер LMX: document.lm2:71268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71268)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_983b6ea09ddacccb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71307)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71307):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-256)

  Источник: [dattput.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-232) · [netcdf.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:71290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71290)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_036eaa37e78da882).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L71329)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L71329):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-324)

  Источник: [dattput.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-300) · [netcdf.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1174) · [Адаптер LMX: document.lm2:71312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f20388807a49f1ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L71914)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L71914):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_string(input_ncid input_varid input_name input_len input_op)
  ```

  **Реализация C:** [dattput.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-75)

  Источник: [dattput.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-48) · [netcdf.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1153) · [Адаптер LMX: document.lm2:71899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71899)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_aa640125aac65fd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L71894)

  Начать {put,get}_att

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       static double rh_range[] = {0.0, 100.0};
       static char title[] = "example netCDF dataset";
          ...
       status = nc_open("foo.nc", NC_WRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_redef(ncid);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_put_att_double (ncid, rh_id, "valid_range",
                                   NC_DOUBLE, 2, rh_range);
       if (status != NC_NOERR) handle_error(status);
       status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                                 strlen(title), title)
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_enddef(ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L71894):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  <a id="worked-capi_090a6d7088166c4a"></a>
  **Пример на LMX · `nc_put_att_text`**

  Проверим, успешно ли завершился вызов `nc_put_att_text`.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_put_att_text(ncid varid name len op)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_put_att_text_example Пример

  Вот пример использования nc_put_att_double() для добавления атрибута переменной с именем valid_range для переменной netCDF с именем rh и nc_put_att_text() для добавления глобального атрибута с именем title в существующий dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dattput.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-153)

  Источник: [dattput.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-85) · [netcdf.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:71878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71878)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_090a6d7088166c4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71352)

  Начало устаревшего, то же, что и function с заменой "_ubyte" на "_uchar".

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71352):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-494)

  Источник: [dattput.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-470) · [netcdf.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1901) · [Адаптер LMX: document.lm2:71334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7b5964304d38f6c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71365)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71365):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-290)

  Источник: [dattput.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-266) · [netcdf.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1160) · [Адаптер LMX: document.lm2:71334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_329fa4ee191b3574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71387)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71387):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-562)

  Источник: [dattput.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-538) · [netcdf.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1216) · [Адаптер LMX: document.lm2:71370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_87a553618a5233ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71409)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71409):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-631)

  Источник: [dattput.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-607) · [netcdf.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1230) · [Адаптер LMX: document.lm2:71392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6890c5a73bcbb01a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71431)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71431):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-528)

  Источник: [dattput.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-504) · [netcdf.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1209) · [Адаптер LMX: document.lm2:71414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0f56d712779c364d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L79425)

  **Форма вызова [`ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L79425):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att(input_ncid input_varid input_name input_xtype input_nelems input_value)
  ```

  Источник: [pnetcdf.h.in:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-963) · [Адаптер LMX: document.lm2:79411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79411) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8ec9eb08aaecd495).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L79205)

  **Форма вызова [`ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L79205):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-987) · [Адаптер LMX: document.lm2:79191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79191) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f0140ee0def37938).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L79224)

  **Форма вызова [`ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L79224):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-983) · [Адаптер LMX: document.lm2:79210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79210) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6dd9df466869fac7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L79243)

  **Форма вызова [`ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L79243):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-979) · [Адаптер LMX: document.lm2:79229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79229) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_caa623482c9e28f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L79262)

  **Форма вызова [`ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L79262):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1038) · [Адаптер LMX: document.lm2:79248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79248) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6cdf1a4bb1b2c804).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79281)

  **Форма вызова [`ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79281):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-991) · [Адаптер LMX: document.lm2:79267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79267) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ede3eaa28a54b8e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79300)

  **Форма вызова [`ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79300):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-971) · [Адаптер LMX: document.lm2:79286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79286) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_218d8299d9b48f08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L79319)

  **Форма вызова [`ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L79319):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-975) · [Адаптер LMX: document.lm2:79305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79305) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3983461961fa37fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L79151)

  **Форма вызова [`ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L79151):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  Источник: [pnetcdf.h.in:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-967) · [Адаптер LMX: document.lm2:79139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79139) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0dff5c4a57943f4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79338)

  **Форма вызова [`ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79338):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1026) · [Адаптер LMX: document.lm2:79324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79324) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef8dfec9877f05f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79349)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79349):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1019) · [Адаптер LMX: document.lm2:79324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79324) · [pnetcdf.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1022) · [Адаптер LMX: document.lm2:79324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79324)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_66a4a48c8069dba1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79368)

  **Форма вызова [`ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79368):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1034) · [Адаптер LMX: document.lm2:79354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79354) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a8f51d4f55b153f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79387)

  **Форма вызова [`ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79387):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1042) · [Адаптер LMX: document.lm2:79373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79373) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cce02e20ad83951a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79406)

  **Форма вызова [`ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79406):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1030) · [Адаптер LMX: document.lm2:79392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79392) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_02bd2e9a24e21ea7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Имена, типы и изменение атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `newname` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep`, `xtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | Индекс/ID, тип и длина атрибута либо новое имя при переименовании; bufsize ограничивает буфер отдельных универсальных интерфейсов. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L71019)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L71019):**

  ```lm2
  document\netcdf\netcdf\NC_RO_del_att(input_ncid input_varid input_arg3)
  ```

  **Реализация C:** [dreadonly.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-41)

  Источник: [dreadonly.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-30) · [netcdf_dispatch.h.in:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-173) · [Адаптер LMX: document.lm2:71009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71009)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5e6c2d94647a7e11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71102)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71102):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_att(input_ncid input_varid input_name input_newname)
  ```

  **Реализация C:** [dreadonly.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-25)

  Источник: [dreadonly.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-13) · [netcdf_dispatch.h.in:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-171) · [Адаптер LMX: document.lm2:71091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71091)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4e6bf0e50a261b9a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L81966)

  Возвращает метаданные атрибута заданного атрибута ID, указанного им ID 'attrid'  данной переменной, указанной его ID, 'varid'. . Возвращаемые метаданные включают имя атрибута, внешний datatype netCDF, количество элементов и pointer на его содержимое во внешнем format, т. е. в Big-Endian. Примечание. Пользователи не должны изменять содержимое, указанное argument 'name' и 'value'.

  **Форма вызова [`cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L81966):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_attr(input_hid input_varid input_attrid input_name input_xtype input_nelems input_value)
  ```

  **Реализация C:** [cdl_header_parser.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-892)

  Источник: [cdl_header_parser.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-885) · [pnetcdf.h.in:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4603) · [Адаптер LMX: document.lm2:81945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1247483f74d200c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L71145)

  Скопируйте атрибут из одного открытого файла в другой.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L71145):**

  ```lm2
  document\netcdf\netcdf\nc_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Особая задача программирования: эта function должна работать, даже если один из других файлов является файлом netcdf версии 1.0 (т. е. не HDF5). Поэтому используйте только function netcdf api верхнего уровня.

  Из документации netcdf-3: Выходной dataset netCDF должен находиться в режиме определения, если копируемый атрибут еще не существует для целевой переменной или если это приведет к увеличению существующего целевого атрибута.

  </details>

  **Реализация C:** [dcopy.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=ru#line-587)

  Источник: [dcopy.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=ru#line-565) · [netcdf.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1135) · [Адаптер LMX: document.lm2:71132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_432dc4b2bdbb89f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L71046)

  Удалить атрибут.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя.
  ::NC_EINVAL Имя не указано.
  ::NC_EPERM Файл открыт read-only.
  ::NC_ENOTINDEFINE Файл не находится в режиме определения.
  ::NC_ENOTATT Атрибут не найден.
  ::NC_EATTMETA Сбой на уровне HDF5.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
          ...
       status = nc_open("foo.nc", NC_WRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_redef(ncid);
       if (status != NC_NOERR) handle_error(status);
       status = nc_del_att(ncid, rh_id, "Units");
       if (status != NC_NOERR) handle_error(status);
       status = nc_enddef(ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L71046):**

  ```lm2
  document\netcdf\netcdf\nc_del_att(input_ncid input_varid input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function nc_del_att() удаляет атрибут netCDF из открытого dataset netCDF. Для классических format netCDF dataset должен находиться в режиме определения, чтобы удалить атрибут. В файлах netCDF-4/HDF5  атрибуты можно удалить в любое время.

  </details>

  **Реализация C:** [datt.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-177)

  Источник: [datt.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-122) · [netcdf.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1141) · [Адаптер LMX: document.lm2:71023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8b2d1b01827551b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L71713)

  Начать _att

  **Результат:** ::NC_NOERR ошибки нет.
  ::NC_EBADID некорректный ncid.
  ::NC_ENOTVAR некорректный varid.
  ::NC_EBADGRPID некорректный group ID.
  ::NC_EBADNAME некорректное имя.
  ::NC_ENOTATT attribute не найден.
  ::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
  ::NC_ENOMEM недостаточно memory.
  ::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       nc_type vr_type, t_type;
       size_t  vr_len, t_len;

          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_att (ncid, rh_id, "valid_range", &vr_type, &vr_len);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_att (ncid, NC_GLOBAL, "title", &t_type, &t_len);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L71713):**

  ```lm2
  document\netcdf\netcdf\nc_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_inq_att_example Пример

  Вот пример использования nc_inq_att() для определения type и длины переменного атрибута с именем valid_range для переменной netCDF с именем rh и глобального атрибута с именем title в существующем dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dattinq.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-86)

  Источник: [dattinq.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-17) · [netcdf.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1116) · [Адаптер LMX: document.lm2:71692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71692)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_134d1bc1992ff74a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L71594)

  nc_inq_attid_example Пример

  **Результат:** ::NC_NOERR нет ошибок.
  ::NC_EBADID плохой NCID.
  ::NC_ENOTVAR плохой вариант.
  ::NC_EBADGRPID неверная группа ID.
  ::NC_EBADNAME неправильное имя.
  ::Атрибут NC_ENOTATT не найден.
  ::NC_ENOMEM недостаточно memory.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
       ...
       printf("**** testing fill value with three other attributes...");
       {
  #define NUM_LEADERS 3
           char leader[NUM_LEADERS][NC_MAX_NAME + 1] = {"hair_length_of_strategoi",
                                                        "hair_length_of_Miltiades",
                                                        "hair_length_of_Darius_I"};
           short hair_length[NUM_LEADERS] = {3, 11, 4};
           short short_in;
           int a;

           if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
           if (nc_def_dim(ncid, DIM1_NAME, DIM1_LEN, &dimids[0])) ERR;
           if (nc_def_var(ncid, VAR_NAME, NC_BYTE, NUM_DIMS, dimids, &varid)) ERR;
           for (a = 0; a < NUM_LEADERS; a++)
              if (nc_put_att_short(ncid, varid, leader[a], NC_SHORT, 1, &hair_length[a])) ERR;
           if (nc_put_att_schar(ncid, varid, _FillValue, NC_BYTE, 1, &fill_value)) ERR;
           if (nc_close(ncid)) ERR;

           if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
           for (a = 0; a < NUM_LEADERS; a++)
           {
              ...
              if (nc_inq_attid(ncid, 0, leader[a], &attnum_in)) ERR;
              if (attnum_in != a) ERR;
           }

           if (nc_close(ncid)) ERR;
  ```

  **Форма вызова [`nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L71594):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример использования nc_inq_attid() из nc_test4/tst_vars2.c. В этом примере в файле создаются три атрибута. Затем его снова открывают и проверяют их IDs. Это будут 0, 1,  и 2 в том порядке, в котором атрибуты были записаны в файл.

  </details>

  **Реализация C:** [dattinq.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-164)

  Источник: [dattinq.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-95) · [netcdf.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1123) · [Адаптер LMX: document.lm2:71578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71578)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_df6952c08ae1e43c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L71789)

  nc_inq_attlen_example Пример

  **Результат:** ::NC_NOERR ошибки нет.
  ::NC_EBADID некорректный ncid.
  ::NC_ENOTVAR некорректный varid.
  ::NC_EBADGRPID некорректный group ID.
  ::NC_EBADNAME некорректное имя.
  ::NC_ENOTATT attribute не найден.
  ::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
  ::NC_ENOMEM недостаточно memory.
  ::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
       ...
  int
  check_attrs(int ncid, int obj)
  {
      int attid;
      int natts = 0;
      size_t len;
      nc_type type;
      char *vlstr;
      char fixstr[10];
      int x;

      ...
      if (nc_inq_attlen(ncid, obj, VSTR_ATT1_NAME, &len)) ERR_GOTO;
      if (len != 1) ERR_GOTO;
      ...
      if (nc_inq_attlen(ncid, obj, VSTR_ATT2_NAME, &len)) ERR_GOTO;
      if (len != 1) ERR_GOTO;

  ```

  **Форма вызова [`nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L71789):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  <a id="worked-capi_063563c6093871fa"></a>
  **Пример на LMX · `nc_inq_attlen`**

  Проверим, успешно ли завершился вызов `nc_inq_attlen`.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_inq_attlen(ncid varid name lenp)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_h_scalar.c, который проверяет атрибуты уже открытого файла netCDF. В этом коде проверяется длина двух атрибутов и оказывается 1.

  </details>

  **Реализация C:** [dattinq.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-424)

  Источник: [dattinq.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-366) · [netcdf.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1129) · [Адаптер LMX: document.lm2:71773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71773)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_063563c6093871fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L74804)

  nc_inq_attname_example Пример

  **Результат:** ::NC_NOERR ошибки нет.
  ::NC_EBADID некорректный ncid.
  ::NC_ENOTVAR некорректный varid.
  ::NC_EBADGRPID некорректный group ID.
  ::NC_EBADNAME некорректное имя.
  ::NC_ENOTATT attribute не найден.
  ::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
  ::NC_ENOMEM недостаточно memory.
  ::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
       ...
  #define NUM_ATTS 8
  #define ATT_MAX_NAME 25
  int
  tst_att_ordering(int cmode)
  {
     int ncid;
     char name[NUM_ATTS][ATT_MAX_NAME + 1] = {"Gc", "Gb", "Gs", "Gi", "Gf",
                                              "Gd", "Gatt-name-dashes", "Gatt.name.dots"};
     int len[NUM_ATTS] = {0, 2, 3, 3, 3, 3, 1, 1};
     signed char b[2] = {-128, 127};
     short s[3] = {-32768, 0, 32767};
     int i[3] = {42, 0, -42};
     float f[3] = {42.0, -42.0, 42.0};
     double d[3] = {420.0, -420.0, 420.0};
     int att_name_dashes = -1, att_name_dots = -2;
     char name_in[NC_MAX_NAME];
     int j;

     if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
     ...
     if (nc_put_att_text(ncid, NC_GLOBAL, name[0], len[0], NULL)) ERR;
     if (nc_put_att_schar(ncid, NC_GLOBAL, name[1], NC_BYTE, len[1], b)) ERR;
     if (nc_put_att_short(ncid, NC_GLOBAL, name[2], NC_SHORT, len[2], s)) ERR;
     if (nc_put_att_int(ncid, NC_GLOBAL, name[3], NC_INT, len[3], i)) ERR;
     if (nc_put_att_float(ncid, NC_GLOBAL, name[4], NC_FLOAT, len[4], f)) ERR;
     if (nc_put_att_double(ncid, NC_GLOBAL, name[5], NC_DOUBLE, len[5], d)) ERR;
     if (nc_put_att_int(ncid, NC_GLOBAL, name[6], NC_INT, len[6], &att_name_dashes)) ERR;
     if (nc_put_att_int(ncid, NC_GLOBAL, name[7], NC_INT, len[7], &att_name_dots)) ERR;
     if (nc_close(ncid)) ERR;

     ...
     if (nc_open(FILE_NAME, 0, &ncid)) ERR;
     for (j = 0; j < NUM_ATTS; j++)
     {
        if (nc_inq_attname(ncid, NC_GLOBAL, j, name_in)) ERR;
        if (strcmp(name_in, name[j])) ERR;
     }

     if (nc_close(ncid)) ERR;

  ```

  **Форма вызова [`nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L74804):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_atts3.c: в файл добавляется переменная каждого type с именами из array 'names'. Затем файл открывается повторно и в цикле for проверяются имена атрибутов.

  </details>

  **Реализация C:** [dattinq.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-255)

  Источник: [dattinq.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-172) · [netcdf.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1132) · [Адаптер LMX: document.lm2:74788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74788)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9f7f07c4ca4727eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L71668)

  nc_inq_atttype_example Пример

  **Результат:** ::NC_NOERR ошибки нет.
  ::NC_EBADID некорректный ncid.
  ::NC_ENOTVAR некорректный varid.
  ::NC_EBADGRPID некорректный group ID.
  ::NC_EBADNAME некорректное имя.
  ::NC_ENOTATT attribute не найден.
  ::NC_ECHAR недопустимое преобразование в NC_CHAR или из него.
  ::NC_ENOMEM недостаточно memory.
  ::NC_ERANGE выход за допустимый диапазон при преобразовании данных.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
       ...
      printf("*** Checking accessing file through netCDF-4 API...");
      {
          int ncid, varid, attid;
          nc_type type;

          if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
          ...
          if (nc_inq_atttype(ncid, NC_GLOBAL, INT_ATT_NAME, &type)) ERR;
          if (type != NC_INT) ERR;

  ```

  **Форма вызова [`nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L71668):**

  ```lm2
  document\netcdf\netcdf\nc_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_h_refs.c. В этом примере открыт файл с integer атрибутом. Его type подтвержден как NC_INT.

  </details>

  **Реализация C:** [dattinq.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-358)

  Источник: [dattinq.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-309) · [netcdf.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1126) · [Адаптер LMX: document.lm2:71652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71652)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d1e231228cbede5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71118)

  Переименуйте атрибут.

  **Результат:** ::NC_NOERR — ошибок нет.
  ::NC_EBADID — неверный ncid.
  ::NC_ENOTVAR — неверный varid.
  ::NC_EBADNAME — недопустимое имя.
  ::NC_EMAXNAME — новое имя слишком длинное.
  ::NC_EINVAL — имя или новое имя не указано.
  ::NC_ENAMEINUSE — имя уже используется.
  ::NC_EPERM — файл был открыт read-only.
  ::NC_ENOTINDEFINE — файл не находится в режиме определения.
  ::NC_ENOTATT — атрибут не найден.
  ::NC_EHDFERR — ошибка на уровне HDF5.
  ::NC_ENOMEM — недостаточно memory.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_rename_att(ncid, rh_id, "units", "Units");
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71118):**

  ```lm2
  document\netcdf\netcdf\nc_rename_att(input_ncid input_varid input_name input_newname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function nc_rename_att() изменяет имя атрибута. В классических format, если новое имя длиннее исходного, dataset netCDF должен находиться в режиме определения. В файлах netCDF-4/HDF5  атрибуты можно переименовать в любое время. Вы не можете переименовать атрибут, чтобы он имел то же имя, что и другой атрибут той же переменной.

  </details>

  **Реализация C:** [datt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-113)

  Источник: [datt.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-56) · [netcdf.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1138) · [Адаптер LMX: document.lm2:71091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71091)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dafab09c9d2a89fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L71155)

  **Результат:** 0 для успеха или -1 для неудачи.

  **Форма вызова [`ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L71155):**

  ```lm2
  document\netcdf\netcdf\ncattcopy(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  **Реализация C:** [dv2i.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1511)

  Источник: [dv2i.c:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1495) · [netcdf.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2091) · [Адаптер LMX: document.lm2:71132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8e9783c87486e1a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L71065)

  **Результат:** 1 для успеха или -1 для неудачи.

  **Форма вызова [`ncattdel`](../../docs/core_catalog/bindings/document.lm2#L71065):**

  ```lm2
  document\netcdf\netcdf\ncattdel(input_ncid input_varid input_name)
  ```

  **Реализация C:** [dv2i.c:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1604)

  Источник: [dv2i.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1590) · [netcdf.h:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2101) · [Адаптер LMX: document.lm2:71023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71023)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9d2a5e2658d08006).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L71519)

  **Результат:** 1 для успеха или -1 для неудачи.

  **Форма вызова [`ncattget`](../../docs/core_catalog/bindings/document.lm2#L71519):**

  ```lm2
  document\netcdf\netcdf\ncattget(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dv2i.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1479)

  Источник: [dv2i.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1464) · [netcdf.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2088) · [Адаптер LMX: document.lm2:71496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b57e992ea353a4f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L71687)

  **Результат:** 1 для успеха или -1 для неудачи. (Это восхитительный артефакт ушедшей эпохи программирования на C, не так ли?)

  **Форма вызова [`ncattinq`](../../docs/core_catalog/bindings/document.lm2#L71687):**

  ```lm2
  document\netcdf\netcdf\ncattinq(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  **Реализация C:** [dv2i.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1440)

  Источник: [dv2i.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1423) · [netcdf.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2085) · [Адаптер LMX: document.lm2:71673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_39f60bce86f569df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L74813)

  **Результат:** attnum в случае успеха или -1 в случае неудачи.

  **Форма вызова [`ncattname`](../../docs/core_catalog/bindings/document.lm2#L74813):**

  ```lm2
  document\netcdf\netcdf\ncattname(input_ncid input_varid input_attnum input_name)
  ```

  **Реализация C:** [dv2i.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1543)

  Источник: [dv2i.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1528) · [netcdf.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2095) · [Адаптер LMX: document.lm2:74788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74788)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7197bf271aee6b6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L71175)

  **Результат:** dimid или -1 в случае сбоя.

  **Форма вызова [`ncattput`](../../docs/core_catalog/bindings/document.lm2#L71175):**

  ```lm2
  document\netcdf\netcdf\ncattput(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dv2i.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1405)

  Источник: [dv2i.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1388) · [netcdf.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2081) · [Адаптер LMX: document.lm2:71160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71160)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_33cbc6002fe23da1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L71127)

  **Результат:** 1 для успеха или -1 для неудачи.

  **Форма вызова [`ncattrename`](../../docs/core_catalog/bindings/document.lm2#L71127):**

  ```lm2
  document\netcdf\netcdf\ncattrename(input_ncid input_varid input_name input_newname)
  ```

  **Реализация C:** [dv2i.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1574)

  Источник: [dv2i.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1559) · [netcdf.h:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2098) · [Адаптер LMX: document.lm2:71091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71091)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2aabf8533281692c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L78914)

  **Форма вызова [`ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L78914):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_attach(input_ncid input_bufsize)
  ```

  **Реализация C:** [file.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2756)

  Источник: [pnetcdf.h.in:2359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2359) · [Адаптер LMX: document.lm2:78907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78907) · [ncmpio_bput.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_bput.c&lang=ru#line-36)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d44df06b0844984f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L79186)

  Это коллективная подпрограмма. ncid_out должен находиться в режиме определения. Если имя атрибута varid_in уже существовало в varid_out, это означает перезапись атрибута в varid_out. В этом случае, если пространство, используемое атрибутом varid_in, больше, чем пространство varid_out, то этот API должен вызываться, когда файл находится в режиме определения.

  **Форма вызова [`ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L79186):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  **Реализация C:** [attribute.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-128)

  Источник: [attribute.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-121) · [pnetcdf.h.in:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-953) · [Адаптер LMX: document.lm2:79172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4dc5cedf13904416).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L79108)

  Это коллективная подпрограмма. Этот API должен вызываться в режиме определения.

  **Форма вызова [`ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L79108):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_del_att(input_ncid input_varid input_name)
  ```

  **Реализация C:** [attribute.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-363)

  Источник: [attribute.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-359) · [pnetcdf.h.in:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-960) · [Адаптер LMX: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4182c5ff9cd4987).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L79617)

  Начать _att

  **Форма вызова [`ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L79617):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  **Реализация C:** [attribute.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-23)

  Источник: [pnetcdf.h.in:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-934) · [Адаптер LMX: document.lm2:79604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79604) · [pnetcdf.h.in:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-937) · [Адаптер LMX: document.lm2:79604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bf81029f20c0b446).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L79516)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L79516):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  **Реализация C:** [attribute.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-73)

  Источник: [attribute.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-71) · [pnetcdf.h.in:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-941) · [Адаптер LMX: document.lm2:79505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79505)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5b393f524c68bdf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L79455)

  **Форма вызова [`ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L79455):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  **Реализация C:** [attribute.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-62)

  Источник: [pnetcdf.h.in:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-947) · [Адаптер LMX: document.lm2:79445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79445) · [attribute.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9c1ea272f2a3f1ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L81940)

  **Форма вызова [`ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L81940):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  **Реализация C:** [attribute.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-100)

  Источник: [pnetcdf.h.in:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-950) · [Адаптер LMX: document.lm2:81931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81931) · [attribute.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_597e9806f1e1c288).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L79599)

  **Форма вызова [`ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L79599):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  **Реализация C:** [attribute.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-51)

  Источник: [pnetcdf.h.in:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-944) · [Адаптер LMX: document.lm2:79589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79589) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4d005fc3566de7cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L79167)

  Это коллективная подпрограмма. Если новое имя длиннее старого, этот API должен быть вызван в режиме определения.

  **Форма вызова [`ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L79167):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_att(input_ncid input_varid input_name input_newname)
  ```

  **Реализация C:** [attribute.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-238)

  Источник: [attribute.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-234) · [pnetcdf.h.in:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-957) · [Адаптер LMX: document.lm2:79156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4e68fc05ebf35908).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
