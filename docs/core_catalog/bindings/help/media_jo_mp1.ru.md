# media:jo_mp1 — справка по методам

Закреплённая версия исходников: `1.00 (upstream date 2014-26-1)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_dd7db9a5c2d6654c"></a>
## `jo_read_mp1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr` | Входные данные, используемые операцией. † |
| `inputSize` | `int` | Длина или размер данных, на которые ссылается `input`. † |
| `output` | `@@short` | Место для результата операции. † |
| `outputSize` | `@int` | Длина или размер данных, на которые ссылается `output`. † |
| `hz` | `@int` | Принимает частоту дискретизации декодированного звука в отсчётах в секунду на канал. † |
| `channels` | `@int` | Принимает число каналов декодированного звука. † |

**Тип результата LMX:** `native_bool`.

```c
extern bool jo_read_mp1 ( const void * input , int inputSize , short ** output , int * outputSize , int * hz , int * channels )
```

общественное достояние Простой, минималистичный декодер MPEG Layer 1 - http://jonolick.com

История изменений:
1.00 (2014-26-1) Первоначальный выпуск.

Основное использование:
int hz, channels, outputSize;
short *output;
jo_read_mp1(input, inputSize, output, outputSize, hz, channels);
// Do something with the data here
free(output);

**Нативный результат:** `bool`.

**Форма вызова [`jo_read_mp1`](../audio.lm2#L40072):**

```lm2
audio\jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MPEG-1 Audio Layer I](https://ru.wikipedia.org/wiki/MPEG-1_Audio_Layer_I) · [Исходники автора: jo_mp1](https://www.jonolick.com/code.html)
