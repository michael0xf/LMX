# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L45841) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L55929) — Освободить ресурсы группы, открытой через H5Gcreate или H5Gopen.
- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L47313)
- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L53286)
- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L51604) — Создать группу в файле.
- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L56033)
- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L47035)
- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L55934) — Немедленно записать буферы группы на диск, сохранив данные в cache.
- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L53442)
- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L55939) — Получить список свойств создания группы group_id.
- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L50312) — Получить сведения о группе в области loc_id.
- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L46704)
- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51876) — Получить сведения о группе, выбранной по позиции в индексе.
- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L46889)
- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L52145) — Получить сведения о группе name в области loc_id.
- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L47070)
- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L53455)
- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L50369)
- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50959)
- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L54447)
- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L54362)
- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L52080)
- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L49543)
- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L51550)
- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L52999)
- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L51241)
- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L50338)
- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L53092) — Открыть существующую группу name в области loc_id.
- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L47538)
- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L55944) — Очистить буферы группы и сразу загрузить обновлённые данные с диска.
- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L52732)
- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L50343)
- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L55165) — Освободить неиспользуемую память средствами сборки мусора HDF5.
- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L55493) — Получить текущие размеры списков свободной памяти разных видов.
- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L55409) — Получить основной, дополнительный и выпускной номера версии подключённой HDF5.

### Имена и связи

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `did`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L49802) — Получить текущие размеры набора did в cur_dims.
- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L52375) — Получить выбранные данные из набора.
- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L49813) — Получить размер типа данных набора did.
- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L51086) — Скопировать ссылку src_name из области src_loc_id в dst_loc_id.
- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L46514) — Создать внешнюю ссылку.
- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L51071) — Создать жёсткую ссылку на существующий объект файла HDF5.
- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L47227)
- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L47908) — Создать мягкую ссылку на объект файла HDF5.
- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L46723)
- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L51168) — Создать в link_loc_id ссылку link_name пользовательского типа link_type с данными udata.
- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L53104) — Удалить ссылку name из области loc_id.
- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L47554)
- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51839) — Удалить n-ю ссылку группы согласно индексу index и порядку order.
- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L47202)
- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L53109) — Проверить наличие ссылки name в области loc_id.
- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L47053)
- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L52158)
- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L52163) — Получить сведения о ссылке в linfo.
- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L51892)
- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L51897) — Получить метаданные ссылки группы, выбранной по индексу и порядку обхода.
- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51294) — Получить имя n-й ссылки группы по индексу idx_type и порядку order.
- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L51137) — Получить значение ссылки name.
- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51277) — Получить значение n-й ссылки группы по индексу index и порядку order.
- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L55181) — Проверить, зарегистрирован ли пользовательский класс ссылок.
- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L49380)
- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L49385) — Обойти ссылки файла или группы group_id по индексу idx_type, вызывая op для каждой ссылки.
- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L47422)
- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L51033)
- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L51038) — Обойти ссылки группы loc_id и group_name по индексу idx_type, вызывая op для каждой ссылки.
- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L51091) — Переместить ссылку внутри файла HDF5.
- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L55257)
- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L48402) — Декодировать сведения о внешней ссылке из буфера ext_linkval, полученного через H5Lget_val.
- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L55186) — Отменить регистрацию пользовательского класса ссылок, запрещая их обход, запросы и перемещение.
- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L49415)
- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L49420)
- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L52097)
- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L52102)

### Сведения и операции над объектами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L50451) — Проверить, запрещена ли запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L56134) — Закрыть группу, набор или именованный тип object_id.
- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L47355)
- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L51106) — Скопировать группу, набор или сохранённый тип src_name из src_loc_id в dst_loc_id.
- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L47246)
- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L56139) — Уменьшить счётчик жёстких ссылок на объект.
- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L56144) — Запретить запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L56149) — Разрешить запись метаданных объекта из cache в файл.
- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L53114) — Проверить, указывает ли ссылка name в loc_id на существующий объект HDF5.
- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L56114) — Немедленно записать буферы объекта на диск, сохранив данные в cache.
- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L47341)
- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53298) — Получить комментарий объекта в буфер comment.
- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L51151) — Получить комментарий именованного объекта в буфер comment.
- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L50380)
- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53482)
- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53487) — Получить метаданные объекта loc_id в oinfo.
- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L51913)
- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L51422)
- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L51427) — Получить метаданные объекта, выбранного в группе loc_id и group_name по индексу idx_type, порядку order и позиции n.
- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L52176)
- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L51565)
- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L51570) — Получить метаданные объекта loc_id и name в структуру oinfo типа H5O_info2_t.
- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L47441)
- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53492) — Получить сведения о файловом представлении объекта loc_id.
- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51432) — Получить сведения о файловом представлении объекта, выбранного в группе по индексу, порядку и позиции n.
- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L51575) — Получить сведения о файловом представлении объекта loc_id и name.
- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L56154) — Увеличить счётчик жёстких ссылок на объект.
- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L53709) — Создать жёсткую ссылку new_link_name в new_loc_id на объект object_id.
- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L53119) — Открыть группу, набор или именованный тип по области loc_id и пути name.
- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L47559)
- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L54351)
- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51844) — Открыть n-й объект группы loc_id и group_name.
- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L47207)
- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L49129) — Открыть объект по loc_id и токену token.
- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L56164) — Очистить буферы объекта и сразу загрузить обновлённые данные с диска.
- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L47369)
- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L50402) — Задать комментарий объекта из строки comment.
- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L52132) — Задать комментарий именованного объекта из строки comment.
- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L51784) — Сравнить токены объектов token1 и token2 для файла или группы loc_id.
- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L52768) — Восстановить токен объекта из строки token_str для области loc_id.
- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L52756) — Сериализовать токен объекта token области loc_id в строку token_str.
- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L49434)
- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L49593)
- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L49598)
- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L52118)
- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L52060)
- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L52065)
- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L55170) — Инициализировать HDF5.

### Короткие операции с атрибутами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L50348) — Проверить наличие атрибута name у объекта loc_id.
- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L51340) — Прочитать атрибут attr_name в представлении типа mem_type_id.
- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L51698) — Прочитать атрибут attr_name объекта obj_name как char.
- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L51703) — Прочитать атрибут attr_name объекта obj_name как double.
- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L51708) — Прочитать атрибут attr_name объекта obj_name как float.
- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L51962) — Получить сведения об атрибуте attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L51713) — Прочитать атрибут attr_name объекта obj_name как int.
- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L51718) — Прочитать атрибут attr_name объекта obj_name как long.
- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L51723) — Прочитать атрибут объекта, заданного loc_id и obj_name, как long long.
- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L51771) — Получить число измерений атрибута attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L51728) — Прочитать атрибут attr_name объекта obj_name как short.
- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L51733) — Прочитать строковый атрибут attr_name объекта obj_name.
- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L51738) — Прочитать атрибут attr_name объекта obj_name как unsigned char.
- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L51743) — Прочитать атрибут attr_name объекта obj_name как unsigned int.
- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L51748) — Прочитать атрибут attr_name объекта obj_name как `unsigned long long`.
- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L51753) — Прочитать атрибут attr_name объекта obj_name как unsigned long.
- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L51758) — Прочитать атрибут attr_name объекта obj_name как unsigned short.
- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L51480) — Создать и записать атрибут char с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L51485) — Создать и записать атрибут double с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L51490) — Создать и записать атрибут float с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L51495) — Создать и записать атрибут int с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L51500) — Создать и записать атрибут long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L51505) — Создать и записать атрибут long long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L51510) — Создать и записать атрибут short с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L51685) — Создать и записать строковый атрибут attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L51515) — Создать и записать атрибут unsigned char с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L51520) — Создать и записать атрибут unsigned int с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L51525) — Создать и записать атрибут `unsigned long long` с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L51530) — Создать и записать атрибут unsigned long с именем attr_name у объекта obj_name.
- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L51535) — Создать и записать атрибут unsigned short с именем attr_name у объекта obj_name.

### Ссылки на объекты и области

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | HDF5 reference на объект, атрибут или область. Ref_type задаёт вид ссылки; src/dst используются при копировании, две ref — при сравнении, access lists — при открытии цели. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L55519) — Скопировать ссылку из src_ref_ptr в dst_ref_ptr.
- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L47952)
- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L51326) — Создать ссылку на атрибут attr_name объекта name в области loc_id.
- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L51228) — Создать ссылку на объект name в области loc_id.
- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L52303) — Создать ссылку на область space_id внутри объекта name в loc_id.
- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L49511)
- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L53623)
- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L55475)
- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L55465) — Проверить, указывают ли две ссылки на один объект, область или атрибут.
- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L46646) — Получить имя атрибута по ссылке ref_ptr.
- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L46651) — Получить имя файла по ссылке ref_ptr на объект, область или атрибут.
- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L49364) — Получить имя объекта по ссылке ref; loc_id задаёт содержащий ссылку файл.
- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L48274) — Получить имя объекта по ссылке ref_ptr на объект, область или атрибут.
- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L49487)
- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L49556) — Получить тип объекта, на который указывает ссылка.
- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L48214) — Получить тип объекта, на который указывает ссылка.
- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L49475) — Скопировать область данных набора по ссылке ref и восстановить в копии указанную ссылкой выборку.
- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L55480) — Получить тип ссылки.
- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L48311) — Открыть атрибут HDF5 по ссылке.
- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L47087)
- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L48323) — Открыть объект HDF5 по ссылке.
- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L47103)
- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L48328) — Скопировать область данных набора по ссылке ref_ptr и восстановить в копии указанную ссылкой выборку.
- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L47108)
- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L48387) — Изменить размер существующего буфера.

### Короткие операции с данными и типами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name`, `name`, `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `buf` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L51385) — Создать текстовое описание типа данных HDF5.
- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L50353) — Проверить наличие набора name в группе loc_id.
- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L52417) — Получить сведения о наборе dset_name объекта loc_id.
- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L52720) — Получить число измерений набора dset_name объекта loc_id.
- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50975) — Создать и записать набор dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50990) — Создать и записать набор char с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50995) — Создать и записать набор double с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L51000) — Создать и записать набор float с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L51005) — Создать и записать набор int с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L51010) — Создать и записать набор long с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L51015) — Создать и записать набор short с именем dset_name у объекта loc_id.
- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L52666) — Создать и записать строковый набор dset_name у объекта loc_id.
- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L48415) — Открыть образ файла HDF5 в памяти по адресу buf_ptr размером buf_size.
- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50945) — Проверить действительность пути path относительно объекта loc_id.
- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L51215) — Прочитать набор dset_name объекта loc_id.
- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L52683) — Прочитать набор dset_name объекта loc_id как char.
- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L52688) — Прочитать набор dset_name объекта loc_id как double.
- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L52693) — Прочитать набор dset_name объекта loc_id как float.
- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L52698) — Прочитать набор dset_name объекта loc_id как int.
- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L52703) — Прочитать набор dset_name объекта loc_id как long.
- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L52708) — Прочитать набор dset_name объекта loc_id как short.
- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L52671) — Прочитать строковый набор dset_name объекта loc_id.
- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L46186) — Создать тип данных HDF5 по текстовому описанию.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
