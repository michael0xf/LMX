# extras:quirc — справка по методам

Закреплённая версия исходников: `v1.2`. Лицензия: ISC.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_03f6ef7bc55621cb"></a>
## `quirc_begin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `struct quirc *` | Параметр исходного C-объявления. |
| `w` | `int *` | Параметр исходного C-объявления. |
| `h` | `int *` | Параметр исходного C-объявления. |

```c
uint8_t * quirc_begin ( struct quirc * q , int * w , int * h )
```

Эти function используются для обработки изображений для распознавания QR-кода. Сначала необходимо вызвать quirc_begin(), чтобы получить доступ к buffer, в который должно быть помещено входное изображение. При желании можно вернуть текущую ширину и высоту.

После заполнения buffer должна быть вызвана function quirc_end() для обработки изображения для распознавания QR-кода. Местоположение и содержимое каждого кода можно получить с помощью function доступа, описанных ниже.

**Native result:** `uint8_t *`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_begin(q := input_q; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:47](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L47) · [quirc.h:56](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)


<a id="method-capi_ec93b02db9ed6c17"></a>
## `quirc_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `const struct quirc *` | Параметр исходного C-объявления. |

```c
int quirc_count ( const struct quirc * q )
```

Возвращает количество QR-кодов, идентифицированных в последнем обработанном изображении.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_count(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:158](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L158) · [quirc.h:161](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)


<a id="method-capi_e61edb7fe7deb593"></a>
## `quirc_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `const struct quirc_code *` | Параметр исходного C-объявления. |
| `data` | `struct quirc_data *` | Параметр исходного C-объявления. |

```c
quirc_decode_error_t quirc_decode ( const struct quirc_code * code , struct quirc_data * data )
```

Декодируйте код QR, возвращая payload.

**Native result:** `quirc_decode_error_t`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_decode(code := input_code; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:167](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L167) · [quirc.h:168](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)


<a id="method-capi_4138438764bdc40f"></a>
## `quirc_destroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `struct quirc *` | Параметр исходного C-объявления. |

```c
void quirc_destroy ( struct quirc * q )
```

Уничтожьте распознаватель кода QR.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_destroy(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:36](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L36) · [quirc.h:37](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37)


<a id="method-capi_8de134e55c0f39b8"></a>
## `quirc_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `struct quirc *` | Параметр исходного C-объявления. |

```c
void quirc_end ( struct quirc * q )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_end(q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:57](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_924cbcce0b44151b"></a>
## `quirc_extract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `const struct quirc *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |
| `code` | `struct quirc_code *` | Параметр исходного C-объявления. |

```c
void quirc_extract ( const struct quirc * q , int index , struct quirc_code * code )
```

Извлеките код QR, указанный по данному index.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_extract(q := input_q; index := input_index; code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:163](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L163) · [quirc.h:164](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)


<a id="method-capi_8965102ceee75c04"></a>
## `quirc_flip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `struct quirc_code *` | Параметр исходного C-объявления. |

```c
void quirc_flip ( struct quirc_code * code )
```

Переверните код QR в соответствии с дополнительной функцией зеркала ISO 18004:2015.

**Native result:** `void`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_flip(code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:171](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L171) · [quirc.h:172](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)


<a id="method-capi_10f25b8a0ab13248"></a>
## `quirc_new`

### Аргументы

Без аргументов.

```c
struct quirc * quirc_new ( void )
```

Создайте новый распознаватель кода QR. Эта function вернет NULL, если не удалось выделить достаточно memory.

**Native result:** `struct quirc *`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [quirc.h:31](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L31) · [quirc.h:34](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)


<a id="method-capi_b1a990fe277e9878"></a>
## `quirc_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `struct quirc *` | Параметр исходного C-объявления. |
| `w` | `int` | Параметр исходного C-объявления. |
| `h` | `int` | Параметр исходного C-объявления. |

```c
int quirc_resize ( struct quirc * q , int w , int h )
```

Измените размер распознавателя кода QR. Размер изображения должен быть указан перед анализом кодов.

Эта function возвращает 0 в случае успеха или -1, если не удалось выделить достаточно memory.

**Native result:** `int`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_resize(q := input_q; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:39](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L39) · [quirc.h:45](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)


<a id="method-capi_b0acb2607813b0a1"></a>
## `quirc_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `quirc_decode_error_t` | Параметр исходного C-объявления. |

```c
const char * quirc_strerror ( quirc_decode_error_t err )
```

Возвращает строковое сообщение об ошибке для error code.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_strerror(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [quirc.h:77](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L77) · [quirc.h:78](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)


<a id="method-capi_8f7438bdf0f21bf5"></a>
## `quirc_version`

### Аргументы

Без аргументов.

```c
const char * quirc_version ( void )
```

Получите string версии библиотеки.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
image\code\quirc\quirc_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [quirc.h:28](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L28) · [quirc.h:29](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)
