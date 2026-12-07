# QR-коды

QR-коды — библиотеки QR Code Generator и quirc.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\code`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| QR Code Generator | [Справка](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1558) | Генерация QR-кодов с рабочими буферами вызывающего и выбором компактного режима сегментов. |
| quirc | [Справка](../../docs/core_catalog/bindings/extras_quirc.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L1806) | Обнаружение и декодирование QR-кодов в полутоновых изображениях из буферов декодера quirc. |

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

- [`image\code\qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L1764)

  Кодирует заданные двоичные данные в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

  **Форма вызова [`qrcodegen_encodeBinary`](../../docs/core_catalog/bindings/image.lm2#L1764):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeBinary(input_dataAndTemp input_dataLen input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:166](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L166) · [qrcodegen.h:191](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_65187046eaffcf92).

- [`image\code\qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1705)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_encodeSegments`](../../docs/core_catalog/bindings/image.lm2#L1705):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeSegments(input_segs input_len input_ecl input_tempBuffer input_qrcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:195](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L195) · [qrcodegen.h:232](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_d3a76b5635b38a20).

- [`image\code\qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1685)

  Кодирует данные сегменты в код QR, возвращая true в случае успеха. Если данные слишком длинные, чтобы поместиться в любую версию в заданном диапазоне на данном уровне ECC, возвращается false.

  **Форма вызова [`qrcodegen_encodeSegmentsAdvanced`](../../docs/core_catalog/bindings/image.lm2#L1685):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeSegmentsAdvanced(input_segs input_len input_ecl input_minVersion input_maxVersion input_mask input_boostEcl input_tempBuffer input_qrcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:203](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L203) · [qrcodegen.h:267](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_7f218d1787f90060).

- [`image\code\qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1631)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_encodeText`](../../docs/core_catalog/bindings/image.lm2#L1631):**

  ```lm2
  image\code\qrcodegen\qrcodegen_encodeText(input_text input_tempBuffer input_qrcode input_ecl input_minVersion input_maxVersion input_mask input_boostEcl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:128](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L128) · [qrcodegen.h:150](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_8accdad006b01311).

- [`image\code\qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1657)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_makeAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1657):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeAlphanumeric(input_text input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:924](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L924) · [qrcodegen.h:349](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_b8f00c94c4a07583).

- [`image\code\qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L1738)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_makeBytes`](../../docs/core_catalog/bindings/image.lm2#L1738):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeBytes(input_data input_len input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:875](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L875) · [qrcodegen.h:335](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_0fd95e0845734005).

- [`image\code\qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L1778)

  Возвращает сегмент, представляющий указатель расширенной интерпретации канала (ECI) с заданным значением назначения.

  **Форма вызова [`qrcodegen_makeEci`](../../docs/core_catalog/bindings/image.lm2#L1778):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeEci(input_assignVal input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:958](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L958) · [qrcodegen.h:357](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_56f12dbc5a34ae1f).

- [`image\code\qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1644)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_makeNumeric`](../../docs/core_catalog/bindings/image.lm2#L1644):**

  ```lm2
  image\code\qrcodegen\qrcodegen_makeNumeric(input_digits input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:890](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L890) · [qrcodegen.h:343](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_d61d105219a1b755).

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

- [`image\code\qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L1605)

  Возвращает количество byte (uint8_t), необходимое для buffer данных сегмента, содержащего заданное количество символов, в данном режиме. Примечания: - В случае ошибки возвращает SIZE_MAX, т. е. numChars > INT16_MAX , или внутренний расчет количества необходимых bit превышает INT16_MAX (т. е. 32767). - В противном случае все действительные результаты находятся в диапазоне [0, ceil(INT16_MAX / 8)], i.e. не более 4096. - Пользователь может выделить для buffer больше byte, чем необходимо. - Для байтового режима numChars измеряет количество byte, а не кодовых точек Unicode. - Для В режиме ECI numChars должен быть 0, и возвращается наихудшее количество byte. Фактический сегмент ECI может иметь более короткие данные. Для режимов, отличных от ECI, результат будет точным.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_calcSegmentBufferSize`](../../docs/core_catalog/bindings/image.lm2#L1605):**

  ```lm2
  image\code\qrcodegen\qrcodegen_calcSegmentBufferSize(input_mode input_numChars)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:831](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L831) · [qrcodegen.h:321](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_32335b1553244aae).

- [`image\code\qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1722)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_getModule`](../../docs/core_catalog/bindings/image.lm2#L1722):**

  ```lm2
  image\code\qrcodegen\qrcodegen_getModule(input_qrcode input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:761](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L761) · [qrcodegen.h:375](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_a122e965b5e2274b).

- [`image\code\qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1589)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: stdout; входные тексты встроены в пример.

  **Форма вызова [`qrcodegen_getSize`](../../docs/core_catalog/bindings/image.lm2#L1589):**

  ```lm2
  image\code\qrcodegen\qrcodegen_getSize(input_qrcode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:751](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L751) · [qrcodegen.h:366](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_be22a293de9daf6d).

- [`image\code\quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L1893)

  Измените размер распознавателя кода QR. Размер изображения должен быть указан перед анализом кодов.

  **Форма вызова [`quirc_resize`](../../docs/core_catalog/bindings/image.lm2#L1893):**

  ```lm2
  image\code\quirc\quirc_resize(input_q input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:39](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L39) · [quirc.h:45](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_b1a990fe277e9878).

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

- [`image\code\qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1569)

  Проверяет, может ли данная string быть закодирована как сегмент в буквенно-цифровом режиме. string является кодируемой, если каждый символ находится в следующем наборе: от 0 до 9, от A до Z (только заглавные буквы), пробел, доллар, процент, звездочка, плюс, дефис, точка, косая черта, двоеточие.

  **Форма вызова [`qrcodegen_isAlphanumeric`](../../docs/core_catalog/bindings/image.lm2#L1569):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isAlphanumeric(input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:820](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L820) · [qrcodegen.h:313](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_afdcdccab64f388a).

- [`image\code\qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1576)

  Проверяет, может ли данная string быть закодирована как сегмент в числовом режиме. string является кодируемой, если каждый символ находится в диапазоне от 0 до 9.

  **Форма вызова [`qrcodegen_isNumeric`](../../docs/core_catalog/bindings/image.lm2#L1576):**

  ```lm2
  image\code\qrcodegen\qrcodegen_isNumeric(input_text)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qrcodegen.c:809](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.c#L809) · [qrcodegen.h:306](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/c/qrcodegen.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_qrcodegen.ru.md#method-capi_4768e115539dce6b).

- [`image\code\quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L1910)

  Эти function используются для обработки изображений для распознавания QR-кода. Сначала необходимо вызвать quirc_begin(), чтобы получить доступ к buffer, в который должно быть помещено входное изображение. При желании можно вернуть текущую ширину и высоту.

  **Форма вызова [`quirc_begin`](../../docs/core_catalog/bindings/image.lm2#L1910):**

  ```lm2
  image\code\quirc\quirc_begin(input_q input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:47](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L47) · [quirc.h:56](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_03f6ef7bc55621cb).

- [`image\code\quirc_count`](../../docs/core_catalog/bindings/image.lm2#L1815)

  Возвращает количество QR-кодов, идентифицированных в последнем обработанном изображении.

  **Форма вызова [`quirc_count`](../../docs/core_catalog/bindings/image.lm2#L1815):**

  ```lm2
  image\code\quirc\quirc_count(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:158](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L158) · [quirc.h:161](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_ec93b02db9ed6c17).

- [`image\code\quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L1878)

  Декодируйте код QR, возвращая payload.

  **Форма вызова [`quirc_decode`](../../docs/core_catalog/bindings/image.lm2#L1878):**

  ```lm2
  image\code\quirc\quirc_decode(input_code input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:167](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L167) · [quirc.h:168](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_e61edb7fe7deb593).

- [`image\code\quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L1825)

  Уничтожьте распознаватель кода QR.

  **Форма вызова [`quirc_destroy`](../../docs/core_catalog/bindings/image.lm2#L1825):**

  ```lm2
  image\code\quirc\quirc_destroy(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:36](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L36) · [quirc.h:37](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_4138438764bdc40f).

- [`image\code\quirc_end`](../../docs/core_catalog/bindings/image.lm2#L1830)

  **Форма вызова [`quirc_end`](../../docs/core_catalog/bindings/image.lm2#L1830):**

  ```lm2
  image\code\quirc\quirc_end(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:57](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_8de134e55c0f39b8).

- [`image\code\quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L1865)

  Извлеките код QR, указанный по данному index.

  **Форма вызова [`quirc_extract`](../../docs/core_catalog/bindings/image.lm2#L1865):**

  ```lm2
  image\code\quirc\quirc_extract(input_q input_index input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:163](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L163) · [quirc.h:164](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_924cbcce0b44151b).

- [`image\code\quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L1840)

  Переверните код QR в соответствии с дополнительной функцией зеркала ISO 18004:2015.

  **Форма вызова [`quirc_flip`](../../docs/core_catalog/bindings/image.lm2#L1840):**

  ```lm2
  image\code\quirc\quirc_flip(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:171](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L171) · [quirc.h:172](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_8965102ceee75c04).

- [`image\code\quirc_new`](../../docs/core_catalog/bindings/image.lm2#L1929)

  Создайте новый распознаватель кода QR. Эта function вернет NULL, если не удалось выделить достаточно memory.

  **Форма вызова [`quirc_new`](../../docs/core_catalog/bindings/image.lm2#L1929):**

  ```lm2
  image\code\quirc\quirc_new()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [quirc.h:31](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L31) · [quirc.h:34](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_10f25b8a0ab13248).

- [`image\code\quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L1851)

  Возвращает строковое сообщение об ошибке для error code.

  **Форма вызова [`quirc_strerror`](../../docs/core_catalog/bindings/image.lm2#L1851):**

  ```lm2
  image\code\quirc\quirc_strerror(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quirc.h:77](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L77) · [quirc.h:78](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_b0acb2607813b0a1).

- [`image\code\quirc_version`](../../docs/core_catalog/bindings/image.lm2#L1920)

  Получите string версии библиотеки.

  **Форма вызова [`quirc_version`](../../docs/core_catalog/bindings/image.lm2#L1920):**

  ```lm2
  image\code\quirc\quirc_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [quirc.h:28](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L28) · [quirc.h:29](https://github.com/dlbeer/quirc/blob/542848dd6b9b0eaa9587bbf25b9bc67bd8a71fca/lib/quirc.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_quirc.ru.md#method-capi_8f7438bdf0f21bf5).

<a id="example-capi_4768e115539dce6b"></a>
### Шаблон вызова: `image\code\qrcodegen_isNumeric`

Проверка применимости числового режима QR к тексту 123456.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_extras_qrcodegen_readonly_char_e2ed270516: text
        return: c.bool
        run:
            return: image\code\qrcodegen_isNumeric(text)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `text` | NUL-terminated ASCII string "123456" held live for the call. |

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/extras_qrcodegen.help.lm2#L58)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_ec93b02db9ed6c17"></a>
### Шаблон вызова: `image\code\quirc_count`

Проверка отсутствия QR-сеток на однородном белом изображении 32 × 32.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_extras_quirc_readonly_struct_quirc_155019fb75: q
        return: int
        run:
            return: image\code\quirc_count(q)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `q` | Live quirc instance after quirc_resize(q,32,32), quirc_begin, filling its 1024 grayscale bytes with 255, and quirc_end. |

Условия этого примера:

- Keep the decoder alive; do not call quirc_begin again until extracting any desired results. Destroy the decoder after the fixture.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/extras_quirc.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.
