# Атрибуты

Атрибуты — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.netcdf`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78686) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут — именованное значение при переменной или файле. Типизированные get/put-варианты задают представление данных в памяти; копирование и переименование сохраняют отдельные операции над метаданными.

### Чтение значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ip`, `value` | Буфер, в который get_att читает значения атрибута; выбранный суффикс функции задаёт тип элементов в памяти. |

- [`document.netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L71509)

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

  **Форма вызова [`nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L71509):**

  ```lm2
  document.netcdf\netcdf\nc_get_att(input_ncid input_varid input_name input_ip)
  ```

  <a id="worked-capi_ec90447970c63479"></a>
  **Пример на LMX · `nc_get_att`**

  Проверим, успешно ли завершился вызов `nc_get_att`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_get_att(ncid varid name ip)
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

  Источник: [dattget.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-73) · [netcdf.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-848) · [LMX adapter: document.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec90447970c63479).

  <a id="reading-method-capi_ec90447970c63479"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L71554)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L71554):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-453)

  Источник: [dattget.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-429) · [netcdf.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1206) · [LMX adapter: document.lm2:71541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71541)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d0bb6a1b91793fc7).

  <a id="reading-method-capi_d0bb6a1b91793fc7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L71572)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L71572):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-420)

  Источник: [dattget.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-396) · [netcdf.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1199) · [LMX adapter: document.lm2:71559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3de94b188d5ef7d4).

  <a id="reading-method-capi_3de94b188d5ef7d4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L71610)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L71610):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-354)

  Источник: [dattget.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-330) · [netcdf.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1185) · [LMX adapter: document.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f0633a4ea3210327).

  <a id="reading-method-capi_f0633a4ea3210327"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L71628)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L71628):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-387)

  Источник: [dattget.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-363) · [netcdf.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1192) · [LMX adapter: document.lm2:71615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec36786a402d453f).

  <a id="reading-method-capi_ec36786a402d453f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71646)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71646):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-585)

  Источник: [dattget.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-561) · [netcdf.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1227) · [LMX adapter: document.lm2:71633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71633)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_53c73747f21528fb).

  <a id="reading-method-capi_53c73747f21528fb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71749)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71749):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-255)

  Источник: [dattget.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-231) · [netcdf.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1171) · [LMX adapter: document.lm2:71736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71736)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6328fb1c4aebce5b).

  <a id="reading-method-capi_6328fb1c4aebce5b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L71767)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L71767):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-321)

  Источник: [dattget.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-297) · [netcdf.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1178) · [LMX adapter: document.lm2:71754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71754)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a99313390cdc41d8).

  <a id="reading-method-capi_a99313390cdc41d8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L71731)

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

  **Форма вызова [`nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L71731):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_string(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-711)

  Источник: [dattget.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-627) · [netcdf.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1157) · [LMX adapter: document.lm2:71717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9956775815528f87).

  <a id="reading-method-capi_9956775815528f87"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L71536)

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

  **Форма вызова [`nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L71536):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Обработка терминаторов NULL не указана в netCDF. Программы C могут записывать атрибуты с терминатором NULL или без него. Читатель должен узнать, использовались ли терминаторы NULL, и, если нет, добавить терминатор NULL при чтении текстовых атрибутов.

  <h1>Пример</h1>

  Вот пример использования nc_get_att_text() для чтения глобального атрибута с именем title в существующем dataset netCDF с именем foo.nc.

  В этом примере мы узнаем длину атрибута, чтобы можно было выделить array, добавив 1 на случай, если потребуется терминатор NULL. Затем мы принимаем меры предосторожности, присваивая последнему элементу array значение 0, чтобы NULL завершил string. Если терминатор NULL был записан с этим атрибутом, strlen(title) покажет правильную длину (количество символов перед первым терминатором NULL).

  </details>

  **Реализация C:** [dattget.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-222)

  Источник: [dattget.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-150) · [netcdf.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1150) · [LMX adapter: document.lm2:71523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8ef9a8dbf6087055).

  <a id="reading-method-capi_8ef9a8dbf6087055"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71806)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71806):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-486)

  Источник: [dattget.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-462) · [netcdf.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1906) · [LMX adapter: document.lm2:71793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e698beff0b16c2a8).

  <a id="reading-method-capi_e698beff0b16c2a8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71817)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71817):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-288)

  Источник: [dattget.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-264) · [netcdf.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1164) · [LMX adapter: document.lm2:71793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_febe2ac4a6da117b).

  <a id="reading-method-capi_febe2ac4a6da117b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71835)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71835):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-552)

  Источник: [dattget.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-528) · [netcdf.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1220) · [LMX adapter: document.lm2:71822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71822)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8147d1a8226717e6).

  <a id="reading-method-capi_8147d1a8226717e6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71854)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71854):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-618)

  Источник: [dattget.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-594) · [netcdf.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1234) · [LMX adapter: document.lm2:71840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71840)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_34b7c3a634759ab0).

  <a id="reading-method-capi_34b7c3a634759ab0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71872)

  **Результат:** ::NC_NOERR для успеха.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTVAR Неверный вариант.
  ::NC_EBADNAME Плохое имя. См. `object_name`.
  ::NC_EINVAL Недопустимые parameter.
  ::NC_ENOTATT Невозможно найти атрибут.
  ::NC_ECHAR Невозможно преобразовать в или из NC_CHAR.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_ERANGE Преобразование данных вышло за пределы допустимого диапазона.

  **Форма вызова [`nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71872):**

  ```lm2
  document.netcdf\netcdf\nc_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dattget.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-519)

  Источник: [dattget.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=ru#line-495) · [netcdf.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1213) · [LMX adapter: document.lm2:71859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_70e5a6c455b0500a).

  <a id="reading-method-capi_70e5a6c455b0500a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L79439)

  **Форма вызова [`ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L79439):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att(input_ncid input_varid input_name input_value)
  ```

  Источник: [pnetcdf.h.in:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-995) · [LMX adapter: document.lm2:79429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79429) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5bf26d665cbf8279).

  <a id="reading-method-capi_5bf26d665cbf8279"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L79484)

  **Форма вызова [`ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L79484):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1013) · [LMX adapter: document.lm2:79474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79474) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d1b6bfac3c6537d5).

  <a id="reading-method-capi_d1b6bfac3c6537d5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L79499)

  **Форма вызова [`ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L79499):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1010) · [LMX adapter: document.lm2:79489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79489) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1740771b0e4394de).

  <a id="reading-method-capi_1740771b0e4394de"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L79529)

  **Форма вызова [`ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L79529):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1007) · [LMX adapter: document.lm2:79519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79519) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ea97b15686a91967).

  <a id="reading-method-capi_ea97b15686a91967"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L79568)

  **Форма вызова [`ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L79568):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1058) · [LMX adapter: document.lm2:79558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79558) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_26ed0cbee9afa836).

  <a id="reading-method-capi_26ed0cbee9afa836"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79583)

  **Форма вызова [`ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79583):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1016) · [LMX adapter: document.lm2:79573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79573) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80fd42f2678b8283).

  <a id="reading-method-capi_80fd42f2678b8283"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79631)

  **Форма вызова [`ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79631):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1001) · [LMX adapter: document.lm2:79621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79621) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7dda4ae3200fccd4).

  <a id="reading-method-capi_7dda4ae3200fccd4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L79646)

  **Форма вызова [`ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L79646):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1004) · [LMX adapter: document.lm2:79636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79636) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_055d6cd8d81dcf88).

  <a id="reading-method-capi_055d6cd8d81dcf88"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L79469)

  **Форма вызова [`ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L79469):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-998) · [LMX adapter: document.lm2:79459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79459) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_045b503b18f64a36).

  <a id="reading-method-capi_045b503b18f64a36"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79661)

  **Форма вызова [`ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79661):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1049) · [LMX adapter: document.lm2:79651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79651) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_875893ba4bb37c80).

  <a id="reading-method-capi_875893ba4bb37c80"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79669)

  **Форма вызова [`ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79669):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1046) · [LMX adapter: document.lm2:79651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79651) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4c898ce0862af804).

  <a id="reading-method-capi_4c898ce0862af804"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79684)

  **Форма вызова [`ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79684):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1055) · [LMX adapter: document.lm2:79674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79674) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4707be97a933ca1).

  <a id="reading-method-capi_c4707be97a933ca1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79699)

  **Форма вызова [`ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79699):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1061) · [LMX adapter: document.lm2:79689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79689) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2447f8c699d27391).

  <a id="reading-method-capi_2447f8c699d27391"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79714)

  **Форма вызова [`ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79714):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  Источник: [pnetcdf.h.in:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1052) · [LMX adapter: document.lm2:79704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79704) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ec080dca2424f02a).

  <a id="reading-method-capi_ec080dca2424f02a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Запись значений атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtype`, `datatype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `len`, `op`, `value`, `nelems` | Исходные значения атрибута и их число. Для текстового атрибута длина задаётся в символах типа char, для численного — в элементах выбранного типа. |

- [`document.netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L71477)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L71477):**

  ```lm2
  document.netcdf\netcdf\NC_RO_put_att(input_ncid input_varid input_name input_datatype input_len input_value input_arg7)
  ```

  **Реализация C:** [dreadonly.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-61)

  Источник: [dreadonly.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-46) · [netcdf_dispatch.h.in:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-174) · [LMX adapter: document.lm2:71458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_959176b3a72a5430).

  <a id="reading-method-capi_959176b3a72a5430"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L71453)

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

  **Форма вызова [`nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L71453):**

  ```lm2
  document.netcdf\netcdf\nc_put_att(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_put_att_double_example Пример

  Вот пример использования nc_put_att_double() для добавления атрибута переменной с именем valid_range для переменной netCDF с именем rh и nc_put_att_text() для добавления глобального атрибута с именем title в существующий dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dattput.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-222)

  Источник: [dattput.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-163) · [netcdf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-843) · [LMX adapter: document.lm2:71435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_eebf060127c71c90).

  <a id="reading-method-capi_eebf060127c71c90"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L71196)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L71196):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-460)

  Источник: [dattput.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-436) · [netcdf.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1202) · [LMX adapter: document.lm2:71179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71179)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dfbd7069f7a99e8a).

  <a id="reading-method-capi_dfbd7069f7a99e8a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L71218)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L71218):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-426)

  Источник: [dattput.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-402) · [netcdf.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1195) · [LMX adapter: document.lm2:71201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71201)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_66a0407552c51613).

  <a id="reading-method-capi_66a0407552c51613"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L71240)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L71240):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-358)

  Источник: [dattput.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-334) · [netcdf.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1181) · [LMX adapter: document.lm2:71223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7ee46ba28cc7dcb6).

  <a id="reading-method-capi_7ee46ba28cc7dcb6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L71262)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L71262):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-392)

  Источник: [dattput.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-368) · [netcdf.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1188) · [LMX adapter: document.lm2:71245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71245)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_605c14f0ea21384e).

  <a id="reading-method-capi_605c14f0ea21384e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71284)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71284):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-596)

  Источник: [dattput.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-572) · [netcdf.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1223) · [LMX adapter: document.lm2:71267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_983b6ea09ddacccb).

  <a id="reading-method-capi_983b6ea09ddacccb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71306)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L71306):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-256)

  Источник: [dattput.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-232) · [netcdf.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1167) · [LMX adapter: document.lm2:71289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_036eaa37e78da882).

  <a id="reading-method-capi_036eaa37e78da882"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L71328)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L71328):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-324)

  Источник: [dattput.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-300) · [netcdf.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1174) · [LMX adapter: document.lm2:71311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71311)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f20388807a49f1ee).

  <a id="reading-method-capi_f20388807a49f1ee"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L71913)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L71913):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_string(input_ncid input_varid input_name input_len input_op)
  ```

  **Реализация C:** [dattput.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-75)

  Источник: [dattput.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-48) · [netcdf.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1153) · [LMX adapter: document.lm2:71898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71898)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_aa640125aac65fd6).

  <a id="reading-method-capi_aa640125aac65fd6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L71893)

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

  **Форма вызова [`nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L71893):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  <a id="worked-capi_090a6d7088166c4a"></a>
  **Пример на LMX · `nc_put_att_text`**

  Проверим, успешно ли завершился вызов `nc_put_att_text`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_put_att_text(ncid varid name len op)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_put_att_text_example Пример

  Вот пример использования nc_put_att_double() для добавления атрибута переменной с именем valid_range для переменной netCDF с именем rh и nc_put_att_text() для добавления глобального атрибута с именем title в существующий dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dattput.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-153)

  Источник: [dattput.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-85) · [netcdf.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1144) · [LMX adapter: document.lm2:71877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71877)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_090a6d7088166c4a).

  <a id="reading-method-capi_090a6d7088166c4a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71351)

  Начало устаревшего, то же, что и function с заменой "_ubyte" на "_uchar".

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L71351):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-494)

  Источник: [dattput.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-470) · [netcdf.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1901) · [LMX adapter: document.lm2:71333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71333)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7b5964304d38f6c4).

  <a id="reading-method-capi_7b5964304d38f6c4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71364)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L71364):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-290)

  Источник: [dattput.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-266) · [netcdf.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1160) · [LMX adapter: document.lm2:71333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71333)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_329fa4ee191b3574).

  <a id="reading-method-capi_329fa4ee191b3574"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71386)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L71386):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-562)

  Источник: [dattput.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-538) · [netcdf.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1216) · [LMX adapter: document.lm2:71369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71369)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_87a553618a5233ab).

  <a id="reading-method-capi_87a553618a5233ab"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71408)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L71408):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-631)

  Источник: [dattput.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-607) · [netcdf.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1230) · [LMX adapter: document.lm2:71391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6890c5a73bcbb01a).

  <a id="reading-method-capi_6890c5a73bcbb01a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71430)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Недопустимое или глобальное значение _FillValue.
  ::NC_ENOTVAR Не удалось найти вариант.
  ::NC_EBADTYPE Значение заполнения и переменная должны быть одного type.
  ::NC_ENOMEM Недостаточно memory ::NC_ELATEFILL Слишком поздно устанавливать значение заполнения.

  **Форма вызова [`nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L71430):**

  ```lm2
  document.netcdf\netcdf\nc_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dattput.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-528)

  Источник: [dattput.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=ru#line-504) · [netcdf.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1209) · [LMX adapter: document.lm2:71413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_0f56d712779c364d).

  <a id="reading-method-capi_0f56d712779c364d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L79424)

  **Форма вызова [`ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L79424):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att(input_ncid input_varid input_name input_xtype input_nelems input_value)
  ```

  Источник: [pnetcdf.h.in:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-963) · [LMX adapter: document.lm2:79410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79410) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8ec9eb08aaecd495).

  <a id="reading-method-capi_8ec9eb08aaecd495"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L79204)

  **Форма вызова [`ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L79204):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-987) · [LMX adapter: document.lm2:79190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79190) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f0140ee0def37938).

  <a id="reading-method-capi_f0140ee0def37938"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L79223)

  **Форма вызова [`ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L79223):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-983) · [LMX adapter: document.lm2:79209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79209) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6dd9df466869fac7).

  <a id="reading-method-capi_6dd9df466869fac7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L79242)

  **Форма вызова [`ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L79242):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-979) · [LMX adapter: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79228) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_caa623482c9e28f0).

  <a id="reading-method-capi_caa623482c9e28f0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L79261)

  **Форма вызова [`ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L79261):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1038) · [LMX adapter: document.lm2:79247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79247) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6cdf1a4bb1b2c804).

  <a id="reading-method-capi_6cdf1a4bb1b2c804"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79280)

  **Форма вызова [`ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L79280):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-991) · [LMX adapter: document.lm2:79266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79266) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ede3eaa28a54b8e1).

  <a id="reading-method-capi_ede3eaa28a54b8e1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79299)

  **Форма вызова [`ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L79299):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-971) · [LMX adapter: document.lm2:79285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79285) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_218d8299d9b48f08).

  <a id="reading-method-capi_218d8299d9b48f08"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L79318)

  **Форма вызова [`ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L79318):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-975) · [LMX adapter: document.lm2:79304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79304) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3983461961fa37fd).

  <a id="reading-method-capi_3983461961fa37fd"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L79150)

  **Форма вызова [`ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L79150):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  Источник: [pnetcdf.h.in:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-967) · [LMX adapter: document.lm2:79138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79138) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0dff5c4a57943f4e).

  <a id="reading-method-capi_0dff5c4a57943f4e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79337)

  **Форма вызова [`ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L79337):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1026) · [LMX adapter: document.lm2:79323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79323) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ef8dfec9877f05f9).

  <a id="reading-method-capi_ef8dfec9877f05f9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79348)

  type пропуска: uchar, ubyte, ushort, uint, long, ulonglong string.

  **Форма вызова [`ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L79348):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1019) · [LMX adapter: document.lm2:79323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79323) · [pnetcdf.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1022) · [LMX adapter: document.lm2:79323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79323)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_66a4a48c8069dba1).

  <a id="reading-method-capi_66a4a48c8069dba1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79367)

  **Форма вызова [`ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L79367):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1034) · [LMX adapter: document.lm2:79353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79353) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a8f51d4f55b153f7).

  <a id="reading-method-capi_a8f51d4f55b153f7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79386)

  **Форма вызова [`ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L79386):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1042) · [LMX adapter: document.lm2:79372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79372) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cce02e20ad83951a).

  <a id="reading-method-capi_cce02e20ad83951a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79405)

  **Форма вызова [`ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L79405):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Источник: [pnetcdf.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-1030) · [LMX adapter: document.lm2:79391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79391) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_02bd2e9a24e21ea7).

  <a id="reading-method-capi_02bd2e9a24e21ea7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Имена, типы и изменение атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name`, `newname` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep`, `xtype` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | Индекс/ID, тип и длина атрибута либо новое имя при переименовании; bufsize ограничивает буфер отдельных универсальных интерфейсов. |

- [`document.netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L71018)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L71018):**

  ```lm2
  document.netcdf\netcdf\NC_RO_del_att(input_ncid input_varid input_arg3)
  ```

  **Реализация C:** [dreadonly.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-41)

  Источник: [dreadonly.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-30) · [netcdf_dispatch.h.in:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-173) · [LMX adapter: document.lm2:71008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71008)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5e6c2d94647a7e11).

  <a id="reading-method-capi_5e6c2d94647a7e11"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71101)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71101):**

  ```lm2
  document.netcdf\netcdf\NC_RO_rename_att(input_ncid input_varid input_name input_newname)
  ```

  **Реализация C:** [dreadonly.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-25)

  Источник: [dreadonly.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-13) · [netcdf_dispatch.h.in:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-171) · [LMX adapter: document.lm2:71090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71090)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4e6bf0e50a261b9a).

  <a id="reading-method-capi_4e6bf0e50a261b9a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L81965)

  Возвращает метаданные атрибута заданного атрибута ID, указанного им ID 'attrid'  данной переменной, указанной его ID, 'varid'. . Возвращаемые метаданные включают имя атрибута, внешний datatype netCDF, количество элементов и pointer на его содержимое во внешнем format, т. е. в Big-Endian. Примечание. Пользователи не должны изменять содержимое, указанное argument 'name' и 'value'.

  **Форма вызова [`cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L81965):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_inq_attr(input_hid input_varid input_attrid input_name input_xtype input_nelems input_value)
  ```

  **Реализация C:** [cdl_header_parser.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-892)

  Источник: [cdl_header_parser.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-885) · [pnetcdf.h.in:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4603) · [LMX adapter: document.lm2:81944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1247483f74d200c0).

  <a id="reading-method-capi_1247483f74d200c0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L71144)

  Скопируйте атрибут из одного открытого файла в другой.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L71144):**

  ```lm2
  document.netcdf\netcdf\nc_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Особая задача программирования: эта function должна работать, даже если один из других файлов является файлом netcdf версии 1.0 (т. е. не HDF5). Поэтому используйте только function netcdf api верхнего уровня.

  Из документации netcdf-3: Выходной dataset netCDF должен находиться в режиме определения, если копируемый атрибут еще не существует для целевой переменной или если это приведет к увеличению существующего целевого атрибута.

  </details>

  **Реализация C:** [dcopy.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=ru#line-587)

  Источник: [dcopy.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=ru#line-565) · [netcdf.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1135) · [LMX adapter: document.lm2:71131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_432dc4b2bdbb89f9).

  <a id="reading-method-capi_432dc4b2bdbb89f9"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L71045)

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

  **Форма вызова [`nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L71045):**

  ```lm2
  document.netcdf\netcdf\nc_del_att(input_ncid input_varid input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function nc_del_att() удаляет атрибут netCDF из открытого dataset netCDF. Для классических format netCDF dataset должен находиться в режиме определения, чтобы удалить атрибут. В файлах netCDF-4/HDF5  атрибуты можно удалить в любое время.

  </details>

  **Реализация C:** [datt.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-177)

  Источник: [datt.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-122) · [netcdf.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1141) · [LMX adapter: document.lm2:71022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8b2d1b01827551b1).

  <a id="reading-method-capi_8b2d1b01827551b1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L71712)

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

  **Форма вызова [`nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L71712):**

  ```lm2
  document.netcdf\netcdf\nc_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  nc_inq_att_example Пример

  Вот пример использования nc_inq_att() для определения type и длины переменного атрибута с именем valid_range для переменной netCDF с именем rh и глобального атрибута с именем title в существующем dataset netCDF с именем foo.nc:

  </details>

  **Реализация C:** [dattinq.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-86)

  Источник: [dattinq.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-17) · [netcdf.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1116) · [LMX adapter: document.lm2:71691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71691)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_134d1bc1992ff74a).

  <a id="reading-method-capi_134d1bc1992ff74a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L71593)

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

  **Форма вызова [`nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L71593):**

  ```lm2
  document.netcdf\netcdf\nc_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример использования nc_inq_attid() из nc_test4/tst_vars2.c. В этом примере в файле создаются три атрибута. Затем его снова открывают и проверяют их IDs. Это будут 0, 1,  и 2 в том порядке, в котором атрибуты были записаны в файл.

  </details>

  **Реализация C:** [dattinq.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-164)

  Источник: [dattinq.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-95) · [netcdf.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1123) · [LMX adapter: document.lm2:71577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71577)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_df6952c08ae1e43c).

  <a id="reading-method-capi_df6952c08ae1e43c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L71788)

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

  **Форма вызова [`nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L71788):**

  ```lm2
  document.netcdf\netcdf\nc_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  <a id="worked-capi_063563c6093871fa"></a>
  **Пример на LMX · `nc_inq_attlen`**

  Проверим, успешно ли завершился вызов `nc_inq_attlen`.

  ```lm2
  int:
      status := document.netcdf\netcdf\nc_inq_attlen(ncid varid name lenp)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_h_scalar.c, который проверяет атрибуты уже открытого файла netCDF. В этом коде проверяется длина двух атрибутов и оказывается 1.

  </details>

  **Реализация C:** [dattinq.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-424)

  Источник: [dattinq.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-366) · [netcdf.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1129) · [LMX adapter: document.lm2:71772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71772)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_063563c6093871fa).

  <a id="reading-method-capi_063563c6093871fa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L74803)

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

  **Форма вызова [`nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L74803):**

  ```lm2
  document.netcdf\netcdf\nc_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_atts3.c: в файл добавляется переменная каждого type с именами из array 'names'. Затем файл открывается повторно и в цикле for проверяются имена атрибутов.

  </details>

  **Реализация C:** [dattinq.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-255)

  Источник: [dattinq.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-172) · [netcdf.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1132) · [LMX adapter: document.lm2:74787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9f7f07c4ca4727eb).

  <a id="reading-method-capi_9f7f07c4ca4727eb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L71667)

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

  **Форма вызова [`nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L71667):**

  ```lm2
  document.netcdf\netcdf\nc_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_h_refs.c. В этом примере открыт файл с integer атрибутом. Его type подтвержден как NC_INT.

  </details>

  **Реализация C:** [dattinq.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-358)

  Источник: [dattinq.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-309) · [netcdf.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1126) · [LMX adapter: document.lm2:71651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71651)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d1e231228cbede5c).

  <a id="reading-method-capi_d1e231228cbede5c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71117)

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

  **Форма вызова [`nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71117):**

  ```lm2
  document.netcdf\netcdf\nc_rename_att(input_ncid input_varid input_name input_newname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function nc_rename_att() изменяет имя атрибута. В классических format, если новое имя длиннее исходного, dataset netCDF должен находиться в режиме определения. В файлах netCDF-4/HDF5  атрибуты можно переименовать в любое время. Вы не можете переименовать атрибут, чтобы он имел то же имя, что и другой атрибут той же переменной.

  </details>

  **Реализация C:** [datt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-113)

  Источник: [datt.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=ru#line-56) · [netcdf.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1138) · [LMX adapter: document.lm2:71090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71090)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_dafab09c9d2a89fb).

  <a id="reading-method-capi_dafab09c9d2a89fb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L71154)

  **Результат:** 0 для успеха или -1 для неудачи.

  **Форма вызова [`ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L71154):**

  ```lm2
  document.netcdf\netcdf\ncattcopy(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  **Реализация C:** [dv2i.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1511)

  Источник: [dv2i.c:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1495) · [netcdf.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2091) · [LMX adapter: document.lm2:71131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71131)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8e9783c87486e1a2).

  <a id="reading-method-capi_8e9783c87486e1a2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L71064)

  **Результат:** 1 для успеха или -1 для неудачи.

  **Форма вызова [`ncattdel`](../../docs/core_catalog/bindings/document.lm2#L71064):**

  ```lm2
  document.netcdf\netcdf\ncattdel(input_ncid input_varid input_name)
  ```

  **Реализация C:** [dv2i.c:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1604)

  Источник: [dv2i.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1590) · [netcdf.h:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2101) · [LMX adapter: document.lm2:71022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71022)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9d2a5e2658d08006).

  <a id="reading-method-capi_9d2a5e2658d08006"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L71518)

  **Результат:** 1 для успеха или -1 для неудачи.

  **Форма вызова [`ncattget`](../../docs/core_catalog/bindings/document.lm2#L71518):**

  ```lm2
  document.netcdf\netcdf\ncattget(input_ncid input_varid input_name input_ip)
  ```

  **Реализация C:** [dv2i.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1479)

  Источник: [dv2i.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1464) · [netcdf.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2088) · [LMX adapter: document.lm2:71495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b57e992ea353a4f4).

  <a id="reading-method-capi_b57e992ea353a4f4"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L71686)

  **Результат:** 1 для успеха или -1 для неудачи. (Это восхитительный артефакт ушедшей эпохи программирования на C, не так ли?)

  **Форма вызова [`ncattinq`](../../docs/core_catalog/bindings/document.lm2#L71686):**

  ```lm2
  document.netcdf\netcdf\ncattinq(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  **Реализация C:** [dv2i.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1440)

  Источник: [dv2i.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1423) · [netcdf.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2085) · [LMX adapter: document.lm2:71672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71672)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_39f60bce86f569df).

  <a id="reading-method-capi_39f60bce86f569df"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L74812)

  **Результат:** attnum в случае успеха или -1 в случае неудачи.

  **Форма вызова [`ncattname`](../../docs/core_catalog/bindings/document.lm2#L74812):**

  ```lm2
  document.netcdf\netcdf\ncattname(input_ncid input_varid input_attnum input_name)
  ```

  **Реализация C:** [dv2i.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1543)

  Источник: [dv2i.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1528) · [netcdf.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2095) · [LMX adapter: document.lm2:74787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_7197bf271aee6b6a).

  <a id="reading-method-capi_7197bf271aee6b6a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L71174)

  **Результат:** dimid или -1 в случае сбоя.

  **Форма вызова [`ncattput`](../../docs/core_catalog/bindings/document.lm2#L71174):**

  ```lm2
  document.netcdf\netcdf\ncattput(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **Реализация C:** [dv2i.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1405)

  Источник: [dv2i.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1388) · [netcdf.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2081) · [LMX adapter: document.lm2:71159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_33cbc6002fe23da1).

  <a id="reading-method-capi_33cbc6002fe23da1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L71126)

  **Результат:** 1 для успеха или -1 для неудачи.

  **Форма вызова [`ncattrename`](../../docs/core_catalog/bindings/document.lm2#L71126):**

  ```lm2
  document.netcdf\netcdf\ncattrename(input_ncid input_varid input_name input_newname)
  ```

  **Реализация C:** [dv2i.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1574)

  Источник: [dv2i.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1559) · [netcdf.h:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2098) · [LMX adapter: document.lm2:71090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-71090)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2aabf8533281692c).

  <a id="reading-method-capi_2aabf8533281692c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L78913)

  **Форма вызова [`ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L78913):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_buffer_attach(input_ncid input_bufsize)
  ```

  **Реализация C:** [file.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2756)

  Источник: [pnetcdf.h.in:2359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2359) · [LMX adapter: document.lm2:78906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78906) · [ncmpio_bput.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_bput.c&lang=ru#line-36)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_d44df06b0844984f).

  <a id="reading-method-capi_d44df06b0844984f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L79185)

  Это коллективная подпрограмма. ncid_out должен находиться в режиме определения. Если имя атрибута varid_in уже существовало в varid_out, это означает перезапись атрибута в varid_out. В этом случае, если пространство, используемое атрибутом varid_in, больше, чем пространство varid_out, то этот API должен вызываться, когда файл находится в режиме определения.

  **Форма вызова [`ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L79185):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  **Реализация C:** [attribute.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-128)

  Источник: [attribute.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-121) · [pnetcdf.h.in:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-953) · [LMX adapter: document.lm2:79171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4dc5cedf13904416).

  <a id="reading-method-capi_4dc5cedf13904416"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L79107)

  Это коллективная подпрограмма. Этот API должен вызываться в режиме определения.

  **Форма вызова [`ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L79107):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_del_att(input_ncid input_varid input_name)
  ```

  **Реализация C:** [attribute.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-363)

  Источник: [attribute.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-359) · [pnetcdf.h.in:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-960) · [LMX adapter: document.lm2:79098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79098)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c4182c5ff9cd4987).

  <a id="reading-method-capi_c4182c5ff9cd4987"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L79616)

  Начать _att

  **Форма вызова [`ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L79616):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  **Реализация C:** [attribute.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-23)

  Источник: [pnetcdf.h.in:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-934) · [LMX adapter: document.lm2:79603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79603) · [pnetcdf.h.in:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-937) · [LMX adapter: document.lm2:79603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79603)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bf81029f20c0b446).

  <a id="reading-method-capi_bf81029f20c0b446"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L79515)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L79515):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  **Реализация C:** [attribute.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-73)

  Источник: [attribute.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-71) · [pnetcdf.h.in:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-941) · [LMX adapter: document.lm2:79504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79504)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5b393f524c68bdf7).

  <a id="reading-method-capi_5b393f524c68bdf7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L79454)

  **Форма вызова [`ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L79454):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  **Реализация C:** [attribute.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-62)

  Источник: [pnetcdf.h.in:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-947) · [LMX adapter: document.lm2:79444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79444) · [attribute.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_9c1ea272f2a3f1ec).

  <a id="reading-method-capi_9c1ea272f2a3f1ec"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L81939)

  **Форма вызова [`ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L81939):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  **Реализация C:** [attribute.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-100)

  Источник: [pnetcdf.h.in:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-950) · [LMX adapter: document.lm2:81930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-81930) · [attribute.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_597e9806f1e1c288).

  <a id="reading-method-capi_597e9806f1e1c288"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L79598)

  **Форма вызова [`ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L79598):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  **Реализация C:** [attribute.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-51)

  Источник: [pnetcdf.h.in:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-944) · [LMX adapter: document.lm2:79588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79588) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/b3779d61374cc577839b953c13140cbf3e52ae86/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4d005fc3566de7cf).

  <a id="reading-method-capi_4d005fc3566de7cf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L79166)

  Это коллективная подпрограмма. Если новое имя длиннее старого, этот API должен быть вызван в режиме определения.

  **Форма вызова [`ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L79166):**

  ```lm2
  document.netcdf\pnetcdf\ncmpi_rename_att(input_ncid input_varid input_name input_newname)
  ```

  **Реализация C:** [attribute.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-238)

  Источник: [attribute.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=ru#line-234) · [pnetcdf.h.in:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-957) · [LMX adapter: document.lm2:79155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-79155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4e68fc05ebf35908).

  <a id="reading-method-capi_4e68fc05ebf35908"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
