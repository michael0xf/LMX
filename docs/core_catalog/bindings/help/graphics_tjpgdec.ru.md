# graphics:tjpgdec — справка по методам

Закреплённая версия исходников: `R0.03 + official patch1 (2023-05-17; build view)`. Лицензия: Разрешительное уведомление ChaN.

<a id="example"></a>
## Пример на LMX · `jd_prepare`

Источник содержит 16 нулевых байтов. Подготовим декодер, рабочую область на 4096 байтов и функцию `readBytes`, которая возвращает 0 на конце потока.

```lm2
ReadJpegHeader:
    @image\tjpgdec\JDEC: decoder
    image\tjpgdec\jd_prepare_infunc_callback: readBytes
    @: pool
    @: source
    return: image\tjpgdec\JRESULT
    run:
        size_t: capacity 4096
        return: image\tjpgdec\jd_prepare(decoder readBytes pool capacity source)
```

До конца потока не найдено начало JPEG. Код `JDR_INP` (2) показывает, что продолжать декодирование нельзя.

[`jd_prepare`](#method-capi_2d369764c2d816c7)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_ad25fd77f65640fe"></a>
## `jd_decomp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jd` | `@JDEC` | Инициализированный decompression object. |
| `outfunc` | `jd_decomp_outfunc_callback` | Функция вывода RGB. |
| `scale` | `uint8_t` | Output de-scaling factor от 0 до 3. |

**Тип результата LMX:** `JRESULT`.

```c
JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )
```

**Нативный результат:** `JRESULT`.

**Форма вызова [`jd_decomp`](../image.lm2#L83265):**

```lm2
image\tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
```

**Реализация C:** [tjpgd.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1118)

Источник: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95) · [tjpgd.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1119) · [tjpgd.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1120) · [tjpgd.c:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1121)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Исходники автора: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jd` | `@JDEC` | Пустой decompressor object. |
| `infunc` | `jd_prepare_infunc_callback` | Функция чтения JPEG stream. |
| `pool` | `@` | Working buffer сессии decompression. |
| `sz_pool` | `size_t` | Размер working buffer. |
| `dev` | `@` | I/O device identifier сессии. |

**Тип результата LMX:** `JRESULT`.

```c
JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )
```

function TJpgDec API

**Нативный результат:** `JRESULT`.

**Форма вызова [`jd_prepare`](../image.lm2#L83284):**

```lm2
image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
```

**Реализация C:** [tjpgd.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-962)

Источник: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94) · [tjpgd.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L967) · [tjpgd.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L964) · [tjpgd.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L963) · [tjpgd.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L965) · [tjpgd.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L966)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Исходники автора: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)
