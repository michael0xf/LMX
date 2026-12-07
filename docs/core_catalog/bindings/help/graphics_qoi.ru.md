# graphics:qoi — справка по методам

Закреплённая версия исходников: `ffb2d2cb74a1`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_3d56ff4bdb00c6eb"></a>
## `qoi_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_graphics_qoi_readonly_void_6c3fac0109` | — |
| `size` | `int` | — |
| `desc` | `@c.qoi_desc` | — |
| `channels` | `int` | — |

```c
void * qoi_decode ( const void * data , int size , qoi_desc * desc , int channels )
```

Декодируйте изображение QOI из memory.

function либо возвращает NULL в случае сбоя (неверные parameter или сбой malloc), либо pointer на декодированные пиксели. В случае успеха структура qoi_desc заполняется описанием из заголовка файла.

После использования возвращаемые данные пикселей должны иметь вид free()d.

**Native result:** `void *`.

**Форма вызова [`qoi_decode`](../image.lm2#L65408):**

```lm2
image\qoi\qoi_decode(input_data input_size input_desc input_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [qoi.h:281](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L281) · [qoi.h:289](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L289)


<a id="method-capi_de18374fa8b80584"></a>
## `qoi_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `c.lmx_graphics_qoi_readonly_void_6c3fac0109` | — |
| `desc` | `c.lmx_graphics_qoi_readonly_qoi_desc_32e89d4622` | — |
| `out_len` | `@int` | — |

```c
void * qoi_encode ( const void * data , const qoi_desc * desc , int * out_len )
```

Закодируйте необработанные пиксели RGB или RGBA в изображение QOI в memory.

function либо возвращает NULL в случае сбоя (неверные parameter или сбой malloc), либо pointer на закодированные данные в случае успеха. В случае успеха out_len устанавливается на размер закодированных данных в byte.

После использования возвращаемые данные qoi должны иметь вид free()d.

**Native result:** `void *`.

**Форма вызова [`qoi_encode`](../image.lm2#L65391):**

```lm2
image\qoi\qoi_encode(input_data input_desc input_out_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [qoi.h:270](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L270) · [qoi.h:278](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L278)


<a id="method-capi_0f9e4e5c78e5c435"></a>
## `qoi_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_graphics_qoi_readonly_char_cb6b0f6e1b` | — |
| `desc` | `@c.qoi_desc` | — |
| `channels` | `int` | — |

```c
void * qoi_read ( const char * filename , qoi_desc * desc , int channels )
```

Считайте и декодируйте образ QOI из файловой системы. Если каналы — 0, используется количество каналов из заголовка файла. Если каналы 3 или 4, выходной format будет принудительно соответствовать этому количеству каналов.

function либо возвращает NULL в случае сбоя (неверные данные, сбой malloc или fopen), либо pointer на декодированные пиксели. В случае успеха структура qoi_desc будет заполнена описанием из заголовка файла.

После использования возвращаемые данные пикселей должны иметь вид free()d.

**Native result:** `void *`.

**Фрагмент исходного примера:**

```c

	pixels = (void *)stbi_load(argv[1], &w, &h, NULL, channels);
}
else if (STR_ENDS_WITH(argv[1], ".qoi")) {
	qoi_desc desc;
	pixels = qoi_read(argv[1], &desc, 0);
	channels = desc.channels;
	w = desc.width;
	h = desc.height;
}

if (pixels == NULL) {
	printf("Couldn't load/decode %s\n", argv[1]);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Входной PNG/QOI и имя выходного файла с расширением .png либо .qoi.

**Форма вызова [`qoi_read`](../image.lm2#L65376):**

```lm2
image\qoi\qoi_read(input_filename input_desc input_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [qoi.h:255](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L255) · [qoi.h:265](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L265) · [qoiconv.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qoi/qoiconv.c#L60)


<a id="method-capi_fcd773a6b86139d2"></a>
## `qoi_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_graphics_qoi_readonly_char_cb6b0f6e1b` | — |
| `data` | `c.lmx_graphics_qoi_readonly_void_6c3fac0109` | — |
| `desc` | `c.lmx_graphics_qoi_readonly_qoi_desc_32e89d4622` | — |

```c
int qoi_write ( const char * filename , const void * data , const qoi_desc * desc )
```

Закодируйте необработанные пиксели RGB или RGBA в изображение QOI и запишите его в файловую систему. Структура qoi_desc должна быть заполнена шириной, высотой изображения, количеством каналов (3 = RGB, 4 = RGBA)  и цветовым пространством.

function возвращает 0 в случае сбоя (неверные parameter, сбой fopen или malloc) или количество byte, записанных в случае успеха.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
int encoded = 0;
if (STR_ENDS_WITH(argv[2], ".png")) {
	encoded = stbi_write_png(argv[2], w, h, channels, pixels, 0);
}
else if (STR_ENDS_WITH(argv[2], ".qoi")) {
	encoded = qoi_write(argv[2], pixels, &(qoi_desc){
		.width = w,
		.height = h,
		.channels = channels,
		.colorspace = QOI_SRGB
	});
}

```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Входной PNG/QOI и имя выходного файла с расширением .png либо .qoi.

**Форма вызова [`qoi_write`](../image.lm2#L65360):**

```lm2
image\qoi\qoi_write(input_filename input_data input_desc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [qoi.h:245](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L245) · [qoi.h:252](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L252) · [qoiconv.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/qoi/qoiconv.c#L76)
