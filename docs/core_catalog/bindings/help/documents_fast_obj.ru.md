# documents:fast_obj — справка по методам

Закреплённая версия исходников: `v1.3`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_9b483bfca972ec7c"></a>
## `fast_obj_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mesh` | `@c.fastObjMesh` | — |

```c
void fast_obj_destroy ( fastObjMesh * mesh )
```

**Native result:** `void`.

**Форма вызова [`fast_obj_destroy`](../image.lm2#L66012):**

```lm2
image\scene\fast_obj\fast_obj_destroy(input_mesh)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fast_obj.h:177](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L177)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41fe1c6e5be4d9fe"></a>
## `fast_obj_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_documents_fast_obj_readonly_char_e97410b82a` | — |

```c
fastObjMesh * fast_obj_read ( const char * path )
```

**Native result:** `fastObjMesh *`.

**Форма вызова [`fast_obj_read`](../image.lm2#L65989):**

```lm2
image\scene\fast_obj\fast_obj_read(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fast_obj.h:175](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5849ffce6b154bdf"></a>
## `fast_obj_read_with_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_documents_fast_obj_readonly_char_e97410b82a` | — |
| `callbacks` | `c.lmx_documents_fast_obj_readonly_fastObjCallbacks_8af222888f` | — |
| `user_data` | `@` | — |

```c
fastObjMesh * fast_obj_read_with_callbacks ( const char * path , const fastObjCallbacks * callbacks , void * user_data )
```

**Native result:** `fastObjMesh *`.

**Форма вызова [`fast_obj_read_with_callbacks`](../image.lm2#L66003):**

```lm2
image\scene\fast_obj\fast_obj_read_with_callbacks(input_path input_callbacks input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [fast_obj.h:176](https://github.com/thisistherk/fast_obj/blob/42629f744269e004907a6fb4f16c6c7f69acc586/fast_obj.h#L176)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
