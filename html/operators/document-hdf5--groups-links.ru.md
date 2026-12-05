# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-groups-links"></a>
## Группы, ссылки и объекты

Группы образуют иерархию имён. Link связывает имя с объектом или внешней целью; object-методы получают сведения об общей цели, независимо от конкретного пути к ней.

### Создание и обход групп

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `gapl_id`, `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `ginfo`, `idx`, `idx_type`, `order`, `n`, `buf`, `size`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12859) — Освободить ресурсы группы, открытой через H5Gcreate или H5Gopen.
- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12871)
- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12887)
- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12901) — Создать группу в файле.
- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12917)
- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12931)
- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12951) — Немедленно записать буферы группы на диск, сохранив данные в cache.
- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12963)
- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12978) — Получить список свойств создания группы group_id.
- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L12990) — Получить сведения о группе в области loc_id.
- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13003)
- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13020) — Получить сведения о группе, выбранной по позиции в индексе.
- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13038)
- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13060) — Получить сведения о группе name в области loc_id.
- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13075)
- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13094)
- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13109)
- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13122)
- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13137)
- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13152)
- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13165)
- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13181)
- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13196)
- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13212)
- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13226)
- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13241)
- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13254) — Открыть существующую группу name в области loc_id.
- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13268)
- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13286) — Очистить буферы группы и сразу загрузить обновлённые данные с диска.
- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13298)
- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13312)
- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24477) — Освободить неиспользуемую память средствами сборки мусора HDF5.
- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24488) — Получить текущие размеры списков свободной памяти разных видов.
- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24503) — Получить основной, дополнительный и выпускной номера версии подключённой HDF5.

### Имена и связи

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `did`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13784) — Получить текущие размеры набора did в cur_dims.
- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13797) — Получить выбранные данные из набора.
- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13813) — Получить размер типа данных набора did.
- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14628) — Скопировать ссылку src_name из области src_loc_id в dst_loc_id.
- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14645) — Создать внешнюю ссылку.
- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14662) — Создать жёсткую ссылку на существующий объект файла HDF5.
- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14679)
- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14700) — Создать мягкую ссылку на объект файла HDF5.
- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14716)
- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14736) — Создать в link_loc_id ссылку link_name пользовательского типа link_type с данными udata.
- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14754) — Удалить ссылку name из области loc_id.
- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14768)
- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14786) — Удалить n-ю ссылку группы согласно индексу index и порядку order.
- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14803)
- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14824) — Проверить наличие ссылки name в области loc_id.
- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14838)
- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14857)
- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14872) — Получить сведения о ссылке в linfo.
- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14887)
- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14905) — Получить метаданные ссылки группы, выбранной по индексу и порядку обхода.
- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14923) — Получить имя n-й ссылки группы по индексу idx_type и порядку order.
- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14942) — Получить значение ссылки name.
- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14958) — Получить значение n-й ссылки группы по индексу index и порядку order.
- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14977) — Проверить, зарегистрирован ли пользовательский класс ссылок.
- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14989)
- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15006) — Обойти ссылки файла или группы group_id по индексу idx_type, вызывая op для каждой ссылки.
- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15023)
- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15044)
- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15063) — Обойти ссылки группы loc_id и group_name по индексу idx_type, вызывая op для каждой ссылки.
- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15082) — Переместить ссылку внутри файла HDF5.
- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15099)
- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15111) — Декодировать сведения о внешней ссылке из буфера ext_linkval, полученного через H5Lget_val.
- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15127) — Отменить регистрацию пользовательского класса ссылок, запрещая их обход, запросы и перемещение.
- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15139)
- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15155)
- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15171)
- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15189)

### Сведения и операции над объектами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15528) — Проверить, запрещена ли запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15541) — Закрыть группу, набор или именованный тип object_id.
- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15553)
- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15569) — Скопировать группу, набор или сохранённый тип src_name из src_loc_id в dst_loc_id.
- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15586)
- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15607) — Уменьшить счётчик жёстких ссылок на объект.
- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15619) — Запретить запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15631) — Разрешить запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15643) — Проверить, указывает ли ссылка name в loc_id на существующий объект HDF5.
- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15657) — Немедленно записать буферы объекта на диск, сохранив данные в cache.
- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15669)
- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15685) — Получить комментарий объекта в буфер comment.
- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15699) — Получить комментарий именованного объекта в буфер comment.
- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15715)
- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15728)
- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15742) — Получить метаданные объекта loc_id в oinfo.
- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15756)
- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15774)
- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15793) — Получить метаданные объекта, выбранного в группе loc_id и group_name по индексу idx_type, порядку order и позиции n.
- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15812)
- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15827)
- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15843) — Получить метаданные объекта loc_id и name в структуру oinfo типа H5O_info2_t.
- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15859)
- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15879) — Получить сведения о файловом представлении объекта loc_id.
- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15893) — Получить сведения о файловом представлении объекта, выбранного в группе по индексу, порядку и позиции n.
- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15912) — Получить сведения о файловом представлении объекта loc_id и name.
- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15928) — Увеличить счётчик жёстких ссылок на объект.
- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15940) — Создать жёсткую ссылку new_link_name в new_loc_id на объект object_id.
- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15956) — Открыть группу, набор или именованный тип по области loc_id и пути name.
- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15970)
- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L15988)
- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16001) — Открыть n-й объект группы loc_id и group_name.
- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16018)
- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16039) — Открыть объект по loc_id и токену token.
- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16052) — Очистить буферы объекта и сразу загрузить обновлённые данные с диска.
- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16064)
- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16080) — Задать комментарий объекта из строки comment.
- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16093) — Задать комментарий именованного объекта из строки comment.
- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16108) — Сравнить токены объектов token1 и token2 для файла или группы loc_id.
- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16123) — Восстановить токен объекта из строки token_str для области loc_id.
- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16137) — Сериализовать токен объекта token области loc_id в строку token_str.
- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16151)
- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16167)
- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16184)
- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16201)
- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16219)
- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L16238)
- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24541) — Инициализировать HDF5.

### Короткие операции с атрибутами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13841) — Проверить наличие атрибута name у объекта loc_id.
- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13867) — Прочитать атрибут attr_name в представлении типа mem_type_id.
- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13883) — Прочитать атрибут attr_name объекта obj_name как char.
- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13898) — Прочитать атрибут attr_name объекта obj_name как double.
- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13913) — Прочитать атрибут attr_name объекта obj_name как float.
- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13928) — Получить сведения об атрибуте attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13945) — Прочитать атрибут attr_name объекта obj_name как int.
- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13960) — Прочитать атрибут attr_name объекта obj_name как long.
- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13975) — Прочитать атрибут объекта, заданного loc_id и obj_name, как long long.
- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13990) — Получить число измерений атрибута attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14005) — Прочитать атрибут attr_name объекта obj_name как short.
- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14020) — Прочитать строковый атрибут attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14035) — Прочитать атрибут attr_name объекта obj_name как unsigned char.
- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14050) — Прочитать атрибут attr_name объекта obj_name как unsigned int.
- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14065) — Прочитать атрибут attr_name объекта obj_name как `unsigned long long`.
- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14080) — Прочитать атрибут attr_name объекта obj_name как unsigned long.
- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14095) — Прочитать атрибут attr_name объекта obj_name как unsigned short.
- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14408) — Создать и записать атрибут char с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14424) — Создать и записать атрибут double с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14440) — Создать и записать атрибут float с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14456) — Создать и записать атрибут int с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14472) — Создать и записать атрибут long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14488) — Создать и записать атрибут long long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14504) — Создать и записать атрибут short с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14520) — Создать и записать строковый атрибут attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14535) — Создать и записать атрибут unsigned char с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14551) — Создать и записать атрибут unsigned int с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14567) — Создать и записать атрибут `unsigned long long` с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14583) — Создать и записать атрибут unsigned long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14599) — Создать и записать атрибут unsigned short с именем attr_name у объекта obj_name.

### Ссылки на объекты и области

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | HDF5 reference на объект, атрибут или область. Ref_type задаёт вид ссылки; src/dst используются при копировании, две ref — при сравнении, access lists — при открытии цели. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20288) — Скопировать ссылку из src_ref_ptr в dst_ref_ptr.
- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20301)
- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20317) — Создать ссылку на атрибут attr_name объекта name в области loc_id.
- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20333) — Создать ссылку на объект name в области loc_id.
- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20348) — Создать ссылку на область space_id внутри объекта name в loc_id.
- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20364)
- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20378)
- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20393)
- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20405) — Проверить, указывают ли две ссылки на один объект, область или атрибут.
- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20418) — Получить имя атрибута по ссылке ref_ptr.
- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20432) — Получить имя файла по ссылке ref_ptr на объект, область или атрибут.
- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20446) — Получить имя объекта по ссылке ref; loc_id задаёт содержащий ссылку файл.
- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20462) — Получить имя объекта по ссылке ref_ptr на объект, область или атрибут.
- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20477)
- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20491) — Получить тип объекта, на который указывает ссылка.
- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20506) — Получить тип объекта, на который указывает ссылка.
- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20520) — Скопировать область данных набора по ссылке ref и восстановить в копии указанную ссылкой выборку.
- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20534) — Получить тип ссылки.
- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20546) — Открыть атрибут HDF5 по ссылке.
- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20560)
- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20578) — Открыть объект HDF5 по ссылке.
- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20592)
- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20610) — Скопировать область данных набора по ссылке ref_ptr и восстановить в копии указанную ссылкой выборку.
- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L20624)
- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L24552) — Изменить размер существующего буфера.

### Короткие операции с данными и типами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name`, `name`, `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `buf` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13826) — Создать текстовое описание типа данных HDF5.
- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L13854) — Проверить наличие набора name в группе loc_id.
- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14110) — Получить сведения о наборе dset_name объекта loc_id.
- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14126) — Получить число измерений набора dset_name объекта loc_id.
- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14140) — Создать и записать набор dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14157) — Создать и записать набор char с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14173) — Создать и записать набор double с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14189) — Создать и записать набор float с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14205) — Создать и записать набор int с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14221) — Создать и записать набор long с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14237) — Создать и записать набор short с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14253) — Создать и записать строковый набор dset_name у объекта loc_id.
- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14267) — Открыть образ файла HDF5 в памяти по адресу buf_ptr размером buf_size.
- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14281) — Проверить действительность пути path относительно объекта loc_id.
- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14295) — Прочитать набор dset_name объекта loc_id.
- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14310) — Прочитать набор dset_name объекта loc_id как char.
- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14324) — Прочитать набор dset_name объекта loc_id как double.
- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14338) — Прочитать набор dset_name объекта loc_id как float.
- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14352) — Прочитать набор dset_name объекта loc_id как int.
- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14366) — Прочитать набор dset_name объекта loc_id как long.
- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14380) — Прочитать набор dset_name объекта loc_id как short.
- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14394) — Прочитать строковый набор dset_name объекта loc_id.
- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L14615) — Создать тип данных HDF5 по текстовому описанию.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
