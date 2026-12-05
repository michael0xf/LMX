# Типы данных

Типы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Каталог](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

<a id="purpose-datatypes"></a>
## Типы данных

Описание примитивных и составных типов, их свойств и преобразований.

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1416)
- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1417)
- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1418)
- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1419) — Задать num_threads внутренних потоков для распараллеливаемых операций.
- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1423)
- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1424) — Создать тип массива, каждый элемент которого имеет тип base_id.
- [`document\hdf5\H5Tclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1425) — Освободить тип dtype_id.
- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1426)
- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1429)
- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1430) — Сохранить временный тип в файле как неизменяемый именованный тип.
- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1431)
- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1432)
- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1434) — Проверить, является ли dtype_id сохранённым типом или временным описанием.
- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1435) — Проверить, выполняется ли преобразование src_id в dst_id встроенным преобразованием компилятора.
- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1436) — Создать тип комплексного числа с действительной и мнимой частями.
- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1437) — Преобразовать nelmts элементов из типа src_id в dst_id.
- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1438) — Скопировать существующий тип данных.
- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1439) — Создать тип заданного класса и размера в байтах.
- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1441)
- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1442) — Восстановить тип HDF5 из двоичного описания в буфере и вернуть его идентификатор.
- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1443) — Проверить, содержит ли type_id типы класса dtype_class.
- [`document\hdf5\H5Tencode`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1444) — Закодировать описание типа в двоичный буфер.
- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1445) — Создать перечисление на основе целочисленного типа dtype_id.
- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1446) — Добавить элемент в тип перечисления.
- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1447) — Получить имя элемента перечисления type по значению.
- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1448) — Получить значение элемента перечисления dtype_id по имени.
- [`document\hdf5\H5Tequal`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1449) — Проверить, обозначают ли два идентификатора одинаковый тип данных.
- [`document\hdf5\H5Tfind`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1450) — Найти функцию преобразования src_id в dst_id.
- [`document\hdf5\H5Tflush`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1451) — Немедленно записать буферы сохранённого типа type_id на диск, сохранив данные в cache.
- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1453)
- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1454) — Получить размеры измерений типа массива в dims.
- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1455) — Получить число измерений типа массива.
- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1456) — Получить класс типа type_id.
- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1457) — Получить список свойств создания типа type_id.
- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1458) — Получить набор символов строкового типа.
- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1459) — Получить смещение экспоненты типа с плавающей точкой.
- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1460) — Получить расположение битовых полей типа с плавающей точкой.
- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1461) — Получить способ заполнения неиспользуемых внутренних битов типа с плавающей точкой.
- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1462) — Получить класс типа поля составного типа.
- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1463) — Получить индекс поля составного типа или элемента перечисления.
- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1464) — Получить имя поля составного типа или элемента перечисления.
- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1465) — Получить смещение поля в байтах от начала значения составного типа.
- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1466) — Получить тип указанного поля.
- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1467) — Получить значение элемента перечисления member_no.
- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1468) — Получить идентификатор нативного типа, эквивалентного type_id.
- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1469) — Получить число полей составного типа или элементов перечисления.
- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1470) — Получить способ нормализации мантиссы типа с плавающей точкой.
- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1471) — Получить битовое смещение первого значимого бита.
- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1472) — Получить порядок байтов атомарного типа.
- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1473) — Получить способы заполнения незначащих младших и старших битов.
- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1474) — Получить точность атомарного типа или типа, основанного на атомарном: массива, перечисления или значений переменной длины.
- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1475) — Получить способ представления знака целочисленного типа.
- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1476) — Получить размер типа в байтах. Для строк переменной длины возвращается размер указателя на строку, для типов постоянного размера — размер самого значения.
- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1477) — Получить способ дополнения строк до заданной длины.
- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1478) — Получить базовый тип, от которого образован указанный тип.
- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1479) — Получить метку непрозрачного типа.
- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1480) — Добавить поле в составной тип.
- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1481) — Проверить, является ли тип строкой переменной длины.
- [`document\hdf5\H5Tlock`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1482) — Заблокировать тип: разрешить только чтение и запретить уничтожение.
- [`document\hdf5\H5Topen1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1484)
- [`document\hdf5\H5Topen2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1485) — Открыть сохранённый тип по идентификатору файла или группы и вернуть его идентификатор.
- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1486)
- [`document\hdf5\H5Tpack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1488) — Рекурсивно убрать выравнивающие промежутки из составного типа для компактного хранения.
- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1489) — Освободить буферы, выделенные для значений переменной длины.
- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1490) — Очистить буферы сохранённого типа и заново загрузить их содержимое с диска.
- [`document\hdf5\H5Tregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1491) — Зарегистрировать функцию преобразования для конкретной пары типов или класса преобразований.
- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1492) — Задать набор символов для строкового или символьного типа.
- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1493) — Задать смещение экспоненты числа с плавающей точкой.
- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1494) — Задать положения и размеры битовых полей числа с плавающей точкой.
- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1495) — Задать заполнение неиспользуемых битов внутри представления числа с плавающей точкой.
- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1496) — Задать нормализацию мантиссы числа с плавающей точкой.
- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1497) — Задать битовое смещение первого значащего бита.
- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1498) — Задать порядок байтов типа.
- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1499) — Задать заполнение незначащих младших и старших битов.
- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1500) — Задать точность атомарного типа.
- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1501) — Задать способ представления знака целочисленного типа.
- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1502) — Задать полный размер типа в байтах.
- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1503) — Задать способ дополнения строк до заданной длины.
- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1504) — Присвоить непрозрачному типу описательную метку ASCII.
- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1505) — Удалить функцию преобразования, соответствующую заданным условиям: виду преобразования, исходному и целевому типам и функции.
- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1506) — Создать тип одномерного массива переменной длины с указанным типом элементов.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
