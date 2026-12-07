# graphics:nanojpeg — справка по методам

Закреплённая версия исходников: `1.3.6 (2026-11-03), SVN r21`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_1fe68c07d348c766"></a>
## `njDecode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jpeg` | `c.lmx_graphics_nanojpeg_readonly_void_f2c9c02075` | — |
| `size` | `c.lmx_graphics_nanojpeg_readonly_int_6d25af5a9d` | — |

```c
nj_result_t njDecode ( const void * jpeg , const int size )
```

njDecode: декодировать изображение JPEG. Декодирует дамп memory файла JPEG во внутренние buffer. parameter: jpeg = pointer на дамп memory. размер = Размер файла JPEG.

**Результат:** error code в случае неудачи или NJ_OK (ноль) в случае успеха.

**Форма вызова [`njDecode`](../image.lm2#L64756):**

```lm2
image\nanojpeg\njDecode(input_jpeg input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nanojpeg.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L132) · [nanojpeg.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138)


<a id="method-capi_7ebc52cc054eafed"></a>
## `njDone`

### Аргументы

Без аргументов.

```c
void njDone ( void )
```

njDone: Деинициализировать NanoJPEG. Сбрасывает внутреннее состояние NanoJPEG и освобождает всю memory, выделенную NanoJPEG во время выполнения. После вызова njDone() все еще возможно декодировать другое изображение.

**Native result:** `void`.

**Форма вызова [`njDone`](../image.lm2#L64809):**

```lm2
image\nanojpeg\njDone()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L167) · [nanojpeg.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171)


<a id="method-capi_37f50cffca86a3bb"></a>
## `njGetHeight`

### Аргументы

Без аргументов.

```c
int njGetHeight ( void )
```

njGetHeight: Возвращает высоту (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetHeight() не определен.

**Native result:** `int`.

**Форма вызова [`njGetHeight`](../image.lm2#L64779):**

```lm2
image\nanojpeg\njGetHeight()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L144) · [nanojpeg.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146)


<a id="method-capi_837502caa5cd4d3b"></a>
## `njGetImage`

### Аргументы

Без аргументов.

```c
unsigned char * njGetImage ( void )
```

njGetImage: возвращает декодированные данные изображения. Возвращает pointer на последнее изображение. Расположение memory побайтовое, сверху вниз, без каких-либо дополнений между строками. Пиксели цветных изображений будут храниться в виде трех последовательных byte для красного, зеленого и синего каналов. Таким образом, этот format данных совместим с format файлов PGM или PPM и texture format OpenGL GL_LUMINANCE8 или GL_RGB8. Если njDecode() завершился неудачно, результат njGetImage() не определен.

**Native result:** `unsigned char *`.

**Форма вызова [`njGetImage`](../image.lm2#L64769):**

```lm2
image\nanojpeg\njGetImage()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L153) · [nanojpeg.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160)


<a id="method-capi_6f2a7ce8bcc9359a"></a>
## `njGetImageSize`

### Аргументы

Без аргументов.

```c
int njGetImageSize ( void )
```

njGetImageSize: Возвращает размер (в byte) данных изображения, возвращаемых функцией njGetImage(). Если njDecode() завершился неудачно, результат njGetImageSize() не определен.

**Native result:** `int`.

**Форма вызова [`njGetImageSize`](../image.lm2#L64786):**

```lm2
image\nanojpeg\njGetImageSize()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L162) · [nanojpeg.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L165)


<a id="method-capi_ce856e10ad48ded1"></a>
## `njGetWidth`

### Аргументы

Без аргументов.

```c
int njGetWidth ( void )
```

njGetWidth: Возвращает ширину (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

**Native result:** `int`.

**Форма вызова [`njGetWidth`](../image.lm2#L64793):**

```lm2
image\nanojpeg\njGetWidth()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L140) · [nanojpeg.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142)


<a id="method-capi_c0e83c8c0708b7a8"></a>
## `njInit`

### Аргументы

Без аргументов.

```c
void njInit ( void )
```

njInit: инициализировать NanoJPEG. По соображениям безопасности ее следует вызывать хотя бы один раз перед использованием любой другой function NanoJPEG.

**Native result:** `void`.

**Форма вызова [`njInit`](../image.lm2#L64816):**

```lm2
image\nanojpeg\njInit()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L127) · [nanojpeg.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130)


<a id="method-capi_782971db28315e2c"></a>
## `njIsColor`

### Аргументы

Без аргументов.

```c
int njIsColor ( void )
```

njIsColor: Возвращает 1, если последнее декодированное изображение является цветным (RGB), или 0, если это изображение в оттенках серого. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

**Native result:** `int`.

**Форма вызова [`njIsColor`](../image.lm2#L64800):**

```lm2
image\nanojpeg\njIsColor()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nanojpeg.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L148) · [nanojpeg.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L151)
