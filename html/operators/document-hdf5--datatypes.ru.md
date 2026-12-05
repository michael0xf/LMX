# Типы данных

Типы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datatypes"></a>
## Типы данных

Тип HDF5 описывает размер, порядок байтов и состав элемента: число, строку, массив или compound. Его можно построить, сравнить и использовать при передаче данных; изменяемый тип закрывают после работы.

### Параметры типов и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `size`, `prec`, `offset`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `lock_count`, `acquired`, `count`, `num_threads` | Состояние блокировки H5TS: число захватов, признак успешного получения и количество потоков. |

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21556)
- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21569)
- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21581)
- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21593) — Задать num_threads внутренних потоков для распараллеливаемых операций.
- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22435) — Задать набор символов для строкового или символьного типа.
- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22448) — Задать смещение экспоненты числа с плавающей точкой.
- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22461) — Задать положения и размеры битовых полей числа с плавающей точкой.
- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22478) — Задать заполнение неиспользуемых битов внутри представления числа с плавающей точкой.
- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22491) — Задать нормализацию мантиссы числа с плавающей точкой.
- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22504) — Задать битовое смещение первого значащего бита.
- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22517) — Задать порядок байтов типа.
- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22530) — Задать заполнение незначащих младших и старших битов.
- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22544) — Задать точность атомарного типа.
- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22557) — Задать способ представления знака целочисленного типа.
- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22570) — Задать полный размер типа в байтах.
- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22583) — Задать способ дополнения строк до заданной длины.
- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22596) — Присвоить непрозрачному типу описательную метку ASCII.

### Создание, именование и преобразование типов

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `base_id`, `member_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `lcpl_id`, `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `size`, `offset` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `name`, `ndims`, `dim`, `member_id`, `parent_id`, `value` | Размерности array-типа, номер/имя поля compound либо имя и значение enum. Два type IDs задают сравниваемые типы. |
| `src_id`, `dst_id`, `pers`, `func`, `nelmts`, `buf`, `background`, `pcdata` | Исходный/целевой тип преобразования, число элементов и изменяемый буфер. Background предоставляет дополнительную память; func/pcdata задают зарегистрированный конвертер и его состояние. |

- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21605)
- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21620) — Создать тип массива, каждый элемент которого имеет тип base_id.
- [`document\hdf5\H5Tclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21634) — Освободить тип dtype_id.
- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21646)
- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21662)
- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21676) — Сохранить временный тип в файле как неизменяемый именованный тип.
- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21693)
- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21708)
- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21729) — Проверить, является ли dtype_id сохранённым типом или временным описанием.
- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21766) — Преобразовать nelmts элементов из типа src_id в dst_id.
- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21783) — Скопировать существующий тип данных.
- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21795) — Создать тип заданного класса и размера в байтах.
- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21860) — Создать перечисление на основе целочисленного типа dtype_id.
- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21872) — Добавить элемент в тип перечисления.
- [`document\hdf5\H5Tfind`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21928) — Найти функцию преобразования src_id в dst_id.
- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22296) — Добавить поле в составной тип.
- [`document\hdf5\H5Tlock`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22323) — Заблокировать тип: разрешить только чтение и запретить уничтожение.
- [`document\hdf5\H5Topen1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22335)
- [`document\hdf5\H5Topen2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22348) — Открыть сохранённый тип по идентификатору файла или группы и вернуть его идентификатор.
- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22362)
- [`document\hdf5\H5Tpack`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22380) — Рекурсивно убрать выравнивающие промежутки из составного типа для компактного хранения.
- [`document\hdf5\H5Tregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22419) — Зарегистрировать функцию преобразования для конкретной пары типов или класса преобразований.
- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22609) — Удалить функцию преобразования, соответствующую заданным условиям: виду преобразования, исходному и целевому типам и функции.
- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22625) — Создать тип одномерного массива переменной длины с указанным типом элементов.

### Размер, состав и свойства типа

| Аргументы | Назначение и использование |
| --- | --- |
| `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `membno`, `name`, `value`, `dims`, `type1_id`, `type2_id` | Размерности array-типа, номер/имя поля compound либо имя и значение enum. Два type IDs задают сравниваемые типы. |

- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21741) — Проверить, выполняется ли преобразование src_id в dst_id встроенным преобразованием компилятора.
- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21754) — Создать тип комплексного числа с действительной и мнимой частями.
- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21808)
- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21820) — Восстановить тип HDF5 из двоичного описания в буфере и вернуть его идентификатор.
- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21833) — Проверить, содержит ли type_id типы класса dtype_class.
- [`document\hdf5\H5Tencode`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21846) — Закодировать описание типа в двоичный буфер.
- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21886) — Получить имя элемента перечисления type по значению.
- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21901) — Получить значение элемента перечисления dtype_id по имени.
- [`document\hdf5\H5Tequal`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21915) — Проверить, обозначают ли два идентификатора одинаковый тип данных.
- [`document\hdf5\H5Tflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21942) — Немедленно записать буферы сохранённого типа type_id на диск, сохранив данные в cache.
- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21954)
- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21968) — Получить размеры измерений типа массива в dims.
- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21981) — Получить число измерений типа массива.
- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21993) — Получить класс типа type_id.
- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22005) — Получить список свойств создания типа type_id.
- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22017) — Получить набор символов строкового типа.
- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22029) — Получить смещение экспоненты типа с плавающей точкой.
- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22041) — Получить расположение битовых полей типа с плавающей точкой.
- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22058) — Получить способ заполнения неиспользуемых внутренних битов типа с плавающей точкой.
- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22070) — Получить класс типа поля составного типа.
- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22083) — Получить индекс поля составного типа или элемента перечисления.
- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22096) — Получить имя поля составного типа или элемента перечисления.
- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22109) — Получить смещение поля в байтах от начала значения составного типа.
- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22122) — Получить тип указанного поля.
- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22135) — Получить значение элемента перечисления member_no.
- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22149) — Получить идентификатор нативного типа, эквивалентного type_id.
- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22162) — Получить число полей составного типа или элементов перечисления.
- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22174) — Получить способ нормализации мантиссы типа с плавающей точкой.
- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22186) — Получить битовое смещение первого значимого бита.
- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22198) — Получить порядок байтов атомарного типа.
- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22210) — Получить способы заполнения незначащих младших и старших битов.
- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22224) — Получить точность атомарного типа или типа, основанного на атомарном: массива, перечисления или значений переменной длины.
- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22236) — Получить способ представления знака целочисленного типа.
- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22248) — Получить размер типа в байтах. Для строк переменной длины возвращается размер указателя на строку, для типов постоянного размера — размер самого значения.
- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22260) — Получить способ дополнения строк до заданной длины.
- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22272) — Получить базовый тип, от которого образован указанный тип.
- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22284) — Получить метку непрозрачного типа.
- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22311) — Проверить, является ли тип строкой переменной длины.
- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22392) — Освободить буферы, выделенные для значений переменной длины.
- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L22407) — Очистить буферы сохранённого типа и заново загрузить их содержимое с диска.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
