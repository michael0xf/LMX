# media:jo_mpeg — справка по методам

Закреплённая версия исходников: `1.03 (2024-08-15)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_4b1df25f0240a045"></a>
## `jo_write_mpeg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fp` | `FILE *` | Параметр исходного C-объявления. |
| `rgbx` | `const unsigned char *` | Параметр исходного C-объявления. |
| `width` | `int` | Параметр исходного C-объявления. |
| `height` | `int` | Параметр исходного C-объявления. |
| `fps` | `int` | Параметр исходного C-объявления. |

```c
extern void jo_write_mpeg ( FILE * fp , const unsigned char * rgbx , int width , int height , int fps )
```

Чтобы получить для этого файл заголовка, либо вырежьте и вставьте заголовок, либо создайте jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, а затем включите в него jo_mpeg.c.

Возвращает false в случае неудачи

**Native result:** `void`.

**Форма вызова:**

```lm2
video\jo_mpeg\jo_write_mpeg(fp := input_fp; rgbx := input_rgbx; width := input_width; height := input_height; fps := input_fps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)
