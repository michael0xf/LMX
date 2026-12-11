# media:jo_mp1 — справка по методам

Закреплённая версия исходников: `1.00 (upstream date 2014-26-1)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

<a id="example"></a>
## Пример на LMX · `jo_read_mp1`

Первые байты `FF F0` похожи на начало звукового кадра. Добавим шесть нулевых байтов. Подготовим пустой указатель для отсчётов и поля для количества, частоты и числа каналов.

```lm2
CheckAudioHeader:
    const_void_ptr: data
    @@short: samples
    @int: sampleCount
    @int: rate
    @int: channels
    return: native_bool
    run:
        int: length 8
        return: audio\jo_mp1\jo_read_mp1(data length samples sampleCount rate channels)
```

Декодер отвергает заголовок Layer I и обнуляет число отсчётов. Двух начальных байтов недостаточно для распознавания кадра.

[`jo_read_mp1`](#method-capi_dd7db9a5c2d6654c)

## Практические примеры

- [Декодировать бесшумный кадр MPEG Layer I](#scenario-more_systems_mp1_silent_frame)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_dd7db9a5c2d6654c"></a>
## `jo_read_mp1`

общественное достояние Простой, минималистичный декодер MPEG Layer 1 - http://jonolick.com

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

**Нативный результат:** `bool`.

**Форма вызова [`jo_read_mp1`](../audio.lm2#L40072):**

```lm2
audio\jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
```

<details>
<summary>Подробности из документации библиотеки</summary>

История изменений:
1.00 (2014-26-1) Первоначальный выпуск.

Основное использование:
int hz, channels, outputSize;
short *output;
jo_read_mp1(input, inputSize, output, outputSize, hz, channels);
// Do something with the data here
free(output);

</details>

Источник: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MPEG-1 Audio Layer I](https://ru.wikipedia.org/wiki/MPEG-1_Audio_Layer_I) · [Исходники автора: jo_mp1](https://www.jonolick.com/code.html)

<a id="scenario-more_systems_mp1_silent_frame"></a>
**Декодировать бесшумный кадр MPEG Layer I**

Подадим короткий кадр MPEG-1 Layer I с нулевым распределением битов по частотным полосам. Его декодирование даёт тишину в двух каналах.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMp1SilentFrame:
    return: int
    run:
        [136]uchar: frame
        Standard\memset(@frame[0] 0 136)
        frame[0] := 0xff
        frame[1] := 0xff
        frame[2] := 0x40
        @short: pcm 0
        int: count 0
        int: rate 0
        int: channels 0
        Standard\assert(audio\jo_mp1\jo_read_mp1(@frame[0] 136 @pcm @count @rate @channels))
        Standard\assert(pcm != 0 && count = 768 && rate = 44100 && channels = 2)
        int: i 0
        while: i < count
            Standard\assert(pcm[i] = 0)
            i += 1
        Standard\free(pcm)
        Standard\puts("MPEG Layer I: 384 silent stereo samples at 44100 Hz")
        return: 0
```

Возвращаются 768 целых значений PCM: по 384 на канал при 44100 Гц. Все значения равны нулю; полученный буфер освобождается приложением.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.lm3&lang=ru&ref=main#line-1)
