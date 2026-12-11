# graphics:tpng — справка по методам

Закреплённая версия исходников: `v1.0`. Лицензия: MIT, включая уведомления tinfl.

<a id="example"></a>
## Пример на LMX · `tpng_get_rgba`

Вместо сигнатуры PNG передадим восемь нулевых байтов. В полях ширины и высоты заранее запишем 99.

```lm2
TryPng:
    const_uint8_t_ptr: signature
    @uint32_t: width
    @uint32_t: height
    return: @uint8_t
    run:
        uint32_t: size 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

Декодер вернёт пустой указатель и обнулит оба поля. Так размеры предыдущего изображения не попадут в результат.

[`tpng_get_rgba`](#method-capi_fccffc9fb2add23b)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rawData` | `const_uint8_t_ptr` | Закодированные данные PNG для декодирования в пиксели RGBA. † |
| `rawSize` | `uint32_t` | Длина закодированных данных PNG в байтах. † |
| `w` | `@uint32_t` | Место возврата ширины декодированного изображения. † |
| `h` | `@uint32_t` | Место возврата высоты декодированного изображения. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )
```

Возвращает buffer необработанных данных, содержащий 32-битный buffer данных RGBA. Должно быть освобождено.

**Нативный результат:** `uint8_t *`.

**Форма вызова [`tpng_get_rgba`](../image.lm2#L83306):**

```lm2
image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
```

**Реализация C:** [tpng.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=ru#line-262)

Источник: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45) · [tpng.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tpng/tpng.h#L45)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: tpng: tpng_get_rgba](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)
