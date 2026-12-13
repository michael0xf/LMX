# QR-коды

QR-коды — библиотеки QR Code Generator и quirc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\code`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| QR Code Generator | [Справка](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1793) | Генерация QR-кодов с рабочими буферами вызывающего и выбором компактного режима сегментов. |
| quirc | [Справка](../../docs/core_catalog/bindings/extras_quirc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2084) | Обнаружение и декодирование QR-кодов в полутоновых изображениях из буферов декодера quirc. |

## Содержание

- [Создание графического кода](#purpose-encoding)
- [Модули и геометрия кода](#purpose-modules)
- [Данные и параметры](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание графического кода

QR можно построить из текста, бинарных данных или заранее подготовленных сегментов. Выбор сегментов управляет способом кодирования; уровень коррекции и допустимые версии ограничивают размер результата.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf` | Буфер отдельного QR-сегмента. calcSegmentBufferSize(mode, numChars) рассчитывает требуемую ёмкость в байтах. |
| `segs`, `len` | В encodeSegments segs — массив подготовленных сегментов, len — их число. В makeBytes len задаёт число входных байтов. |
| `assignVal` | Номер ECI, задающий способ интерпретации следующих данных QR. |
| `text`, `digits`, `data`, `dataLen` | Текст, цифры или байты полезной нагрузки и их длина. |
| `qrcode`, `tempBuffer`, `dataAndTemp` | Массив результата и рабочая память кодера. Для qrcodegen размеры выбираются по максимальной разрешённой версии QR. |
| `ecl`, `boostEcl`, `minVersion`, `maxVersion`, `mask` | Уровень исправления ошибок, разрешение его повышения, диапазон версий QR и маска модулей. |

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L2043)

  Кодирует заданные двоичные данные в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

  **Форма вызова [`qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L2043):**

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

  **Реализация C:** [qrcodegen.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-167)

  Источник: [qrcodegen.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-166) · [qrcodegen.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-191) · [Адаптер LMX: image.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2023)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_65187046eaffcf92).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:226 (qrcodegen: qrcodegen_encodeBinary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-226) · [Адаптер LMX: image.lm2:2023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2023)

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-binary-capacity.lm3&lang=ru&ref=main#line-1)

- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1955)

  Кодирует данные сегменты в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию на данном уровне ECC, возвращается false.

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

  **Форма вызова [`qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1955):**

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

  **Реализация C:** [qrcodegen.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-196)

  Источник: [qrcodegen.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-195) · [qrcodegen.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:1941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1941)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_d3a76b5635b38a20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:263 (qrcodegen: qrcodegen_encodeSegments)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:1941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1941)

- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1936)

  Кодирует данные сегменты в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

  **Форма вызова [`qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1936):**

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

  **Реализация C:** [qrcodegen.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-204)

  Источник: [qrcodegen.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-203) · [qrcodegen.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-267) · [Адаптер LMX: image.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_7f218d1787f90060).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:302 (qrcodegen: qrcodegen_encodeSegmentsAdvanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-302) · [Адаптер LMX: image.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1915)

- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1910)

  Кодирует данную текстовую string в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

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

  **Форма вызова [`qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1910):**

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

  **Реализация C:** [qrcodegen.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-129)

  Источник: [qrcodegen.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-128) · [qrcodegen.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-150) · [Адаптер LMX: image.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_8accdad006b01311).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:187 (qrcodegen: qrcodegen_encodeText)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1891)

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

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fqr-text-grid.lm3&lang=ru&ref=main#line-1)

- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1886)

  Возвращает сегмент, представляющий данную текстовую string, закодированную в буквенно-цифровом режиме. Допустимые символы: от 0 до 9, от A до Z (только заглавные буквы), пробел, доллар, процент, звездочка, плюс, дефис, точка, косая черта, двоеточие.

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

  **Форма вызова [`qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1886):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. комментарий к документации в заголовочном файле.

  </details>

  **Реализация C:** [qrcodegen.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-925)

  Источник: [qrcodegen.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-924) · [qrcodegen.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1877)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_b8f00c94c4a07583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:354 (qrcodegen: qrcodegen_makeAlphanumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-354) · [Адаптер LMX: image.lm2:1877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1877)

- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L1987)

  Возвращает сегмент, представляющий заданные двоичные данные, закодированные в байтовом режиме. Все входные array byte приемлемы. Любая текстовая string может быть преобразована в UTF-8 bytes и закодирована как сегмент байтового режима.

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

  **Форма вызова [`qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L1987):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. комментарий к документации в заголовочном файле.

  </details>

  **Реализация C:** [qrcodegen.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-876)

  Источник: [qrcodegen.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-875) · [qrcodegen.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-335) · [Адаптер LMX: image.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1976)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_0fd95e0845734005).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:340 (qrcodegen: qrcodegen_makeBytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-340) · [Адаптер LMX: image.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1976)

- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L2018)

  Возвращает сегмент, представляющий указатель расширенной интерпретации канала (ECI) с заданным значением назначения.

  **Форма вызова [`qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L2018):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. комментарий к документации в заголовочном файле.

  </details>

  **Реализация C:** [qrcodegen.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-959)

  Источник: [qrcodegen.c:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-958) · [qrcodegen.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2009)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_56f12dbc5a34ae1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:361 (qrcodegen: qrcodegen_makeEci)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-361) · [Адаптер LMX: image.lm2:2009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2009)

- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1873)

  Возвращает сегмент, представляющий заданную string десятичных цифр, закодированную в числовом режиме.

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

  **Форма вызова [`qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1873):**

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

  **Реализация C:** [qrcodegen.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-891)

  Источник: [qrcodegen.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-890) · [qrcodegen.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-343) · [Адаптер LMX: image.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1865)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_d61d105219a1b755).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:346 (qrcodegen: qrcodegen_makeNumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-346) · [Адаптер LMX: image.lm2:1865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1865)

<a id="purpose-modules"></a>
## Модули и геометрия кода

Модуль — одна квадратная клетка QR. После кодирования получите размер сетки и считайте её модули, чтобы нарисовать изображение; декодер, наоборот, извлекает сетку из входных пикселей.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `q` | Объект распознавателя quirc, размер рабочего изображения которого меняется. |
| `qrcode` | Построенный QR-код для чтения размера или отдельного модуля. |
| `x`, `y` | Координаты проверяемого модуля QR. |
| `w`, `h` | Размеры изображения распознавателя. |
| `mode`, `numChars` | Режим сегмента и число символов для расчёта размера. |

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L2004)

  Возвращает количество byte (uint8_t), необходимое для buffer данных сегмента, содержащего заданное количество символов, в данном режиме.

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

  **Форма вызова [`qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L2004):**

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

  **Реализация C:** [qrcodegen.c:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-832)

  Источник: [qrcodegen.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-831) · [qrcodegen.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-321) · [Адаптер LMX: image.lm2:1992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1992)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_32335b1553244aae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:332 (qrcodegen: qrcodegen_calcSegmentBufferSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-332) · [Адаптер LMX: image.lm2:1992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1992)

- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1971)

  Возвращает цвет модуля (пикселя) по заданным координатам, который является ложным для светлого или истинным для темного. В верхнем левом углу указаны координаты (x=0, y=0). Если данные координаты выходят за пределы, возвращается false (свет).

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

  **Форма вызова [`qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1971):**

  ```lm2
  image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. комментарий к документации в заголовочном файле.

  </details>

  **Реализация C:** [qrcodegen.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-762)

  Источник: [qrcodegen.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-761) · [qrcodegen.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_a122e965b5e2274b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:380 (qrcodegen: qrcodegen_getModule)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-380) · [Адаптер LMX: image.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1960)

- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1824)

  Возвращает длину стороны заданного кода QR, предполагая, что кодирование прошло успешно. Результат находится в диапазоне [21, 177]. . Обратите внимание, что длина buffer array связана с длиной стороны: каждый 'uint8_t qrcode[]' должен иметь длину не менее qrcodegen_BUFFER_LEN_FOR_VERSION(версия), что равно ceil(size^2 / 8 + 1).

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

  **Форма вызова [`qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1824):**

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

  **Реализация C:** [qrcodegen.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-752)

  Источник: [qrcodegen.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-751) · [qrcodegen.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-366) · [Адаптер LMX: image.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1816)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_be22a293de9daf6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:372 (qrcodegen: qrcodegen_getSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1816)

- [`image\code\quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L2123)

  Измените размер распознавателя кода QR. Размер изображения должен быть указан перед анализом кодов.

  **Форма вызова [`quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L2123):**

  ```lm2
  image\code\quirc\quirc_resize(input_q input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает 0 в случае успеха или -1, если не удалось выделить достаточно memory.

  </details>

  **Реализация C:** [quirc.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-48)

  Источник: [quirc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-39) · [Адаптер LMX: image.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114) · [quirc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_b1a990fe277e9878).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:45 (quirc: quirc_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2114)

<a id="purpose-configuration"></a>
## Данные и параметры

Числовой и буквенно-цифровой режимы подходят разным наборам символов. Проверка режима помогает выбрать компактный сегмент; функции размера позволяют подготовить рабочие буферы до кодирования.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `q`, `w`, `h` | Распознаватель QR и размеры его рабочего изображения. |
| `index`, `code`, `data` | Номер найденного кода, его описание и результат декодирования. |
| `text` | Проверяемый текст для выбора режима QR. |
| `err` | Код ошибки, преобразуемый в сообщение. |

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1804)

  Проверяет, может ли данная string быть закодирована как сегмент в буквенно-цифровом режиме. string является кодируемой, если каждый символ находится в следующем наборе: от 0 до 9, от A до Z (только заглавные буквы), пробел, доллар, процент, звездочка, плюс, дефис, точка, косая черта, двоеточие.

  **Форма вызова [`qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1804):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. комментарий к документации в заголовочном файле.

  </details>

  **Реализация C:** [qrcodegen.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-821)

  Источник: [qrcodegen.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-820) · [qrcodegen.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-313) · [Адаптер LMX: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_afdcdccab64f388a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:318 (qrcodegen: qrcodegen_isAlphanumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-318) · [Адаптер LMX: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)

- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1811)

  Проверяет, может ли данная string быть закодирована как сегмент в числовом режиме. string является кодируемой, если каждый символ находится в диапазоне от 0 до 9.

  **Форма вызова [`qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1811):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isNumeric(input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Открытая function — см. комментарий к документации в заголовочном файле.

  </details>

  **Реализация C:** [qrcodegen.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-810)

  Источник: [qrcodegen.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.c&lang=ru#line-809) · [qrcodegen.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-306) · [Адаптер LMX: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_4768e115539dce6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: qrcodegen.h:310 (qrcodegen: qrcodegen_isNumeric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqrcodegen%2Fc%2Fqrcodegen.h&lang=ru#line-310) · [Адаптер LMX: image.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1796)

- [`image\code\quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L2139)

  Эти function используются для обработки изображений для распознавания QR-кода. Сначала необходимо вызвать quirc_begin(), чтобы получить доступ к buffer, в который должно быть помещено входное изображение. При желании можно вернуть текущую ширину и высоту.

  **Форма вызова [`quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L2139):**

  ```lm2
  image\code\quirc\quirc_begin(input_q input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После заполнения buffer должна быть вызвана function quirc_end() для обработки изображения для распознавания QR-кода. Местоположение и содержимое каждого кода можно получить с помощью function доступа, описанных ниже.

  </details>

  **Реализация C:** [identify.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1090)

  Источник: [quirc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-47) · [Адаптер LMX: image.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128) · [quirc.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_03f6ef7bc55621cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:56 (quirc: quirc_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2128)

- [`image\code\quirc_count`](../../docs/core_catalog/bindings/image.lm2#L2192)

  Возвращает количество QR-кодов, идентифицированных в последнем обработанном изображении.

  **Форма вызова [`quirc_count`](../../docs/core_catalog/bindings/image.lm2#L2192):**

  ```lm2
  image\code\quirc\quirc_count(input_q)
  ```

  **Реализация C:** [quirc.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-143)

  Источник: [quirc.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186) · [quirc.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_ec93b02db9ed6c17).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:161 (quirc: quirc_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2186)

- [`image\code\quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L2095)

  Декодируйте код QR, возвращая payload.

  **Форма вызова [`quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L2095):**

  ```lm2
  image\code\quirc\quirc_decode(input_code input_data)
  ```

  **Реализация C:** [decode.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=ru#line-883)

  Источник: [quirc.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-167) · [Адаптер LMX: image.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087) · [quirc.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_e61edb7fe7deb593).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:168 (quirc: quirc_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2087)

- [`image\code\quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L2202)

  Уничтожьте распознаватель кода QR.

  **Форма вызова [`quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L2202):**

  ```lm2
  image\code\quirc\quirc_destroy(input_q)
  ```

  **Реализация C:** [quirc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-37)

  Источник: [quirc.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-36) · [Адаптер LMX: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197) · [quirc.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-37) · [Адаптер LMX: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_4138438764bdc40f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:37 (quirc: quirc_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-37) · [Адаптер LMX: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)

- [`image\code\quirc_end`](../../docs/core_catalog/bindings/image.lm2#L2207)

  **Форма вызова [`quirc_end`](../../docs/core_catalog/bindings/image.lm2#L2207):**

  ```lm2
  image\code\quirc\quirc_end(input_q)
  ```

  **Реализация C:** [identify.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1104)

  Источник: [quirc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197) · [quirc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_8de134e55c0f39b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:57 (quirc: quirc_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:2197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2197)

- [`image\code\quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L2109)

  Извлеките код QR, указанный по данному index.

  **Форма вызова [`quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L2109):**

  ```lm2
  image\code\quirc\quirc_extract(input_q input_index input_code)
  ```

  **Реализация C:** [identify.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fidentify.c&lang=ru#line-1118)

  Источник: [quirc.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100) · [quirc.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_924cbcce0b44151b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:164 (quirc: quirc_extract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2100)

- [`image\code\quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L2217)

  Переверните код QR в соответствии с дополнительной функцией зеркала ISO 18004:2015.

  **Форма вызова [`quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L2217):**

  ```lm2
  image\code\quirc\quirc_flip(input_code)
  ```

  **Реализация C:** [decode.c:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fdecode.c&lang=ru#line-935)

  Источник: [quirc.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:2212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212) · [quirc.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_8965102ceee75c04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:172 (quirc: quirc_flip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2212)

- [`image\code\quirc_new`](../../docs/core_catalog/bindings/image.lm2#L2158)

  Создайте новый распознаватель кода QR. Эта function вернет NULL, если не удалось выделить достаточно memory.

  **Форма вызова [`quirc_new`](../../docs/core_catalog/bindings/image.lm2#L2158):**

  ```lm2
  image\code\quirc\quirc_new()
  ```

  **Реализация C:** [quirc.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-26)

  Источник: [quirc.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-31) · [Адаптер LMX: image.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2152) · [quirc.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-34) · [Адаптер LMX: image.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2152)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_10f25b8a0ab13248).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:34 (quirc: quirc_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-34) · [Адаптер LMX: image.lm2:2152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2152)

  <a id="scenario-more_systems_quirc_read_code"></a>
  **Прочитать QR-код из изображения в памяти**

  Построим QR-код строки «LMX» и нарисуем его чёрными квадратами с белой рамкой. quirc получает обычное серое изображение, по одному байту на пиксель.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/extras_quirc.lm2"
  include: "../bindings/extensions/qrcodegen.lm2"

  MoreSystemsQuircReadCode:
      return: int
      run:
          @image\code\quirc\struct_quirc: reader := image\code\quirc\quirc_new()
          Standard\assert(reader != 0)
          [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: temporary
          [QrcodeNative\qrcodegen_BUFFER_LEN_MAX()]uchar: qr
          Standard\assert(image\code\qrcodegen\qrcodegen_encodeText("LMX" @temporary[0] @qr[0] QrcodeNative\qrcodegen_Ecc_LOW() 1 1 QrcodeNative\qrcodegen_Mask_0() 0))
          int:
              modules := image\code\qrcodegen\qrcodegen_getSize(@qr[0])
              side := (modules + 8) * 4
          Standard\assert(image\code\quirc\quirc_resize(reader side side) = 0)
          int:
              width := 0
              height := 0
          @uchar: pixels := image\code\quirc\quirc_begin(reader @width @height)
          Standard\assert(pixels != 0 && width = side && height = side)
          Standard\memset(pixels 255 side * side)
          int: y := 0
          while: y < modules
              int: x := 0
              while: x < modules
                  if: image\code\qrcodegen\qrcodegen_getModule(@qr[0] x y)
                      int: dy := 0
                      while: dy < 4
                          int: dx := 0
                          while: dx < 4
                              pixels[((y + 4) * 4 + dy) * side + (x + 4) * 4 + dx] := 0
                              dx += 1
                          dy += 1
                  x += 1
              y += 1
          image\code\quirc\quirc_end(reader)
          Standard\assert(image\code\quirc\quirc_count(reader) = 1)
          image\code\quirc\struct_quirc_code: code
          image\code\quirc\struct_quirc_data: data
          image\code\quirc\quirc_extract(reader 0 @code)
          Standard\assert(image\code\quirc\quirc_decode(@code @data) = QuircNative\QUIRC_SUCCESS())
          Standard\assert(data\payload_len = 3 && Standard\memcmp(data\payload "LMX" 3) = 0)
          image\code\quirc\quirc_destroy(reader)
          Standard\puts("QR decoded text = LMX")
          return: 0
  ```

  Детектор находит один QR-код; декодирование возвращает три исходных байта LMX. Масштаб 4 × 4 делает каждый модуль хорошо различимым.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_quirc_read_code.lm3&lang=ru&ref=main#line-1)

- [`image\code\quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L2181)

  Возвращает строковое сообщение об ошибке для error code.

  **Форма вызова [`quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L2181):**

  ```lm2
  image\code\quirc\quirc_strerror(input_err)
  ```

  **Реализация C:** [quirc.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-159)

  Источник: [quirc.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175) · [quirc.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_b0acb2607813b0a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:78 (quirc: quirc_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:2175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2175)

- [`image\code\quirc_version`](../../docs/core_catalog/bindings/image.lm2#L2149)

  Получите string версии библиотеки.

  **Форма вызова [`quirc_version`](../../docs/core_catalog/bindings/image.lm2#L2149):**

  ```lm2
  image\code\quirc\quirc_version()
  ```

  <a id="worked-capi_8f7438bdf0f21bf5"></a>
  **Пример на LMX · `quirc_version`**

  Сохраним адрес, возвращённый `quirc_version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := image\code\quirc\quirc_version()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [quirc.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.c&lang=ru#line-21)

  Источник: [quirc.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-28) · [Адаптер LMX: image.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2143) · [quirc.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-29) · [Адаптер LMX: image.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_8f7438bdf0f21bf5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QR-код](https://ru.wikipedia.org/wiki/QR-%D0%BA%D0%BE%D0%B4) · [Исходник C: quirc.h:29 (quirc: quirc_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fquirc%2Flib%2Fquirc.h&lang=ru#line-29) · [Адаптер LMX: image.lm2:2143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2143)

<a id="example-capi_4768e115539dce6b"></a>
### Пример на LMX · `qrcodegen_isNumeric`

Для строки C `123456` проверим, можно ли записать данные в QR-код в компактном числовом режиме.

```lm2
NumericQr:
    const: @char: text
    return: native_bool
    run:
        return: image\code\qrcodegen\qrcodegen_isNumeric(text)
```

Все шесть символов — цифры, поэтому метод возвращает истину. Если появится буква, нужно будет выбрать другой режим.

[`qrcodegen_isNumeric`](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_4768e115539dce6b) · [Исходные данные](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L66)

**Практические примеры**

- [Подобрать размер QR для двоичных данных](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#scenario-qr-binary-capacity)
- [Превратить короткий текст в сетку QR](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#scenario-qr-text-grid)

<a id="example-capi_ec93b02db9ed6c17"></a>
### Пример на LMX · `quirc_count`

Заполним все пиксели изображения 32 × 32 значением белого 255 и завершим поиск вызовом `quirc_end`. Проверим, есть ли что расшифровывать.

```lm2
FoundQr:
    const: @image\code\quirc\struct_quirc: decoder
    return: int
    run:
        int: count := image\code\quirc\quirc_count(decoder)
        return: count > 0
```

На белом фоне библиотека находит 0 кодов. Извлекать элемент с индексом 0 в этом случае нельзя.

[`quirc_count`](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_ec93b02db9ed6c17) · [Исходные данные](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L67)

**Практические примеры**

- [Прочитать QR-код из изображения в памяти](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#scenario-more_systems_quirc_read_code)
