# extras:qrcodegen — справка по методам

Закреплённая версия исходников: `v1.8.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `qrcodegen_isNumeric`

Для строки C `123456` проверим, можно ли записать данные в QR-код в компактном числовом режиме.

```lm2
NumericQr:
    const: @char: text
    return: native_bool
    run:
        return: image\code\qrcodegen\qrcodegen_isNumeric(text)
```

Все шесть символов — цифры, поэтому метод возвращает истину. Если появится буква, нужно будет выбрать другой режим.

[`qrcodegen_isNumeric`](#method-capi_4768e115539dce6b)

## Практические примеры

- [Подобрать размер QR для двоичных данных](#scenario-qr-binary-capacity)
- [Превратить короткий текст в сетку QR](#scenario-qr-text-grid)

## Примеры вызовов

[`qrcodegen_getSize`](#worked-capi_be22a293de9daf6d) · [`qrcodegen_makeNumeric`](#worked-capi_d61d105219a1b755)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_32335b1553244aae"></a>
## `qrcodegen_calcSegmentBufferSize`

Возвращает количество byte (uint8_t), необходимое для buffer данных сегмента, содержащего заданное количество символов, в данном режиме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mode` | `enum_qrcodegen_Mode` | Режим данных создаваемого QR-сегмента. † |
| `numChars` | `size_t` | Количество символов сегмента; в байтовом режиме это число байтов, а в режиме ECI — ноль. † |

**Тип результата LMX:** `size_t`.

```c
size_t qrcodegen_calcSegmentBufferSize ( enum qrcodegen_Mode mode , size_t numChars )
```

**Нативный результат:** `size_t`.

**Фрагмент исходного примера:**

```c
	if (ok)
		printQr(qrcode);
	free(concat);
}
{
	uint8_t *segBuf0 = malloc(qrcodegen_calcSegmentBufferSize(qrcodegen_Mode_ALPHANUMERIC, strlen(silver0)) * sizeof(uint8_t));
	uint8_t *segBuf1 = malloc(qrcodegen_calcSegmentBufferSize(qrcodegen_Mode_NUMERIC, strlen(silver1)) * sizeof(uint8_t));
	if (segBuf0 == NULL || segBuf1 == NULL) {
		perror("malloc");
		exit(EXIT_FAILURE);
	}
	struct qrcodegen_Segment segs[] = {
		qrcodegen_makeAlphanumeric(silver0, segBuf0),
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_calcSegmentBufferSize`](../image.lm2#L2004):**

```lm2
image\code\qrcodegen\qrcodegen_calcSegmentBufferSize(input_mode input_numChars)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает количество byte (uint8_t), необходимое для buffer данных сегмента, содержащего заданное количество символов, в данном режиме.

Примечания: - В случае ошибки возвращает SIZE_MAX, т. е. numChars > INT16_MAX , или внутренний расчет количества необходимых bit превышает INT16_MAX (т. е. 32767). - В противном случае все действительные результаты находятся в диапазоне [0, ceil(INT16_MAX / 8)], i.e. не более 4096. - Пользователь может выделить для buffer больше byte, чем необходимо. - Для байтового режима numChars измеряет количество byte, а не кодовых точек Unicode. - Для В режиме ECI numChars должен быть 0, и возвращается наихудшее количество byte. Фактический сегмент ECI может иметь более короткие данные.

Для режимов, отличных от ECI, результат будет точным.

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-832)

Источник: [qrcodegen.c:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-831) · [qrcodegen.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-321) · [Адаптер LMX: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1992) · [qrcodegen.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-332) · [Адаптер LMX: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1992) · [qrcodegen-demo.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-144) · [qrcodegen.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-332) · [Адаптер LMX: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1992)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:332 (qrcodegen: qrcodegen_calcSegmentBufferSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-332) · [Адаптер LMX: image.lm2:1992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1992)


<a id="method-capi_65187046eaffcf92"></a>
## `qrcodegen_encodeBinary`

Кодирует заданные двоичные данные в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dataAndTemp` | `@[]uint8_t` | Буфер исходных двоичных данных, затем используемый кодировщиком как рабочая память. † |
| `dataLen` | `size_t` | Количество исходных байтов в dataAndTemp. † |
| `qrcode` | `@[]uint8_t` | Буфер результата для закодированного QR-символа, включая сетку модулей. † |
| `ecl` | `enum_qrcodegen_Ecc` | Запрошенный минимальный уровень коррекции ошибок QR-кода. † |
| `minVersion` | `int` | Минимально допустимая версия создаваемого QR-символа. † |
| `maxVersion` | `int` | Максимально допустимая версия создаваемого QR-символа. † |
| `mask` | `enum_qrcodegen_Mask` | Шаблон маски QR-кода либо qrcodegen_Mask_AUTO для автоматического выбора. † |
| `boostEcl` | `native_bool` | Разрешение повысить уровень коррекции ошибок, если выбранная версия QR-кода это позволяет. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_encodeBinary ( uint8_t dataAndTemp [ ] , size_t dataLen , uint8_t qrcode [ ] , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl )
```

**Нативный результат:** `bool`.

**Форма вызова [`qrcodegen_encodeBinary`](../image.lm2#L2043):**

```lm2
image\code\qrcodegen\qrcodegen_encodeBinary(input_dataAndTemp input_dataLen input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется 1 <= minVersion <= maxVersion <= 40.

. Для вывода автоматически выбирается наименьшая возможная версия кода QR в заданном диапазоне. Если boostEcl истинно, то уровень результата ECC может быть выше, чем argument ecl, если это можно сделать без увеличения версии. mask находится в диапазоне от qrcodegen_Mask_0 до 7, чтобы принудительно использовать эту mask, или qrcodegen_Mask_AUTO, чтобы автоматически выбрать подходящую mask (что может быть медленным).

По поводу array, положим len = qrcodegen_BUFFER_LEN_FOR_VERSION(maxVersion):
-  перед вызовом function:
— Диапазоны array dataAndTemp[0 : len] и qrcode[0 :len] должны разрешать чтение и запись; следовательно, каждый array должен иметь длину не менее len.
- Два диапазона не должны перекрываться (алиасинг).
- Диапазон входного array dataAndTemp[0 : dataLen]  обычно должен быть допустимым UTF-8 text, но не требуется стандартом кода QR.
— Исходное состояние dataAndTemp[dataLen : len] и qrcode[0 : len] может быть неинициализировано, поскольку function всегда записывает перед чтением.
- После возврата function:
— Оба диапазона не гарантируют, какие элементы инициализируются и какие значения сохраняются.
- dataAndTemp не содержит полезных данных и его следует рассматривать как полностью неинициализированный.
- В случае успеха qrcode можно передать в qrcodegen_getSize() и qrcodegen_getModule().

В случае успеха результирующий код QR будет использовать байтовый режим для кодирования данных.

В самом оптимистичном случае код QR версии 40 с младшим ECC может содержать любую последовательность byte длиной до 2953. Это жесткий верхний предел стандарта кода QR.

Пожалуйста, обратитесь к спецификации кода QR для получения информации о емкости данных для каждой версии, уровне ECC и режиме кодирования текста.

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-167)

Источник: [qrcodegen.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-166) · [qrcodegen.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-191) · [Адаптер LMX: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2023) · [qrcodegen.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-226) · [Адаптер LMX: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2023) · [qrcodegen.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-226) · [Адаптер LMX: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2023)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:226 (qrcodegen: qrcodegen_encodeBinary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-226) · [Адаптер LMX: image.lm2:2023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2023)

<a id="scenario-qr-binary-capacity"></a>
**Подобрать размер QR для двоичных данных**

Подготовим 40 двоичных байтов, включая нулевой. Сначала ограничим код версией 1, затем разрешим версии до 4.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"
include: "../bindings/extensions/qrcodegen.lm2"

QrBinaryCapacity:
    return: int
    run:
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: data
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: code
        int: i := 0
        while: i < 40
            data[i] := (i * 7) & 255
            i += 1
        if: image\code\qrcodegen_encodeBinary(@data[0] 40 @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 1 QrcodeNative\qrcodegen_Mask_1() 0) != 0
            return: 1
        i := 0
        while: i < 40
            data[i] := (i * 7) & 255
            i += 1
        if: image\code\qrcodegen_encodeBinary(@data[0] 40 @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 4 QrcodeNative\qrcodegen_Mask_1() 0) = 0
            return: 1
        if: image\code\qrcodegen_getSize(@code[0]) != 29
            return: 1
        if: image\code\qrcodegen_getModule(@code[0] 28 0) = 0 || image\code\qrcodegen_getModule(@code[0] 27 1) != 0
            return: 1
        Standard\puts("qr-binary-capacity: ok")
        return: 0
```

В первую попытку данные не помещаются. Во вторую выбирается версия 3 с сеткой 29×29; первый нулевой байт не завершает двоичное сообщение.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d3a76b5635b38a20"></a>
## `qrcodegen_encodeSegments`

Кодирует данные сегменты в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию на данном уровне ECC, возвращается false.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segs` | `const: @[]struct_qrcodegen_Segment` | Упорядоченная последовательность сегментов данных для QR-кодирования. † |
| `len` | `size_t` | Количество сегментов данных QR-кода в массиве segs. † |
| `ecl` | `enum_qrcodegen_Ecc` | Запрошенный минимальный уровень коррекции ошибок QR-кода. † |
| `tempBuffer` | `@[]uint8_t` | Рабочий буфер, используемый при построении QR-символа. † |
| `qrcode` | `@[]uint8_t` | Буфер результата для закодированного QR-символа, включая сетку модулей. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_encodeSegments ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )
```

**Нативный результат:** `bool`.

**Фрагмент исходного примера:**

```c
		}
		struct qrcodegen_Segment segs[] = {
			qrcodegen_makeAlphanumeric(silver0, segBuf0),
			qrcodegen_makeNumeric(silver1, segBuf1),
		};
		ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
		free(segBuf0);
		free(segBuf1);
		if (ok)
			printQr(qrcode);
	}
}

```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_encodeSegments`](../image.lm2#L1955):**

```lm2
image\code\qrcodegen\qrcodegen_encodeSegments(input_segs input_len input_ecl input_tempBuffer input_qrcode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для вывода автоматически выбирается наименьшая возможная версия кода QR. Уровень результата ECC может быть выше, чем argument ecl, если это можно сделать без увеличения версии.

Что касается байтовых array, положим len = qrcodegen_BUFFER_LEN_FOR_VERSION(qrcodegen_VERSION_MAX):
-  перед вызовом function:
— Диапазоны array tempBuffer[0 : len] и qrcode[0 :len] должны разрешать чтение и запись; следовательно, каждый array должен иметь длину не менее len.
- Два диапазона не должны перекрываться (алиасинг).
— Исходное состояние обоих диапазонов может быть неинициализировано, поскольку function всегда записывает перед чтением.
— Сегменты входного array могут содержать сегменты, buffer данных которых перекрываются с tempBuffer.
- После возврата function:
— Оба диапазона не гарантируют, какие элементы инициализируются и какие значения сохраняются.
- tempBuffer не содержит полезных данных и его следует рассматривать как полностью неинициализированный.
- Любой сегмент, buffer данных которого перекрывается с tempBuffer[0 : len], должен рассматриваться как имеющий недопустимые значения в этом array.
- В случае успеха qrcode можно передать в qrcodegen_getSize() и qrcodegen_getModule().

Пожалуйста, обратитесь к спецификации кода QR для получения информации о емкости данных для каждой версии, уровне ECC и режиме кодирования текста.

Эта function позволяет пользователю создавать собственную последовательность сегментов, которая переключается между режимами (например, буквенно-цифровым и байтовым) для кодирования текста в меньшем пространстве.
Это API низкого уровня; API высокого уровня — это qrcodegen_encodeText() и qrcodegen_encodeBinary().

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-196)

Источник: [qrcodegen.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-195) · [qrcodegen.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1941) · [qrcodegen.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1941) · [qrcodegen-demo.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-154) · [qrcodegen.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1941)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:263 (qrcodegen: qrcodegen_encodeSegments)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:1941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1941)


<a id="method-capi_7f218d1787f90060"></a>
## `qrcodegen_encodeSegmentsAdvanced`

Кодирует данные сегменты в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `segs` | `const: @[]struct_qrcodegen_Segment` | Упорядоченная последовательность сегментов данных для QR-кодирования. † |
| `len` | `size_t` | Количество сегментов данных QR-кода в массиве segs. † |
| `ecl` | `enum_qrcodegen_Ecc` | Запрошенный минимальный уровень коррекции ошибок QR-кода. † |
| `minVersion` | `int` | Минимально допустимая версия создаваемого QR-символа. † |
| `maxVersion` | `int` | Максимально допустимая версия создаваемого QR-символа. † |
| `mask` | `enum_qrcodegen_Mask` | Шаблон маски QR-кода либо qrcodegen_Mask_AUTO для автоматического выбора. † |
| `boostEcl` | `native_bool` | Разрешение повысить уровень коррекции ошибок, если выбранная версия QR-кода это позволяет. † |
| `tempBuffer` | `@[]uint8_t` | Рабочий буфер, используемый при построении QR-символа. † |
| `qrcode` | `@[]uint8_t` | Буфер результата для закодированного QR-символа, включая сетку модулей. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_encodeSegmentsAdvanced ( const struct qrcodegen_Segment segs [ ] , size_t len , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] )
```

**Нативный результат:** `bool`.

**Форма вызова [`qrcodegen_encodeSegmentsAdvanced`](../image.lm2#L1936):**

```lm2
image\code\qrcodegen\qrcodegen_encodeSegmentsAdvanced(input_segs input_len input_ecl input_minVersion input_maxVersion input_mask input_boostEcl input_tempBuffer input_qrcode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Требуется 1 <= minVersion <= maxVersion <= 40.

. Для вывода автоматически выбирается наименьшая возможная версия кода QR в заданном диапазоне. Если boostEcl истинно, то уровень результата ECC может быть выше, чем argument ecl, если это можно сделать без увеличения версии. mask находится в диапазоне от qrcodegen_Mask_0 до 7, чтобы принудительно использовать эту mask, или qrcodegen_Mask_AUTO, чтобы автоматически выбрать подходящую mask (что может быть медленным).

О байтовых array, положим len = qrcodegen_BUFFER_LEN_FOR_VERSION(qrcodegen_VERSION_MAX):
-  перед вызовом function:
— Диапазоны array tempBuffer[0 : len] и qrcode[0 :len] должны разрешать чтение и запись; следовательно, каждый array должен иметь длину не менее len.
- Два диапазона не должны перекрываться (алиасинг).
— Исходное состояние обоих диапазонов может быть неинициализировано, поскольку function всегда записывает перед чтением.
— Сегменты входного array могут содержать сегменты, buffer данных которых перекрываются с tempBuffer.
- После возврата function:
— Оба диапазона не гарантируют, какие элементы инициализируются и какие значения сохраняются.
- tempBuffer не содержит полезных данных и его следует рассматривать как полностью неинициализированный.
- Любой сегмент, buffer данных которого перекрывается с tempBuffer[0 : len], должен рассматриваться как имеющий недопустимые значения в этом array.
- В случае успеха qrcode можно передать в qrcodegen_getSize() и qrcodegen_getModule().

Пожалуйста, обратитесь к спецификации кода QR для получения информации о емкости данных для каждой версии, уровне ECC и режиме кодирования текста.

Эта function позволяет пользователю создавать собственную последовательность сегментов, которая переключается между режимами (например, буквенно-цифровым и байтовым) для кодирования текста в меньшем пространстве.
Это API низкого уровня; API высокого уровня — это qrcodegen_encodeText() и qrcodegen_encodeBinary().

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-204)

Источник: [qrcodegen.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-203) · [qrcodegen.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-267) · [Адаптер LMX: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1915) · [qrcodegen.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-302) · [Адаптер LMX: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1915) · [qrcodegen.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-302) · [Адаптер LMX: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1915)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:302 (qrcodegen: qrcodegen_encodeSegmentsAdvanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-302) · [Адаптер LMX: image.lm2:1915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1915)


<a id="method-capi_8accdad006b01311"></a>
## `qrcodegen_encodeText`

Кодирует данную текстовую string в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `tempBuffer` | `@[]uint8_t` | Рабочий буфер, используемый при построении QR-символа. † |
| `qrcode` | `@[]uint8_t` | Буфер результата для закодированного QR-символа, включая сетку модулей. † |
| `ecl` | `enum_qrcodegen_Ecc` | Запрошенный минимальный уровень коррекции ошибок QR-кода. † |
| `minVersion` | `int` | Минимально допустимая версия создаваемого QR-символа. † |
| `maxVersion` | `int` | Максимально допустимая версия создаваемого QR-символа. † |
| `mask` | `enum_qrcodegen_Mask` | Шаблон маски QR-кода либо qrcodegen_Mask_AUTO для автоматического выбора. † |
| `boostEcl` | `native_bool` | Разрешение повысить уровень коррекции ошибок, если выбранная версия QR-кода это позволяет. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_encodeText ( const char * text , uint8_t tempBuffer [ ] , uint8_t qrcode [ ] , enum qrcodegen_Ecc ecl , int minVersion , int maxVersion , enum qrcodegen_Mask mask , bool boostEcl )
```

**Нативный результат:** `bool`.

**Фрагмент исходного примера:**

```c
	enum qrcodegen_Ecc errCorLvl = qrcodegen_Ecc_LOW;  // Error correction level

	// Make and print the QR Code symbol
	uint8_t qrcode[qrcodegen_BUFFER_LEN_MAX];
	uint8_t tempBuffer[qrcodegen_BUFFER_LEN_MAX];
	bool ok = qrcodegen_encodeText(text, tempBuffer, qrcode, errCorLvl,
		qrcodegen_VERSION_MIN, qrcodegen_VERSION_MAX, qrcodegen_Mask_AUTO, true);
	if (ok)
		printQr(qrcode);
}


// Creates a variety of QR Codes that exercise different features of the library, and prints each one to the console.
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_encodeText`](../image.lm2#L1910):**

```lm2
image\code\qrcodegen\qrcodegen_encodeText(input_text input_tempBuffer input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Входной текст должен быть закодирован в UTF-8  и не содержать NUL.
Требуется 1 <= minVersion <= maxVersion <= 40.

. Для вывода автоматически выбирается наименьшая возможная версия кода QR в заданном диапазоне. Если boostEcl истинно, то уровень результата ECC может быть выше, чем argument ecl, если это можно сделать без увеличения версии. mask находится в диапазоне от qrcodegen_Mask_0 до 7, чтобы принудительно использовать эту mask, или qrcodegen_Mask_AUTO, чтобы автоматически выбрать подходящую mask (что может быть медленным).

По поводу array, положим len = qrcodegen_BUFFER_LEN_FOR_VERSION(maxVersion):
-  перед вызовом function:
— Диапазоны array tempBuffer[0 : len] и qrcode[0 :len] должны разрешать чтение и запись; следовательно, каждый array должен иметь длину не менее len.
- Два диапазона не должны перекрываться (алиасинг).
— Исходное состояние обоих диапазонов может быть неинициализировано, поскольку function всегда записывает перед чтением.
- После возврата function:
— Оба диапазона не гарантируют, какие элементы инициализируются и какие значения сохраняются.
- tempBuffer не содержит полезных данных и его следует рассматривать как полностью неинициализированный.
- В случае успеха qrcode можно передать в qrcodegen_getSize() и qrcodegen_getModule().

В случае успеха результирующий код QR может использовать числовой, буквенно-цифровой или байтовый режим для кодирования текста.

В наиболее оптимистичном случае код QR версии 40 с младшим ECC может содержать любую string UTF-8  длиной до 2953 byte или любую буквенно-цифровую string длиной до 4296 символов или любую string цифр до Символы 7089.
Эти цифры представляют собой жесткий верхний предел стандарта кода QR.

Пожалуйста, обратитесь к спецификации кода QR для получения информации о емкости данных для каждой версии, уровне ECC и режиме кодирования текста.

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-129)

Источник: [qrcodegen.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-128) · [qrcodegen.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-150) · [Адаптер LMX: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1891) · [qrcodegen.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1891) · [qrcodegen-demo.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-64) · [qrcodegen.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1891)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:187 (qrcodegen: qrcodegen_encodeText)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:1891](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1891)

<a id="scenario-qr-text-grid"></a>
**Превратить короткий текст в сетку QR**

Закодируем HELLO WORLD в QR версии 1 со средним уровнем коррекции ошибок и фиксированной маской. Затем прочитаем модули сетки через qrcodegen_getModule.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/image.lm2"
include: "../bindings/extensions/qrcodegen.lm2"

QrTextGrid:
    return: int
    run:
        []char: payload := "HELLO WORLD\0"
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: work
        [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uint8_t: code
        if: image\code\qrcodegen_encodeText(@payload[0] @work[0] @code[0] QrcodeNative\qrcodegen_Ecc_MEDIUM() 1 1 QrcodeNative\qrcodegen_Mask_0() 0) = 0
            return: 1
        int: size := image\code\qrcodegen_getSize(@code[0])
        if: size != 21 || image\code\qrcodegen_getModule(@code[0] 0 0) = 0
            return: 1
        if: image\code\qrcodegen_getModule(@code[0] 1 1) != 0 || image\code\qrcodegen_getModule(@code[0] 3 3) = 0
            return: 1
        int:
            dark := 0
            y := 0
        while: y < size
            int: x := 0
            while: x < size
                dark += image\code\qrcodegen_getModule(@code[0] x y)
                x += 1
            y += 1
        if: dark <= 0 || dark >= size * size
            return: 1
        Standard\puts("qr-text-grid: ok")
        return: 0
```

Размер сетки равен 21×21. Проверяются тёмная внешняя рамка, светлый промежуток и тёмный центр углового поискового узора.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_a122e965b5e2274b"></a>
## `qrcodegen_getModule`

Возвращает цвет модуля (пикселя) по заданным координатам, который является ложным для светлого или истинным для темного. В верхнем левом углу указаны координаты (x=0, y=0). Если данные координаты выходят за пределы, возвращается false (свет).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qrcode` | `const: @[]uint8_t` | Закодированный QR-символ, сетка модулей которого считывается. † |
| `x` | `int` | Горизонтальный индекс модуля в сетке QR-кода. † |
| `y` | `int` | Вертикальный индекс модуля в сетке QR-кода. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_getModule ( const uint8_t qrcode [ ] , int x , int y )
```

**Нативный результат:** `bool`.

**Фрагмент исходного примера:**

```c
static void printQr(const uint8_t qrcode[]) {
	int size = qrcodegen_getSize(qrcode);
	int border = 4;
	for (int y = -border; y < size + border; y++) {
		for (int x = -border; x < size + border; x++) {
			fputs((qrcodegen_getModule(qrcode, x, y) ? "##" : "  "), stdout);
		}
		fputs("\n", stdout);
	}
	fputs("\n", stdout);
}
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_getModule`](../image.lm2#L1971):**

```lm2
image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-762)

Источник: [qrcodegen.c:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-761) · [qrcodegen.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1960) · [qrcodegen.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-380) · [Адаптер LMX: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1960) · [qrcodegen-demo.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-330) · [qrcodegen.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-380) · [Адаптер LMX: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1960)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:380 (qrcodegen: qrcodegen_getModule)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-380) · [Адаптер LMX: image.lm2:1960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1960)


<a id="method-capi_be22a293de9daf6d"></a>
## `qrcodegen_getSize`

Возвращает длину стороны заданного кода QR, предполагая, что кодирование прошло успешно. Результат находится в диапазоне [21, 177]. . Обратите внимание, что длина buffer array связана с длиной стороны: каждый 'uint8_t qrcode[]' должен иметь длину не менее qrcodegen_BUFFER_LEN_FOR_VERSION(версия), что равно ceil(size^2 / 8 + 1).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `qrcode` | `const: @[]uint8_t` | Закодированный QR-символ, сетка модулей которого считывается. † |

**Тип результата LMX:** `int`.

```c
int qrcodegen_getSize ( const uint8_t qrcode [ ] )
```

**Нативный результат:** `int`.

**Фрагмент исходного примера:**

```c

/*---- Utilities ----*/

// Prints the given QR Code to the console.
static void printQr(const uint8_t qrcode[]) {
	int size = qrcodegen_getSize(qrcode);
	int border = 4;
	for (int y = -border; y < size + border; y++) {
		for (int x = -border; x < size + border; x++) {
			fputs((qrcodegen_getModule(qrcode, x, y) ? "##" : "  "), stdout);
		}
		fputs("\n", stdout);
	}
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_getSize`](../image.lm2#L1824):**

```lm2
image\code\qrcodegen\qrcodegen_getSize(input_qrcode)
```

<a id="worked-capi_be22a293de9daf6d"></a>
**Пример на LMX · `qrcodegen_getSize`**

Сравним результат `qrcodegen_getSize` с порогом 16, включая саму границу.

```lm2
int:
    measured := image\code\qrcodegen\qrcodegen_getSize(qrcode)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-752)

Источник: [qrcodegen.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-751) · [qrcodegen.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-366) · [Адаптер LMX: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1816) · [qrcodegen.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1816) · [qrcodegen-demo.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-326) · [qrcodegen.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1816)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:372 (qrcodegen: qrcodegen_getSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1816)


<a id="method-capi_afdcdccab64f388a"></a>
## `qrcodegen_isAlphanumeric`

Проверяет, может ли данная string быть закодирована как сегмент в буквенно-цифровом режиме. string является кодируемой, если каждый символ находится в следующем наборе: от 0 до 9, от A до Z (только заглавные буквы), пробел, доллар, процент, звездочка, плюс, дефис, точка, косая черта, двоеточие.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_isAlphanumeric ( const char * text )
```

**Нативный результат:** `bool`.

**Форма вызова [`qrcodegen_isAlphanumeric`](../image.lm2#L1804):**

```lm2
image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-821)

Источник: [qrcodegen.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-820) · [qrcodegen.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-313) · [Адаптер LMX: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796) · [qrcodegen.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-318) · [Адаптер LMX: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:318 (qrcodegen: qrcodegen_isAlphanumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-318) · [Адаптер LMX: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)


<a id="method-capi_4768e115539dce6b"></a>
## `qrcodegen_isNumeric`

Проверяет, может ли данная string быть закодирована как сегмент в числовом режиме. string является кодируемой, если каждый символ находится в диапазоне от 0 до 9.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `native_bool`.

```c
bool qrcodegen_isNumeric ( const char * text )
```

**Нативный результат:** `bool`.

**Форма вызова [`qrcodegen_isNumeric`](../image.lm2#L1811):**

```lm2
image\code\qrcodegen\qrcodegen_isNumeric(input_text)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-810)

Источник: [qrcodegen.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-809) · [qrcodegen.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-306) · [Адаптер LMX: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796) · [qrcodegen.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-310) · [Адаптер LMX: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:310 (qrcodegen: qrcodegen_isNumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-310) · [Адаптер LMX: image.lm2:1796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)


<a id="method-capi_b8f00c94c4a07583"></a>
## `qrcodegen_makeAlphanumeric`

Возвращает сегмент, представляющий данную текстовую string, закодированную в буквенно-цифровом режиме. Допустимые символы: от 0 до 9, от A до Z (только заглавные буквы), пробел, доллар, процент, звездочка, плюс, дефис, точка, косая черта, двоеточие.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `buf` | `@[]uint8_t` | Память для закодированных битовых данных создаваемого сегмента. † |

**Тип результата LMX:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeAlphanumeric ( const char * text , uint8_t buf [ ] )
```

**Нативный результат:** `struct qrcodegen_Segment`.

**Фрагмент исходного примера:**

```c
if (segBuf0 == NULL || segBuf1 == NULL) {
	perror("malloc");
	exit(EXIT_FAILURE);
}
struct qrcodegen_Segment segs[] = {
	qrcodegen_makeAlphanumeric(silver0, segBuf0),
	qrcodegen_makeNumeric(silver1, segBuf1),
};
ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
free(segBuf0);
free(segBuf1);
if (ok)
	printQr(qrcode);
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_makeAlphanumeric`](../image.lm2#L1886):**

```lm2
image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-925)

Источник: [qrcodegen.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-924) · [qrcodegen.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1877) · [qrcodegen.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1877) · [qrcodegen-demo.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-151) · [qrcodegen.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1877)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:354 (qrcodegen: qrcodegen_makeAlphanumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1877)


<a id="method-capi_0fd95e0845734005"></a>
## `qrcodegen_makeBytes`

Возвращает сегмент, представляющий заданные двоичные данные, закодированные в байтовом режиме. Все входные array byte приемлемы. Любая текстовая string может быть преобразована в UTF-8 bytes и закодирована как сегмент байтового режима.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @[]uint8_t` | Исходные байты для сегмента QR-кода в байтовом режиме. † |
| `len` | `size_t` | Количество исходных байтов сегмента. † |
| `buf` | `@[]uint8_t` | Память для закодированных битовых данных создаваемого сегмента. † |

**Тип результата LMX:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeBytes ( const uint8_t data [ ] , size_t len , uint8_t buf [ ] )
```

**Нативный результат:** `struct qrcodegen_Segment`.

**Фрагмент исходного примера:**

```c
if (segBuf0 == NULL || segBuf1 == NULL || segBuf2 == NULL) {
	perror("malloc");
	exit(EXIT_FAILURE);
}
struct qrcodegen_Segment segs[] = {
	qrcodegen_makeBytes(bytes, strlen(golden0), segBuf0),
	qrcodegen_makeNumeric(golden1, segBuf1),
	qrcodegen_makeAlphanumeric(golden2, segBuf2),
};
free(bytes);
ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
free(segBuf0);
free(segBuf1);
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_makeBytes`](../image.lm2#L1987):**

```lm2
image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-876)

Источник: [qrcodegen.c:875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-875) · [qrcodegen.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-335) · [Адаптер LMX: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1976) · [qrcodegen.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-340) · [Адаптер LMX: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1976) · [qrcodegen-demo.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-200) · [qrcodegen.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-340) · [Адаптер LMX: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1976)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:340 (qrcodegen: qrcodegen_makeBytes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-340) · [Адаптер LMX: image.lm2:1976](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1976)


<a id="method-capi_56f12dbc5a34ae1f"></a>
## `qrcodegen_makeEci`

Возвращает сегмент, представляющий указатель расширенной интерпретации канала (ECI) с заданным значением назначения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `assignVal` | `long` | Код назначения Extended Channel Interpretation для кодирования. † |
| `buf` | `@[]uint8_t` | Память для закодированных битовых данных создаваемого сегмента. † |

**Тип результата LMX:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeEci ( long assignVal , uint8_t buf [ ] )
```

**Нативный результат:** `struct qrcodegen_Segment`.

**Форма вызова [`qrcodegen_makeEci`](../image.lm2#L2018):**

```lm2
image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-959)

Источник: [qrcodegen.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-958) · [qrcodegen.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2009) · [qrcodegen.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-361) · [Адаптер LMX: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2009) · [qrcodegen.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-361) · [Адаптер LMX: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2009)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:361 (qrcodegen: qrcodegen_makeEci)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-361) · [Адаптер LMX: image.lm2:2009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2009)


<a id="method-capi_d61d105219a1b755"></a>
## `qrcodegen_makeNumeric`

Возвращает сегмент, представляющий заданную string десятичных цифр, закодированную в числовом режиме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `digits` | `const: @char` | Строка десятичных цифр для сегмента QR-кода в числовом режиме. † |
| `buf` | `@[]uint8_t` | Память для закодированных битовых данных создаваемого сегмента. † |

**Тип результата LMX:** `struct_qrcodegen_Segment`.

```c
struct qrcodegen_Segment qrcodegen_makeNumeric ( const char * digits , uint8_t buf [ ] )
```

**Нативный результат:** `struct qrcodegen_Segment`.

**Фрагмент исходного примера:**

```c
		perror("malloc");
		exit(EXIT_FAILURE);
	}
	struct qrcodegen_Segment segs[] = {
		qrcodegen_makeAlphanumeric(silver0, segBuf0),
		qrcodegen_makeNumeric(silver1, segBuf1),
	};
	ok = qrcodegen_encodeSegments(segs, sizeof(segs) / sizeof(segs[0]), qrcodegen_Ecc_LOW, tempBuffer, qrcode);
	free(segBuf0);
	free(segBuf1);
	if (ok)
		printQr(qrcode);
}
```

Входные тексты приведены в коде. Результат поступит в стандартный вывод. Лицензия примера — MIT.

**Форма вызова [`qrcodegen_makeNumeric`](../image.lm2#L1873):**

```lm2
image\code\qrcodegen\qrcodegen_makeNumeric(input_digits input_buf)
```

<a id="worked-capi_d61d105219a1b755"></a>
**Пример на LMX · `qrcodegen_makeNumeric`**

Соберём входные данные для `qrcodegen_makeNumeric` в одном описании метода.

```lm2
ReadQrcodegenMakeNumeric:
    const: @char: digits
    @[]uint8_t: buf
    return: image\code\qrcodegen\struct_qrcodegen_Segment
    run:
        return: image\code\qrcodegen\qrcodegen_makeNumeric(digits buf)
```

При вызове `run` получим значение типа `struct_qrcodegen_Segment`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. комментарий к документации в заголовочном файле.

</details>

**Реализация C:** [qrcodegen.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-891)

Источник: [qrcodegen.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-890) · [qrcodegen.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-343) · [Адаптер LMX: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1865) · [qrcodegen.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1865) · [qrcodegen-demo.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fqrcodegen%2Fc%2Fqrcodegen-demo.c&lang=ru#line-152) · [qrcodegen.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1865)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:346 (qrcodegen: qrcodegen_makeNumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:1865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1865)
