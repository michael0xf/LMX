# graphics:tpng — справка по методам

Закреплённая версия исходников: `v1.0`. Лицензия: MIT, включая уведомления tinfl.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rawData` | `const uint8_t *` | Параметр исходного C-объявления. |
| `rawSize` | `uint32_t` | Параметр исходного C-объявления. |
| `w` | `uint32_t *` | Параметр исходного C-объявления. |
| `h` | `uint32_t *` | Параметр исходного C-объявления. |

```c
uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )
```

Возвращает buffer необработанных данных, содержащий 32-битный buffer данных RGBA. Должно быть освобождено.

**Native result:** `uint8_t *`.

**Форма вызова:**

```lm2
image\tpng\tpng_get_rgba(rawData := input_rawData; rawSize := input_rawSize; w := input_w; h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)
