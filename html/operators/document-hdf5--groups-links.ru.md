# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-groups-links"></a>
## Группы, ссылки и объекты

Группы образуют иерархию имён. Link связывает имя с объектом или внешней целью; object-методы получают сведения об общей цели, независимо от конкретного пути к ней.

### Создание и обход групп

- `document\hdf5\H5Gclose` — Освободить ресурсы группы, открытой через H5Gcreate или H5Gopen.
- `document\hdf5\H5Gclose_async`
- `document\hdf5\H5Gcreate1`
- `document\hdf5\H5Gcreate2` — Создать группу в файле.
- `document\hdf5\H5Gcreate_anon`
- `document\hdf5\H5Gcreate_async`
- `document\hdf5\H5Gflush` — Немедленно записать буферы группы на диск, сохранив данные в cache.
- `document\hdf5\H5Gget_comment`
- `document\hdf5\H5Gget_create_plist` — Получить список свойств создания группы group_id.
- `document\hdf5\H5Gget_info` — Получить сведения о группе в области loc_id.
- `document\hdf5\H5Gget_info_async`
- `document\hdf5\H5Gget_info_by_idx` — Получить сведения о группе, выбранной по позиции в индексе.
- `document\hdf5\H5Gget_info_by_idx_async`
- `document\hdf5\H5Gget_info_by_name` — Получить сведения о группе name в области loc_id.
- `document\hdf5\H5Gget_info_by_name_async`
- `document\hdf5\H5Gget_linkval`
- `document\hdf5\H5Gget_num_objs`
- `document\hdf5\H5Gget_objinfo`
- `document\hdf5\H5Gget_objname_by_idx`
- `document\hdf5\H5Gget_objtype_by_idx`
- `document\hdf5\H5Giterate`
- `document\hdf5\H5Glink`
- `document\hdf5\H5Glink2`
- `document\hdf5\H5Gmove`
- `document\hdf5\H5Gmove2`
- `document\hdf5\H5Gopen1`
- `document\hdf5\H5Gopen2` — Открыть существующую группу name в области loc_id.
- `document\hdf5\H5Gopen_async`
- `document\hdf5\H5Grefresh` — Очистить буферы группы и сразу загрузить обновлённые данные с диска.
- `document\hdf5\H5Gset_comment`
- `document\hdf5\H5Gunlink`
- `document\hdf5\H5garbage_collect` — Освободить неиспользуемую память средствами сборки мусора HDF5.
- `document\hdf5\H5get_free_list_sizes` — Получить текущие размеры списков свободной памяти разных видов.
- `document\hdf5\H5get_libversion` — Получить основной, дополнительный и выпускной номера версии подключённой HDF5.

### Имена и связи

- `document\hdf5\H5LDget_dset_dims` — Получить текущие размеры набора did в cur_dims.
- `document\hdf5\H5LDget_dset_elmts` — Получить выбранные данные из набора.
- `document\hdf5\H5LDget_dset_type_size` — Получить размер типа данных набора did.
- `document\hdf5\H5Lcopy` — Скопировать ссылку src_name из области src_loc_id в dst_loc_id.
- `document\hdf5\H5Lcreate_external` — Создать внешнюю ссылку.
- `document\hdf5\H5Lcreate_hard` — Создать жёсткую ссылку на существующий объект файла HDF5.
- `document\hdf5\H5Lcreate_hard_async`
- `document\hdf5\H5Lcreate_soft` — Создать мягкую ссылку на объект файла HDF5.
- `document\hdf5\H5Lcreate_soft_async`
- `document\hdf5\H5Lcreate_ud` — Создать в link_loc_id ссылку link_name пользовательского типа link_type с данными udata.
- `document\hdf5\H5Ldelete` — Удалить ссылку name из области loc_id.
- `document\hdf5\H5Ldelete_async`
- `document\hdf5\H5Ldelete_by_idx` — Удалить n-ю ссылку группы согласно индексу index и порядку order.
- `document\hdf5\H5Ldelete_by_idx_async`
- `document\hdf5\H5Lexists` — Проверить наличие ссылки name в области loc_id.
- `document\hdf5\H5Lexists_async`
- `document\hdf5\H5Lget_info1`
- `document\hdf5\H5Lget_info2` — Получить сведения о ссылке в linfo.
- `document\hdf5\H5Lget_info_by_idx1`
- `document\hdf5\H5Lget_info_by_idx2` — Получить метаданные ссылки группы, выбранной по индексу и порядку обхода.
- `document\hdf5\H5Lget_name_by_idx` — Получить имя n-й ссылки группы по индексу idx_type и порядку order.
- `document\hdf5\H5Lget_val` — Получить значение ссылки name.
- `document\hdf5\H5Lget_val_by_idx` — Получить значение n-й ссылки группы по индексу index и порядку order.
- `document\hdf5\H5Lis_registered` — Проверить, зарегистрирован ли пользовательский класс ссылок.
- `document\hdf5\H5Literate1`
- `document\hdf5\H5Literate2` — Обойти ссылки файла или группы group_id по индексу idx_type, вызывая op для каждой ссылки.
- `document\hdf5\H5Literate_async`
- `document\hdf5\H5Literate_by_name1`
- `document\hdf5\H5Literate_by_name2` — Обойти ссылки группы loc_id и group_name по индексу idx_type, вызывая op для каждой ссылки.
- `document\hdf5\H5Lmove` — Переместить ссылку внутри файла HDF5.
- `document\hdf5\H5Lregister`
- `document\hdf5\H5Lunpack_elink_val` — Декодировать сведения о внешней ссылке из буфера ext_linkval, полученного через H5Lget_val.
- `document\hdf5\H5Lunregister` — Отменить регистрацию пользовательского класса ссылок, запрещая их обход, запросы и перемещение.
- `document\hdf5\H5Lvisit1`
- `document\hdf5\H5Lvisit2`
- `document\hdf5\H5Lvisit_by_name1`
- `document\hdf5\H5Lvisit_by_name2`

### Сведения и операции над объектами

- `document\hdf5\H5Oare_mdc_flushes_disabled` — Проверить, запрещена ли запись метаданных объекта из cache в файл.
- `document\hdf5\H5Oclose` — Закрыть группу, набор или именованный тип object_id.
- `document\hdf5\H5Oclose_async`
- `document\hdf5\H5Ocopy` — Скопировать группу, набор или сохранённый тип src_name из src_loc_id в dst_loc_id.
- `document\hdf5\H5Ocopy_async`
- `document\hdf5\H5Odecr_refcount` — Уменьшить счётчик жёстких ссылок на объект.
- `document\hdf5\H5Odisable_mdc_flushes` — Запретить запись метаданных объекта из cache в файл.
- `document\hdf5\H5Oenable_mdc_flushes` — Разрешить запись метаданных объекта из cache в файл.
- `document\hdf5\H5Oexists_by_name` — Проверить, указывает ли ссылка name в loc_id на существующий объект HDF5.
- `document\hdf5\H5Oflush` — Немедленно записать буферы объекта на диск, сохранив данные в cache.
- `document\hdf5\H5Oflush_async`
- `document\hdf5\H5Oget_comment` — Получить комментарий объекта в буфер comment.
- `document\hdf5\H5Oget_comment_by_name` — Получить комментарий именованного объекта в буфер comment.
- `document\hdf5\H5Oget_info1`
- `document\hdf5\H5Oget_info2`
- `document\hdf5\H5Oget_info3` — Получить метаданные объекта loc_id в oinfo.
- `document\hdf5\H5Oget_info_by_idx1`
- `document\hdf5\H5Oget_info_by_idx2`
- `document\hdf5\H5Oget_info_by_idx3` — Получить метаданные объекта, выбранного в группе loc_id и group_name по индексу idx_type, порядку order и позиции n.
- `document\hdf5\H5Oget_info_by_name1`
- `document\hdf5\H5Oget_info_by_name2`
- `document\hdf5\H5Oget_info_by_name3` — Получить метаданные объекта loc_id и name в структуру oinfo типа H5O_info2_t.
- `document\hdf5\H5Oget_info_by_name_async`
- `document\hdf5\H5Oget_native_info` — Получить сведения о файловом представлении объекта loc_id.
- `document\hdf5\H5Oget_native_info_by_idx` — Получить сведения о файловом представлении объекта, выбранного в группе по индексу, порядку и позиции n.
- `document\hdf5\H5Oget_native_info_by_name` — Получить сведения о файловом представлении объекта loc_id и name.
- `document\hdf5\H5Oincr_refcount` — Увеличить счётчик жёстких ссылок на объект.
- `document\hdf5\H5Olink` — Создать жёсткую ссылку new_link_name в new_loc_id на объект object_id.
- `document\hdf5\H5Oopen` — Открыть группу, набор или именованный тип по области loc_id и пути name.
- `document\hdf5\H5Oopen_async`
- `document\hdf5\H5Oopen_by_addr`
- `document\hdf5\H5Oopen_by_idx` — Открыть n-й объект группы loc_id и group_name.
- `document\hdf5\H5Oopen_by_idx_async`
- `document\hdf5\H5Oopen_by_token` — Открыть объект по loc_id и токену token.
- `document\hdf5\H5Orefresh` — Очистить буферы объекта и сразу загрузить обновлённые данные с диска.
- `document\hdf5\H5Orefresh_async`
- `document\hdf5\H5Oset_comment` — Задать комментарий объекта из строки comment.
- `document\hdf5\H5Oset_comment_by_name` — Задать комментарий именованного объекта из строки comment.
- `document\hdf5\H5Otoken_cmp` — Сравнить токены объектов token1 и token2 для файла или группы loc_id.
- `document\hdf5\H5Otoken_from_str` — Восстановить токен объекта из строки token_str для области loc_id.
- `document\hdf5\H5Otoken_to_str` — Сериализовать токен объекта token области loc_id в строку token_str.
- `document\hdf5\H5Ovisit1`
- `document\hdf5\H5Ovisit2`
- `document\hdf5\H5Ovisit3`
- `document\hdf5\H5Ovisit_by_name1`
- `document\hdf5\H5Ovisit_by_name2`
- `document\hdf5\H5Ovisit_by_name3`
- `document\hdf5\H5open` — Инициализировать HDF5.

### Короткие операции с атрибутами

- `document\hdf5\H5LTfind_attribute` — Проверить наличие атрибута name у объекта loc_id.
- `document\hdf5\H5LTget_attribute` — Прочитать атрибут attr_name в представлении типа mem_type_id.
- `document\hdf5\H5LTget_attribute_char` — Прочитать атрибут attr_name объекта obj_name как char.
- `document\hdf5\H5LTget_attribute_double` — Прочитать атрибут attr_name объекта obj_name как double.
- `document\hdf5\H5LTget_attribute_float` — Прочитать атрибут attr_name объекта obj_name как float.
- `document\hdf5\H5LTget_attribute_info` — Получить сведения об атрибуте attr_name объекта obj_name.
- `document\hdf5\H5LTget_attribute_int` — Прочитать атрибут attr_name объекта obj_name как int.
- `document\hdf5\H5LTget_attribute_long` — Прочитать атрибут attr_name объекта obj_name как long.
- `document\hdf5\H5LTget_attribute_long_long` — Прочитать атрибут объекта, заданного loc_id и obj_name, как long long.
- `document\hdf5\H5LTget_attribute_ndims` — Получить число измерений атрибута attr_name объекта obj_name.
- `document\hdf5\H5LTget_attribute_short` — Прочитать атрибут attr_name объекта obj_name как short.
- `document\hdf5\H5LTget_attribute_string` — Прочитать строковый атрибут attr_name объекта obj_name.
- `document\hdf5\H5LTget_attribute_uchar` — Прочитать атрибут attr_name объекта obj_name как unsigned char.
- `document\hdf5\H5LTget_attribute_uint` — Прочитать атрибут attr_name объекта obj_name как unsigned int.
- `document\hdf5\H5LTget_attribute_ullong` — Прочитать атрибут attr_name объекта obj_name как `unsigned long long`.
- `document\hdf5\H5LTget_attribute_ulong` — Прочитать атрибут attr_name объекта obj_name как unsigned long.
- `document\hdf5\H5LTget_attribute_ushort` — Прочитать атрибут attr_name объекта obj_name как unsigned short.
- `document\hdf5\H5LTset_attribute_char` — Создать и записать атрибут char с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_double` — Создать и записать атрибут double с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_float` — Создать и записать атрибут float с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_int` — Создать и записать атрибут int с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_long` — Создать и записать атрибут long с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_long_long` — Создать и записать атрибут long long с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_short` — Создать и записать атрибут short с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_string` — Создать и записать строковый атрибут attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_uchar` — Создать и записать атрибут unsigned char с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_uint` — Создать и записать атрибут unsigned int с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_ullong` — Создать и записать атрибут `unsigned long long` с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_ulong` — Создать и записать атрибут unsigned long с именем attr_name у объекта obj_name.
- `document\hdf5\H5LTset_attribute_ushort` — Создать и записать атрибут unsigned short с именем attr_name у объекта obj_name.

### Ссылки на объекты и области

- `document\hdf5\H5Rcopy` — Скопировать ссылку из src_ref_ptr в dst_ref_ptr.
- `document\hdf5\H5Rcreate`
- `document\hdf5\H5Rcreate_attr` — Создать ссылку на атрибут attr_name объекта name в области loc_id.
- `document\hdf5\H5Rcreate_object` — Создать ссылку на объект name в области loc_id.
- `document\hdf5\H5Rcreate_region` — Создать ссылку на область space_id внутри объекта name в loc_id.
- `document\hdf5\H5Rdereference1`
- `document\hdf5\H5Rdereference2`
- `document\hdf5\H5Rdestroy`
- `document\hdf5\H5Requal` — Проверить, указывают ли две ссылки на один объект, область или атрибут.
- `document\hdf5\H5Rget_attr_name` — Получить имя атрибута по ссылке ref_ptr.
- `document\hdf5\H5Rget_file_name` — Получить имя файла по ссылке ref_ptr на объект, область или атрибут.
- `document\hdf5\H5Rget_name` — Получить имя объекта по ссылке ref; loc_id задаёт содержащий ссылку файл.
- `document\hdf5\H5Rget_obj_name` — Получить имя объекта по ссылке ref_ptr на объект, область или атрибут.
- `document\hdf5\H5Rget_obj_type1`
- `document\hdf5\H5Rget_obj_type2` — Получить тип объекта, на который указывает ссылка.
- `document\hdf5\H5Rget_obj_type3` — Получить тип объекта, на который указывает ссылка.
- `document\hdf5\H5Rget_region` — Скопировать область данных набора по ссылке ref и восстановить в копии указанную ссылкой выборку.
- `document\hdf5\H5Rget_type` — Получить тип ссылки.
- `document\hdf5\H5Ropen_attr` — Открыть атрибут HDF5 по ссылке.
- `document\hdf5\H5Ropen_attr_async`
- `document\hdf5\H5Ropen_object` — Открыть объект HDF5 по ссылке.
- `document\hdf5\H5Ropen_object_async`
- `document\hdf5\H5Ropen_region` — Скопировать область данных набора по ссылке ref_ptr и восстановить в копии указанную ссылкой выборку.
- `document\hdf5\H5Ropen_region_async`
- `document\hdf5\H5resize_memory` — Изменить размер существующего буфера.

### Короткие операции с данными и типами

- `document\hdf5\H5LTdtype_to_text` — Создать текстовое описание типа данных HDF5.
- `document\hdf5\H5LTfind_dataset` — Проверить наличие набора name в группе loc_id.
- `document\hdf5\H5LTget_dataset_info` — Получить сведения о наборе dset_name объекта loc_id.
- `document\hdf5\H5LTget_dataset_ndims` — Получить число измерений набора dset_name объекта loc_id.
- `document\hdf5\H5LTmake_dataset` — Создать и записать набор dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_char` — Создать и записать набор char с именем dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_double` — Создать и записать набор double с именем dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_float` — Создать и записать набор float с именем dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_int` — Создать и записать набор int с именем dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_long` — Создать и записать набор long с именем dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_short` — Создать и записать набор short с именем dset_name у объекта loc_id.
- `document\hdf5\H5LTmake_dataset_string` — Создать и записать строковый набор dset_name у объекта loc_id.
- `document\hdf5\H5LTopen_file_image` — Открыть образ файла HDF5 в памяти по адресу buf_ptr размером buf_size.
- `document\hdf5\H5LTpath_valid` — Проверить действительность пути path относительно объекта loc_id.
- `document\hdf5\H5LTread_dataset` — Прочитать набор dset_name объекта loc_id.
- `document\hdf5\H5LTread_dataset_char` — Прочитать набор dset_name объекта loc_id как char.
- `document\hdf5\H5LTread_dataset_double` — Прочитать набор dset_name объекта loc_id как double.
- `document\hdf5\H5LTread_dataset_float` — Прочитать набор dset_name объекта loc_id как float.
- `document\hdf5\H5LTread_dataset_int` — Прочитать набор dset_name объекта loc_id как int.
- `document\hdf5\H5LTread_dataset_long` — Прочитать набор dset_name объекта loc_id как long.
- `document\hdf5\H5LTread_dataset_short` — Прочитать набор dset_name объекта loc_id как short.
- `document\hdf5\H5LTread_dataset_string` — Прочитать строковый набор dset_name объекта loc_id.
- `document\hdf5\H5LTtext_to_dtype` — Создать тип данных HDF5 по текстовому описанию.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
