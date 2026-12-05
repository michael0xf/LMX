# Типы данных

Типы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datatypes"></a>
## Типы данных

Тип HDF5 описывает размер, порядок байтов и состав элемента: число, строку, массив или compound. Его можно построить, сравнить и использовать при передаче данных; изменяемый тип закрывают после работы.

### Синхронизация библиотеки

- `document\hdf5\H5TSmutex_acquire`
- `document\hdf5\H5TSmutex_get_attempt_count`
- `document\hdf5\H5TSmutex_release`
- `document\hdf5\H5TSset_internal_threads` — Задать num_threads внутренних потоков для распараллеливаемых операций.
- `document\hdf5\H5Tset_cset` — Задать набор символов для строкового или символьного типа.
- `document\hdf5\H5Tset_ebias` — Задать смещение экспоненты числа с плавающей точкой.
- `document\hdf5\H5Tset_fields` — Задать положения и размеры битовых полей числа с плавающей точкой.
- `document\hdf5\H5Tset_inpad` — Задать заполнение неиспользуемых битов внутри представления числа с плавающей точкой.
- `document\hdf5\H5Tset_norm` — Задать нормализацию мантиссы числа с плавающей точкой.
- `document\hdf5\H5Tset_offset` — Задать битовое смещение первого значащего бита.
- `document\hdf5\H5Tset_order` — Задать порядок байтов типа.
- `document\hdf5\H5Tset_pad` — Задать заполнение незначащих младших и старших битов.
- `document\hdf5\H5Tset_precision` — Задать точность атомарного типа.
- `document\hdf5\H5Tset_sign` — Задать способ представления знака целочисленного типа.
- `document\hdf5\H5Tset_size` — Задать полный размер типа в байтах.
- `document\hdf5\H5Tset_strpad` — Задать способ дополнения строк до заданной длины.
- `document\hdf5\H5Tset_tag` — Присвоить непрозрачному типу описательную метку ASCII.

### Создание, именование и преобразование типов

- `document\hdf5\H5Tarray_create1`
- `document\hdf5\H5Tarray_create2` — Создать тип массива, каждый элемент которого имеет тип base_id.
- `document\hdf5\H5Tclose` — Освободить тип dtype_id.
- `document\hdf5\H5Tclose_async`
- `document\hdf5\H5Tcommit1`
- `document\hdf5\H5Tcommit2` — Сохранить временный тип в файле как неизменяемый именованный тип.
- `document\hdf5\H5Tcommit_anon`
- `document\hdf5\H5Tcommit_async`
- `document\hdf5\H5Tcommitted` — Проверить, является ли dtype_id сохранённым типом или временным описанием.
- `document\hdf5\H5Tconvert` — Преобразовать nelmts элементов из типа src_id в dst_id.
- `document\hdf5\H5Tcopy` — Скопировать существующий тип данных.
- `document\hdf5\H5Tcreate` — Создать тип заданного класса и размера в байтах.
- `document\hdf5\H5Tenum_create` — Создать перечисление на основе целочисленного типа dtype_id.
- `document\hdf5\H5Tenum_insert` — Добавить элемент в тип перечисления.
- `document\hdf5\H5Tfind` — Найти функцию преобразования src_id в dst_id.
- `document\hdf5\H5Tinsert` — Добавить поле в составной тип.
- `document\hdf5\H5Tlock` — Заблокировать тип: разрешить только чтение и запретить уничтожение.
- `document\hdf5\H5Topen1`
- `document\hdf5\H5Topen2` — Открыть сохранённый тип по идентификатору файла или группы и вернуть его идентификатор.
- `document\hdf5\H5Topen_async`
- `document\hdf5\H5Tpack` — Рекурсивно убрать выравнивающие промежутки из составного типа для компактного хранения.
- `document\hdf5\H5Tregister` — Зарегистрировать функцию преобразования для конкретной пары типов или класса преобразований.
- `document\hdf5\H5Tunregister` — Удалить функцию преобразования, соответствующую заданным условиям: виду преобразования, исходному и целевому типам и функции.
- `document\hdf5\H5Tvlen_create` — Создать тип одномерного массива переменной длины с указанным типом элементов.

### Размер, состав и свойства типа

- `document\hdf5\H5Tcompiler_conv` — Проверить, выполняется ли преобразование src_id в dst_id встроенным преобразованием компилятора.
- `document\hdf5\H5Tcomplex_create` — Создать тип комплексного числа с действительной и мнимой частями.
- `document\hdf5\H5Tdecode1`
- `document\hdf5\H5Tdecode2` — Восстановить тип HDF5 из двоичного описания в буфере и вернуть его идентификатор.
- `document\hdf5\H5Tdetect_class` — Проверить, содержит ли type_id типы класса dtype_class.
- `document\hdf5\H5Tencode` — Закодировать описание типа в двоичный буфер.
- `document\hdf5\H5Tenum_nameof` — Получить имя элемента перечисления type по значению.
- `document\hdf5\H5Tenum_valueof` — Получить значение элемента перечисления dtype_id по имени.
- `document\hdf5\H5Tequal` — Проверить, обозначают ли два идентификатора одинаковый тип данных.
- `document\hdf5\H5Tflush` — Немедленно записать буферы сохранённого типа type_id на диск, сохранив данные в cache.
- `document\hdf5\H5Tget_array_dims1`
- `document\hdf5\H5Tget_array_dims2` — Получить размеры измерений типа массива в dims.
- `document\hdf5\H5Tget_array_ndims` — Получить число измерений типа массива.
- `document\hdf5\H5Tget_class` — Получить класс типа type_id.
- `document\hdf5\H5Tget_create_plist` — Получить список свойств создания типа type_id.
- `document\hdf5\H5Tget_cset` — Получить набор символов строкового типа.
- `document\hdf5\H5Tget_ebias` — Получить смещение экспоненты типа с плавающей точкой.
- `document\hdf5\H5Tget_fields` — Получить расположение битовых полей типа с плавающей точкой.
- `document\hdf5\H5Tget_inpad` — Получить способ заполнения неиспользуемых внутренних битов типа с плавающей точкой.
- `document\hdf5\H5Tget_member_class` — Получить класс типа поля составного типа.
- `document\hdf5\H5Tget_member_index` — Получить индекс поля составного типа или элемента перечисления.
- `document\hdf5\H5Tget_member_name` — Получить имя поля составного типа или элемента перечисления.
- `document\hdf5\H5Tget_member_offset` — Получить смещение поля в байтах от начала значения составного типа.
- `document\hdf5\H5Tget_member_type` — Получить тип указанного поля.
- `document\hdf5\H5Tget_member_value` — Получить значение элемента перечисления member_no.
- `document\hdf5\H5Tget_native_type` — Получить идентификатор нативного типа, эквивалентного type_id.
- `document\hdf5\H5Tget_nmembers` — Получить число полей составного типа или элементов перечисления.
- `document\hdf5\H5Tget_norm` — Получить способ нормализации мантиссы типа с плавающей точкой.
- `document\hdf5\H5Tget_offset` — Получить битовое смещение первого значимого бита.
- `document\hdf5\H5Tget_order` — Получить порядок байтов атомарного типа.
- `document\hdf5\H5Tget_pad` — Получить способы заполнения незначащих младших и старших битов.
- `document\hdf5\H5Tget_precision` — Получить точность атомарного типа или типа, основанного на атомарном: массива, перечисления или значений переменной длины.
- `document\hdf5\H5Tget_sign` — Получить способ представления знака целочисленного типа.
- `document\hdf5\H5Tget_size` — Получить размер типа в байтах. Для строк переменной длины возвращается размер указателя на строку, для типов постоянного размера — размер самого значения.
- `document\hdf5\H5Tget_strpad` — Получить способ дополнения строк до заданной длины.
- `document\hdf5\H5Tget_super` — Получить базовый тип, от которого образован указанный тип.
- `document\hdf5\H5Tget_tag` — Получить метку непрозрачного типа.
- `document\hdf5\H5Tis_variable_str` — Проверить, является ли тип строкой переменной длины.
- `document\hdf5\H5Treclaim` — Освободить буферы, выделенные для значений переменной длины.
- `document\hdf5\H5Trefresh` — Очистить буферы сохранённого типа и заново загрузить их содержимое с диска.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
