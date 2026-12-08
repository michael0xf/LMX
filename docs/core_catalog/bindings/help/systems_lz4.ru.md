# systems:lz4 — справка по методам

Закреплённая версия исходников: `v1.11.1`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_90399fc52058e896"></a>
## `LZ4F_cctx_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@const_LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_STATIC_API size_t LZ4F_cctx_size ( const LZ4F_cctx * cctx )
```

Проверка размера context: v1.11.0+ Эти function возвращают общий объем memory, занимаемый предоставленным context.

**Нативный результат:** `size_t`.

**Форма вызова [`LZ4F_cctx_size`](../archive.lm2#L2926):**

```lm2
archive\lz4\LZ4F_cctx_size(input_cctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-905)

Источник: [lz4frame.h:902](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L902) · [lz4frame.h:905](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_cctx_size](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)


<a id="method-capi_2e464b35b2defd0e"></a>
## `LZ4F_compressBegin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `prefsPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressBegin ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_preferences_t * prefsPtr )
```

запишет заголовок frame в dstBuffer. Успех гарантирован при dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes. Фактический размер заголовка находится между LZ4F_HEADER_SIZE_MIN и LZ4F_HEADER_SIZE_MAX, в зависимости от предпочтений, и требуется только этот размер. argument сначала проверяются: их отклонение (например, dstCapacity слишком мал) не изменяет `cctx`, поэтому текущий frame продолжается. Другие сбои (например, распределение) делают его недействительным (см. LZ4F_compressUpdate()). `prefsPtr` , это необязательно: NULL может быть предоставлен для установки всех настроек по умолчанию.

**Результат:** : количество byte, записанных в dstBuffer для заголовка или error code (который можно проверить с помощью LZ4F_isError())

**Форма вызова [`LZ4F_compressBegin`](../archive.lm2#L1837):**

```lm2
archive\lz4\LZ4F_compressBegin(input_cctx input_dstBuffer input_dstCapacity input_prefsPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1093)

Источник: [lz4frame.h:375](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L375) · [lz4frame.h:386](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L386)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressBegin](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L386)


<a id="method-capi_6e734cddaa8451e5"></a>
## `LZ4F_compressBegin_usingCDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `cdict` | `@const_LZ4F_CDict` | Подготовленный словарь сжатия с повторно используемыми байтами и состоянием поиска. † |
| `prefsPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressBegin_usingCDict ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_CDict * cdict , const LZ4F_preferences_t * prefsPtr )
```

стабильно с версии 1.10 Инициирует сжатие словаря потоковой передачи и записывает заголовок frame в dstBuffer. Успех гарантирован при @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (см. LZ4F_compressBegin()). не является обязательным: можно указать NULL в качестве argument, однако обратите внимание, что это единственный способ вставить @dictID в заголовок frame. должен пережить сеанс сжатия.

**Результат:** : количество byte, записанных в dstBuffer для заголовка или error code, который можно проверить с помощью LZ4F_isError().

**Форма вызова [`LZ4F_compressBegin_usingCDict`](../archive.lm2#L1777):**

```lm2
archive\lz4\LZ4F_compressBegin_usingCDict(input_cctx input_dstBuffer input_dstCapacity input_cdict input_prefsPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1112)

Источник: [lz4frame.h:731](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L731) · [lz4frame.h:740](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L740)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressBegin_usingCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L740)


<a id="method-capi_bf973f07b73f3eb5"></a>
## `LZ4F_compressBegin_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `dictBuffer` | `const_void_ptr` | Байты словаря, используемые как история сжатия. † |
| `dictSize` | `size_t` | Длина словаря в байтах. † |
| `prefsPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressBegin_usingDict ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * dictBuffer , size_t dictSize , const LZ4F_preferences_t * prefsPtr )
```

стабильно с версии 1.10 Инициирует потоковую передачу сжатия по словарю и записывает заголовок frame в dstBuffer. Успех гарантирован при @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (см. LZ4F_compressBegin()). не является обязательным: можно указать NULL в качестве argument, однако это единственный способ указать dictID в заголовке frame. должен пережить сеанс сжатия.

**Результат:** : количество byte, записанных в dstBuffer для заголовка, или error code (который можно проверить с помощью LZ4F_isError()). В случае независимых блоков каждый блок использует словарь, как и в случае с CDict (LZ4F_compressBegin_usingCDict()), а также в случае связанных блоков при многопоточном сжатии nbWorkers >= 1 ().
Связанные блоки с nbWorkers == 0  используют словарь как историю, предшествующую первому блоку.
Словарь переваривается при каждом запуске frame для его уровня сжатия: быстрее, чем LZ4F_createCDict(), но менее тщательно на быстрых уровнях (frame могут быть немного больше, чем при использовании CDict, или меньше на уровне 2).
Чтобы сжать несколько frame, выберите CDict.

**Форма вызова [`LZ4F_compressBegin_usingDict`](../archive.lm2#L1754):**

```lm2
archive\lz4\LZ4F_compressBegin_usingDict(input_cctx input_dstBuffer input_dstCapacity input_dictBuffer input_dictSize input_prefsPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1102)

Источник: [lz4frame.h:656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L656) · [lz4frame.h:672](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L672)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressBegin_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L672)


<a id="method-capi_6d7e0d1c4c02c5e9"></a>
## `LZ4F_compressBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `srcSize` | `size_t` | Число несжатых входных байтов, также используемое при вычислении верхней границы выхода. † |
| `prefsPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressBound ( size_t srcSize , const LZ4F_preferences_t * prefsPtr )
```

Предоставляет минимум dstCapacity, необходимый для гарантии успеха LZ4F_compressUpdate(), с учетом srcSize и предпочтений для наихудшего сценария. Допускаются меньшие мощности, но тогда операция может не удаться. Когда srcSize==0, LZ4F_compressBound()  предоставляет dstCapacity для LZ4F_flush() и LZ4F_compressEnd() вместо этого: в однопоточном режиме их вывод остается строго под ним, так что их завершает один вызов; с nbWorkers >= 1, каждый вызов генерирует по крайней мере одно задание, см. LZ4F_preferences_t.nbWorkers. . Обратите внимание, что результат действителен только для одного вызова LZ4F_compressUpdate(). При многократном вызове LZ4F_compressUpdate(), если output buffer постепенно заполняется, а не очищается и повторно используется с самого начала, перед каждым вызовом необходимо проверять, достаточно ли осталось емкости, используя LZ4F_compressBound().

LZ4F_compressBound() :

**Результат:** всегда одинаков для srcSize и prefsPtr.
prefsPtr . Это необязательно: если указан NULL, предпочтения будут установлены для покрытия наихудшего сценария.
технические подробности:
если автоматическая промывка не включена, учитывается (блоки srcSize / blockSize + 1) , хранятся в несжатом виде:
внутренний buffer может быть уже заполнен (до (blockSize-1) byte), созданный как отдельный частичный блок при переключении между сжатым и несжатым вводом или оставшийся от неполного LZ4F_flush().
При использовании nbWorkers >= 1 ( и без autoFlush задания заменяют блоки: учитывается ceil(srcSize / jobSize) jobs (1 job, если srcSize == 0),
см. LZ4F_preferences_t.nbWorkers.
). Он также включает нижний колонтитул frame (окончание + контрольную сумму), поскольку он может быть сгенерирован LZ4F_compressEnd().
не включает заголовок frame, поскольку он уже был сгенерирован LZ4F_compressBegin().

минимальная емкость dstBuffer для данного srcSize для обработки наихудшего сценария.
structure LZ4F_preferences_t не является обязательной: если NULL, настройки будут установлены для покрытия наихудшего сценария.
Эта function не может дать сбой.

**Форма вызова [`LZ4F_compressBound`](../archive.lm2#L2680):**

```lm2
archive\lz4\LZ4F_compressBound(input_srcSize input_prefsPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1128)

Источник: [lz4frame.c:1123](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L1123) · [lz4frame.h:390](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L390) · [lz4frame.h:412](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L412)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressBound](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L412)


<a id="method-capi_956619cc8a84e6e8"></a>
## `LZ4F_compressEnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `cOptPtr` | `@const_LZ4F_compressOptions_t` | Параметры текущего вызова сжатия, включая сохранность исходного буфера. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressEnd ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_compressOptions_t * cOptPtr )
```

Чтобы правильно завершить frame LZ4, вызовите LZ4F_compressEnd(). Он очистит все данные, оставшиеся в `cctx` (например, LZ4_flush()), и правильно финализирует frame с помощью endMark и контрольной суммы. Каждый вызов заполняет dstBuffer или завершает frame (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_compressEnd() с любым dstCapacity. В однопоточном режиме один вызов завершает frame, когда dstCapacity >= LZ4F_compressBound(0, prefsPtr). До завершения только LZ4F_compressEnd() может продолжить frame (LZ4F_compressBegin() покидает его). `cOptPtr` не является обязательным: можно указать NULL, и в этом случае для всех параметров будут установлены значения по умолчанию.

LZ4F_compressEnd() :
Для корректного завершения сжатого frame вызовите LZ4F_compressEnd().
Функция выполнит flush всех данных, оставшихся в compressionContext (как LZ4_flush()),
а также корректно завершит frame, добавив endMark и (optional) checksum.
Вызов заполняет @dstBuffer либо завершает frame:
пока return равен @dstCapacity, может оставаться output: вызовите LZ4F_compressEnd() ещё раз.
structure LZ4F_compressOptions_t необязательна: в качестве argument можно передать NULL.

**Результат:** : количество byte, записанных в dstBuffer, или error code в случае сбоя (который можно проверить с помощью LZ4F_isError())
dstCapacity == 0  отклонен (LZ4F_ERROR_dstCapacity_tooSmall), без изменения frame.
После завершения или после ошибки `cctx` снова доступен для другой задачи сжатия.

**Форма вызова [`LZ4F_compressEnd`](../archive.lm2#L1799):**

```lm2
archive\lz4\LZ4F_compressEnd(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2656)

Источник: [lz4frame.c:2645](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2645) · [lz4frame.h:452](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L452) · [lz4frame.h:466](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L466)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressEnd](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L466)


<a id="method-capi_4c9e983d4377eba2"></a>
## `LZ4F_compressFrame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `srcBuffer` | `const_void_ptr` | Несжатые входные байты для кодирования в кадре LZ4. † |
| `srcSize` | `size_t` | Число несжатых входных байтов, также используемое при вычислении верхней границы выхода. † |
| `preferencesPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressFrame ( void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_preferences_t * preferencesPtr )
```

Сжимайте содержимое srcBuffer в frame, сжатый LZ4. Это одноразовая операция: весь входной контент потребляется, а весь выходной контент генерируется.

Примечание. Это операция без сохранения состояния (состояние LZ4F_cctx не требуется).
Чтобы уменьшить нагрузку на allocator, LZ4F_compressFrame() по умолчанию использует stack для выделения места для состояния сжатия и некоторой таблицы.
Если такое использование stack слишком интенсивно для вашего приложения, рассмотрите возможность компиляции `lz4frame.c` с макросом времени компиляции LZ4F_HEAPMODE, установленным вместо 1.
Все распределения состояний будут использовать heap.
Это также означает, что каждый вызов LZ4F_compressFrame() будет запускать несколько внутренних вызовов alloc/free.
Многопоточное сжатие (preferencesPtr->nbWorkers >= 1) также распределяет worker thread, состояния и buffer заданий.

Успех гарантирован, если разрешен @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
A меньшего размера @dstCapacity: предпринимается попытка сжатия, которая завершается неудачей с LZ4F_ERROR_dstCapacity_tooSmall, если frame не помещается.
не является обязательным: можно указать NULL, и в этом случае все настройки будут установлены по умолчанию.

LZ4F_compressFrame() :
Сжать весь srcBuffer в действительный frame LZ4 за один шаг.
Успех гарантирован при использовании dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
. В противном случае сжатие при использовании dstCapacity_tooSmall завершится неудачей, если frame не подходит.
structure LZ4F_preferences_t не является обязательной: вы можете указать NULL в качестве argument. Все настройки будут установлены по умолчанию.

**Результат:** : количество byte, записанных в dstBuffer.
или error code в случае сбоя (можно проверить с помощью LZ4F_isError())

**Форма вызова [`LZ4F_compressFrame`](../archive.lm2#L2540):**

```lm2
archive\lz4\LZ4F_compressFrame(input_dstBuffer input_dstCapacity input_srcBuffer input_srcSize input_preferencesPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-649)

Источник: [lz4frame.c:641](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L641) · [lz4frame.h:264](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L264) · [lz4frame.h:284](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L284)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressFrame](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L284)


<a id="method-capi_edec6f0d099544d1"></a>
## `LZ4F_compressFrameBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `srcSize` | `size_t` | Число несжатых входных байтов, также используемое при вычислении верхней границы выхода. † |
| `preferencesPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressFrameBound ( size_t srcSize , const LZ4F_preferences_t * preferencesPtr )
```

Возвращает максимально возможный сжатый размер с помощью LZ4F_compressFrame() с учетом srcSize и предпочтений. `preferencesPtr` является необязательным. Его можно заменить на NULL, и в этом случае function примет настройки по умолчанию. Примечание: этот результат можно использовать только с LZ4F_compressFrame(). Это также может относиться к LZ4F_compressUpdate() _only if_ никакая операция сброса() никогда не выполняется.

**Нативный результат:** `size_t`.

**Форма вызова [`LZ4F_compressFrameBound`](../archive.lm2#L2656):**

```lm2
archive\lz4\LZ4F_compressFrameBound(input_srcSize input_preferencesPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-470)

Источник: [lz4frame.h:288](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L288) · [lz4frame.h:294](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L294)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressFrameBound](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L294)


<a id="method-capi_315fd6294166b280"></a>
## `LZ4F_compressFrame_usingCDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dst` | `@` | Целевое хранилище результата операции. † |
| `dstCapacity` | `size_t` | Доступная вместимость буфера `dst`. † |
| `src` | `const_void_ptr` | Исходные данные операции. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |
| `cdict` | `@const_LZ4F_CDict` | Подготовленный словарь сжатия с повторно используемыми байтами и состоянием поиска. † |
| `preferencesPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressFrame_usingCDict ( LZ4F_cctx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const LZ4F_CDict * cdict , const LZ4F_preferences_t * preferencesPtr )
```

стабильно с версии 1.10 Сжимайте весь srcBuffer в действительный frame LZ4, используя обработанный словарь. должен указывать на context, созданный LZ4F_createCompressionContext(). Если @cdict==NULL, сжимайте без словаря. Успех гарантирован, если разрешен @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr). A меньшего размера @dstCapacity: предпринимается попытка сжатия, которая завершается неудачей с LZ4F_ERROR_dstCapacity_tooSmall, если frame не помещается. structure LZ4F_preferences_t необязательна: можно указать NULL в качестве argument, но это не рекомендуется, поскольку это единственный способ указать @dictID в заголовке frame.

LZ4F_compressFrame_usingCDict() :
Сжать srcBuffer с использованием dictionary за один шаг.
cdict может быть NULL; в этом случае dictionary не используется.
Успех гарантирован при dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
Иначе, если frame не помещается, сжатие завершается ошибкой dstCapacity_tooSmall.
Structure LZ4F_preferences_t необязательна: в качестве argument можно передать NULL.
Однако только через неё можно передать dictID, поэтому такой вариант не рекомендуется.

**Результат:** : количество byte, записанных в dstBuffer.
или error code в случае сбоя (можно проверить с помощью LZ4F_isError())
Примечание. Для более крупных входных данных, генерирующих несколько независимых блоков, эта точка входа использует словарь для каждого блока.

: количество byte, записанных в dstBuffer, или error code в случае сбоя (можно проверить с помощью LZ4F_isError())

**Форма вызова [`LZ4F_compressFrame_usingCDict`](../archive.lm2#L1696):**

```lm2
archive\lz4\LZ4F_compressFrame_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict input_preferencesPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-580)

Источник: [lz4frame.c:570](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L570) · [lz4frame.h:711](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L711) · [lz4frame.h:725](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L725)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressFrame_usingCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L725)


<a id="method-capi_5b4eef8c2c74fc46"></a>
## `LZ4F_compressUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `srcBuffer` | `const_void_ptr` | Несжатые входные байты для кодирования в кадре LZ4. † |
| `srcSize` | `size_t` | Число несжатых входных байтов, также используемое при вычислении верхней границы выхода. † |
| `cOptPtr` | `@const_LZ4F_compressOptions_t` | Параметры текущего вызова сжатия, включая сохранность исходного буфера. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_compressUpdate ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_compressOptions_t * cOptPtr )
```

LZ4F_compressUpdate() можно вызывать повторно, чтобы сжать столько данных, сколько необходимо. Успех гарантирован, если разрешен dstCapacity >= LZ4F_compressBound(srcSize, prefsPtr). A меньшего размера dstCapacity: предпринимается попытка сжатия, но с LZ4F_ERROR_dstCapacity_tooSmall происходит сбой, если выходные данные не подходят. После ошибки frame становится недействительным: его невозможно продолжить, и последующие операции завершаются неудачно, пока новый frame не будет запущен с помощью LZ4F_compressBegin(). При использовании cOptPtr->несжатый == 1 (v1.11.0+) вместо этого src сохраняется в виде несжатых блоков. Переключение между сжатыми и несжатыми входными данными сначала сбрасывает буферизованные данные как отдельный блок. В однопоточном режиме со связанными блоками блоки, сжатые после несжатого ввода, не ссылаются ни на что перед ними (коэффициент сжатия может быть немного ниже). `cOptPtr` не является обязательным: можно указать NULL, и в этом случае все параметры будут установлены по умолчанию.

LZ4F_compressUpdate() :
LZ4F_compressUpdate()  можно вызывать повторно, чтобы сжать столько данных, сколько необходимо.
В случае успеха function всегда полностью потребляет @srcBuffer.
Данные src либо буферизуются, либо сжимаются в @dstBuffer.
При использовании @compressOptionsPtr->uncompressed == 1 данные src вместо этого сохраняются в виде несжатых блоков.
В случае связанных блоков блоки, сжатые следующими, не ссылаются на предшествующие им данные (однопоточный режим) и не ссылаются на несжатые данные (многопоточный режим, см. LZ4F_compressJob()).
Переключение между сжатыми и несжатыми входными данными сначала сбрасывает буферизованные данные.
Успех гарантирован, если @dstCapacity >= LZ4F_compressBound(srcSize, preferencesPtr).
В противном случае операция завершится неудачей с dstCapacity_tooSmall, если ее выходные данные не подходят.
необязательно: укажите NULL для обозначения "default".

**Результат:** : количество byte, записанных в `dstBuffer` (оно может быть нулевым, что означает, что входные данные были только что буферизованы).
или error code в случае сбоя (который можно проверить с помощью LZ4F_isError())

: количество byte, записанных в dstBuffer. Оно может быть нулевым, что означает, что входные данные были только что буферизованы.
или error code в случае сбоя (который можно проверить с помощью LZ4F_isError()). После ошибки frame становится недействительным и его необходимо перезапустить с помощью LZ4F_compressBegin().

**Форма вызова [`LZ4F_compressUpdate`](../archive.lm2#L1724):**

```lm2
archive\lz4\LZ4F_compressUpdate(input_cctx input_dstBuffer input_dstCapacity input_srcBuffer input_srcSize input_cOptPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2538)

Источник: [lz4frame.c:2523](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2523) · [lz4frame.h:414](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L414) · [lz4frame.h:429](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L429)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressUpdate](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L429)


<a id="method-capi_519ff7bfd8138dc3"></a>
## `LZ4F_compressionLevel_max`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
LZ4FLIB_API int LZ4F_compressionLevel_max ( void )
```

**Результат:** максимально допустимый уровень сжатия (на данный момент: 12)

**Форма вызова [`LZ4F_compressionLevel_max`](../archive.lm2#L2699):**

```lm2
archive\lz4\LZ4F_compressionLevel_max()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4frame.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-409)

Источник: [lz4frame.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L297) · [lz4frame.h:300](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L300)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_compressionLevel_max](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L300)


<a id="method-capi_3f7c1ab22daa31ba"></a>
## `LZ4F_createCDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Байты словаря, используемые как история сжатия. † |
| `dictSize` | `size_t` | Длина словаря в байтах. † |

**Тип результата LMX:** `@LZ4F_CDict`.

```c
LZ4FLIB_API LZ4F_CDict * LZ4F_createCDict ( const void * dictBuffer , size_t dictSize )
```

стабильно с версии 1.10. При сжатии нескольких сообщений/блоков с использованием одного и того же словаря рекомендуется инициализировать его только один раз. LZ4_createCDict() создаст обработанный словарь, готовый к запуску будущих операций сжатия без задержки запуска. LZ4_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания LZ4_CDict, поскольку его содержимое копируется в CDict.

LZ4F_createCDict() :
При сжатии нескольких messages / blocks с одним dictionary рекомендуется загрузить его только один раз.
LZ4F_createCDict() создаёт подготовленный dictionary, позволяющий начинать последующие операции сжатия без задержки на подготовку.
LZ4F_CDict можно создать один раз и одновременно использовать из нескольких threads, поскольку доступ к нему — read-only.
Можно освободить после создания LZ4F_CDict, поскольку его содержимое копируется в CDict

**Результат:** : обработанный словарь для сжатия или NULL в случае неудачи.

**Форма вызова [`LZ4F_createCDict`](../archive.lm2#L1616):**

```lm2
archive\lz4\LZ4F_createCDict(input_dictBuffer input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-742)

Источник: [lz4frame.c:736](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L736) · [lz4frame.h:703](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L703) · [lz4frame.h:708](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L708)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L708)


<a id="method-capi_2189444d6c02c9db"></a>
## `LZ4F_createCDict_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `LZ4F_CustomMem` | Обработчики выделения, необязательного обнулённого выделения и освобождения памяти с их контекстом. † |
| `dictBuffer` | `const_void_ptr` | Байты словаря, используемые как история сжатия. † |
| `dictSize` | `size_t` | Длина словаря в байтах. † |

**Тип результата LMX:** `@LZ4F_CDict`.

```c
LZ4FLIB_STATIC_API LZ4F_CDict * LZ4F_createCDict_advanced ( LZ4F_CustomMem customMem , const void * dictBuffer , size_t dictSize )
```

-*************************************************** Сжатие словаря ***************************************************

**Нативный результат:** `LZ4F_CDict *`.

**Форма вызова [`LZ4F_createCDict_advanced`](../archive.lm2#L1374):**

```lm2
archive\lz4\LZ4F_createCDict_advanced(input_customMem input_dictBuffer input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-699)

Источник: [lz4frame.c:694](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L694) · [lz4frame.h:900](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createCDict_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)


<a id="method-capi_5f4bfc960aab214d"></a>
## `LZ4F_createCompressionContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctxPtr` | `@@LZ4F_cctx` | Принимает новый контекст сжатия кадров. † |
| `version` | `uint` | Значение LZ4F_VERSION вызывающей стороны для проверки совместимости API контекста. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_createCompressionContext ( LZ4F_cctx * * cctxPtr , unsigned version )
```

Первое, что нужно сделать, — это создать object compressionContext, который будет отслеживать состояние работы во время потокового сжатия. Это достигается с помощью LZ4F_createCompressionContext(), который принимает в качестве argument версию и pointer на LZ4F_cctx*, в который нужно записать полученный pointer. предоставленный файл должен быть LZ4F_VERSION. Он предназначен для отслеживания потенциального несоответствия версий, особенно при использовании DLL. function предоставляет pointer на полностью выделенный object LZ4F_cctx. должно быть != NULL. Если @return != ноль, создание context не удалось. Созданный context сжатия можно использовать несколько раз для последовательных операций потоковой передачи. После завершения всех заданий потокового сжатия object состояния можно освободить с помощью LZ4F_freeCompressionContext(). Примечание 1. LZ4F_freeCompressionContext() всегда выполняется успешно. Его return value можно игнорировать. Примечание 2. LZ4F_freeCompressionContext() отлично работает с pointer ввода NULL (ничего не делать).

LZ4F_createCompressionContext() :
Сначала следует создать object compressionContext, который будет использоваться во всех операциях compression.
Для этого служит LZ4F_createCompressionContext(), принимающая версию и structure LZ4F_preferences_t.
Переданная версия должна быть LZ4F_VERSION. Она позволяет отслеживать возможные несовместимые различия между binaries.
function предоставит pointer на выделенный object LZ4F_compressionContext_t.
Если результат LZ4F_errorCode_t не OK_NoError, при создании context произошла ошибка.
object может освободить свою memory с помощью LZ4F_freeCompressionContext();

**Нативный результат:** `LZ4F_errorCode_t`.

**Форма вызова [`LZ4F_createCompressionContext`](../archive.lm2#L2556):**

```lm2
archive\lz4\LZ4F_createCompressionContext(input_cctxPtr input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-785)

Источник: [lz4frame.c:776](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L776) · [lz4frame.h:339](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L339) · [lz4frame.h:354](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L354)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createCompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L354)


<a id="method-capi_cc52dedfe58be919"></a>
## `LZ4F_createCompressionContext_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `LZ4F_CustomMem` | Обработчики выделения, необязательного обнулённого выделения и освобождения памяти с их контекстом. † |
| `version` | `uint` | Значение LZ4F_VERSION вызывающей стороны для проверки совместимости API контекста. † |

**Тип результата LMX:** `@LZ4F_cctx`.

```c
LZ4FLIB_STATIC_API LZ4F_cctx * LZ4F_createCompressionContext_advanced ( LZ4F_CustomMem customMem , unsigned version )
```

-********************************* Расширенные function сжатия *********************************

**Нативный результат:** `LZ4F_cctx *`.

**Форма вызова [`LZ4F_createCompressionContext_advanced`](../archive.lm2#L1387):**

```lm2
archive\lz4\LZ4F_createCompressionContext_advanced(input_customMem input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-763)

Источник: [lz4frame.c:758](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L758) · [lz4frame.h:898](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L898)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createCompressionContext_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L898)


<a id="method-capi_8b2d0118f6b5ca8a"></a>
## `LZ4F_createDecompressionContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctxPtr` | `@@LZ4F_dctx` | Принимает новый контекст распаковки кадров. † |
| `version` | `uint` | Значение LZ4F_VERSION вызывающей стороны для проверки совместимости API контекста. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_createDecompressionContext ( LZ4F_dctx * * dctxPtr , unsigned version )
```

Создайте object LZ4F_dctx для отслеживания всех операций распаковки. предоставленный код должен быть LZ4F_VERSION. должно быть действительным. function заполняет @dctxPtr значением pointer на выделенный и инициализированный object LZ4F_dctx. @return — это errorCode, который можно протестировать с помощью LZ4F_isError(). memory dctx можно освободить с помощью LZ4F_freeDecompressionContext(); Результат LZ4F_freeDecompressionContext() указывает текущее состояние decompressionContext при выпуске. То есть должно быть == 0, если распаковка была завершена полностью и правильно.

LZ4F_createDecompressionContext() :
Создать decompressionContext object, отслеживающий все операции decompression.
Возвращает pointer на полностью выделенный и инициализированный LZ4F_decompressionContext object.
Позже object можно освободить вызовом LZ4F_freeDecompressionContext().

**Результат:** : если != 0, при создании context произошла ошибка.

**Форма вызова [`LZ4F_createDecompressionContext`](../archive.lm2#L2572):**

```lm2
archive\lz4\LZ4F_createDecompressionContext(input_dctxPtr input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2771)

Источник: [lz4frame.c:2764](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2764) · [lz4frame.h:490](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L490) · [lz4frame.h:500](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L500)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L500)


<a id="method-capi_1576e5d628e1ea65"></a>
## `LZ4F_createDecompressionContext_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customMem` | `LZ4F_CustomMem` | Обработчики выделения, необязательного обнулённого выделения и освобождения памяти с их контекстом. † |
| `version` | `uint` | Значение LZ4F_VERSION вызывающей стороны для проверки совместимости API контекста. † |

**Тип результата LMX:** `@LZ4F_dctx`.

```c
LZ4FLIB_STATIC_API LZ4F_dctx * LZ4F_createDecompressionContext_advanced ( LZ4F_CustomMem customMem , unsigned version )
```

**Нативный результат:** `LZ4F_dctx *`.

**Форма вызова [`LZ4F_createDecompressionContext_advanced`](../archive.lm2#L1398):**

```lm2
archive\lz4\LZ4F_createDecompressionContext_advanced(input_customMem input_version)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2754)

Источник: [lz4frame.h:899](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createDecompressionContext_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)


<a id="method-capi_19025645f5c9748a"></a>
## `LZ4F_dctx_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@const_LZ4F_dctx` | Контекст распаковки кадров: стадия разбора, метаданные кадра, буферы и история словаря. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_STATIC_API size_t LZ4F_dctx_size ( const LZ4F_dctx * dctx )
```

**Нативный результат:** `size_t`.

**Форма вызова [`LZ4F_dctx_size`](../archive.lm2#L2936):**

```lm2
archive\lz4\LZ4F_dctx_size(input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2795)

Источник: [lz4frame.h:906](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_dctx_size](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)


<a id="method-capi_682724a25a80e59f"></a>
## `LZ4F_decompress`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@LZ4F_dctx` | [in] Действительный context распаковки, созданный LZ4F_createDecompressionContext(). |
| `dstBuffer` | `@` | [out] buffer назначения для распакованных byte. Может меняться между звонками. |
| `dstSizePtr` | `@size_t` | [in,out] In: емкость `dstBuffer` в byte. Out: количество записанных byte (<= входное значение). |
| `srcBuffer` | `const_void_ptr` | [in] Исходный buffer, содержащий (больше) сжатых данных. Может указывать на середину большего buffer. |
| `srcSizePtr` | `@size_t` | [in,out] In: количество доступных byte в `srcBuffer.` Out: количество использованных byte (<= входное значение). |
| `dOptPtr` | `@const_LZ4F_decompressOptions_t` | Параметры текущего вызова распаковки, включая сохранность выходного буфера и проверку контрольных сумм. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_decompress ( LZ4F_dctx * dctx , void * dstBuffer , size_t * dstSizePtr , const void * srcBuffer , size_t * srcSizePtr , const LZ4F_decompressOptions_t * dOptPtr )
```

Постепенно распаковывает frame LZ4 в предоставленные пользователем buffer.

Вызовите повторно, пока return value не станет 0 (frame полностью декодирован) или пока не будет получено сообщение об ошибке.
При каждом вызове function потребляет до *srcSizePtr byte из `srcBuffer` и создает до *dstSizePtr byte в `dstBuffer.`. Она обновляет оба pointer размера с фактическим количеством потребленных/произведенных byte. Отдельного этапа промывки нет.

Типичный цикл:
- Предоставьте все имеющиеся у вас входные данные и доступный output buffer.
- Узнайте, сколько ресурсов было потреблено и сколько продукции было произведено.
- Используйте return value как подсказку о том, какое количество исходных byte будет идеальным в следующий раз.

Содержимое dstBuffer в [0, *dstSizePtr) a] представляет собой распакованные данные.
Контрольная сумма содержимого, если она присутствует, проверяется только в конце frame (возврат 0).

LZ4F_decompress() :
. Вызовите эту function повторно, чтобы восстановить сжатые данные в srcBuffer.
function попытается декодировать до *srcSizePtr byte из srcBuffer в dstBuffer емкостью *dstSizePtr.

Количество byte, преобразованных в dstBuffer, будет указано в формате *dstSizePtr (обязательно <= исходное значение).

Количество byte, эффективно прочитанных из srcBuffer, будет указано в *srcSizePtr (обязательно <= исходное значение).
Если количество прочитанных byte < количества предоставленных byte, операция распаковки не завершена.
Остальные данные придется представить снова при последующем вызове.

Результат function — это подсказка о том, какой srcSize лучше использовать для следующего вызова LZ4F_decompress.
Схематически это размер текущего (или оставшегося) сжатого блока + заголовок следующего блока.
Соблюдение подсказки дает небольшой прирост производительности, поскольку позволяет меньше перетасовывать buffer.
Обратите внимание, что это всего лишь подсказка, и это всегда возможно для любого значения srcSize.
Когда frame полностью декодирован, @return будет 0.
Если распаковка не удалась, @return — это error code, который можно проверить с помощью LZ4F_isError().

**Результат:** См. случаи @retval.
>0 Подсказка (в byte), сколько исходных byte лучше всего предоставить при следующем вызове.
Это также указывает на то, что текущий frame еще не завершен: декомпрессор ожидает большего количества входных данных или может потребовать дополнительное выходное пространство для продолжения работы.
Пользователь всегда может передать любой объем ввода; это значение является лишь подсказкой о производительности.
Подсказка всегда распространяется до конца заголовка следующего блока (включая endMark) или до конца frame после использования endMark. Следовательно, предоставление точно указанного количества входных данных прекращает декодирование сразу после заголовка блока, который определяет начало блока (см. LZ4F_resumeFrame() в разделе static).
0 Текущий frame полностью декодирован. Если *srcSizePtr меньше указанного значения, неизрасходованный хвост является началом другого frame (если есть).
error error code; протестируйте с LZ4F_isError(ret). pointer размера по-прежнему сообщают о byte, израсходованных и произведенных до возникновения ошибки, но созданные byte могут быть недействительными.
После ошибки dctx не возобновляется: перед повторным использованием вызовите LZ4F_resetDecompressionContext().

pre: `dctx` — допустимое состояние, созданное LZ4F_createDecompressionContext().
сообщение: *srcSizePtr и *dstSizePtr обновляются с учетом фактического использованного/выработанного byte.
Примечание. function не может использовать все предоставленные входные данные при каждом вызове. Всегда проверяйте *srcSizePtr.
Снова представьте все неиспользованные исходные byte при следующем вызове.
примечание: содержимое `dstBuffer` перезаписывается; он не обязательно должен быть стабильным во время вызовов.
Примечание. После завершения frame (return==0) вы можете сразу начать подачу следующего frame в тот же `dctx` (опционально можно использовать LZ4F_resetDecompressionContext()).

предупреждение: если вы заранее вызвали LZ4F_getFrameInfo(), вы должны увеличить `srcBuffer` и уменьшить *srcSizePtr на количество использованных byte (заголовок frame). Невыполнение этого требования может привести к сбою распаковки или, что еще хуже, к скрытому повреждению.

см.: LZ4F_getFrameInfo(), LZ4F_isError(), LZ4F_resetDecompressionContext(),
LZ4F_createDecompressionContext(), LZ4F_freeDecompressionContext()

**Форма вызова [`LZ4F_decompress`](../archive.lm2#L1922):**

```lm2
archive\lz4\LZ4F_decompress(input_dctx input_dstBuffer input_dstSizePtr input_srcBuffer input_srcSizePtr input_dOptPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:3170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3170)

Источник: [lz4frame.c:3152](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3152) · [lz4frame.h:571](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L571) · [lz4frame.h:625](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L625)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_decompress](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L625)


<a id="method-capi_06a5c94488ccffbb"></a>
## `LZ4F_decompress_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctxPtr` | `@LZ4F_dctx` | Контекст распаковки кадров: стадия разбора, метаданные кадра, буферы и история словаря. † |
| `dstBuffer` | `@` | Буфер для распакованных байтов. † |
| `dstSizePtr` | `@size_t` | Вместимость выхода на входе; принимает число полученных распакованных байтов. † |
| `srcBuffer` | `const_void_ptr` | Байты сжатого кадра для распаковки или анализа. † |
| `srcSizePtr` | `@size_t` | Число доступных сжатых байтов на входе; принимает число использованных байтов. † |
| `dict` | `const_void_ptr` | Байты словаря для разрешения обратных ссылок сжатых данных. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |
| `decompressOptionsPtr` | `@const_LZ4F_decompressOptions_t` | Параметры текущего вызова распаковки, включая сохранность выходного буфера и проверку контрольных сумм. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_decompress_usingDict ( LZ4F_dctx * dctxPtr , void * dstBuffer , size_t * dstSizePtr , const void * srcBuffer , size_t * srcSizePtr , const void * dict , size_t dictSize , const LZ4F_decompressOptions_t * decompressOptionsPtr )
```

стабильно с версии 1.10 То же, что и LZ4F_decompress(), с использованием предопределенного словаря. Используется словарь "in place", без какой-либо предварительной обработки. * Он должен оставаться доступным на протяжении всего декодирования frame.

LZ4F_decompress_usingDict() :
Работает как LZ4F_decompress(), но использует заранее заданный dictionary.
Dictionary используется "in place", без предварительной обработки.
Он должен оставаться доступным на протяжении всего декодирования frame.

**Нативный результат:** `size_t`.

**Форма вызова [`LZ4F_decompress_usingDict`](../archive.lm2#L1888):**

```lm2
archive\lz4\LZ4F_decompress_usingDict(input_dctxPtr input_dstBuffer input_dstSizePtr input_srcBuffer input_srcSizePtr input_dict input_dictSize input_decompressOptionsPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:3583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3583)

Источник: [lz4frame.c:3578](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3578) · [lz4frame.h:677](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L677) · [lz4frame.h:682](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L682)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_decompress_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L682)


<a id="method-capi_ec3c95732054f619"></a>
## `LZ4F_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `cOptPtr` | `@const_LZ4F_compressOptions_t` | Параметры текущего вызова сжатия, включая сохранность исходного буфера. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_flush ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_compressOptions_t * cOptPtr )
```

Когда данные необходимо сгенерировать и отправить немедленно, не дожидаясь полного заполнения блока, можно вызвать LZ4_flush(). Он немедленно сжимает любые данные, буферизованные в cctx. Каждый вызов заполняет dstBuffer или завершает сброс (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_flush() с любым dstCapacity. В однопоточном режиме один вызов завершает сброс, когда dstCapacity >= LZ4F_compressBound(0, prefsPtr). . Первый вызов сжимает буферизованный ввод: после его возврата ввод больше не читается (см. LZ4F_srcStableUntilFlush). LZ4F_compressUpdate()  может следовать за неполным сбросом: оставшийся вывод идет первым. `cOptPtr` не является обязательным: можно предоставить NULL, все параметры будут установлены по умолчанию.

LZ4F_flush() :
Если сжатые данные нужно отправить сразу, не ожидая заполнения block,
вызовите LZ4F_flush(): он немедленно сожмёт оставшиеся данные в LZ4F_cctx.
Call заполняет @dstBuffer либо завершает flush:
пока он возвращает @dstCapacity, могут оставаться output data; вызовите LZ4F_flush() снова.
Первый call задаёт flush point: входные данные, сохранённые в cctx, сжимаются (все jobs завершены).
Результатом работы function является количество byte, записанных в dstBuffer.
Оно может быть нулевым, это означает, что в LZ4F_cctx не осталось данных.
function выводит error code в случае сбоя (можно проверить с помощью LZ4F_isError()). Один вызов завершает сброс, когда dstCapacity >= LZ4F_compressBound(0, preferencesPtr).
dstCapacity == 0  отклонен (dstCapacity_tooSmall), когда есть что-то для сброса, без изменения frame.
LZ4F_compressOptions_t* не является обязательным: NULL является допустимым argument.

**Результат:** : количество byte, записанных в dstBuffer (может быть равно нулю, если в cctx нет данных) или error code в случае сбоя (что можно проверить с помощью LZ4F_isError())
dstCapacity == 0  отклонено (LZ4F_ERROR_dstCapacity_tooSmall), когда вывод остается без изменения frame.
LZ4F_flush() требует наличия текущего frame.

**Форма вызова [`LZ4F_flush`](../archive.lm2#L1815):**

```lm2
archive\lz4\LZ4F_flush(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2619)

Источник: [lz4frame.c:2606](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2606) · [lz4frame.h:434](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L434) · [lz4frame.h:448](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L448)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_flush](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L448)


<a id="method-capi_87a1ab23603124d8"></a>
## `LZ4F_freeCDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `CDict` | `@LZ4F_CDict` | Подготовленный словарь сжатия с повторно используемыми байтами и состоянием поиска. † |

```c
LZ4FLIB_API void LZ4F_freeCDict ( LZ4F_CDict * CDict )
```

**Нативный результат:** `void`.

**Форма вызова [`LZ4F_freeCDict`](../archive.lm2#L2800):**

```lm2
archive\lz4\LZ4F_freeCDict(input_CDict)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-748)

Источник: [lz4frame.h:709](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_freeCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)


<a id="method-capi_f5c52f591f5cb304"></a>
## `LZ4F_freeCompressionContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_freeCompressionContext ( LZ4F_cctx * cctx )
```

**Нативный результат:** `LZ4F_errorCode_t`.

**Форма вызова [`LZ4F_freeCompressionContext`](../archive.lm2#L2810):**

```lm2
archive\lz4\LZ4F_freeCompressionContext(input_cctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-796)

Источник: [lz4frame.h:355](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L355)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_freeCompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L355)


<a id="method-capi_350600653c9f475d"></a>
## `LZ4F_freeDecompressionContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@LZ4F_dctx` | Контекст распаковки кадров: стадия разбора, метаданные кадра, буферы и история словаря. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_API LZ4F_errorCode_t LZ4F_freeDecompressionContext ( LZ4F_dctx * dctx )
```

**Нативный результат:** `LZ4F_errorCode_t`.

**Форма вызова [`LZ4F_freeDecompressionContext`](../archive.lm2#L2820):**

```lm2
archive\lz4\LZ4F_freeDecompressionContext(input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2783)

Источник: [lz4frame.h:501](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_freeDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)


<a id="method-capi_b5fdfcd9b267dfe1"></a>
## `LZ4F_getBlockSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `blockSizeID` | `LZ4F_blockSizeID_t` | Перечисление размера блока кадра для получения соответствующего предела в байтах. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_STATIC_API size_t LZ4F_getBlockSize ( LZ4F_blockSizeID_t blockSizeID )
```

**Результат:** , в скалярном format (size_t), максимальный размер блока, связанный с @blockSizeID, или error code (можно проверить с помощью LZ4F_isError()), если @blockSizeID недействителен.

**Форма вызова [`LZ4F_getBlockSize`](../archive.lm2#L998):**

```lm2
archive\lz4\LZ4F_getBlockSize(input_blockSizeID)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-411)

Источник: [lz4frame.h:821](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L821) · [lz4frame.h:826](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getBlockSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)


<a id="method-capi_9d8371761afd7873"></a>
## `LZ4F_getErrorCode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `functionResult` | `size_t` | Результат операции с кадром LZ4, который может кодировать ошибку. † |

**Тип результата LMX:** `LZ4F_errorCodes`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCodes LZ4F_getErrorCode ( size_t functionResult )
```

прежнее имя, сохранено для совместимости

**Нативный результат:** `LZ4F_errorCodes`.

**Форма вызова [`LZ4F_getErrorCode`](../archive.lm2#L2999):**

```lm2
archive\lz4\LZ4F_getErrorCode(input_functionResult)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-362)

Источник: [lz4frame.h:812](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L812) · [lz4frame.h:815](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getErrorCode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)


<a id="method-capi_d0700752777414d1"></a>
## `LZ4F_getErrorName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `LZ4F_errorCode_t` | Результат LZ4 либо закодированная ошибка для проверки. † |

**Тип результата LMX:** `const_char_ptr`.

```c
LZ4FLIB_API const char * LZ4F_getErrorName ( LZ4F_errorCode_t code )
```

< возвращаемая string error code; для отладки

**Нативный результат:** `const char *`.

**Форма вызова [`LZ4F_getErrorName`](../archive.lm2#L1039):**

```lm2
archive\lz4\LZ4F_getErrorName(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-355)

Источник: [lz4frame.h:120](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getErrorName](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)


<a id="method-capi_81734c5f1e7c9f60"></a>
## `LZ4F_getFrameInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@LZ4F_dctx` | Контекст распаковки кадров: стадия разбора, метаданные кадра, буферы и история словаря. † |
| `frameInfoPtr` | `@LZ4F_frameInfo_t` | Принимает метаданные кадра: режим блоков, контрольные суммы, размер данных и идентификатор словаря. † |
| `srcBuffer` | `const_void_ptr` | Байты сжатого кадра для распаковки или анализа. † |
| `srcSizePtr` | `@size_t` | Число доступных сжатых байтов на входе; принимает число использованных байтов. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_getFrameInfo ( LZ4F_dctx * dctx , LZ4F_frameInfo_t * frameInfoPtr , const void * srcBuffer , size_t * srcSizePtr )
```

Эта function извлекает parameter frame (макс. blockSize, dictID, etc.). Его использование не является обязательным: пользователь также может напрямую вызвать LZ4F_decompress().

Извлеченная информация заполнит существующую structure LZ4F_frameInfo_t.
Это может быть полезно для целей выделения и идентификации словаря.

LZ4F_getFrameInfo() может работать в следующих ситуациях:

1) В начале нового frame, перед любым вызовом LZ4F_decompress().
Он будет декодировать заголовок из `srcBuffer`, используя заголовок и запуская процесс декодирования.

Размер ввода должен быть достаточно большим, чтобы вместить полный заголовок frame.
Размер заголовка frame можно узнать заранее с помощью LZ4F_headerSize().
Размер заголовка frame является переменным, но гарантированно составляет >= LZ4F_HEADER_SIZE_MIN byte и не более <= LZ4F_HEADER_SIZE_MAX byte.
Следовательно, слепое предоставление byte LZ4F_HEADER_SIZE_MAX или более всегда будет работать.
Разрешено предоставлять больше входных данных, чем размер заголовка, LZ4F_getFrameInfo() будет использовать только заголовок.

Если размер входных данных недостаточно велик, то есть меньше размера заголовка, function завершится ошибкой и вернет error code.

2) После начала декодирования можно в любое время вызвать LZ4F_getFrameInfo() для извлечения уже декодированных parameter frame, хранящихся в dctx.

Обратите внимание: если декодирование едва началось и еще не прочитано достаточно информации для декодирования заголовка, LZ4F_getFrameInfo() завершится неудачей.

Количество byte, использованных из srcBuffer, будет обновлено в *srcSizePtr (обязательно <= исходное значение).
LZ4F_getFrameInfo() потребляет byte только тогда, когда декодирование еще не началось и когда декодирование заголовка прошло успешно.
Затем декомпрессия должна возобновиться с (srcBuffer + *srcSizePtr).

LZ4F_getFrameInfo() :
. Эта function извлекает parameter frame (макс. blockSize, контрольную сумму frame и т. д.).
Использование не является обязательным. Целью является предоставление соответствующей информации для целей распределения.
Эта function работает в ситуациях 2:
- В начале нового frame, в этом случае он декодирует эту информацию из `srcBuffer` и запустит процесс декодирования.
Объем предоставленных входных данных должен быть достаточно большим для успешного декодирования заголовка frame.
Размер заголовка является переменным, но гарантированно будет <= LZ4F_HEADER_SIZE_MAX byte. Можно предоставить больше входных данных, чем этот минимум.
- После начала декодирования. В этом случае входные данные не считываются, parameter frame извлекаются из dctx.
Количество byte, использованных из srcBuffer, будет обновлено в пределах *srcSizePtr (обязательно <= исходное значение).
Декомпрессия должна возобновиться с (srcBuffer + *srcSizePtr).

**Результат:** : подсказка о том, сколько byte srcSize ожидает LZ4F_decompress() для следующего вызова, или error code, который можно проверить с помощью LZ4F_isError().
примечание 1: в случае ошибки dctx не изменяется. Операцию декодирования можно безопасно возобновить с самого начала.
Примечание 2: parameter frame *копируются* в уже выделенную structure LZ4F_frameInfo_t.

: подсказка о том, сколько byte srcSize ожидает LZ4F_decompress() для следующего вызова, или error code, который можно проверить с помощью LZ4F_isError(). Примечание 1 : в случае ошибки dctx не изменяется. Операции декодирования могут возобновиться с того места, где они были остановлены.
Примечание 2: parameter frame *копируются* в уже выделенную structure LZ4F_frameInfo_t.

**Форма вызова [`LZ4F_getFrameInfo`](../archive.lm2#L1862):**

```lm2
archive\lz4\LZ4F_getFrameInfo(input_dctx input_frameInfoPtr input_srcBuffer input_srcSizePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2961)

Источник: [lz4frame.c:2946](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2946) · [lz4frame.h:523](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L523) · [lz4frame.h:567](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L567)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getFrameInfo](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L567)


<a id="method-capi_4feb96acae0c09df"></a>
## `LZ4F_getMaxNbWorkers`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint`.

```c
LZ4FLIB_STATIC_API unsigned LZ4F_getMaxNbWorkers ( void )
```

v1.11.0+ (экспериментальная, см. LZ4F_preferences_t.nbWorkers)

**Результат:** : максимальное количество worker thread, которые может использовать context сжатия:
0, когда эта библиотека скомпилирована без поддержки многопоточности (LZ4F_MULTITHREAD), в противном случае ограничение применяется к LZ4F_preferences_t.nbWorkers (1024,  или 128 в битовых системах 32).

**Форма вызова [`LZ4F_getMaxNbWorkers`](../archive.lm2#L2780):**

```lm2
archive\lz4\LZ4F_getMaxNbWorkers()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4frame.c:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-510)

Источник: [lz4frame.h:828](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L828) · [lz4frame.h:833](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getMaxNbWorkers](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)


<a id="method-capi_6c992c810a9d4bf8"></a>
## `LZ4F_getVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint`.

```c
LZ4FLIB_API unsigned LZ4F_getVersion ( void )
```

**Нативный результат:** `unsigned`.

**Форма вызова [`LZ4F_getVersion`](../archive.lm2#L2785):**

```lm2
archive\lz4\LZ4F_getVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4frame.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-407)

Источник: [lz4frame.h:337](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getVersion](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)


<a id="method-capi_f89a1e927bcd6da3"></a>
## `LZ4F_headerSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_void_ptr` | Начало закодированного заголовка кадра LZ4. † |
| `srcSize` | `size_t` | Длина или размер данных, на которые ссылается `src`. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_API size_t LZ4F_headerSize ( const void * src , size_t srcSize )
```

v1.9.0+ Укажите размер заголовка frame, начинающийся с `src`. `srcSize` , который должен быть >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, чего достаточно для декодирования длины заголовка.

LZ4F_headerSize() :

**Результат:** : размер заголовка frame или error code, который можно проверить с помощью LZ4F_isError(). Примечание. Размер заголовка frame является переменным, но гарантированно будет
>= LZ4F_HEADER_SIZE_MIN byte и <= LZ4F_HEADER_SIZE_MAX byte.

: размер заголовка frame или error code, который можно проверить с помощью LZ4F_isError().

**Форма вызова [`LZ4F_headerSize`](../archive.lm2#L1632):**

```lm2
archive\lz4\LZ4F_headerSize(input_src input_srcSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2920)

Источник: [lz4frame.c:2916](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2916) · [lz4frame.h:512](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L512) · [lz4frame.h:521](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L521)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_headerSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L521)


<a id="method-capi_961ebc4ec0dc51a1"></a>
## `LZ4F_isError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `LZ4F_errorCode_t` | Результат LZ4 либо закодированная ошибка для проверки. † |

**Тип результата LMX:** `uint`.

```c
LZ4FLIB_API unsigned LZ4F_isError ( LZ4F_errorCode_t code )
```

< сообщает, когда результатом function является error code

**Нативный результат:** `unsigned`.

**Форма вызова [`LZ4F_isError`](../archive.lm2#L1049):**

```lm2
archive\lz4\LZ4F_isError(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-350)

Источник: [lz4frame.h:119](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_isError](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)


<a id="method-capi_be6f4b92f91ba64e"></a>
## `LZ4F_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fRead` | `@LZ4_readFile_t` | Дескриптор входного файла LZ4 с состоянием распаковки, буферами и позицией в распакованных данных. † |
| `buf` | `@` | Буфер для распакованных байтов файла. † |
| `size` | `size_t` | Запрашиваемое число несжатых байтов для чтения или записи. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_STATIC_API size_t LZ4F_read ( LZ4_readFile_t * lz4fRead , void * buf , size_t size )
```

Считайте содержимое lz4file в buffer. `lz4f` должен использовать LZ4_readOpen для установки первым. `buf` читает buffer данных. `size` Размер buffer чтения данных.

**Результат:** : количество прочитанных byte, 0 в конце файла или error code (можно проверить с помощью LZ4F_isError()).
Файл, заканчивающийся внутри фрейма (усеченный), считается ошибкой (ERROR_io_read).
После ошибки декодирования (поврежденные данные) он продолжает возвращать эту ошибку до тех пор, пока не будет выполнен обратный вызов LZ4F_seek().

**Форма вызова [`LZ4F_read`](../archive.lm2#L1984):**

```lm2
archive\lz4\LZ4F_read(input_lz4fRead input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-292)

Источник: [lz4file.h:74](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L74) · [lz4file.h:83](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L83)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_67cb41926cdfbb18"></a>
## `LZ4F_readClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fRead` | `@LZ4_readFile_t` | Дескриптор входного файла LZ4 с состоянием распаковки, буферами и позицией в распакованных данных. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readClose ( LZ4_readFile_t * lz4fRead )
```

Закройте handle lz4file. `lz4f` должен использовать LZ4_readOpen для установки первым.

**Нативный результат:** `LZ4F_errorCode_t`.

**Форма вызова [`LZ4F_readClose`](../archive.lm2#L2842):**

```lm2
archive\lz4\LZ4F_readClose(input_lz4fRead)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-448)

Источник: [lz4file.h:104](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L104) · [lz4file.h:108](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L108)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_32e69b164d929bb7"></a>
## `LZ4F_readOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fRead` | `@@LZ4_readFile_t` | pointer для получения handle прочитанного файла. Это parameter OUT, поэтому его начальное значение игнорируется и будет перезаписано. Его значение при выходе допустимо только в том случае, если function возвращает LZ4F_OK_NoError. В случае сбоя ему присваивается значение NULL. |
| `fp` | `@FILE` | FILE* расположен в начале файла LZ4 (двоичный режим). |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readOpen ( LZ4_readFile_t * * lz4fRead , FILE * fp )
```

Открывает файл LZ4 для чтения. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме.

**Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
Можно протестировать с помощью LZ4F_isError().

примечание: после завершения необходимо закрыть с помощью LZ4F_readClose().

**Форма вызова [`LZ4F_readOpen`](../archive.lm2#L2588):**

```lm2
archive\lz4\LZ4F_readOpen(input_lz4fRead input_fp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-222)

Источник: [lz4file.h:51](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L51) · [lz4file.h:66](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L66)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_027bf0813a7a4eb3"></a>
## `LZ4F_readOpen_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fRead` | `@@LZ4_readFile_t` | Принимает новый дескриптор входного файла LZ4. † |
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `customMem` | `LZ4F_CustomMem` | Обработчики выделения, необязательного обнулённого выделения и освобождения памяти с их контекстом. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readOpen_advanced ( LZ4_readFile_t * * lz4fRead , FILE * fp , LZ4F_CustomMem customMem )
```

v1.11.0+ То же, что и LZ4F_readOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context распаковки, вплоть до LZ4F_readClose().

**Нативный результат:** `LZ4F_errorCode_t`.

**Форма вызова [`LZ4F_readOpen_advanced`](../archive.lm2#L2604):**

```lm2
archive\lz4\LZ4F_readOpen_advanced(input_lz4fRead input_fp input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-180)

Источник: [lz4file.h:68](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L68) · [lz4file.h:72](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L72)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_832e0ca9a0a112cb"></a>
## `LZ4F_resetDecompressionContext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@LZ4F_dctx` | Контекст распаковки кадров: стадия разбора, метаданные кадра, буферы и история словаря. † |

```c
LZ4FLIB_API void LZ4F_resetDecompressionContext ( LZ4F_dctx * dctx )
```

добавлено в v1.8.0. В случае ошибки context остается в состоянии "undefined". В этом случае необходимо сбросить его перед повторным использованием. Этот method также можно использовать для резкой остановки любой незавершенной распаковки и запуска новой, используя те же ресурсы context.

==--- Операции потоковой декомпрессии ---==

**Нативный результат:** `void`.

**Форма вызова [`LZ4F_resetDecompressionContext`](../archive.lm2#L2831):**

```lm2
archive\lz4\LZ4F_resetDecompressionContext(input_dctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2804)

Источник: [lz4frame.c:2803](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2803) · [lz4frame.h:631](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L631) · [lz4frame.h:636](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L636)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_resetDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L636)


<a id="method-capi_50eaa9b6efe028c6"></a>
## `LZ4F_resumeFrame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dctx` | `@LZ4F_dctx` | Контекст распаковки кадров: стадия разбора, метаданные кадра, буферы и история словаря. † |
| `frameInfo` | `@const_LZ4F_frameInfo_t` | Ранее прочитанные метаданные возобновляемого кадра. † |
| `decodedPos` | `ulonglong` | Число байтов, уже распакованных в возобновляемом кадре до новой границы блока. † |
| `dict` | `const_void_ptr` | Байты истории перед возобновляемым связанным блоком либо словарь кадра для независимых блоков. † |
| `dictSize` | `size_t` | Длина или размер данных, на которые ссылается `dict`. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_STATIC_API size_t LZ4F_resumeFrame ( LZ4F_dctx * dctx , const LZ4F_frameInfo_t * frameInfo , unsigned long long decodedPos , const void * dict , size_t dictSize )
```

v1.11.0+ Подготавливает @dctx к декодированию frame, начиная с одного из его блоков, а не с его начала. Типичным вариантом использования является произвольный доступ с использованием информации, записанной во время предыдущего прохода декодирования. Начало блока можно определить, предоставив LZ4F_decompress() именно указанный объем входных данных: декодирование затем прекращается сразу после заголовка блока (блок начинается в начале этого заголовка). : parameter frame, предоставленные LZ4F_getFrameInfo(). : положение блока в декодированном содержимом frame. , @dictSize: данные, на которые может ссылаться блок, которые должны быть сохранены во время предыдущего прохода декодирования: - связанные блоки: копия (до) 64 KB , декодированная непосредственно перед блоком. Если декодировано меньше 64 KB , им должен предшествовать конец словаря frame, если таковой имеется. Сохранение 64 KB  за точку возобновления — это стоимость произвольного доступа внутри frame с использованием связанных блоков. - независимые блоки: словарь фрейма, если он есть, или NULL. Никакой истории не нужно. должен оставаться доступным до конца frame. Затем предоставьте LZ4F_decompress() сжатые данные, начиная с заголовка блока. Контрольные суммы блоков и размер содержимого остаются проверенными, но контрольная сумма содержимого, охватывающая весь frame, пропускается. Любое декодирование, выполняемое в @dctx, прекращается.

LZ4F_resumeFrame() :
см. lz4frame.h (раздел static)

**Результат:** : 0 или error code (можно проверить с помощью LZ4F_isError())

**Форма вызова [`LZ4F_resumeFrame`](../archive.lm2#L1945):**

```lm2
archive\lz4\LZ4F_resumeFrame(input_dctx input_frameInfo input_decodedPos input_dict input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4frame.c:3600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3600)

Источник: [lz4frame.c:3598](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3598) · [lz4frame.h:850](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L850) · [lz4frame.h:870](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L870)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_resumeFrame](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L870)


<a id="method-capi_66bf90bcd786c72d"></a>
## `LZ4F_seek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fRead` | `@LZ4_readFile_t` | Дескриптор входного файла LZ4 с состоянием распаковки, буферами и позицией в распакованных данных. † |
| `offset` | `longlong` | Смещение в байтах распакованных данных относительно origin. † |
| `origin` | `int` | Основание SEEK_SET или SEEK_CUR в распакованных данных; SEEK_END не поддерживается. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_seek ( LZ4_readFile_t * lz4fRead , long long offset , int origin )
```

v1.11.0+ Перемещает позицию чтения в декодированных данных, например fseek(). : SEEK_SET (с начала) или SEEK_CUR (с текущей позиции). SEEK_END не поддерживается. Поиск вперед декодирует и отбрасывает данные до запрошенной позиции. Для поиска назад требуется, чтобы FILE* был доступным для поиска: декодирование возобновляется с ближайшей предыдущей точки возобновления, записываемой автоматически во время чтения: начинается frame, и блок начинается внутри frame с использованием независимых блоков. Внутри frame, использующих связанные блоки, декодирование возобновляется с начала frame: отдавайте предпочтение независимым блокам для файлов, предназначенных для произвольного доступа.

**Результат:** : 0 в случае успеха или error code (можно проверить с помощью LZ4F_isError()).
Поиск за пределами декодированных данных останавливается в конце и возвращает ошибку.

**Форма вызова [`LZ4F_seek`](../archive.lm2#L1965):**

```lm2
archive\lz4\LZ4F_seek(input_lz4fRead input_offset input_origin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-397)

Источник: [lz4file.h:85](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L85) · [lz4file.h:97](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L97)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_c34335bc4eeab175"></a>
## `LZ4F_tell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fRead` | `@const_LZ4_readFile_t` | Дескриптор входного файла LZ4 с состоянием распаковки, буферами и позицией в распакованных данных. † |

**Тип результата LMX:** `ulonglong`.

```c
LZ4FLIB_STATIC_API unsigned long long LZ4F_tell ( const LZ4_readFile_t * lz4fRead )
```

v1.11.0+

**Результат:** : текущая позиция чтения в декодированных данных.

**Форма вызова [`LZ4F_tell`](../archive.lm2#L2948):**

```lm2
archive\lz4\LZ4F_tell(input_lz4fRead)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-443)

Источник: [lz4file.h:99](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L99) · [lz4file.h:102](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L102)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_cdd2c47964ea3cd7"></a>
## `LZ4F_uncompressedUpdate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cctx` | `@LZ4F_cctx` | Контекст сжатия кадров: параметры кадра, история сжатия, временные буферы и состояние контрольной суммы. † |
| `dstBuffer` | `@` | Буфер для заголовков, блоков или завершения кадра LZ4, выдаваемых этим вызовом. † |
| `dstCapacity` | `size_t` | Доступная вместимость выходного буфера в байтах. † |
| `srcBuffer` | `const_void_ptr` | Несжатые входные байты для кодирования в кадре LZ4. † |
| `srcSize` | `size_t` | Число несжатых входных байтов, также используемое при вычислении верхней границы выхода. † |
| `cOptPtr` | `@const_LZ4F_compressOptions_t` | Параметры текущего вызова сжатия, включая сохранность исходного буфера. † |

```c
LZ4F_DEPRECATED ( "use LZ4F_compressUpdate() with LZ4F_compressOptions_t.uncompressed instead" ) LZ4FLIB_STATIC_API size_t LZ4F_uncompressedUpdate ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_compressOptions_t * cOptPtr )
```

устаревший LZ4F_compressUpdate() с опцией несжатия.

**Нативный результат:** `LZ4F_DEPRECATED ( "use LZ4F_compressUpdate() with LZ4F_compressOptions_t.uncompressed instead" ) size_t`.

**Форма вызова `LZ4F_uncompressedUpdate`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [lz4frame.c:2554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2554)

Источник: [lz4frame.c:2551](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2551) · [lz4frame.h:841](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L841)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_uncompressedUpdate](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L841)


<a id="method-capi_f695ee67bdc6b0ed"></a>
## `LZ4F_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fWrite` | `@LZ4_writeFile_t` | Дескриптор выходного файла LZ4 с состоянием сжатия и выходными буферами. † |
| `buf` | `const_void_ptr` | Несжатые байты файла для кодирования и записи. † |
| `size` | `size_t` | Запрашиваемое число несжатых байтов для чтения или записи. † |

**Тип результата LMX:** `size_t`.

```c
LZ4FLIB_STATIC_API size_t LZ4F_write ( LZ4_writeFile_t * lz4fWrite , const void * buf , size_t size )
```

buffer записи в lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым. `buf` buffer записи данных. `size` Размер buffer данных записи.

**Нативный результат:** `size_t`.

**Форма вызова [`LZ4F_write`](../archive.lm2#L2275):**

```lm2
archive\lz4\LZ4F_write(input_lz4fWrite input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-558)

Источник: [lz4file.h:136](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L136) · [lz4file.h:142](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L142)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_ca77e4e57f45a637"></a>
## `LZ4F_writeClose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fWrite` | `@LZ4_writeFile_t` | Дескриптор выходного файла LZ4 с состоянием сжатия и выходными буферами. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeClose ( LZ4_writeFile_t * lz4fWrite )
```

Закройте handle lz4file. `lz4f` должен использовать LZ4F_writeOpen для установки первым.

**Результат:** LZ4F_OK_NoError в случае успеха или error code в случае сбоя, включая код из предыдущего LZ4F_write() : тогда frame будет неполным.
Ресурсы освобождаются во всех случаях.

**Форма вызова [`LZ4F_writeClose`](../archive.lm2#L2895):**

```lm2
archive\lz4\LZ4F_writeClose(input_lz4fWrite)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-593)

Источник: [lz4file.h:144](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L144) · [lz4file.h:151](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L151)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_9f7c9d1543b4b367"></a>
## `LZ4F_writeOpen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fWrite` | `@@LZ4_writeFile_t` | pointer для получения file handle записи. Это parameter OUT, поэтому его начальное значение игнорируется и будет перезаписано. Его значение при выходе допустимо только в том случае, если function возвращает LZ4F_OK_NoError. В случае сбоя ему присваивается значение NULL. |
| `fp` | `@FILE` | FILE* расположен в начале файла LZ4 (двоичный режим). |
| `prefsPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeOpen ( LZ4_writeFile_t * * lz4fWrite , FILE * fp , const LZ4F_preferences_t * prefsPtr )
```

Открывает файл LZ4 для записи. Обратите внимание, что handle FILE* `fp` должен быть открыт в двоичном режиме записи.

**Результат:** LZ4F_OK_NoError в случае успеха или error code в случае неудачи.
Можно протестировать с помощью LZ4F_isError().

примечание: после завершения необходимо закрыть с помощью LZ4F_writeClose().

**Форма вызова [`LZ4F_writeOpen`](../archive.lm2#L2622):**

```lm2
archive\lz4\LZ4F_writeOpen(input_lz4fWrite input_fp input_prefsPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-553)

Источник: [lz4file.h:112](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L112) · [lz4file.h:127](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L127)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_01133ac1c3853fb0"></a>
## `LZ4F_writeOpen_advanced`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lz4fWrite` | `@@LZ4_writeFile_t` | Принимает новый дескриптор выходного файла LZ4. † |
| `fp` | `@FILE` | Файловый поток C, используемый операцией. † |
| `prefsPtr` | `@const_LZ4F_preferences_t` | Необязательные параметры кадра: размер и режим блоков, контрольные суммы, размер данных и уровень сжатия. † |
| `customMem` | `LZ4F_CustomMem` | Обработчики выделения, необязательного обнулённого выделения и освобождения памяти с их контекстом. † |

**Тип результата LMX:** `LZ4F_errorCode_t`.

```c
LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeOpen_advanced ( LZ4_writeFile_t * * lz4fWrite , FILE * fp , const LZ4F_preferences_t * prefsPtr , LZ4F_CustomMem customMem )
```

v1.11.0+ То же, что и LZ4F_writeOpen(), со всеми выделениями, выполняемыми @customMem : handle, его buffer и context сжатия, вплоть до LZ4F_writeClose().

**Нативный результат:** `LZ4F_errorCode_t`.

**Форма вызова [`LZ4F_writeOpen_advanced`](../archive.lm2#L2640):**

```lm2
archive\lz4\LZ4F_writeOpen_advanced(input_lz4fWrite input_fp input_prefsPtr input_customMem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4file.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4file.c&lang=ru#line-497)

Источник: [lz4file.h:129](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L129) · [lz4file.h:133](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4file.h#L133)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_827d28a166c98c79"></a>
## `LZ4_attach_HC_dictionary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `working_stream` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `dictionary_stream` | `@const_LZ4_streamHC_t` | Подготовленный поток словаря, история сжатия которого подключается к рабочему потоку. † |

```c
LZ4LIB_API void LZ4_attach_HC_dictionary ( LZ4_streamHC_t * working_stream , const LZ4_streamHC_t * dictionary_stream )
```

стабилен с версии 1.10.0. Этот API позволяет эффективно повторно использовать статический словарь много раз.

Вместо повторной загрузки buffer словаря в рабочий context перед каждым сжатием или копирования LZ4_streamHC_t предварительно загруженного словаря в рабочий LZ4_streamHC_t, эта function вводит механизм настройки без копирования, в котором рабочий stream ссылается на stream словаря на месте.

Сделано несколько предположений о состоянии словарного stream.
В настоящее время ожидается, что будут работать только stream, подготовленные с помощью LZ4_loadDictHC().

Альтернативно, предоставленный pointer stream словаря может быть NULL, и в этом случае любой существующий stream словаря не устанавливается.

Словарь следует присоединять только к stream без какой-либо истории (т. е. к stream, который только что был сброшен).

Словарь останется прикрепленным к рабочему stream только для текущего сеанса stream. Вызовы LZ4_resetStreamHC_fast() или LZ4_initStreamHC() удалят ассоциацию context словаря из рабочего stream. stream словаря (и исходный buffer) должен оставаться на месте/доступным/неизменным в течение всего времени существования сеанса stream.

**Нативный результат:** `void`.

**Форма вызова [`LZ4_attach_HC_dictionary`](../archive.lm2#L2166):**

```lm2
archive\lz4\attach_HC_dictionary(input_working_stream input_dictionary_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1763)

Источник: [lz4hc.h:191](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L191) · [lz4hc.h:216](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L216)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_dffbd32229c9d603"></a>
## `LZ4_attach_dictionary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `workingStream` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |
| `dictionaryStream` | `@const_LZ4_stream_t` | Подготовленный поток словаря, история сжатия которого подключается к рабочему потоку. † |

```c
LZ4LIB_API void LZ4_attach_dictionary ( LZ4_stream_t * workingStream , const LZ4_stream_t * dictionaryStream )
```

стабильно начиная с версии 1.10.0

Это позволяет эффективно повторно использовать статический словарь несколько раз.

Вместо повторной загрузки buffer словаря в рабочий context перед каждым сжатием или копирования LZ4_stream_t предварительно загруженного словаря в рабочий LZ4_stream_t, эта function вводит механизм настройки без копирования, в котором рабочий stream ссылается на @dictionaryStream на месте.

Сделано несколько предположений о состоянии @dictionaryStream.
В настоящее время следует ожидать, что будут работать только состояния, подготовленные с помощью LZ4_loadDict() или LZ4_loadDictSlow().

Альтернативно, предоставленный @dictionaryStream может быть NULL, и в этом случае любой существующий stream словаря не установлен.

Если предоставляется словарь, он заменяет любую ранее существовавшую историю stream.
Содержимое словаря — единственная история, на которую можно ссылаться, и которая логически непосредственно предшествует данным, сжатым при первом последующем вызове сжатия.

Словарь останется подключенным к рабочему stream только при первом вызове сжатия, в конце которого он очищается.
stream (и исходный buffer) должен оставаться на месте/доступным/неизменным до завершения сеанса сжатия.

Примечание. На стороне декомпрессии не существует эквивалентного method LZ4_attach_*(), поскольку нет затрат на инициализацию, а значит, нет необходимости распределять затраты между несколькими сеансами.
Чтобы распаковать блоки LZ4 с использованием словаря, прикрепленного или нет, просто используйте обычный LZ4_setStreamDecode() для потоковой передачи или LZ4_decompress_safe_usingDict() без сохранения состояния для однократной декомпрессии.

**Нативный результат:** `void`.

**Форма вызова [`LZ4_attach_dictionary`](../archive.lm2#L2259):**

```lm2
archive\lz4\attach_dictionary(input_workingStream input_dictionaryStream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1790)

Источник: [lz4.h:391](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L391) · [lz4.h:424](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_attach_dictionary](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)


<a id="method-capi_0ee85d15bc2c0093"></a>
## `LZ4_compressBound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inputSize` | `int` | максимальное поддерживаемое значение — LZ4_MAX_INPUT_SIZE. |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compressBound ( int inputSize )
```

Обеспечивает максимальный размер, который может вывести сжатие LZ4 в сценарии "worst case" (входные данные не сжимаются). Эта function в первую очередь полезна для целей распределения memory (размера целевого buffer). Макрос LZ4_COMPRESSBOUND() также предусмотрен для оценки во время компиляции (например, memory allocation stack). Обратите внимание, что LZ4_compress_default() сжимается быстрее, если dstCapacity >= LZ4_compressBound(srcSize).

**Результат:** максимальный выходной размер в сценарии "worst case" или 0, если входной размер неверен (слишком большой или отрицательный)

**Пример LMX:**

```lm2
archive\lz4\compressBound(0)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 16. Пример не запускался (NOT_RUN).

**Форма вызова [`LZ4_compressBound`](../archive.lm2#L1344):**

```lm2
archive\lz4\compressBound(input_inputSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-779)

Источник: [lz4.h:224](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L224) · [lz4.h:233](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L233)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compressBound](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L233)


<a id="method-capi_5cf766a8517df0ea"></a>
## `LZ4_compress_HC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_HC ( const char * src , char * dst , int srcSize , int dstCapacity , int compressionLevel )
```

Сжимает данные из `src` в `dst` более мощным, но медленным алгоритмом "HC". Для `dst` уже должна быть выделена memory. Compression гарантированно завершится успешно, если `dstCapacity >= LZ4_compressBound(srcSize)` (см. "lz4.h"). Максимальное поддерживаемое значение `srcSize` — LZ4_MAX_INPUT_SIZE (см. "lz4.h"). `compressionLevel`: допустимо любое значение от 1 до LZ4HC_CLEVEL_MAX. Уровни 1 и 2 идентичны: самый быстрый режим HC (начиная с v1.10.0). Уровни от 3 до 9, скорость торговли по соотношению (LZ4HC_CLEVEL_DEFAULT — 9). Уровни от LZ4HC_CLEVEL_OPT_MIN (10)  Используйте оптимальный parser, самый медленный. Значения < 1 выберите LZ4HC_CLEVEL_DEFAULT. Значения > LZ4HC_CLEVEL_MAX ведут себя так же, как LZ4HC_CLEVEL_MAX.

**Результат:** : количество byte, записанных в 'dst' или 0 в случае сбоя сжатия.

**Форма вызова [`LZ4_compress_HC`](../archive.lm2#L1516):**

```lm2
archive\lz4\compress_HC(input_src input_dst input_srcSize input_dstCapacity input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1619)

Источник: [lz4hc.h:55](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L55) · [lz4hc.h:69](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L69)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_a4504e2aa87b25fe"></a>
## `LZ4_compress_HC_continue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `maxDstSize` | `int` | Вместимость выходного буфера в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_HC_continue ( LZ4_streamHC_t * streamHCPtr , const char * src , char * dst , int srcSize , int maxDstSize )
```

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_HC_continue`](../archive.lm2#L2073):**

```lm2
archive\lz4\compress_HC_continue(input_streamHCPtr input_src input_dst input_srcSize input_maxDstSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1836)

Источник: [lz4hc.h:163](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L163)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_2ecfc1ead01a8e0b"></a>
## `LZ4_compress_HC_continue_destSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSizePtr` | `@int` | Число входных байтов на входе; принимает число байтов, сжатых в доступный выходной объём. † |
| `targetDstSize` | `int` | Предельный размер сжатого выхода в байтах; используется только помещающаяся часть входа. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_HC_continue_destSize ( LZ4_streamHC_t * LZ4_streamHCPtr , const char * src , char * dst , int * srcSizePtr , int targetDstSize )
```

v1.9.0+ Аналогичен LZ4_compress_HC_continue(), но будет считывать как можно больше данных из `src`, чтобы уложиться в бюджет `targetDstSize`. Результат представлен в частях 2:

**Результат:** : количество byte, записанных в 'dst' (обязательно <= targetDstSize) или 0, если сжатие не удалось.
`srcSizePtr` : в случае успеха *srcSizePtr будет обновлено, чтобы указать, сколько byte было прочитано из `src`.
Обратите внимание, что эта function может не использовать весь ввод.

**Форма вызова [`LZ4_compress_HC_continue_destSize`](../archive.lm2#L2096):**

```lm2
archive\lz4\compress_HC_continue_destSize(input_LZ4_streamHCPtr input_src input_dst input_srcSizePtr input_targetDstSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1845)

Источник: [lz4hc.h:167](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L167) · [lz4hc.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L177)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_1da1619925921289"></a>
## `LZ4_compress_HC_destSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stateHC` | `@` | Предоставленная рабочая память состояния поиска LZ4; требуемый размер задаёт соответствующая функция sizeofState. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSizePtr` | `@int` | Число входных байтов на входе; принимает число байтов, сжатых в доступный выходной объём. † |
| `targetDstSize` | `int` | Предельный размер сжатого выхода в байтах; используется только помещающаяся часть входа. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_HC_destSize ( void * stateHC , const char * src , char * dst , int * srcSizePtr , int targetDstSize , int compressionLevel )
```

v1.9.0+ Будет сжимать как можно больше данных из `src`, чтобы уложиться в бюджет `targetDstSize`. Результат представлен в частях 2:

Предполагается, что состояние имеет правильный размер (>= sizeof(LZ4_streamHC_t))

**Результат:** : количество byte, записанных в 'dst' (обязательно <= targetDstSize) или 0, если сжатие не удалось.
`srcSizePtr` : в случае успеха *srcSizePtr обновляется, чтобы указать, сколько byte было прочитано из `src`.

**Форма вызова [`LZ4_compress_HC_destSize`](../archive.lm2#L2470):**

```lm2
archive\lz4\compress_HC_destSize(input_stateHC input_src input_dst input_srcSizePtr input_targetDstSize input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1639)

Источник: [lz4hc.c:1638](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1638) · [lz4hc.h:86](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L86) · [lz4hc.h:94](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L94)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_c15dbbceb7724a9e"></a>
## `LZ4_compress_HC_extStateHC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stateHC` | `@` | Предоставленная рабочая память состояния поиска LZ4; требуемый размер задаёт соответствующая функция sizeofState. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `maxDstSize` | `int` | Вместимость выходного буфера в байтах. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_HC_extStateHC ( void * stateHC , const char * src , char * dst , int srcSize , int maxDstSize , int compressionLevel )
```

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_HC_extStateHC`](../archive.lm2#L2396):**

```lm2
archive\lz4\compress_HC_extStateHC(input_stateHC input_src input_dst input_srcSize input_maxDstSize input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1612)

Источник: [lz4hc.h:83](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L83)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_45470915828328f6"></a>
## `LZ4_compress_HC_extStateHC_fastReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@` | Предоставленная рабочая память состояния поиска LZ4; требуемый размер задаёт соответствующая функция sizeofState. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_STATIC_API int LZ4_compress_HC_extStateHC_fastReset ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int compressionLevel )
```

Вариант LZ4_compress_HC_extStateHC().

Использование этого варианта позволяет избежать дорогостоящего этапа инициализации. Вызов безопасен только в том случае, если известно, что buffer состояния уже правильно инициализирован (см. комментарий выше к LZ4_resetStreamHC_fast() для определения "correctly initialized"). На высоком уровне разница заключается в том, что эта function инициализирует предоставленное состояние вызовом LZ4_resetStreamHC_fast(), тогда как LZ4_compress_HC_extStateHC() начинается с вызова LZ4_initStreamHC().

предполагается, что состояние правильно инициализировано, и в этом случае его размер и alignment уже проверены.

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_HC_extStateHC_fastReset`](../archive.lm2#L2446):**

```lm2
archive\lz4\compress_HC_extStateHC_fastReset(input_state input_src input_dst input_srcSize input_dstCapacity input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1600)

Источник: [lz4hc.c:1598](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1598) · [lz4hc.h:380](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L380) · [lz4hc.h:391](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L391)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_0ca034a42c30754a"></a>
## `LZ4_compress_default`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | максимальное поддерживаемое значение — LZ4_MAX_INPUT_SIZE. |
| `dstCapacity` | `int` | размер buffer 'dst' (который должен быть уже выделен) |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_default ( const char * src , char * dst , int srcSize , int dstCapacity )
```

Сжимает byte 'srcSize' из buffer 'src' в уже выделенный buffer 'dst' размером 'dstCapacity'. Сжатие гарантированно будет успешным, если 'dstCapacity' >= LZ4_compressBound(srcSize). Он также работает быстрее, поэтому это рекомендуемая настройка. Если function не может сжать 'src' в более ограниченный бюджет 'dst', сжатие прекращается *немедленно*, и результат function равен нулю. В этом случае содержимое 'dst' не определено (недействительно).

**Результат:** : количество byte, записанных в buffer 'dst' (обязательно <= dstCapacity) или 0 в случае сбоя сжатия. Примечание. Эта function защищена от сценариев переполнения buffer (никогда не записывает за пределы buffer 'dst' и не читает вне buffer 'source').

**Форма вызова [`LZ4_compress_default`](../archive.lm2#L1449):**

```lm2
archive\lz4\compress_default(input_src input_dst input_srcSize input_dstCapacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1602)

Источник: [lz4.h:181](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L181) · [lz4.h:195](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L195)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_default](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L195)


<a id="method-capi_d81facf8a6b1433c"></a>
## `LZ4_compress_destSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSizePtr` | `@int` | Число входных байтов на входе; принимает число байтов, сжатых в доступный выходной объём. † |
| `targetDstSize` | `int` | Предельный размер сжатого выхода в байтах; используется только помещающаяся часть входа. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_destSize ( const char * src , char * dst , int * srcSizePtr , int targetDstSize )
```

Обратная логика: сжимает как можно больше данных из buffer 'src' в уже выделенный buffer 'dst' размером >= 'dstCapacity'. Эта function либо сжимает все содержимое 'src' в 'dst', если оно достаточно велико, либо полностью заполняет buffer 'dst' как можно большим количеством данных из 'src'. примечание: parameter ускорения имеет фиксированное значение "default".

*srcSizePtr : parameter входа+выхода. Изначально содержит размер ввода.
Будет изменено, чтобы указать, сколько byte было прочитано из 'src' для заполнения 'dst'.
Новое значение обязательно <= входное значение.

**Результат:** : Nb byte, записанных в 'dst' (обязательно <= dstCapacity) или 0, если сжатие не удалось.

Примечание. 'targetDstSize' должен быть >= 1, поскольку это наименьшая допустимая payload lz4.

Примечание 2: начиная с версии 1.8.2 до версии 1.9.1, в этой function была ошибка (исправлена в версии 1.9.2+):
созданный сжатый контент в редких случаях может потребоваться распаковать в buffer назначения, размер которого как минимум на 1 byte больше, чем decompressesSize.
Если приложение использует `LZ4_compress_destSize()`, настоятельно рекомендуется обновить liblz4 до версии 1.9.2 или выше.
Если это невозможно сделать или гарантировать, принимающая function декомпрессии должна предоставить dstCapacity, который > decompressedSize, по крайней мере, на 1 byte.
Подробности см. в https://github.com/lz4/lz4/issues/859.

**Форма вызова [`LZ4_compress_destSize`](../archive.lm2#L1599):**

```lm2
archive\lz4\compress_destSize(input_src input_dst input_srcSizePtr input_targetDstSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1636)

Источник: [lz4.h:255](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L255) · [lz4.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L281)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_destSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L281)


<a id="method-capi_8515a2519fe9eb72"></a>
## `LZ4_compress_destSize_extState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@` | Предоставленная рабочая память состояния поиска LZ4; требуемый размер задаёт соответствующая функция sizeofState. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSizePtr` | `@int` | Число входных байтов на входе; принимает число байтов, сжатых в доступный выходной объём. † |
| `targetDstSize` | `int` | Предельный размер сжатого выхода в байтах; используется только помещающаяся часть входа. † |
| `acceleration` | `int` | Ускорение поиска совпадений: большие значения повышают скорость за счёт степени сжатия. † |

**Тип результата LMX:** `int`.

```c
int LZ4_compress_destSize_extState ( void * state , const char * src , char * dst , int * srcSizePtr , int targetDstSize , int acceleration )
```

представлено в версии 1.10.0 То же, что и LZ4_compress_destSize(), но с использованием внешнего выделенного состояния. Также: раскрывает @acceleration

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_destSize_extState`](../archive.lm2#L2491):**

```lm2
archive\lz4\compress_destSize_extState(input_state input_src input_dst input_srcSizePtr input_targetDstSize input_acceleration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1627)

Источник: [lz4.h:630](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L630) · [lz4.h:634](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L634)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_destSize_extState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L634)


<a id="method-capi_b1e0a8d65957c079"></a>
## `LZ4_compress_fast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `acceleration` | `int` | Ускорение поиска совпадений: большие значения повышают скорость за счёт степени сжатия. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_fast ( const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

То же, что LZ4_compress_default(), но позволяет выбрать коэффициент "acceleration". Чем больше значение ускорения, тем быстрее алгоритм, но и меньше сжатие. Это компромисс. Его можно точно настроить, при этом каждое последующее значение обеспечивает примерно +~3% к скорости. Значение ускорения "1" такое же, как и у обычного LZ4_compress_default(). Значения <= 0 будут заменены на LZ4_ACCELERATION_DEFAULT (в настоящее время == 1, см. раздел LZ4_STATIC_LINKING_ONLY). Значения > LZ4_ACCELERATION_MAX будут заменены на LZ4_ACCELERATION_MAX (в настоящее время == 65537, см. раздел LZ4_STATIC_LINKING_ONLY).

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_fast`](../archive.lm2#L1495):**

```lm2
archive\lz4\compress_fast(input_src input_dst input_srcSize input_dstCapacity input_acceleration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1583)

Источник: [lz4.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L235) · [lz4.h:243](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L243)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L243)


<a id="method-capi_cc10d850e9ac99a4"></a>
## `LZ4_compress_fast_continue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `acceleration` | `int` | Ускорение поиска совпадений: большие значения повышают скорость за счёт степени сжатия. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_fast_continue ( LZ4_stream_t * streamPtr , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

Сжимайте контент 'src', используя данные из ранее сжатых блоков, для лучшей степени сжатия. buffer 'dst' должен быть уже выделен. Если dstCapacity >= LZ4_compressBound(srcSize), сжатие гарантированно пройдет успешно и будет работать быстрее.

от этого входного размера (2 KB по умолчанию, не более 4 KB),
). Копирование таблиц прикрепленного словаря выполняется быстрее, чем просмотр обеих таблиц.
Стоимость копирования соответствует размеру таблицы.

**Результат:** : размер сжатого блока или 0, если есть ошибка (обычно не помещается в 'dst').

Примечание 1: каждый вызов LZ4_compress_fast_continue() генерирует новый блок.
Каждый блок имеет четкие границы.
Каждый блок необходимо распаковать отдельно, вызвав LZ4_decompress_*() с соответствующими метаданными.
Невозможно соединить блоки вместе и ожидать, что один вызов LZ4_decompress_*() распакует их вместе.

Примечание 2: предыдущие 64 КБ исходных данных — __assumed__, чтобы оставаться в неизмененном виде по тому же адресу в memory!

Примечание 3: Когда ввод структурирован как buffer double, каждый buffer может иметь любой размер, включая < 64 KB.
. Убедитесь, что buffer разделены хотя бы одним byte.
Эта конструкция гарантирует, что каждый блок зависит только от предыдущего блока.

Примечание 4: Если input buffer является кольцевым, он может иметь любой размер, включая < 64 KB.

. Примечание 5: После ошибки статус stream не определен (недействителен), его можно только сбросить или освободить.

**Форма вызова [`LZ4_compress_fast_continue`](../archive.lm2#L2228):**

```lm2
archive\lz4\compress_fast_continue(input_streamPtr input_src input_dst input_srcSize input_dstCapacity input_acceleration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1854)

Источник: [lz4.c:1848](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1848) · [lz4.h:427](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L427) · [lz4.h:450](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L450)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_fast_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L450)


<a id="method-capi_88d9eb840c3b84e6"></a>
## `LZ4_compress_fast_extState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@` | Предоставленная рабочая память состояния поиска LZ4; требуемый размер задаёт соответствующая функция sizeofState. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `acceleration` | `int` | Ускорение поиска совпадений: большие значения повышают скорость за счёт степени сжатия. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_compress_fast_extState ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_fast_extState`](../archive.lm2#L2415):**

```lm2
archive\lz4\compress_fast_extState(input_state input_src input_dst input_srcSize input_dstCapacity input_acceleration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1552)

Источник: [lz4.h:253](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L253)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_fast_extState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L253)


<a id="method-capi_96bf5921acdc9697"></a>
## `LZ4_compress_fast_extState_fastReset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@` | Предоставленная рабочая память состояния поиска LZ4; требуемый размер задаёт соответствующая функция sizeofState. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `acceleration` | `int` | Ускорение поиска совпадений: большие значения повышают скорость за счёт степени сжатия. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_STATIC_API int LZ4_compress_fast_extState_fastReset ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )
```

Вариант LZ4_compress_fast_extState().

Использование этого варианта позволяет избежать дорогостоящего этапа инициализации.
Вызов безопасен только в том случае, если известно, что buffer состояния уже правильно инициализирован (см. комментарий выше к LZ4_resetStream_fast() для определения "correctly initialized").
На высоком уровне разница заключается в том, что эта function инициализирует предоставленное состояние вызовом чего-то вроде LZ4_resetStream_fast(), тогда как LZ4_compress_fast_extState() начинается с вызова LZ4_initStream().

LZ4_compress_fast_extState_fastReset() :
A варианта LZ4_compress_fast_extState().

Использование этого варианта позволяет избежать дорогостоящего этапа инициализации. Вызов безопасен только в том случае, если известно, что buffer состояния уже правильно инициализирован (см. комментарий в lz4.h к LZ4_resetStream_fast() для определения "correctly initialized").

**Нативный результат:** `int`.

**Форма вызова [`LZ4_compress_fast_extState_fastReset`](../archive.lm2#L2426):**

```lm2
archive\lz4\compress_fast_extState_fastReset(input_state input_src input_dst input_srcSize input_dstCapacity input_acceleration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1569)

Источник: [lz4.c:1560](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1560) · [lz4.h:618](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L618) · [lz4.h:628](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L628)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_compress_fast_extState_fastReset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L628)


<a id="method-capi_3ba7b90f4e0e1228"></a>
## `LZ4_createStream`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@LZ4_stream_t`.

```c
LZ4LIB_API LZ4_stream_t * LZ4_createStream ( void )
```

-****************************** function потоковой передачи ******************************

**Нативный результат:** `LZ4_stream_t *`.

**Форма вызова [`LZ4_createStream`](../archive.lm2#L2750):**

```lm2
archive\lz4\createStream()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4.c:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1661)

Источник: [lz4.c:1656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1656) · [lz4.h:340](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_createStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)


<a id="method-capi_439c57dd8c21b6ec"></a>
## `LZ4_createStreamDecode`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@LZ4_streamDecode_t`.

```c
LZ4LIB_API LZ4_streamDecode_t * LZ4_createStreamDecode ( void )
```

===== function потоковой декомпрессии =====

**Нативный результат:** `LZ4_streamDecode_t *`.

**Форма вызова [`LZ4_createStreamDecode`](../archive.lm2#L2730):**

```lm2
archive\lz4\createStreamDecode()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4.c:2687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2687)

Источник: [lz4.c:2684](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2684) · [lz4.h:474](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_createStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)


<a id="method-capi_67b9f928e1b7b43e"></a>
## `LZ4_createStreamHC`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@LZ4_streamHC_t`.

```c
LZ4LIB_API LZ4_streamHC_t * LZ4_createStreamHC ( void )
```

Эти function создают и освобождают memory для состояния потоковой передачи LZ4 HC . Вновь созданные состояния автоматически инициализируются. Одно и то же состояние можно использовать несколько раз подряд, начиная с LZ4_resetStreamHC_fast() для запуска нового stream блоков.

распределение

**Нативный результат:** `LZ4_streamHC_t *`.

**Форма вызова [`LZ4_createStreamHC`](../archive.lm2#L2741):**

```lm2
archive\lz4\createStreamHC()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4hc.c:1655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1655)

Источник: [lz4hc.c:1653](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1653) · [lz4hc.h:106](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L106) · [lz4hc.h:112](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L112)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_f34b805dd3ae6eeb"></a>
## `LZ4_decoderRingBufferSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `maxBlockSize` | `int` | Наибольший размер несжатого блока в байтах для кольцевого буфера распаковки. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_decoderRingBufferSize ( int maxBlockSize )
```

v1.8.2+ Примечание: в сценарии ring buffer (optional) предполагается, что блоки распаковываются рядом друг с другом до того момента, пока не станет недостаточно свободного места для следующего блока (remainingSize < maxBlockSize), , на каком этапе он возобновляется с начала ring buffer. При установке такого ring buffer для потоковой декомпрессии обеспечивается минимальный размер этого ring buffer, чтобы он был совместим с любым источником с учетом Состояние maxBlockSize.

LZ4_decoderRingBufferSize() :
при настройке ring buffer для streaming decompression (необязательный сценарий)
предоставляет минимальный размер этого ring buffer,
совместимый с любым источником, соблюдающим условие maxBlockSize.
Примечание: при использовании ring buffer
предполагается, что распакованные blocks располагаются друг за другом.
Когда для следующего block не хватает места (remainingSize < maxBlockSize),
decoding продолжается с начала ring buffer.

**Результат:** : минимальный размер ring buffer или 0 в случае ошибки (недопустимый maxBlockSize).

**Форма вызова [`LZ4_decoderRingBufferSize`](../archive.lm2#L1358):**

```lm2
archive\lz4\decoderRingBufferSize(input_maxBlockSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2734)

Источник: [lz4.c:2723](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2723) · [lz4.h:488](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L488) · [lz4.h:499](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L499)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decoderRingBufferSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L499)


<a id="method-capi_20884cc781464c6c"></a>
## `LZ4_decompress_fast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `originalSize` | `int` | Размер восстанавливаемых несжатых данных. `dst` должен быть заранее выделен и иметь размер >= 'originalSize' bytes. |

```c
LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial() instead" ) LZ4LIB_API int LZ4_decompress_fast ( const char * src , char * dst , int originalSize )
```

**Нативный результат:** `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial() instead" ) int`.

**Форма вызова `LZ4_decompress_fast`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [lz4.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2586)

Источник: [lz4.h:852](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852) · [lz4.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L839)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852)


<a id="method-capi_03c649b8bd70e8f7"></a>
## `LZ4_decompress_fast_continue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_streamDecode` | `@LZ4_streamDecode_t` | История распаковки блоков со ссылками на префикс и внешний словарь. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `originalSize` | `int` | Точная длина несжатого блока в байтах, необходимая быстрому декодеру. † |

```c
LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider migrating towards LZ4_decompress_safe_continue() instead. " "Note that the contract will change (requires block's compressed size, instead of decompressed size)" ) LZ4LIB_API int LZ4_decompress_fast_continue ( LZ4_streamDecode_t * LZ4_streamDecode , const char * src , char * dst , int originalSize )
```

**Нативный результат:** `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider migrating towards LZ4_decompress_safe_continue() instead. " "Note that the contract will change (requires block's compressed size, instead of decompressed size)" ) int`.

**Форма вызова `LZ4_decompress_fast_continue`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [lz4.c:2794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2794)

Источник: [lz4.h:855](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_fast_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)


<a id="method-capi_413c69d70ce27de1"></a>
## `LZ4_decompress_fast_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `originalSize` | `int` | Точная длина несжатого блока в байтах, необходимая быстрому декодеру. † |
| `dictStart` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

```c
LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial_usingDict() instead" ) LZ4LIB_API int LZ4_decompress_fast_usingDict ( const char * src , char * dst , int originalSize , const char * dictStart , int dictSize )
```

**Нативный результат:** `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial_usingDict() instead" ) int`.

**Форма вызова `LZ4_decompress_fast_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [lz4.c:2874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2874)

Источник: [lz4.h:857](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_fast_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)


<a id="method-capi_2624c67b655554ba"></a>
## `LZ4_decompress_safe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `compressedSize` | `int` | Доступная длина сжатого блока в байтах. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_decompress_safe ( const char * src , char * dst , int compressedSize , int dstCapacity )
```

: точный полный размер сжатого блока. : размер buffer назначения (который должен быть уже выделен), предполагается верхняя граница распакованного размера.

===== Создайте экземпляр function декодирования API. =====

**Результат:** : количество byte, распакованных в buffer назначения (обязательно <= dstCapacity), или отрицательный error code (v1.11.0+) :
-1 : общая ошибка: неверный или усеченный ввод или неверные parameter -2: декодированные данные не помещаются в dstCapacity: buffer слишком мал или поврежден ввод -3: byte ссылок на данные перед началом вывода: отсутствующий или неправильный словарь или поврежденные входные данные. Любое отрицательное значение является ошибкой: в будущих версиях могут быть добавлены более конкретные коды.
Примечание 1: Эта function защищена от вредоносных packet данных:
он никогда не будет записывать за пределы buffer 'dst' и не читать за пределами buffer 'source', даже если сжатый блок был злонамеренно изменен, чтобы приказать декодеру выполнить эти действия.
В таком случае декодер немедленно останавливается и считает сжатый блок искаженным.
Примечание. В function должны быть указаны 2 : compressedSize  и dstCapacity, сжатый блок их не содержит.
Реализация может свободно отправлять/хранить/извлекать эту информацию любым наиболее выгодным способом.
Если вам нужен другой format, объединяющий как сжатые данные, так и их метаданные, рассмотрите возможность использования lz4frame.h.

**Форма вызова [`LZ4_decompress_safe`](../archive.lm2#L1427):**

```lm2
archive\lz4\decompress_safe(input_src input_dst input_compressedSize input_dstCapacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2569)

Источник: [lz4.c:2566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2566) · [lz4.h:197](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L197) · [lz4.h:215](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L215)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L215)


<a id="method-capi_b7771acf889e315b"></a>
## `LZ4_decompress_safe_continue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_streamDecode` | `@LZ4_streamDecode_t` | История распаковки блоков со ссылками на префикс и внешний словарь. † |
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_decompress_safe_continue ( LZ4_streamDecode_t * LZ4_streamDecode , const char * src , char * dst , int srcSize , int dstCapacity )
```

Эта function декодирования позволяет распаковывать последовательные блоки в режиме "streaming". Отличие от обычных независимых блоков состоит в том, что новым блокам разрешено находить ссылки на предыдущие блоки. Блок представляет собой неделимый объект и должен быть полностью представлен function декомпрессии. LZ4_decompress_safe_continue() принимает только один блок за раз. Он создан по образцу `LZ4_decompress_safe()` и ведет себя аналогично.

@ LZ4_streamDecode: состояние распаковки, отслеживание положения в memory прошлых данных: точный полный размер одного сжатого блока.
: размер целевого buffer (который должен быть уже выделен) должен быть верхней границей распакованного размера.

_продолжить():
Эти function декодирования позволяют распаковывать несколько блоков в режиме "streaming".
Ранее декодированные блоки должны оставаться доступными в той позиции memory, где они были декодированы.
Если это невозможно, сохраните соответствующую часть декодированных данных в безопасный buffer и укажите, где она находится, с помощью LZ4_setStreamDecode().

**Результат:** : количество byte, распакованных в buffer назначения (обязательно <= dstCapacity) или отрицательный error code (см. LZ4_decompress_safe()).

Последние 64 КБ ранее декодированных данных *должны* оставаться доступными и неизмененными в той позиции memory, где они были ранее декодированы.
Если было декодировано менее 64 КБ данных, все данные должны присутствовать.

Специальное: если сторона декомпрессии устанавливает ring buffer, она должна соблюдать одно из следующих условий:
- Размер buffer декомпрессии равен _at least_ LZ4_decoderRingBufferSize(maxBlockSize).
maxBlockSize  — это максимальный размер любого отдельного блока. Оно может иметь любое значение > 16 byte.
В этом случае buffer кодирования и декодирования не нуждаются в синхронизации.
Фактически данные могут быть получены из любого источника, соответствующего спецификации format LZ4 и соблюдающего maxBlockSize.
- Синхронный режим:
Размер buffer декомпрессии _exactly_ такой же, как размер buffer сжатия, и соответствует точно такому же правилу обновления (границы блоков в тех же позициях), а function декодирования обеспечивает точный размер декомпрессии каждого блока, включая последний (декодирование может записывать до dst + dstCapacity, поверх данных все еще ссылаются), _then_ ring buffer декодирования и кодирования может иметь любой размер, включая маленькие ( < 64 KB).
- buffer декомпрессии больше, чем buffer кодирования, минимум на maxBlockSize + 64 byte.
В этом случае buffer кодирования и декодирования не нуждаются в синхронизации, а ring buffer кодирования может иметь любой размер, в том числе небольшой ( < 64 KB).

). Если эти условия невозможны, сохраните последние 64 КБ декодированных данных в безопасный buffer, где они не могут быть изменены во время распаковки, а затем укажите, где эти данные сохраняются с помощью LZ4_setStreamDecode(), перед распаковкой следующего блока.

**Форма вызова [`LZ4_decompress_safe_continue`](../archive.lm2#L2040):**

```lm2
archive\lz4\decompress_safe_continue(input_LZ4_streamDecode input_src input_dst input_srcSize input_dstCapacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2754)

Источник: [lz4.c:2746](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2746) · [lz4.h:502](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L502) · [lz4.h:541](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L541)


<a id="method-capi_7805f144f9e885f8"></a>
## `LZ4_decompress_safe_partial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `targetOutputSize` | `int` | Запрашиваемое число распакованных байтов до остановки частичного декодера. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_decompress_safe_partial ( const char * src , char * dst , int srcSize , int targetOutputSize , int dstCapacity )
```

Распакуйте сжатый блок LZ4 размером 'srcSize' в позиции 'src' в целевой buffer 'dst' размера 'dstCapacity'. Будет декодировано до 'targetOutputSize' byte. function прекращает декодирование при достижении этой цели. Это может быть полезно для повышения производительности, когда требуется только начало блока.

**Результат:** : количество декодированных byte в `dst` (обязательно <= targetOutputSize) или отрицательный error code (см. LZ4_decompress_safe()), никогда не -2.

Примечание 1: @return может быть < targetOutputSize, если сжатый блок содержит меньше данных.

Примечание. 2 : targetOutputSize  должен быть <= dstCapacity.

Примечание 3: эта function фактически прекращает декодирование при достижении targetOutputSize, поэтому dstCapacity является своего рода избыточным.
Это связано с тем, что в более старых версиях этой function
операция декодирования по-прежнему будет записывать полные последовательности.
Поэтому не было никакой гарантии, что он перестанет писать ровно на targetOutputSize, он мог записать и больше byte, правда, только до dstCapacity.
Раньше для правильной работы этой операции требовался некоторый "margin".
К счастью, в этом больше нет необходимости.
Тем не менее, function сохраняет ту же signature, чтобы сохранить совместимость с API.

Примечание 4: Если srcSize — точный размер блока,
тогда targetOutputSize может быть любым значением, в том числе большим, чем размер распакованного блока.
function в лучшем случае сгенерирует распакованный размер блока.

Примечание 5: если srcSize равен _larger_, чем сжатый размер блока, то targetOutputSize **должен** быть <= распакованный размер блока.
В противном случае *произойдет тихое повреждение*.

**Форма вызова [`LZ4_decompress_safe_partial`](../archive.lm2#L1548):**

```lm2
archive\lz4\decompress_safe_partial(input_src input_dst input_srcSize input_targetOutputSize input_dstCapacity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2577)

Источник: [lz4.h:283](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L283) · [lz4.h:317](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_partial](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)


<a id="method-capi_fdb66a6865f2b666"></a>
## `LZ4_decompress_safe_partial_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `compressedSize` | `int` | Доступная длина сжатого блока в байтах. † |
| `targetOutputSize` | `int` | Запрашиваемое число распакованных байтов до остановки частичного декодера. † |
| `maxOutputSize` | `int` | Вместимость выходного буфера в байтах. † |
| `dictStart` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_decompress_safe_partial_usingDict ( const char * src , char * dst , int compressedSize , int targetOutputSize , int maxOutputSize , const char * dictStart , int dictSize )
```

Ведет себя так же, как LZ4_decompress_safe_partial(), с добавленной возможностью указать сегмент memory для прошлых данных. Совет по повышению производительности: скорость декомпрессии можно существенно увеличить, если dst == dictStart + dictSize..

**Нативный результат:** `int`.

**Форма вызова [`LZ4_decompress_safe_partial_usingDict`](../archive.lm2#L1572):**

```lm2
archive\lz4\decompress_safe_partial_usingDict(input_src input_dst input_compressedSize input_targetOutputSize input_maxOutputSize input_dictStart input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2858)

Источник: [lz4.h:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L559) · [lz4.h:566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_partial_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)


<a id="method-capi_be7ef5ae67e767e7"></a>
## `LZ4_decompress_safe_usingDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const_char_ptr` | Исходные данные операции. † |
| `dst` | `@char` | Целевое хранилище результата операции. † |
| `srcSize` | `int` | Длина или размер данных, на которые ссылается `src`. † |
| `dstCapacity` | `int` | Доступная вместимость буфера `dst`. † |
| `dictStart` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_decompress_safe_usingDict ( const char * src , char * dst , int srcSize , int dstCapacity , const char * dictStart , int dictSize )
```

Работает так же, как комбинация LZ4_setStreamDecode() с последующим LZ4_decompress_safe_continue(). Однако он не имеет состояния: ему не требуется никакого состояния LZ4_streamDecode_t. Словарь считается стабильным: он должен оставаться доступным и неизмененным во время распаковки. Совет по производительности: скорость декомпрессии можно существенно увеличить, если dst == dictStart + dictSize..

Расширенные function декодирования:
_usingDict():
Эти function декодирования работают так же, как и "_continue", словарь должен быть явно указан в parameter.

**Нативный результат:** `int`.

**Форма вызова [`LZ4_decompress_safe_usingDict`](../archive.lm2#L1473):**

```lm2
archive\lz4\decompress_safe_usingDict(input_src input_dst input_srcSize input_dstCapacity input_dictStart input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2842)

Источник: [lz4.c:2835](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2835) · [lz4.h:546](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L546) · [lz4.h:555](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L555)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L555)


<a id="method-capi_191e3f77f1311bfb"></a>
## `LZ4_favorDecompressionSpeed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `favor` | `int` | Включает предпочтение более быстрой распаковки вместо меньшего результата у алгоритма высокого сжатия. † |

```c
LZ4LIB_STATIC_API void LZ4_favorDecompressionSpeed ( LZ4_streamHC_t * LZ4_streamHCPtr , int favor )
```

v1.8.2+ (экспериментальная) Опц. parser отдает предпочтение скорости распаковки над степенью сжатия. Применимо только к уровням >= LZ4HC_CLEVEL_OPT_MIN. Настройка сохраняется с помощью LZ4_resetStreamHC_fast() и LZ4_loadDictHC(), а сбрасывается с помощью LZ4_initStreamHC().

**Нативный результат:** `void`.

**Форма вызова [`LZ4_favorDecompressionSpeed`](../archive.lm2#L2122):**

```lm2
archive\lz4\favorDecompressionSpeed(input_LZ4_streamHCPtr input_favor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1725)

Источник: [lz4hc.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L341) · [lz4hc.h:347](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L347)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_44ea28d740122cb9"></a>
## `LZ4_freeStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_freeStream ( LZ4_stream_t * streamPtr )
```

**Нативный результат:** `int`.

**Форма вызова [`LZ4_freeStream`](../archive.lm2#L2872):**

```lm2
archive\lz4\freeStream(input_streamPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1705)

Источник: [lz4.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_freeStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)


<a id="method-capi_6d91a69eb6b9cacf"></a>
## `LZ4_freeStreamDecode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_stream` | `@LZ4_streamDecode_t` | История распаковки блоков со ссылками на префикс и внешний словарь. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_freeStreamDecode ( LZ4_streamDecode_t * LZ4_stream )
```

**Нативный результат:** `int`.

**Форма вызова [`LZ4_freeStreamDecode`](../archive.lm2#L2852):**

```lm2
archive\lz4\freeStreamDecode(input_LZ4_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2693)

Источник: [lz4.h:475](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_freeStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)


<a id="method-capi_f4a4e9f9feb23246"></a>
## `LZ4_freeStreamHC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_freeStreamHC ( LZ4_streamHC_t * streamHCPtr )
```

**Нативный результат:** `int`.

**Форма вызова [`LZ4_freeStreamHC`](../archive.lm2#L2862):**

```lm2
archive\lz4\freeStreamHC(input_streamHCPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1665)

Источник: [lz4hc.h:113](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L113)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_4d134e20d5a29623"></a>
## `LZ4_initStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stateBuffer` | `@` | Предоставленная память для инициализации состояния потока сжатия LZ4. † |
| `size` | `size_t` | Вместимость памяти состояния потока в байтах. † |

**Тип результата LMX:** `@LZ4_stream_t`.

```c
LZ4LIB_API LZ4_stream_t * LZ4_initStream ( void * stateBuffer , size_t size )
```

v1.9.0+ structure LZ4_stream_t должна быть инициализирована хотя бы один раз. Это делается автоматически при вызове LZ4_createStream(), но не тогда, когда structure просто объявлена в stack (например).

Используйте LZ4_initStream(), чтобы правильно инициализировать вновь объявленный LZ4_stream_t.
Он также может инициализировать любой произвольный buffer достаточного размера и при инициализации возвращает pointer правильного type (@return).

Примечание. Инициализация завершается неудачей, если не соблюдаются условия размера и alignment.
В этом случае результат function — @return NULL.
Примечание 2. structure LZ4_stream_t гарантирует правильное alignment и размер.
Примечание 3. До версии 1.9.0 вместо этого используйте LZ4_resetStream().

**Нативный результат:** `LZ4_stream_t *`.

**Форма вызова [`LZ4_initStream`](../archive.lm2#L2518):**

```lm2
archive\lz4\initStream(input_stateBuffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1682)

Источник: [lz4.h:752](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L752) · [lz4.h:766](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_initStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)


<a id="method-capi_2ca520f16aa82984"></a>
## `LZ4_initStreamHC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@` | Предоставленная память для инициализации состояния потока сжатия LZ4. † |
| `size` | `size_t` | Вместимость памяти состояния потока в байтах. † |

**Тип результата LMX:** `@LZ4_streamHC_t`.

```c
LZ4LIB_API LZ4_streamHC_t * LZ4_initStreamHC ( void * buffer , size_t size )
```

v1.9.0+ Требуется перед первым использованием статически выделенного LZ4_streamHC_t. До версии 1.9.0: вместо этого используйте LZ4_resetStreamHC().

**Нативный результат:** `LZ4_streamHC_t *`.

**Форма вызова [`LZ4_initStreamHC`](../archive.lm2#L2505):**

```lm2
archive\lz4\initStreamHC(input_buffer input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1675)

Источник: [lz4hc.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L281) · [lz4hc.h:285](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L285)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_b474b88fc128f4f6"></a>
## `LZ4_loadDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |
| `dictionary` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_loadDict ( LZ4_stream_t * streamPtr , const char * dictionary , int dictSize )
```

Используйте эту function для ссылки на статический словарь в LZ4_stream_t. Словарь должен оставаться доступным во время сжатия. LZ4_loadDict() запускает сброс, поэтому все предыдущие данные будут забыты. Тот же словарь должен быть загружен на стороне распаковки для успешного декодирования. Словарь полезен для лучшего сжатия небольших данных (диапазон KB). Хотя LZ4 сам принимает любые входные данные в качестве словаря, эффективность словаря также является предметом обсуждения. Если у вас есть сомнения, воспользуйтесь конструктором словарей Zstandard. Загрузка размера 0 разрешена и аналогична сбросу.

**Результат:** : размер загруженного словаря в byte (примечание: загружается только последний 64 KB a)

**Форма вызова [`LZ4_loadDict`](../archive.lm2#L2185):**

```lm2
archive\lz4\loadDict(input_streamPtr input_dictionary input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1780)

Источник: [lz4.h:369](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L369) · [lz4.h:380](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_loadDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)


<a id="method-capi_b136e0761dcffdad"></a>
## `LZ4_loadDictHC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `dictionary` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_loadDictHC ( LZ4_streamHC_t * streamHCPtr , const char * dictionary , int dictSize )
```

Предполагается, что LZ4_streamHCPtr инициализирован правильно.

**Нативный результат:** `int`.

**Форма вызова [`LZ4_loadDictHC`](../archive.lm2#L2055):**

```lm2
archive\lz4\loadDictHC(input_streamHCPtr input_dictionary input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1732)

Источник: [lz4hc.c:1730](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1730) · [lz4hc.h:161](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L161)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_21664c960e7bcfe3"></a>
## `LZ4_loadDictSlow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |
| `dictionary` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_loadDictSlow ( LZ4_stream_t * streamPtr , const char * dictionary , int dictSize )
```

v1.10.0+ То же, что LZ4_loadDict(), но использует немного больше процессора для более тщательного обращения к содержимому словаря. Ожидается, что это немного улучшит степень сжатия. Дополнительные затраты на процессор, вероятно, окупятся, если словарь будет повторно использоваться в нескольких сеансах.

**Результат:** : размер загруженного словаря в byte (примечание: загружается только последний 64 KB a)

**Форма вызова [`LZ4_loadDictSlow`](../archive.lm2#L2196):**

```lm2
archive\lz4\loadDictSlow(input_streamPtr input_dictionary input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1785)

Источник: [lz4.h:382](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L382) · [lz4.h:389](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_loadDictSlow](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)


<a id="method-capi_4a91aca907d594e4"></a>
## `LZ4_resetStream`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |

```c
LZ4_DEPRECATED ( "use LZ4_initStream(s, sizeof(*s)) instead" ) LZ4LIB_API void LZ4_resetStream ( LZ4_stream_t * streamPtr )
```

устаревший (v1.11.0) LZ4_resetStream(s) заменяется на LZ4_initStream(s, sizeof(*s)) : поведение такое же, @s может содержать мусор. Чтобы запустить новый stream в уже инициализированном состоянии, LZ4_resetStream_fast(s) работает быстрее.

resetStream устарел, используйте initStream(), который является более общим.

**Нативный результат:** `LZ4_DEPRECATED ( "use LZ4_initStream(s, sizeof(*s)) instead" ) void`.

**Форма вызова `LZ4_resetStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [lz4.c:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1694)

Источник: [lz4.c:1692](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1692) · [lz4.h:859](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L859) · [lz4.h:863](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L863)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_resetStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L863)


<a id="method-capi_61605422b5ff3e24"></a>
## `LZ4_resetStreamHC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

```c
LZ4_DEPRECATED ( "use LZ4_initStreamHC(s, sizeof(*s)) then LZ4_resetStreamHC_fast(s, level) instead" ) LZ4LIB_API void LZ4_resetStreamHC ( LZ4_streamHC_t * streamHCPtr , int compressionLevel )
```

устаревший (v1.11.0) LZ4_resetStreamHC(s, уровень) заменяется на: LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, уровень); То же поведение: @s может содержать мусор и инициализируется как состояние sizeof(LZ4_streamHC_t) byte. Чтобы запустить новый stream в уже инициализированном состоянии, можно использовать только LZ4_resetStreamHC_fast(s, level).

инициализирует произвольные данные, например LZ4_initStreamHC() : его маркеру расширения нельзя доверять

**Нативный результат:** `LZ4_DEPRECATED ( "use LZ4_initStreamHC(s, sizeof(*s)) then LZ4_resetStreamHC_fast(s, level) instead" ) void`.

**Форма вызова `LZ4_resetStreamHC`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

**Реализация C:** [lz4hc.c:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1698)

Источник: [lz4hc.c:1697](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1697) · [lz4hc.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L297) · [lz4hc.h:304](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L304)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_d6d68f9b9b0081ca"></a>
## `LZ4_resetStreamHC_fast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

```c
LZ4LIB_API void LZ4_resetStreamHC_fast ( LZ4_streamHC_t * streamHCPtr , int compressionLevel )
```

Эти function сжимают данные последовательными блоками любого размера, используя предыдущие блоки в качестве словаря, чтобы улучшить степень сжатия. Одним из ключевых предположений является то, что предыдущие блоки (вплоть до 64 KB) ) остаются доступными для чтения при сжатии следующих блоков. Существует исключение для ring buffer, которые могут быть меньше, чем 64 KB. . Сценарий ring buffer автоматически обнаруживается и обрабатывается в LZ4_compress_HC_continue().

Перед началом сжатия состояние должно быть выделено и правильно инициализировано.
LZ4_createStreamHC() делает и то, и другое, хотя уровень сжатия установлен на LZ4HC_CLEVEL_DEFAULT.

Выбор уровня сжатия можно выполнить с помощью LZ4_resetStreamHC_fast() (запускает новый stream) или LZ4_setCompressionLevel() (в любое время, между блоками в одном stream) (экспериментально).
LZ4_resetStreamHC_fast() работает только с состояниями, которые были правильно инициализированы хотя бы один раз, что автоматически происходит, когда состояние создается с помощью LZ4_createStreamHC().

После сброса первый "fictional block" может быть назначен исходным словарем с помощью LZ4_loadDictHC() (необязательно).
Примечание. Чтобы LZ4_loadDictHC() создал правильную structure данных, необходимо установить уровень сжатия _before_ при загрузке словаря.

Вызовите LZ4_compress_HC_continue() для сжатия каждого последующего блока.
Количество блоков не ограничено.
Предыдущие входные блоки, включая исходный словарь, если он присутствует, должны оставаться доступными и неизмененными во время сжатия.

Разрешено обновлять уровень сжатия в любое время между блоками, используя LZ4_setCompressionLevel() (экспериментально).

Размер buffer должен быть рассчитан на обработку наихудших сценариев (см. LZ4_compressBound(), это обеспечивает успешное сжатие).
В случае сбоя API не гарантирует восстановление, поэтому состояние _must_ будет сброшено.
Чтобы гарантировать успешное сжатие, когда размер buffer @dst не может быть >= LZ4_compressBound(), рассмотрите возможность использования LZ4_compress_HC_continue_destSize().

Всякий раз, когда предыдущие входные блоки не могут быть сохранены неизмененными на месте во время сжатия следующих блоков, можно скопировать последние блоки в более стабильное пространство memory, используя LZ4_saveDictHC().
return value LZ4_saveDictHC() — это размер словаря, фактически сохраненного в 'safeBuffer' (<= 64 KB)

. После завершения потокового сжатия можно запустить новый stream блоков, используя то же состояние LZ4_streamHC_t, просто сбросив его с помощью LZ4_resetStreamHC_fast().

**Нативный результат:** `void`.

**Форма вызова [`LZ4_resetStreamHC_fast`](../archive.lm2#L2136):**

```lm2
archive\lz4\resetStreamHC_fast(input_streamHCPtr input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1704)

Источник: [lz4hc.h:115](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L115) · [lz4hc.h:160](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L160)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_c044169c122a1ba6"></a>
## `LZ4_resetStream_fast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |

```c
LZ4LIB_API void LZ4_resetStream_fast ( LZ4_stream_t * streamPtr )
```

v1.9.0+ Используйте это, чтобы подготовить LZ4_stream_t для новой цепочки зависимых блоков (например, LZ4_compress_fast_continue()).

LZ4_stream_t необходимо инициализировать один раз перед использованием.
Это делается автоматически при создании LZ4_createStream().
Однако, если LZ4_stream_t просто объявлен в stack (например), необходимо сначала его инициализировать, используя LZ4_initStream().

После инициализации запустите любой новый stream с помощью LZ4_resetStream_fast().
Один и тот же LZ4_stream_t можно повторно использовать несколько раз подряд и сжимать несколько stream при условии, что он запускает каждый новый stream с помощью LZ4_resetStream_fast().

LZ4_resetStream_fast() , что намного быстрее, чем LZ4_initStream(), но несовместимо с областями memory, содержащими мусорные данные.

Примечание. Вызов LZ4_resetStream_fast() полезен только в context потокового сжатия.
function *extState* выполняют собственный сброс.
Вызов LZ4_resetStream_fast() ранее является излишним и даже контрпродуктивным.

**Нативный результат:** `void`.

**Форма вызова [`LZ4_resetStream_fast`](../archive.lm2#L2882):**

```lm2
archive\lz4\resetStream_fast(input_streamPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1700)

Источник: [lz4.h:345](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L345) · [lz4.h:367](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_resetStream_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)


<a id="method-capi_245644ee0e8808fc"></a>
## `LZ4_saveDict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamPtr` | `@LZ4_stream_t` | Состояние сжатия блоков с таблицами хеширования и историей словаря. † |
| `safeBuffer` | `@char` | Буфер для сохранения истории словаря независимо от прежних входных буферов. † |
| `maxDictSize` | `int` | Вместимость выхода и максимальный сохраняемый размер словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_saveDict ( LZ4_stream_t * streamPtr , char * safeBuffer , int maxDictSize )
```

Если нельзя гарантировать, что последние 64 КБ останутся доступными в текущем месте memory, сохраните их в более безопасном месте (char* safeBuffer). ). Это схематически эквивалентно memcpy(), за которым следует LZ4_loadDict(), но это намного быстрее, поскольку LZ4_saveDict() не требует перестроения таблиц.

LZ4_saveDict() :
Если нет гарантии, что ранее сжатый data block останется доступен по своему адресу в memory,
сохраните его в более надёжном месте (char* safeBuffer).
Примечание: последующий call LZ4_loadDict() не требуется; dictionary сразу готов к использованию,
поэтому сразу после этого можно вызвать LZ4_compress_fast_continue().

**Результат:** : размер сохраненного словаря в byte (обязательно <= maxDictSize) или 0 в случае ошибки.

: размер сохраненного словаря в byte (обязательно <= dictSize) или 0 в случае ошибки.

**Форма вызова [`LZ4_saveDict`](../archive.lm2#L2247):**

```lm2
archive\lz4\saveDict(input_streamPtr input_safeBuffer input_maxDictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1965)

Источник: [lz4.c:1958](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1958) · [lz4.h:452](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L452) · [lz4.h:459](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L459)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_saveDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L459)


<a id="method-capi_6a54d0b127fd9d33"></a>
## `LZ4_saveDictHC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `safeBuffer` | `@char` | Буфер для сохранения истории словаря независимо от прежних входных буферов. † |
| `maxDictSize` | `int` | Вместимость выхода и максимальный сохраняемый размер словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_saveDictHC ( LZ4_streamHC_t * streamHCPtr , char * safeBuffer , int maxDictSize )
```

сохранить содержимое истории (до 64 KB)  в предоставленный пользователем buffer @param safeBuffer.

LZ4_saveDictHC :
сохраняет содержимое history
в buffer, предоставленный пользователем,
который затем используется для продолжения compression

**Результат:** value — это фактически сохраненный размер словаря (<= MIN(maxDictSize, 64 KB)).
Эта function всегда успешна и ожидает, что ее argument будут действительными.
С этой целью напомним, что (NULL,0)  допустим, а (NULL,!0) нет, и это приведет к сбою сегмента (или Assert() в зависимости от режима компиляции).

**Форма вызова [`LZ4_saveDictHC`](../archive.lm2#L2154):**

```lm2
archive\lz4\saveDictHC(input_streamHCPtr input_safeBuffer input_maxDictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1856)

Источник: [lz4hc.c:1851](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1851) · [lz4hc.h:181](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L181) · [lz4hc.h:188](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L188)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_b22312df03c82294"></a>
## `LZ4_setCompressionLevel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_streamHCPtr` | `@LZ4_streamHC_t` | Состояние сжатия высокого уровня с таблицами поиска совпадений и историей словаря. † |
| `compressionLevel` | `int` | Уровень сжатия, используемый кодеком. † |

```c
LZ4LIB_STATIC_API void LZ4_setCompressionLevel ( LZ4_streamHC_t * LZ4_streamHCPtr , int compressionLevel )
```

v1.8.0+ (экспериментальная) Можно изменить уровень сжатия между последовательными вызовами LZ4_compress_HC_continue*() для динамической адаптации.

**Нативный результат:** `void`.

**Форма вызова [`LZ4_setCompressionLevel`](../archive.lm2#L2109):**

```lm2
archive\lz4\setCompressionLevel(input_LZ4_streamHCPtr input_compressionLevel)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4hc.c:1717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1717)

Источник: [lz4hc.h:333](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L333) · [lz4hc.h:338](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L338)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_33fee554de88eff4"></a>
## `LZ4_setStreamDecode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `LZ4_streamDecode` | `@LZ4_streamDecode_t` | История распаковки блоков со ссылками на префикс и внешний словарь. † |
| `dictionary` | `const_char_ptr` | Байты истории словаря для этого компрессора или декодера блоков. † |
| `dictSize` | `int` | Длина предоставленной истории словаря в байтах. † |

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_setStreamDecode ( LZ4_streamDecode_t * LZ4_streamDecode , const char * dictionary , int dictSize )
```

context LZ4_streamDecode_t можно выделить один раз и повторно использовать несколько раз. Используйте эту function, чтобы начать распаковку нового stream блоков. При желании можно установить словарь. Используйте NULL или размер 0 для сброса заказа. Словарь считается стабильным: он должен оставаться доступным и неизмененным во время следующей распаковки.

LZ4_setStreamDecode() :
Используйте эту function, чтобы указать расположение dictionary.
Она не требуется, если предыдущие данные всё ещё доступны там, где были декодированы.
Разрешена загрузка с size 0; это эквивалентно отсутствию dictionary.

**Результат:** : 1, если ошибка OK, 0 .

**Форма вызова [`LZ4_setStreamDecode`](../archive.lm2#L2002):**

```lm2
archive\lz4\setStreamDecode(input_LZ4_streamDecode input_dictionary input_dictSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lz4.c:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2707)

Источник: [lz4.c:2701](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2701) · [lz4.h:479](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L479) · [lz4.h:486](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L486)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_setStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L486)


<a id="method-capi_a3e61d7d0c1b5b30"></a>
## `LZ4_sizeofState`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_sizeofState ( void )
```

То же, что и LZ4_compress_fast(), использует для своего состояния внешне выделенное пространство memory. Используйте LZ4_sizeofState(), чтобы узнать, сколько memory необходимо выделить, и выделяйте ее на границах 8-byte (обычно используя `malloc()`). Затем предоставьте этот buffer как `void* state` для function сжатия.

**Нативный результат:** `int`.

**Форма вызова [`LZ4_sizeofState`](../archive.lm2#L2707):**

```lm2
archive\lz4\sizeofState()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4.c:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-780)

Источник: [lz4.h:246](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L246) · [lz4.h:252](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_sizeofState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)


<a id="method-capi_1622b4c3fd922208"></a>
## `LZ4_sizeofStateHC`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_sizeofStateHC ( void )
```

То же, что и LZ4_compress_HC(), но использование выделенного извне сегмента memory для `state`. `state` size обеспечивается LZ4_sizeofStateHC(). Сегмент memory должен быть выровнен по границам byte 8 (что обычный malloc() должен делать правильно).

**Нативный результат:** `int`.

**Форма вызова [`LZ4_sizeofStateHC`](../archive.lm2#L2715):**

```lm2
archive\lz4\sizeofStateHC()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4hc.c:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1586)

Источник: [lz4hc.h:77](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L77) · [lz4hc.h:82](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L82)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)


<a id="method-capi_f872f19f87a72ee1"></a>
## `LZ4_versionNumber`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
LZ4LIB_API int LZ4_versionNumber ( void )
```

< номер версии библиотеки; полезно проверить версию dll; требуется версия 1.3.0+

-************************************ Локальные утилиты
************************************

**Нативный результат:** `int`.

**Форма вызова [`LZ4_versionNumber`](../archive.lm2#L2721):**

```lm2
archive\lz4\versionNumber()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4.c:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-777)

Источник: [lz4.c:774](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L774) · [lz4.h:146](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_versionNumber](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)


<a id="method-capi_0e8e0a9aaf11a490"></a>
## `LZ4_versionString`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
LZ4LIB_API const char * LZ4_versionString ( void )
```

< string версии библиотеки; полезно проверить версию dll; требуется версия 1.7.5+

**Нативный результат:** `const char *`.

**Форма вызова [`LZ4_versionString`](../archive.lm2#L2690):**

```lm2
archive\lz4\versionString()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [lz4.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-778)

Источник: [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_versionString](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)


<a id="method-capi_333a3dcb43470d1b"></a>
## `XXH32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr` | Входные данные, используемые операцией. † |
| `length` | `size_t` | Число входных байтов для вычисления xxHash. † |
| `seed` | `uint` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH32_hash_t XXH32 ( const void * input , size_t length , unsigned int seed )
```

Вычислите 32-битовый хеш последовательности "length" byte, хранящихся по адресу memory "input". Memory между input и input+length должна быть допустимой (выделенной и доступной для чтения). "seed" можно использовать для предсказуемого изменения результата. Скорость на Core 2 Duo @ 3 GHz (один thread, тест SMHasher): 5.4 GB/s

**Нативный результат:** `XXH32_hash_t`.

**Форма вызова [`XXH32`](../archive.lm2#L1649):**

```lm2
archive\lz4\XXH32(input_input input_length input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-392)

Источник: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)


<a id="method-capi_74b63ddd20e0abce"></a>
## `XXH32_canonicalFromHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@XXH32_canonical_t` | Буфер для переносимого канонического байтового представления хеша. † |
| `hash` | `XXH32_hash_t` | Числовое значение хеша для преобразования в канонические байты. † |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

type результатов XXH по умолчанию — это базовые unsigned bit 32 и 64. Каноническое представление соответствует удобочитаемому соглашению о записи, известному как big-endian (сначала большие цифры). Эти function позволяют преобразовывать результат хеширования в канонический format и обратно. Таким образом, хеш-значения могут быть записаны в файл или buffer, оставаясь сопоставимыми в разных системах.

**Нативный результат:** `void`.

**Форма вызова [`XXH32_canonicalFromHash`](../archive.lm2#L2290):**

```lm2
archive\lz4\XXH32_canonicalFromHash(input_dst input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-565)

Источник: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_canonicalFromHash](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)


<a id="method-capi_839cae9e58b5db87"></a>
## `XXH32_copyState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `@XXH32_state_t` | Состояние назначения для независимой копии вычисления хеша. † |
| `src_state` | `@const_XXH32_state_t` | Существующее накопительное состояние хеша для копирования. † |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH32_copyState`](../archive.lm2#L2315):**

```lm2
archive\lz4\XXH32_copyState(input_dst_state input_src_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-432)

Источник: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_copyState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)


<a id="method-capi_2bc8cd91c141b3fd"></a>
## `XXH32_createState`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@XXH32_state_t`.

```c
XXH_PUBLIC_API XXH32_state_t * XXH32_createState ( void )
```

====== Потоковая передача хеша ======

**Нативный результат:** `XXH32_state_t *`.

**Форма вызова [`XXH32_createState`](../archive.lm2#L2759):**

```lm2
archive\lz4\XXH32_createState()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xxhash.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-422)

Источник: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_createState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)


<a id="method-capi_020d9f7dd118c06e"></a>
## `XXH32_digest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@const_XXH32_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |

**Тип результата LMX:** `XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )
```

**Нативный результат:** `XXH32_hash_t`.

**Форма вызова [`XXH32_digest`](../archive.lm2#L2968):**

```lm2
archive\lz4\XXH32_digest(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-546)

Источник: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_digest](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)


<a id="method-capi_83575a233cf6f418"></a>
## `XXH32_freeState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH32_freeState`](../archive.lm2#L2905):**

```lm2
archive\lz4\XXH32_freeState(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-426)

Источник: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_freeState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)


<a id="method-capi_e2a6119f38bb68b7"></a>
## `XXH32_hashFromCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_XXH32_canonical_t` | Исходные данные операции. † |

**Тип результата LMX:** `XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

**Нативный результат:** `XXH32_hash_t`.

**Форма вызова [`XXH32_hashFromCanonical`](../archive.lm2#L2958):**

```lm2
archive\lz4\XXH32_hashFromCanonical(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-572)

Источник: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_hashFromCanonical](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)


<a id="method-capi_a0f7e7b9b288a477"></a>
## `XXH32_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |
| `seed` | `uint` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , unsigned int seed )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH32_reset`](../archive.lm2#L2327):**

```lm2
archive\lz4\XXH32_reset(input_statePtr input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-437)

Источник: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_reset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)


<a id="method-capi_4ad88edf4fda95e9"></a>
## `XXH32_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |
| `input` | `const_void_ptr` | Входные данные, используемые операцией. † |
| `length` | `size_t` | Число входных байтов для вычисления xxHash. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH32_update`](../archive.lm2#L2304):**

```lm2
archive\lz4\XXH32_update(input_statePtr input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-515)

Источник: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_update](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)


<a id="method-capi_13faa360c257c582"></a>
## `XXH64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr` | Входные данные, используемые операцией. † |
| `length` | `size_t` | Число входных байтов для вычисления xxHash. † |
| `seed` | `ulonglong` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH64_hash_t XXH64 ( const void * input , size_t length , unsigned long long seed )
```

Вычислив 64-битный хэш последовательности длиной "len", хранящейся по адресу memory "input". "seed" , можно использовать для предсказуемого изменения результата. Эта function работает быстрее в системах с разрядностью 64, но медленнее в системах с разрядностью 32 (см. тест).

**Нативный результат:** `XXH64_hash_t`.

**Форма вызова [`XXH64`](../archive.lm2#L1666):**

```lm2
archive\lz4\XXH64(input_input input_length input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-855)

Источник: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)


<a id="method-capi_4850cb63b001141c"></a>
## `XXH64_canonicalFromHash`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@XXH64_canonical_t` | Буфер для переносимого канонического байтового представления хеша. † |
| `hash` | `XXH64_hash_t` | Числовое значение хеша для преобразования в канонические байты. † |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH64_canonical_t * dst , XXH64_hash_t hash )
```

====== Каноническое представление ======

**Нативный результат:** `void`.

**Форма вызова [`XXH64_canonicalFromHash`](../archive.lm2#L2339):**

```lm2
archive\lz4\XXH64_canonicalFromHash(input_dst input_hash)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1018)

Источник: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_canonicalFromHash](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)


<a id="method-capi_eb9459af6144c1f8"></a>
## `XXH64_copyState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `@XXH64_state_t` | Состояние назначения для независимой копии вычисления хеша. † |
| `src_state` | `@const_XXH64_state_t` | Существующее накопительное состояние хеша для копирования. † |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH64_copyState`](../archive.lm2#L2364):**

```lm2
archive\lz4\XXH64_copyState(input_dst_state input_src_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-893)

Источник: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_copyState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)


<a id="method-capi_a45be822702e4ae1"></a>
## `XXH64_createState`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@XXH64_state_t`.

```c
XXH_PUBLIC_API XXH64_state_t * XXH64_createState ( void )
```

====== Потоковая передача хеша ======

**Нативный результат:** `XXH64_state_t *`.

**Форма вызова [`XXH64_createState`](../archive.lm2#L2768):**

```lm2
archive\lz4\XXH64_createState()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xxhash.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-883)

Источник: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_createState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)


<a id="method-capi_c568af6e247c2597"></a>
## `XXH64_digest`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@const_XXH64_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH64_hash_t XXH64_digest ( const XXH64_state_t * statePtr )
```

**Нативный результат:** `XXH64_hash_t`.

**Форма вызова [`XXH64_digest`](../archive.lm2#L2988):**

```lm2
archive\lz4\XXH64_digest(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1005)

Источник: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_digest](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)


<a id="method-capi_e62966bfeb11cfe7"></a>
## `XXH64_freeState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH64_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH64_freeState`](../archive.lm2#L2915):**

```lm2
archive\lz4\XXH64_freeState(input_statePtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-887)

Источник: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_freeState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)


<a id="method-capi_6dc86d289022441e"></a>
## `XXH64_hashFromCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_XXH64_canonical_t` | Исходные данные операции. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH64_hash_t XXH64_hashFromCanonical ( const XXH64_canonical_t * src )
```

**Нативный результат:** `XXH64_hash_t`.

**Форма вызова [`XXH64_hashFromCanonical`](../archive.lm2#L2978):**

```lm2
archive\lz4\XXH64_hashFromCanonical(input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1025)

Источник: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_hashFromCanonical](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)


<a id="method-capi_882563d7a1ae60e3"></a>
## `XXH64_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH64_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |
| `seed` | `ulonglong` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH64_state_t * statePtr , unsigned long long seed )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH64_reset`](../archive.lm2#L2376):**

```lm2
archive\lz4\XXH64_reset(input_statePtr input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-898)

Источник: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_reset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)


<a id="method-capi_2d6bc3e529cc381f"></a>
## `XXH64_update`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH64_state_t` | Состояние накопительного xxHash с текущими аккумуляторами и буферизованными байтами. † |
| `input` | `const_void_ptr` | Входные данные, используемые операцией. † |
| `length` | `size_t` | Число входных байтов для вычисления xxHash. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH64_state_t * statePtr , const void * input , size_t length )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH64_update`](../archive.lm2#L2353):**

```lm2
archive\lz4\XXH64_update(input_statePtr input_input input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xxhash.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-971)

Источник: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_update](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)


<a id="method-capi_06f3187ba047c0ca"></a>
## `XXH_versionNumber`

### Аргументы

Без аргументов.

**Тип результата LMX:** `uint`.

```c
XXH_PUBLIC_API unsigned XXH_versionNumber ( void )
```

************************************ Версия *************************************

**Нативный результат:** `unsigned`.

**Форма вызова [`XXH_versionNumber`](../archive.lm2#L2791):**

```lm2
archive\lz4\XXH_versionNumber()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xxhash.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-257)

Источник: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH_versionNumber](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)
