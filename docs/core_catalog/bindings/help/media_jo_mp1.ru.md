# media:jo_mp1 — справка по методам

Закреплённая версия исходников: `1.00 (upstream date 2014-26-1)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_dd7db9a5c2d6654c"></a>
## `jo_read_mp1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `input` | `const void *` | Параметр исходного C-объявления. |
| `inputSize` | `int` | Параметр исходного C-объявления. |
| `output` | `short * *` | Параметр исходного C-объявления. |
| `outputSize` | `int *` | Параметр исходного C-объявления. |
| `hz` | `int *` | Параметр исходного C-объявления. |
| `channels` | `int *` | Параметр исходного C-объявления. |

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

**Native result:** `bool`.

**Форма вызова:**

```lm2
audio\jo_mp1\jo_read_mp1(input := input_input; inputSize := input_inputSize; output := input_output; outputSize := input_outputSize; hz := input_hz; channels := input_channels)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)
