# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L50922) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L72872) — Освободить ресурсы группы, открытой через H5Gcreate или H5Gopen.
- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L72873)
- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L72874)
- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L72875) — Создать группу в файле.
- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L72876)
- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L72877)
- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L72878) — Немедленно записать буферы группы на диск, сохранив данные в cache.
- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L72879)
- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L72880) — Получить список свойств создания группы group_id.
- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L72881) — Получить сведения о группе в области loc_id.
- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L72882)
- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72883) — Получить сведения о группе, выбранной по позиции в индексе.
- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L72884)
- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L72885) — Получить сведения о группе name в области loc_id.
- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L72886)
- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L72887)
- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L72888)
- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L72889)
- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72890)
- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72891)
- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L72892)
- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L72893)
- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L72894)
- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L72895)
- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L72896)
- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L72897)
- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L72898) — Открыть существующую группу name в области loc_id.
- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L72899)
- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L72900) — Очистить буферы группы и сразу загрузить обновлённые данные с диска.
- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L72901)
- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L72902)
- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L73646) — Освободить неиспользуемую память средствами сборки мусора HDF5.
- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L73647) — Получить текущие размеры списков свободной памяти разных видов.
- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L73648) — Получить основной, дополнительный и выпускной номера версии подключённой HDF5.

### Имена и связи

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `did`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L72925) — Получить текущие размеры набора did в cur_dims.
- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L72926) — Получить выбранные данные из набора.
- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L72927) — Получить размер типа данных набора did.
- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L72981) — Скопировать ссылку src_name из области src_loc_id в dst_loc_id.
- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L72982) — Создать внешнюю ссылку.
- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L72983) — Создать жёсткую ссылку на существующий объект файла HDF5.
- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L72984)
- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L72985) — Создать мягкую ссылку на объект файла HDF5.
- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L72986)
- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L72987) — Создать в link_loc_id ссылку link_name пользовательского типа link_type с данными udata.
- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L72988) — Удалить ссылку name из области loc_id.
- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L72989)
- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72990) — Удалить n-ю ссылку группы согласно индексу index и порядку order.
- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L72991)
- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L72992) — Проверить наличие ссылки name в области loc_id.
- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L72993)
- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L72994)
- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L72995) — Получить сведения о ссылке в linfo.
- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L72996)
- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L72997) — Получить метаданные ссылки группы, выбранной по индексу и порядку обхода.
- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L72998) — Получить имя n-й ссылки группы по индексу idx_type и порядку order.
- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L72999) — Получить значение ссылки name.
- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L73000) — Получить значение n-й ссылки группы по индексу index и порядку order.
- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L73001) — Проверить, зарегистрирован ли пользовательский класс ссылок.
- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L73002)
- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L73003) — Обойти ссылки файла или группы group_id по индексу idx_type, вызывая op для каждой ссылки.
- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L73004)
- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73005)
- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73006) — Обойти ссылки группы loc_id и group_name по индексу idx_type, вызывая op для каждой ссылки.
- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L73007) — Переместить ссылку внутри файла HDF5.
- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L73008)
- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L73009) — Декодировать сведения о внешней ссылке из буфера ext_linkval, полученного через H5Lget_val.
- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L73010) — Отменить регистрацию пользовательского класса ссылок, запрещая их обход, запросы и перемещение.
- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L73011)
- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L73012)
- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73013)
- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73014)

### Сведения и операции над объектами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L73035) — Проверить, запрещена ли запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L73036) — Закрыть группу, набор или именованный тип object_id.
- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L73037)
- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L73038) — Скопировать группу, набор или сохранённый тип src_name из src_loc_id в dst_loc_id.
- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L73039)
- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L73040) — Уменьшить счётчик жёстких ссылок на объект.
- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L73041) — Запретить запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L73042) — Разрешить запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L73043) — Проверить, указывает ли ссылка name в loc_id на существующий объект HDF5.
- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L73044) — Немедленно записать буферы объекта на диск, сохранив данные в cache.
- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L73045)
- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L73046) — Получить комментарий объекта в буфер comment.
- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L73047) — Получить комментарий именованного объекта в буфер comment.
- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L73048)
- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L73049)
- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L73050) — Получить метаданные объекта loc_id в oinfo.
- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L73051)
- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L73052)
- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L73053) — Получить метаданные объекта, выбранного в группе loc_id и group_name по индексу idx_type, порядку order и позиции n.
- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73054)
- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73055)
- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L73056) — Получить метаданные объекта loc_id и name в структуру oinfo типа H5O_info2_t.
- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L73057)
- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L73058) — Получить сведения о файловом представлении объекта loc_id.
- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L73059) — Получить сведения о файловом представлении объекта, выбранного в группе по индексу, порядку и позиции n.
- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L73060) — Получить сведения о файловом представлении объекта loc_id и name.
- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L73061) — Увеличить счётчик жёстких ссылок на объект.
- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L73062) — Создать жёсткую ссылку new_link_name в new_loc_id на объект object_id.
- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L73063) — Открыть группу, набор или именованный тип по области loc_id и пути name.
- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L73064)
- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L73065)
- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L73066) — Открыть n-й объект группы loc_id и group_name.
- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L73067)
- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L73068) — Открыть объект по loc_id и токену token.
- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L73069) — Очистить буферы объекта и сразу загрузить обновлённые данные с диска.
- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L73070)
- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L73071) — Задать комментарий объекта из строки comment.
- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L73072) — Задать комментарий именованного объекта из строки comment.
- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L73073) — Сравнить токены объектов token1 и token2 для файла или группы loc_id.
- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L73074) — Восстановить токен объекта из строки token_str для области loc_id.
- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L73075) — Сериализовать токен объекта token области loc_id в строку token_str.
- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L73076)
- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L73077)
- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L73078)
- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L73079)
- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L73080)
- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L73081)
- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L73651) — Инициализировать HDF5.

### Короткие операции с атрибутами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L72929) — Проверить наличие атрибута name у объекта loc_id.
- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L72931) — Прочитать атрибут attr_name в представлении типа mem_type_id.
- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L72932) — Прочитать атрибут attr_name объекта obj_name как char.
- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L72933) — Прочитать атрибут attr_name объекта obj_name как double.
- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L72934) — Прочитать атрибут attr_name объекта obj_name как float.
- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L72935) — Получить сведения об атрибуте attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L72936) — Прочитать атрибут attr_name объекта obj_name как int.
- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L72937) — Прочитать атрибут attr_name объекта obj_name как long.
- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L72938) — Прочитать атрибут объекта, заданного loc_id и obj_name, как long long.
- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L72939) — Получить число измерений атрибута attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L72940) — Прочитать атрибут attr_name объекта obj_name как short.
- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L72941) — Прочитать строковый атрибут attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L72942) — Прочитать атрибут attr_name объекта obj_name как unsigned char.
- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L72943) — Прочитать атрибут attr_name объекта obj_name как unsigned int.
- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L72944) — Прочитать атрибут attr_name объекта obj_name как `unsigned long long`.
- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L72945) — Прочитать атрибут attr_name объекта obj_name как unsigned long.
- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L72946) — Прочитать атрибут attr_name объекта obj_name как unsigned short.
- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L72967) — Создать и записать атрибут char с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L72968) — Создать и записать атрибут double с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L72969) — Создать и записать атрибут float с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L72970) — Создать и записать атрибут int с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L72971) — Создать и записать атрибут long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L72972) — Создать и записать атрибут long long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L72973) — Создать и записать атрибут short с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L72974) — Создать и записать строковый атрибут attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L72975) — Создать и записать атрибут unsigned char с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L72976) — Создать и записать атрибут unsigned int с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L72977) — Создать и записать атрибут `unsigned long long` с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L72978) — Создать и записать атрибут unsigned long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L72979) — Создать и записать атрибут unsigned short с именем attr_name у объекта obj_name.

### Ссылки на объекты и области

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | HDF5 reference на объект, атрибут или область. Ref_type задаёт вид ссылки; src/dst используются при копировании, две ref — при сравнении, access lists — при открытии цели. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L73377) — Скопировать ссылку из src_ref_ptr в dst_ref_ptr.
- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L73378)
- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L73379) — Создать ссылку на атрибут attr_name объекта name в области loc_id.
- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L73380) — Создать ссылку на объект name в области loc_id.
- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L73381) — Создать ссылку на область space_id внутри объекта name в loc_id.
- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L73382)
- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L73383)
- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L73384)
- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L73385) — Проверить, указывают ли две ссылки на один объект, область или атрибут.
- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L73386) — Получить имя атрибута по ссылке ref_ptr.
- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L73387) — Получить имя файла по ссылке ref_ptr на объект, область или атрибут.
- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L73388) — Получить имя объекта по ссылке ref; loc_id задаёт содержащий ссылку файл.
- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L73389) — Получить имя объекта по ссылке ref_ptr на объект, область или атрибут.
- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L73390)
- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L73391) — Получить тип объекта, на который указывает ссылка.
- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L73392) — Получить тип объекта, на который указывает ссылка.
- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L73393) — Скопировать область данных набора по ссылке ref и восстановить в копии указанную ссылкой выборку.
- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L73394) — Получить тип ссылки.
- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L73395) — Открыть атрибут HDF5 по ссылке.
- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L73396)
- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L73397) — Открыть объект HDF5 по ссылке.
- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L73398)
- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L73399) — Скопировать область данных набора по ссылке ref_ptr и восстановить в копии указанную ссылкой выборку.
- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L73400)
- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L73652) — Изменить размер существующего буфера.

### Короткие операции с данными и типами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name`, `name`, `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `buf` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L72928) — Создать текстовое описание типа данных HDF5.
- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L72930) — Проверить наличие набора name в группе loc_id.
- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L72947) — Получить сведения о наборе dset_name объекта loc_id.
- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L72948) — Получить число измерений набора dset_name объекта loc_id.
- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L72949) — Создать и записать набор dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L72950) — Создать и записать набор char с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L72951) — Создать и записать набор double с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L72952) — Создать и записать набор float с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L72953) — Создать и записать набор int с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L72954) — Создать и записать набор long с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L72955) — Создать и записать набор short с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L72956) — Создать и записать строковый набор dset_name у объекта loc_id.
- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L72957) — Открыть образ файла HDF5 в памяти по адресу buf_ptr размером buf_size.
- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L72958) — Проверить действительность пути path относительно объекта loc_id.
- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L72959) — Прочитать набор dset_name объекта loc_id.
- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L72960) — Прочитать набор dset_name объекта loc_id как char.
- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L72961) — Прочитать набор dset_name объекта loc_id как double.
- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L72962) — Прочитать набор dset_name объекта loc_id как float.
- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L72963) — Прочитать набор dset_name объекта loc_id как int.
- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L72964) — Прочитать набор dset_name объекта loc_id как long.
- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L72965) — Прочитать набор dset_name объекта loc_id как short.
- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L72966) — Прочитать строковый набор dset_name объекта loc_id.
- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L72980) — Создать тип данных HDF5 по текстовому описанию.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
