# Типы и значения

Типы и значения — библиотеки CMP, MPack, QCBOR, SDL 3 и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L644) | Чтение и запись MessagePack через функции ввода-вывода, переданные вызывающим кодом. |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L2753) | Чтение и запись MessagePack, теги и деревья. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L15250) | Перестановка байтов чисел фиксированной ширины. |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L8525) | Кодирование и декодирование CBOR с поддержкой семантических тегов. |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L15331) | Компактный кодер и декодер CBOR с буферами вызывающего и явными результатами ошибок. |

<a id="purpose-values"></a>
## Типы и значения

Значение содержит тип и соответствующую нагрузку. Сначала определяют тип, затем читают число, строку или размер контейнера; типизированный тег MessagePack отличается от содержимого массива.

### Численные значения и порядок байтов

| Аргументы | Назначение и использование |
| --- | --- |
| `node`, `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `num`, `d`, `arg1`, `i`, `x`, `b`, `f`, `u` | Скаляр, из которого строится тег, или число для перестановки байтов. В SDL_Swap* arg1 — само число, а не адрес массива. |

- [`document\binary\Swap16`](../../docs/core_catalog/bindings/document.lm2#L15268)

  **Форма вызова [`SDL_Swap16`](../../docs/core_catalog/bindings/document.lm2#L15268):**

  ```lm2
  document\binary\sdl\Swap16(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [SDL_endian.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)
  - [SDL_endian.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)
  - [SDL_endian.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)
  - [SDL_endian.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-267) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)
  - [SDL_endian.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)
  - [SDL_endian.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-447) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)

  </details>

  Источник: [SDL_endian.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263) · [SDL_endian.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:15263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15263)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd0247853a9ed5b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Swap16](https://wiki.libsdl.org/SDL3/SDL_Swap16) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\Swap32`](../../docs/core_catalog/bindings/document.lm2#L15288)

  **Форма вызова [`SDL_Swap32`](../../docs/core_catalog/bindings/document.lm2#L15288):**

  ```lm2
  document\binary\sdl\Swap32(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [SDL_endian.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)
  - [SDL_endian.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-300) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)
  - [SDL_endian.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)
  - [SDL_endian.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)
  - [SDL_endian.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)
  - [SDL_endian.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)

  </details>

  Источник: [SDL_endian.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283) · [SDL_endian.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:15283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1c31924966645fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Swap32](https://wiki.libsdl.org/SDL3/SDL_Swap32) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\Swap64`](../../docs/core_catalog/bindings/document.lm2#L15308)

  **Форма вызова [`SDL_Swap64`](../../docs/core_catalog/bindings/document.lm2#L15308):**

  ```lm2
  document\binary\sdl\Swap64(input_arg1)
  ```

  **Реализация в заголовке — варианты исходников:** [SDL_endian.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15303) · [SDL_endian.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-359) · [Адаптер LMX: document.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15303) · [SDL_endian.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15303) · [SDL_endian.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15303)

  Источник: [SDL_endian.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15303) · [SDL_endian.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:15303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eaea77c5039271de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_Swap64](https://wiki.libsdl.org/SDL3/SDL_Swap64) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L15320)

  Поменять byte числа с плавающей запятой.

  **Результат:** x, с byte в обратном порядке.

  **Форма вызова [`SDL_SwapFloat`](../../docs/core_catalog/bindings/document.lm2#L15320):**

  ```lm2
  document\binary\sdl\SwapFloat(input_x)
  ```

  <a id="worked-capi_fe01c7bc3ced75fa"></a>
  **Пример на LMX · `SDL_SwapFloat`**

  Измерим отклонение результата `SwapFloat` от опорного значения `reference`.

  ```lm2
  float: observed := document\binary\sdl\SwapFloat(x)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом значение всегда будет меняться местами, независимо от того, находится ли оно в настоящее время в собственном порядке byte системы или нет. В большинстве случаев вместо этого следует использовать SDL_SwapFloatLE или SDL_SwapFloatBE.

  Обратите внимание, что это принудительно встраиваемая function в заголовке, а не общедоступная function API, доступная в библиотеке SDL (то есть код встроен в вызывающую программу, и linker и динамический loader не смогут найти эту function внутри самого SDL).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация в заголовке:** [SDL_endian.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15313)

  Источник: [SDL_endian.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15313) · [SDL_endian.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_endian.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe01c7bc3ced75fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SwapFloat](https://wiki.libsdl.org/SDL3/SDL_SwapFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`document\binary\cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L16315)

  логические значения

  **Форма вызова [`cbor_value_is_boolean`](../../docs/core_catalog/bindings/document.lm2#L16315):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_boolean(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2ac31514c16c4bb6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:391 (tinycbor: cbor_value_is_boolean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L16326)

  **Форма вызова [`cbor_value_is_double`](../../docs/core_catalog/bindings/document.lm2#L16326):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_double(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_32d87554f8cac0c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:624 (tinycbor: cbor_value_is_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-624) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L16331)

  **Форма вызова [`cbor_value_is_float`](../../docs/core_catalog/bindings/document.lm2#L16331):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_float(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f2ffd961da556af2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:612 (tinycbor: cbor_value_is_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L16337)

  floating point

  **Форма вызова [`cbor_value_is_half_float`](../../docs/core_catalog/bindings/document.lm2#L16337):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_half_float(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-598) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_0f41aa2e09f7fe52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:599 (tinycbor: cbor_value_is_half_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-599) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L16343)

  integer

  **Форма вызова [`cbor_value_is_integer`](../../docs/core_catalog/bindings/document.lm2#L16343):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_integer(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-410) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_774c9801f967b7b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:411 (tinycbor: cbor_value_is_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L16358)

  **Форма вызова [`cbor_value_is_negative_integer`](../../docs/core_catalog/bindings/document.lm2#L16358):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_negative_integer(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_21099cffbce46150).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:415 (tinycbor: cbor_value_is_negative_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L16391)

  **Форма вызова [`cbor_value_is_unsigned_integer`](../../docs/core_catalog/bindings/document.lm2#L16391):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_unsigned_integer(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a152960d8960cc9f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:413 (tinycbor: cbor_value_is_unsigned_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2240)

  **Форма вызова [`cmp_object_as_bool`](../../docs/core_catalog/bindings/document.lm2#L2240):**

  ```lm2
  document\binary\cmp\cmp_object_as_bool(input_obj input_b)
  ```

  **Реализация C:** [cmp.c:3429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3429)

  Источник: [cmp.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2233)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_20e4b5ec0be71f3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:543 (cmp: cmp_object_as_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2233)

- [`document\binary\cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L2143)

  **Форма вызова [`cmp_object_as_double`](../../docs/core_catalog/bindings/document.lm2#L2143):**

  ```lm2
  document\binary\cmp\cmp_object_as_double(input_obj input_d)
  ```

  **Реализация C:** [cmp.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3419)

  Источник: [cmp.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2136)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f663c09d77551222).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:542 (cmp: cmp_object_as_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-542) · [Адаптер LMX: document.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2136)

- [`document\binary\cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L2155)

  **Форма вызова [`cmp_object_as_float`](../../docs/core_catalog/bindings/document.lm2#L2155):**

  ```lm2
  document\binary\cmp\cmp_object_as_float(input_obj input_f)
  ```

  **Реализация C:** [cmp.c:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3410)

  Источник: [cmp.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6b360e7e2776082f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:541 (cmp: cmp_object_as_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:2148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2148)

- [`document\binary\cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L2181)

  **Форма вызова [`cmp_object_as_int`](../../docs/core_catalog/bindings/document.lm2#L2181):**

  ```lm2
  document\binary\cmp\cmp_object_as_int(input_obj input_i)
  ```

  **Реализация C:** [cmp.c:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3269)

  Источник: [cmp.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2173)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d80f076aa2057ba9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:533 (cmp: cmp_object_as_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2173)

- [`document\binary\cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2201)

  **Форма вызова [`cmp_object_as_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2201):**

  ```lm2
  document\binary\cmp\cmp_object_as_sinteger(input_obj input_d)
  ```

  **Реализация C:** [cmp.c:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3339)

  Источник: [cmp.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-535) · [Адаптер LMX: document.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_442eb744dfa1c7d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:535 (cmp: cmp_object_as_sinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-535) · [Адаптер LMX: document.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)

- [`document\binary\cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L2266)

  **Форма вызова [`cmp_object_as_uint`](../../docs/core_catalog/bindings/document.lm2#L2266):**

  ```lm2
  document\binary\cmp\cmp_object_as_uint(input_obj input_i)
  ```

  **Реализация C:** [cmp.c:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3368)

  Источник: [cmp.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-538) · [Адаптер LMX: document.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2258)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_883053314cf11aa8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:538 (cmp: cmp_object_as_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-538) · [Адаптер LMX: document.lm2:2258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2258)

- [`document\binary\cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2308)

  **Форма вызова [`cmp_object_as_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2308):**

  ```lm2
  document\binary\cmp\cmp_object_as_uinteger(input_obj input_u)
  ```

  **Реализация C:** [cmp.c:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3405)

  Источник: [cmp.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:2300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_fdcd079d931ab1d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:540 (cmp: cmp_object_as_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:2300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)

- [`document\binary\cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L2415)

  **Форма вызова [`cmp_object_is_bool`](../../docs/core_catalog/bindings/document.lm2#L2415):**

  ```lm2
  document\binary\cmp\cmp_object_is_bool(input_obj)
  ```

  **Реализация C:** [cmp.c:3155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3155)

  Источник: [cmp.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_00fbcc382aa185d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:524 (cmp: cmp_object_is_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-524) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L2425)

  **Форма вызова [`cmp_object_is_double`](../../docs/core_catalog/bindings/document.lm2#L2425):**

  ```lm2
  document\binary\cmp\cmp_object_is_double(input_obj)
  ```

  **Реализация C:** [cmp.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3141)

  Источник: [cmp.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_56eefb40807336ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:522 (cmp: cmp_object_is_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-522) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L2435)

  **Форма вызова [`cmp_object_is_float`](../../docs/core_catalog/bindings/document.lm2#L2435):**

  ```lm2
  document\binary\cmp\cmp_object_is_float(input_obj)
  ```

  **Реализация C:** [cmp.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3134)

  Источник: [cmp.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_92faedb4bd201a55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:521 (cmp: cmp_object_is_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L2440)

  **Форма вызова [`cmp_object_is_int`](../../docs/core_catalog/bindings/document.lm2#L2440):**

  ```lm2
  document\binary\cmp\cmp_object_is_int(input_obj)
  ```

  **Реализация C:** [cmp.c:3054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3054)

  Источник: [cmp.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_17b1de9630b7c7c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:513 (cmp: cmp_object_is_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2471)

  **Форма вызова [`cmp_object_is_sinteger`](../../docs/core_catalog/bindings/document.lm2#L2471):**

  ```lm2
  document\binary\cmp\cmp_object_is_sinteger(input_obj)
  ```

  **Реализация C:** [cmp.c:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3079)

  Источник: [cmp.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_41246de74ca34323).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:515 (cmp: cmp_object_is_sinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L2486)

  **Форма вызова [`cmp_object_is_uint`](../../docs/core_catalog/bindings/document.lm2#L2486):**

  ```lm2
  document\binary\cmp\cmp_object_is_uint(input_obj)
  ```

  **Реализация C:** [cmp.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3105)

  Источник: [cmp.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-518) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b0b69161659ae720).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:518 (cmp: cmp_object_is_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-518) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2491)

  **Форма вызова [`cmp_object_is_uinteger`](../../docs/core_catalog/bindings/document.lm2#L2491):**

  ```lm2
  document\binary\cmp\cmp_object_is_uinteger(input_obj)
  ```

  **Реализация C:** [cmp.c:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3130)

  Источник: [cmp.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a63029ee591e75fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:520 (cmp: cmp_object_is_uinteger)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-520) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5949)

  Возвращает значение bool узла. Если этот узел имеет неправильный type, возвращается false и возникает mpack_error_type.

  **Форма вызова [`mpack_node_bool`](../../docs/core_catalog/bindings/document.lm2#L5949):**

  ```lm2
  document\binary\mpack\mpack_node_bool(input_node)
  ```

  **Реализация C:** [mpack-node.c:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1970)

  Источник: [mpack-node.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-733) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942) · [mpack-node.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-737) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ce02b7a2c86b3c41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:737 (mpack: mpack_node_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-737) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

- [`document\binary\mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5807)

  Возвращает значение double узла. Базовое значение может быть integer float или double; значение преобразуется в double.

  **Форма вызова [`mpack_node_double`](../../docs/core_catalog/bindings/document.lm2#L5807):**

  ```lm2
  document\binary\mpack\mpack_node_double(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение очень большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-node.c:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2173)

  Источник: [mpack-node.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-831) · [Адаптер LMX: document.lm2:5800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800) · [mpack-node.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-840) · [Адаптер LMX: document.lm2:5800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6aac51c75d0f5278).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:840 (mpack: mpack_node_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-840) · [Адаптер LMX: document.lm2:5800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)

- [`document\binary\mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5814)

  Возвращает значение double узла. Базовое значение должно быть float или double, а не integer. Это гарантирует отсутствие потери точности.

  **Форма вызова [`mpack_node_double_strict`](../../docs/core_catalog/bindings/document.lm2#L5814):**

  ```lm2
  document\binary\mpack\mpack_node_double_strict(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является float или double.

  </details>

  **Реализация C:** [mpack-node.c:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2205)

  Источник: [mpack-node.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:5800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800) · [mpack-node.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:5800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6bb53feff265e377).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:860 (mpack: mpack_node_double_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-860) · [Адаптер LMX: document.lm2:5800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5800)

- [`document\binary\mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5825)

  Возвращает значение float узла. Базовое значение может быть integer float или double; значение преобразуется в float.

  **Форма вызова [`mpack_node_float`](../../docs/core_catalog/bindings/document.lm2#L5825):**

  ```lm2
  document\binary\mpack\mpack_node_float(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является integer float, double or.

  Примечание. Чтение double или большого integer с помощью этой function может привести к потере точности.

  </details>

  **Реализация C:** [mpack-node.c:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2148)

  Источник: [mpack-node.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-818) · [Адаптер LMX: document.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818) · [mpack-node.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_af0b15b7790bbe91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:827 (mpack: mpack_node_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)

- [`document\binary\mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5832)

  Возвращает значение float узла. Базовое значение должно быть float, а не double или integer. Это гарантирует отсутствие потери точности.

  **Форма вызова [`mpack_node_float_strict`](../../docs/core_catalog/bindings/document.lm2#L5832):**

  ```lm2
  document\binary\mpack\mpack_node_float_strict(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не float.

  </details>

  **Реализация C:** [mpack-node.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2192)

  Источник: [mpack-node.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-844) · [Адаптер LMX: document.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818) · [mpack-node.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-850) · [Адаптер LMX: document.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4b04ad0b331df716).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:850 (mpack: mpack_node_float_strict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-850) · [Адаптер LMX: document.lm2:5818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5818)

- [`document\binary\mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5853)

  Возвращает значение узла со знаком 16-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_i16`](../../docs/core_catalog/bindings/document.lm2#L5853):**

  ```lm2
  document\binary\mpack\mpack_node_i16(input_node)
  ```

  **Реализация C:** [mpack-node.c:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2039)

  Источник: [mpack-node.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-769) · [Адаптер LMX: document.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5846) · [mpack-node.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5846)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a7ed9dadfaab1940).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:773 (mpack: mpack_node_i16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-773) · [Адаптер LMX: document.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5846)

- [`document\binary\mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5864)

  Возвращает значение узла со знаком 32-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_i32`](../../docs/core_catalog/bindings/document.lm2#L5864):**

  ```lm2
  document\binary\mpack\mpack_node_i32(input_node)
  ```

  **Реализация C:** [mpack-node.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2071)

  Источник: [mpack-node.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-781) · [Адаптер LMX: document.lm2:5857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5857) · [mpack-node.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-785) · [Адаптер LMX: document.lm2:5857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5857)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7630c3d72d5f80c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:785 (mpack: mpack_node_i32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-785) · [Адаптер LMX: document.lm2:5857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5857)

- [`document\binary\mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5875)

  Возвращает значение узла со знаком 64-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_i64`](../../docs/core_catalog/bindings/document.lm2#L5875):**

  ```lm2
  document\binary\mpack\mpack_node_i64(input_node)
  ```

  **Реализация C:** [mpack-node.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2102)

  Источник: [mpack-node.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868) · [mpack-node.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_12a442d19496eb1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:797 (mpack: mpack_node_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-797) · [Адаптер LMX: document.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)

- [`document\binary\mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5898)

  Возвращает значение узла со знаком 8-bit. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_i8`](../../docs/core_catalog/bindings/document.lm2#L5898):**

  ```lm2
  document\binary\mpack\mpack_node_i8(input_node)
  ```

  **Реализация C:** [mpack-node.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2007)

  Источник: [mpack-node.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-757) · [Адаптер LMX: document.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885) · [mpack-node.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ae4c26f8b0f7656c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:761 (mpack: mpack_node_i8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)

- [`document\binary\mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5842)

  Возвращает значение int узла.

  **Форма вызова [`mpack_node_int`](../../docs/core_catalog/bindings/document.lm2#L5842):**

  ```lm2
  document\binary\mpack\mpack_node_int(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает ноль в случае возникновения ошибки.

  mpack_error_type Если узел не является integer type или не входит в диапазон int

  </details>

  **Реализация C:** [mpack-node.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2132)

  Источник: [mpack-node.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:5836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5836) · [mpack-node.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:5836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5836)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cd7a806da6e72490).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:815 (mpack: mpack_node_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:5836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5836)

- [`document\binary\mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3227)

  Возвращает true, если данная карта узла содержит ровно одну запись с заданным integer ключом.

  **Форма вызова [`mpack_node_map_contains_int`](../../docs/core_catalog/bindings/document.lm2#L3227):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_int(input_node input_num)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1884)

  Источник: [mpack-node.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1408) · [Адаптер LMX: document.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3219) · [mpack-node.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1418) · [Адаптер LMX: document.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3219)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_49d24221fa5ea29c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1418 (mpack: mpack_node_map_contains_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1418) · [Адаптер LMX: document.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3219)

- [`document\binary\mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3434)

  Возвращает true, если данная карта узла содержит ровно одну запись с данным integer ключом без знака.

  **Форма вызова [`mpack_node_map_contains_uint`](../../docs/core_catalog/bindings/document.lm2#L3434):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_uint(input_node input_num)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1888)

  Источник: [mpack-node.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1420) · [Адаптер LMX: document.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3426) · [mpack-node.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1430) · [Адаптер LMX: document.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3426)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cc8771a224cf82b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1430 (mpack: mpack_node_map_contains_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1430) · [Адаптер LMX: document.lm2:3426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3426)

- [`document\binary\mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3205)

  Возвращает узел значения в данной карте для данного integer ключа.

  **Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_int`](../../docs/core_catalog/bindings/document.lm2#L3205):**

  ```lm2
  document\binary\mpack\mpack_node_map_int(input_node input_num)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен существовать на карте. Используйте mpack_node_map_int_optional() для проверки дополнительных ключей.

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1850)

  Источник: [mpack-node.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1275) · [Адаптер LMX: document.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196) · [mpack-node.h:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1289) · [Адаптер LMX: document.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_267a029e11ae0277).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1289 (mpack: mpack_node_map_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1289) · [Адаптер LMX: document.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)

- [`document\binary\mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3215)

  Возвращает узел значения в данной карте для данного integer ключа или отсутствующий узел, если карта не содержит заданный ключ.

  **Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_int_optional`](../../docs/core_catalog/bindings/document.lm2#L3215):**

  ```lm2
  document\binary\mpack\mpack_node_map_int_optional(input_node input_num)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  см.: mpack_node_is_missing()

  </details>

  **Реализация C:** [mpack-node.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1854)

  Источник: [mpack-node.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1291) · [Адаптер LMX: document.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196) · [mpack-node.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1306) · [Адаптер LMX: document.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_14c75f56627f68b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1306 (mpack: mpack_node_map_int_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1306) · [Адаптер LMX: document.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3196)

- [`document\binary\mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3412)

  Возвращает узел значения в данной карте для данного integer ключа без знака.

  **Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_uint`](../../docs/core_catalog/bindings/document.lm2#L3412):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint(input_node input_num)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен существовать на карте. Используйте mpack_node_map_uint_optional() для проверки дополнительных ключей.

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1858)

  Источник: [mpack-node.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1308) · [Адаптер LMX: document.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403) · [mpack-node.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1322) · [Адаптер LMX: document.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_29dfc06e65708c01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1322 (mpack: mpack_node_map_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1322) · [Адаптер LMX: document.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)

- [`document\binary\mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3422)

  Возвращает узел значения в данной карте для данного integer ключа без знака или отсутствующий узел, если карта не содержит заданный ключ.

  **Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_uint_optional`](../../docs/core_catalog/bindings/document.lm2#L3422):**

  ```lm2
  document\binary\mpack\mpack_node_map_uint_optional(input_node input_num)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  см.: mpack_node_is_missing()

  </details>

  **Реализация C:** [mpack-node.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1862)

  Источник: [mpack-node.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1324) · [Адаптер LMX: document.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403) · [mpack-node.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_52ed19c92f1e2d73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1339 (mpack: mpack_node_map_uint_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:3403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3403)

- [`document\binary\mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L6111)

  Устарело.

  **Форма вызова [`mpack_node_print`](../../docs/core_catalog/bindings/document.lm2#L6111):**

  ```lm2
  document\binary\mpack\mpack_node_print(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_node_print_to_stdout().

  </details>

  **Реализация в заголовке:** [mpack-node.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  Источник: [mpack-node.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-675) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e76dfc26f5fe8800).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:680 (mpack: mpack_node_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3281)

  Преобразует узел в псевдо-string JSON для целей отладки, помещая результат в заданный buffer с нулевым знаком завершения.

  **Форма вызова [`mpack_node_print_to_buffer`](../../docs/core_catalog/bindings/document.lm2#L3281):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_buffer(input_node input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в buffer недостаточно места, результат будет усечен (но гарантированно будет иметь нулевое завершение).

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация C:** [mpack-node.c:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1370)

  Источник: [mpack-node.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-632) · [Адаптер LMX: document.lm2:3271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3271) · [mpack-node.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:3271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3271)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2851b6ad43af7e3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:642 (mpack: mpack_node_print_to_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:3271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3271)

- [`document\binary\mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3254)

  Преобразует узел в псевдо-JSON в целях отладки, вызывая заданный callback столько раз, сколько необходимо для вывода символьных данных.

  **Форма вызова [`mpack_node_print_to_callback`](../../docs/core_catalog/bindings/document.lm2#L3254):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_callback(input_node input_callback input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Никакой нуль-терминатор или конечная новая строка не будут записаны.

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация C:** [mpack-node.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1389)

  Источник: [mpack-node.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-644) · [Адаптер LMX: document.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3244) · [mpack-node.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3244)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3ba239ecef69a9a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:653 (mpack: mpack_node_print_to_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-653) · [Адаптер LMX: document.lm2:3244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3244)

- [`document\binary\mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3266)

  Преобразует узел в псевдо-JSON для целей отладки и печатает его в заданный файл.

  **Форма вызова [`mpack_node_print_to_file`](../../docs/core_catalog/bindings/document.lm2#L3266):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_file(input_node input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация C:** [mpack-node.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1401)

  Источник: [mpack-node.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3259) · [mpack-node.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3259)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2acf1e6dcb89e3d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:662 (mpack: mpack_node_print_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3259)

- [`document\binary\mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L6117)

  Преобразует узел в псевдо-JSON для целей отладки и аккуратно выводит его на стандартный вывод.

  **Форма вызова [`mpack_node_print_to_stdout`](../../docs/core_catalog/bindings/document.lm2#L6117):**

  ```lm2
  document\binary\mpack\mpack_node_print_to_stdout(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация в заголовке:** [mpack-node.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  Источник: [mpack-node.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-664) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_70c1eb797761d023).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:671 (mpack: mpack_node_print_to_stdout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6054)

  Возвращает значение double узла в виде необработанного uint64_t. Базовое значение должно быть double, а не float или integer.

  **Форма вызова [`mpack_node_raw_double`](../../docs/core_catalog/bindings/document.lm2#L6054):**

  ```lm2
  document\binary\mpack\mpack_node_raw_double(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является float или double.

  </details>

  **Реализация C:** [mpack-node.c:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2233)

  Источник: [mpack-node.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-874) · [Адаптер LMX: document.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047) · [mpack-node.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a819f082658d0cf9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:880 (mpack: mpack_node_raw_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)

- [`document\binary\mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6029)

  Возвращает значение float узла в виде необработанного uint32_t. Базовое значение должно быть float, а не double или integer.

  **Форма вызова [`mpack_node_raw_float`](../../docs/core_catalog/bindings/document.lm2#L6029):**

  ```lm2
  document\binary\mpack\mpack_node_raw_float(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не float.

  </details>

  **Реализация C:** [mpack-node.c:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2220)

  Источник: [mpack-node.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-864) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-870) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_20cdfb6b3cc0bdbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:870 (mpack: mpack_node_raw_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-870) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

- [`document\binary\mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L6012)

  Возвращает unsigned значение 16-bit узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_u16`](../../docs/core_catalog/bindings/document.lm2#L6012):**

  ```lm2
  document\binary\mpack\mpack_node_u16(input_node)
  ```

  **Реализация C:** [mpack-node.c:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2023)

  Источник: [mpack-node.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-763) · [Адаптер LMX: document.lm2:6005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6005) · [mpack-node.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6005)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_73c41ffaea13c991).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:767 (mpack: mpack_node_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6005)

- [`document\binary\mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L6043)

  Возвращает unsigned значение 32-bit узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_u32`](../../docs/core_catalog/bindings/document.lm2#L6043):**

  ```lm2
  document\binary\mpack\mpack_node_u32(input_node)
  ```

  **Реализация C:** [mpack-node.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2055)

  Источник: [mpack-node.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-775) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_73cc9837de91176b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:779 (mpack: mpack_node_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

- [`document\binary\mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L6061)

  Возвращает 64-битное unsigned значение узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_u64`](../../docs/core_catalog/bindings/document.lm2#L6061):**

  ```lm2
  document\binary\mpack\mpack_node_u64(input_node)
  ```

  **Реализация C:** [mpack-node.c:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2087)

  Источник: [mpack-node.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047) · [mpack-node.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-791) · [Адаптер LMX: document.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fa11fb96ebcf9c2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:791 (mpack: mpack_node_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-791) · [Адаптер LMX: document.lm2:6047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6047)

- [`document\binary\mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L6072)

  Возвращает 8-битное unsigned значение узла. Если этот узел несовместимого type, возникает `mpack_error_type` и возвращается ноль.

  **Форма вызова [`mpack_node_u8`](../../docs/core_catalog/bindings/document.lm2#L6072):**

  ```lm2
  document\binary\mpack\mpack_node_u8(input_node)
  ```

  **Реализация C:** [mpack-node.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1991)

  Источник: [mpack-node.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-751) · [Адаптер LMX: document.lm2:6065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6065) · [mpack-node.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-755) · [Адаптер LMX: document.lm2:6065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6065)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5e5a3dff5f1d9352).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:755 (mpack: mpack_node_u8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-755) · [Адаптер LMX: document.lm2:6065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6065)

- [`document\binary\mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L6001)

  Возвращает unsigned значение int узла.

  **Форма вызова [`mpack_node_uint`](../../docs/core_catalog/bindings/document.lm2#L6001):**

  ```lm2
  document\binary\mpack\mpack_node_uint(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает ноль в случае возникновения ошибки.

  mpack_error_type Если узел не является integer type или не помещается в диапазон unsigned значений int

  </details>

  **Реализация C:** [mpack-node.c:2117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2117)

  Источник: [mpack-node.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:5995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5995) · [mpack-node.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:5995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5995)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9b568e7f7aa5d815).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:806 (mpack: mpack_node_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:5995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5995)

- [`document\binary\mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L7125)

  Выполняет ручное преобразование сокращения необработанного битового представления 64 double. Это полезно для анализа двойных чисел на платформах, поддерживающих только числа с плавающей запятой (например, AVR).

  **Форма вызова [`mpack_shorten_raw_double_to_float`](../../docs/core_catalog/bindings/document.lm2#L7125):**

  ```lm2
  document\binary\mpack\mpack_shorten_raw_double_to_float(input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Мантисса усекается, а не округляется, а субнормальные числа устанавливаются в 0, поэтому это может быть не так точно, как реальное преобразование double в float.

  </details>

  **Реализация в заголовке:** [mpack-common.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118)

  Источник: [mpack-common.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-998) · [Адаптер LMX: document.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118) · [mpack-common.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_847b2dbd2ac695ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:1007 (mpack: mpack_shorten_raw_double_to_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-1007) · [Адаптер LMX: document.lm2:7118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7118)

- [`document\binary\mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L6371)

  **Форма вызова [`mpack_tag_bool`](../../docs/core_catalog/bindings/document.lm2#L6371):**

  ```lm2
  document\binary\mpack\mpack_tag_bool(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_bool().

  </details>

  **Реализация в заголовке:** [mpack-common.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

  Источник: [mpack-common.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-766) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366) · [mpack-common.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_caf86b5385a99251).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:767 (mpack: mpack_tag_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

- [`document\binary\mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6774)

  Получает boolean значение тега type bool. Тег должен иметь type @ref mpack_type_bool.

  **Форма вызова [`mpack_tag_bool_value`](../../docs/core_catalog/bindings/document.lm2#L6774):**

  ```lm2
  document\binary\mpack\mpack_tag_bool_value(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_bool`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  </details>

  **Реализация в заголовке:** [mpack-common.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768)

  Источник: [mpack-common.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768) · [mpack-common.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5d1fbdd6b9a35e90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:443 (mpack: mpack_tag_bool_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6768)

- [`document\binary\mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L2899)

  **Форма вызова [`mpack_tag_double`](../../docs/core_catalog/bindings/document.lm2#L2899):**

  ```lm2
  document\binary\mpack\mpack_tag_double(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_double().

  </details>

  **Реализация в заголовке:** [mpack-common.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894)

  Источник: [mpack-common.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894) · [mpack-common.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_62a311f8283fbbd0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:800 (mpack: mpack_tag_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-800) · [Адаптер LMX: document.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2894)

- [`document\binary\mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L2909)

  **Форма вызова [`mpack_tag_float`](../../docs/core_catalog/bindings/document.lm2#L2909):**

  ```lm2
  document\binary\mpack\mpack_tag_float(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_float().

  </details>

  **Реализация в заголовке:** [mpack-common.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:2904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904)

  Источник: [mpack-common.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-792) · [Адаптер LMX: document.lm2:2904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904) · [mpack-common.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:2904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f2a08b00038e367b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:793 (mpack: mpack_tag_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-793) · [Адаптер LMX: document.lm2:2904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2904)

- [`document\binary\mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2948)

  **Форма вызова [`mpack_tag_int`](../../docs/core_catalog/bindings/document.lm2#L2948):**

  ```lm2
  document\binary\mpack\mpack_tag_int(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_int().

  </details>

  **Реализация в заголовке:** [mpack-common.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

  Источник: [mpack-common.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-781) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943) · [mpack-common.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_4e55c5905d5c51a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:782 (mpack: mpack_tag_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

- [`document\binary\mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6744)

  Получает integer значение со знаком тега type int.

  **Форма вызова [`mpack_tag_int_value`](../../docs/core_catalog/bindings/document.lm2#L6744):**

  ```lm2
  document\binary\mpack\mpack_tag_int_value(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_int`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  предупреждение: это не преобразует подписанные и неподписанные теги! Положительное integer может храниться в теге как `mpack_type_int` или @ref mpack_type_uint. Сначала вы должны проверить type; это можно использовать только в том случае, если type `mpack_type_int`.

  см.: mpack_type_int

  </details>

  **Реализация в заголовке:** [mpack-common.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738)

  Источник: [mpack-common.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738) · [mpack-common.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3ba1f55bc3aebff7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:461 (mpack: mpack_tag_int_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-461) · [Адаптер LMX: document.lm2:6738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6738)

- [`document\binary\mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L6377)

  Создает тег bool.

  **Форма вызова [`mpack_tag_make_bool`](../../docs/core_catalog/bindings/document.lm2#L6377):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bool(input_value)
  ```

  **Реализация в заголовке:** [mpack-common.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

  Источник: [mpack-common.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366) · [mpack-common.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_dc4fb3e1a2c63181).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:306 (mpack: mpack_tag_make_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:6366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6366)

- [`document\binary\mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2954)

  Создает подписанный тег int.

  **Форма вызова [`mpack_tag_make_int`](../../docs/core_catalog/bindings/document.lm2#L2954):**

  ```lm2
  document\binary\mpack\mpack_tag_make_int(input_value)
  ```

  **Реализация в заголовке:** [mpack-common.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

  Источник: [mpack-common.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-329) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943) · [mpack-common.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_debd1056f7a2c2dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:330 (mpack: mpack_tag_make_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:2943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2943)

- [`document\binary\mpack_tag_make_raw_double`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_0c7a5455d2d7880a)

  Генерирует тег double из необработанного uint64_t.

  **Форма вызова `mpack_tag_make_raw_double`:** Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [mpack-common.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364) · [Описание LMX: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399)

  Источник: [mpack-common.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-363) · [Описание LMX: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399) · [mpack-common.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364) · [Описание LMX: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0c7a5455d2d7880a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:364 (mpack: mpack_tag_make_raw_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-364) · [Описание LMX: archives_mpack.lmx:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-399)

- [`document\binary\mpack_tag_make_raw_float`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_d228c55915d190b9)

  Генерирует тег float из необработанного uint32_t.

  **Форма вызова `mpack_tag_make_raw_float`:** Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация в заголовке:** [mpack-common.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350) · [Описание LMX: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400)

  Источник: [mpack-common.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-349) · [Описание LMX: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400) · [mpack-common.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350) · [Описание LMX: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d228c55915d190b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:350 (mpack: mpack_tag_make_raw_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-350) · [Описание LMX: archives_mpack.lmx:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-400)

- [`document\binary\mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L7135)

  Создает unsigned тег int.

  **Форма вызова [`mpack_tag_make_uint`](../../docs/core_catalog/bindings/document.lm2#L7135):**

  ```lm2
  document\binary\mpack\mpack_tag_make_uint(input_value)
  ```

  **Реализация в заголовке:** [mpack-common.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

  Источник: [mpack-common.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-337) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129) · [mpack-common.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0ad0428cfda1f04f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:338 (mpack: mpack_tag_make_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

- [`document\binary\mpack_tag_raw_double_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_69d5efcc0ccbab75)

  **Форма вызова `mpack_tag_raw_double_value`:** Результат: для объявления в скобках не определена цель

  **Реализация в заголовке:** [mpack-common.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521) · [Описание LMX: archives_mpack.lmx:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-407)

  Источник: [mpack-common.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521) · [Описание LMX: archives_mpack.lmx:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_69d5efcc0ccbab75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:521 (mpack: mpack_tag_raw_double_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-521) · [Описание LMX: archives_mpack.lmx:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-407)

- [`document\binary\mpack_tag_raw_float_value`](../../docs/core_catalog/bindings/help/archives_mpack.md#method-capi_035698215d372cec)

  **Форма вызова `mpack_tag_raw_float_value`:** Результат: для объявления в скобках не определена цель

  **Реализация в заголовке:** [mpack-common.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499) · [Описание LMX: archives_mpack.lmx:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-408)

  Источник: [mpack-common.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499) · [Описание LMX: archives_mpack.lmx:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-408)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_035698215d372cec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:499 (mpack: mpack_tag_raw_float_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-499) · [Описание LMX: archives_mpack.lmx:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_mpack.lmx&lang=ru#line-408)

- [`document\binary\mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L7140)

  **Форма вызова [`mpack_tag_uint`](../../docs/core_catalog/bindings/document.lm2#L7140):**

  ```lm2
  document\binary\mpack\mpack_tag_uint(input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_uint().

  </details>

  **Реализация в заголовке:** [mpack-common.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

  Источник: [mpack-common.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-786) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129) · [mpack-common.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0e5fb588f15ceb00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:787 (mpack: mpack_tag_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7129)

- [`document\binary\mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6824)

  Получает unsigned целое значение тега type uint.

  **Форма вызова [`mpack_tag_uint_value`](../../docs/core_catalog/bindings/document.lm2#L6824):**

  ```lm2
  document\binary\mpack\mpack_tag_uint_value(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_uint`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  предупреждение: это не преобразует подписанные и неподписанные теги! Положительное integer может храниться в теге как `mpack_type_int` или @ref mpack_type_uint. Сначала вы должны проверить type; это можно использовать только в том случае, если type `mpack_type_uint`.

  см.: mpack_type_uint

  </details>

  **Реализация в заголовке:** [mpack-common.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818)

  Источник: [mpack-common.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:6818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818) · [mpack-common.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7f439a9d3cd40603).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:479 (mpack: mpack_tag_uint_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-479) · [Адаптер LMX: document.lm2:6818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6818)

### Массивы, map и обход узлов

| Аргументы | Назначение и использование |
| --- | --- |
| `it` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `node`, `it`, `obj`, `value`, `tag`, `map`, `element`, `child` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `count`, `size`, `buffer`, `index`, `maxsize`, `length`, `bufsize`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |

- [`document\binary\cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L16210)

  Перемещает значение CBOR `it` на один элемент, пропуская контейнеры. В отличие от cbor_value_advance_fixed(), эту function можно вызвать для значения CBOR любого type. Однако, если type является контейнер (карта или array) или string с фрагментированной payload, эта function не будет выполняться за постоянное время и будет рекурсивно обращаться к самой себе (она будет выполняться за время O(n) для количества элементов или фрагментов и будет использовать memory O(n) для количества вложенных контейнеров).

  **Форма вызова [`cbor_value_advance`](../../docs/core_catalog/bindings/document.lm2#L16210):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance(input_it)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество рекурсий может быть ограничено во время компиляции, чтобы избежать исчерпания stack в системах с ограничениями.

  са: cbor_value_at_end(), cbor_value_advance_fixed(), cbor_value_enter_container(), cbor_value_leave_container()

  </details>

  **Реализация C:** [cborparser.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-506)

  Источник: [cborparser.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-492) · [cbor.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2937b388cc5104b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:366 (tinycbor: cbor_value_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

- [`document\binary\cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L16217)

  Перемещает значение CBOR `it` на одну позицию фиксированного размера. К type фиксированного размера относятся: integer, теги, простые type (включая boolean, нулевые и неопределенные значения) и type с плавающей запятой.

  **Форма вызова [`cbor_value_advance_fixed`](../../docs/core_catalog/bindings/document.lm2#L16217):**

  ```lm2
  document\binary\tinycbor\cbor_value_advance_fixed(input_it)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если type не имеет фиксированного размера, эта function имеет неопределенное поведение. Перед вызовом этой function код должен быть уверен, что текущий type является одним из type фиксированного размера. Эта function предусмотрена, поскольку она может гарантировать, что она выполняется за постоянное время (O(1)).

  Если вызывающая сторона не может определить, является ли type фиксированным или нет, вместо этого код может использовать function cbor_value_advance().

  са: cbor_value_at_end(), cbor_value_advance(), cbor_value_enter_container(), cbor_value_leave_container()

  </details>

  **Реализация C:** [cborparser.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-454)

  Источник: [cborparser.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-439) · [cbor.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_784ecb09187f3ec5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:365 (tinycbor: cbor_value_advance_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

- [`document\binary\cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L15920)

  Создает iterator CborValue, указывающий на первый элемент контейнера, представленный `it`, и сохраняет его в `recursed.`. object контейнера `it` необходимо сохранить и снова передать в cbor_value_leave_container(), чтобы продолжить обход этого контейнера.

  **Форма вызова [`cbor_value_enter_container`](../../docs/core_catalog/bindings/document.lm2#L15920):**

  ```lm2
  document\binary\tinycbor\cbor_value_enter_container(input_it input_recursed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  iterator `it` CborValue должен указывать на контейнер.

  са: cbor_value_is_container(), cbor_value_leave_container(), cbor_value_advance()

  </details>

  **Реализация C:** [cborparser.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-569)

  Источник: [cborparser.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-559) · [cbor.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-369) · [Адаптер LMX: document.lm2:15910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15910)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2c632f573490ee80).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:369 (tinycbor: cbor_value_enter_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-369) · [Адаптер LMX: document.lm2:15910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15910)

- [`document\binary\cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L16309)

  Карты и array

  **Форма вызова [`cbor_value_is_array`](../../docs/core_catalog/bindings/document.lm2#L16309):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_array(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-564) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_8f3aa4c4a6a23c81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:565 (tinycbor: cbor_value_is_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-565) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L16290)

  **Форма вызова [`cbor_value_is_container`](../../docs/core_catalog/bindings/document.lm2#L16290):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_container(input_it)
  ```

  **Реализация в заголовке:** [cbor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

  Источник: [cbor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_3aa2c0b16a842617).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:367 (tinycbor: cbor_value_is_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

- [`document\binary\cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L16353)

  **Форма вызова [`cbor_value_is_map`](../../docs/core_catalog/bindings/document.lm2#L16353):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_map(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_abfe3251c653b054).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:567 (tinycbor: cbor_value_is_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15762)

  Обновляет `it`, чтобы он указывал на следующий элемент после контейнера. Рекурсивный object \a должен указывать на элемент, полученный либо путем перемещения последнего элемента контейнера (через cbor_value_advance(), cbor_value_advance_fixed(), a, вложенный cbor_value_leave_container(), либо pointer \c next из cbor_value_copy_string() или cbor_value_dup_string()).

  **Форма вызова [`cbor_value_leave_container`](../../docs/core_catalog/bindings/document.lm2#L15762):**

  ```lm2
  document\binary\tinycbor\cbor_value_leave_container(input_it input_recursed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `it` и `recursed` должны быть точно такими же, как переданные в cbor_value_enter_container().

  са: cbor_value_enter_container(), cbor_value_at_end()

  </details>

  **Реализация C:** [cborparser.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-618)

  Источник: [cborparser.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-606) · [cbor.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:15751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15751)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_76f4677539275bad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:370 (tinycbor: cbor_value_leave_container)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:15751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15751)

- [`document\binary\cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L15848)

  Пытается найти значение в карте `map`, соответствующее записи текстовой string `string.`. Если iterator `value` не указывает на карту CBOR, поведение не определено, поэтому рекомендуется выполнить проверку с помощью `cbor_value_get_type` или \ref cbor_value_is_map.

  **Форма вызова [`cbor_value_map_find_value`](../../docs/core_catalog/bindings/document.lm2#L15848):**

  ```lm2
  document\binary\tinycbor\cbor_value_map_find_value(input_map input_string input_element)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если элемент найден, он сохраняется в `element.`. Если элемент, соответствующий ключу, не найден, `element` будет содержать элемент type \ref CborInvalidType. Сопоставление выполняется с помощью cbor_value_text_string_equals(), поэтому string с тегами также будут совпадать.

  Эта function имеет временную сложность O(n), где n — количество элементов на карте, которые необходимо найти. Кроме того, эта function требует O(n) memory в зависимости от количества вложенных контейнеров (карт или array), найденных в качестве элементов этой карты.

  са: cbor_value_is_valid(), cbor_value_text_string_equals(), cbor_value_advance()

  </details>

  **Реализация C:** [cborparser.c:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1402)

  Источник: [cborparser.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1384) · [cbor.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:15836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15836)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_1d91494299aeb24a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:596 (tinycbor: cbor_value_map_find_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:15836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15836)

- [`document\binary\cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15776)

  Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream `out`. Если возникает ошибка, эта function возвращает error code, аналогичный CborParsing.

  **Форма вызова [`cbor_value_to_pretty_advance`](../../docs/core_catalog/bindings/document.lm2#L15776):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance(input_out input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
  Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

  са: cbor_value_to_pretty(), cbor_value_to_pretty_stream(), cbor_value_to_json_advance()

  </details>

  **Реализация C:** [cborpretty_stdio.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-63)

  Источник: [cborpretty_stdio.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-51) · [cbor.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:15767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15767)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e28bd8f6a1c33db7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:711 (tinycbor: cbor_value_to_pretty_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-711) · [Адаптер LMX: document.lm2:15767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15767)

- [`document\binary\cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15791)

  Для следующего API требуется размещенная реализация C (используется FILE*).

  **Форма вызова [`cbor_value_to_pretty_advance_flags`](../../docs/core_catalog/bindings/document.lm2#L15791):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_advance_flags(input_out input_value input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream `out`. Если возникает ошибка, эта function возвращает error code, аналогичный CborParsing.

  Текстовым представлением можно управлять с помощью parameter `flags` (дополнительную информацию см. в разделе CborPrettyFlags).

  Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
  Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

  са: cbor_value_to_pretty_stream(), cbor_value_to_pretty(), cbor_value_to_json_advance()

  </details>

  **Реализация C:** [cborpretty_stdio.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-83)

  Источник: [cborpretty_stdio.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty_stdio.c&lang=ru#line-68) · [cbor.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-708) · [Адаптер LMX: document.lm2:15781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15781)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_4a8e7fb84e3628b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:710 (tinycbor: cbor_value_to_pretty_advance_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-710) · [Адаптер LMX: document.lm2:15781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15781)

- [`document\binary\cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L2277)

  **Форма вызова [`cmp_object_as_array`](../../docs/core_catalog/bindings/document.lm2#L2277):**

  ```lm2
  document\binary\cmp\cmp_object_as_array(input_obj input_size)
  ```

  **Реализация C:** [cmp.c:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3467)

  Источник: [cmp.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_a349d6df85ff3434).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:546 (cmp: cmp_object_as_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

- [`document\binary\cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L2289)

  **Форма вызова [`cmp_object_as_map`](../../docs/core_catalog/bindings/document.lm2#L2289):**

  ```lm2
  document\binary\cmp\cmp_object_as_map(input_obj input_size)
  ```

  **Реализация C:** [cmp.c:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3479)

  Источник: [cmp.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1b573a2e8fa7660f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:547 (cmp: cmp_object_as_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-547) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

- [`document\binary\cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L2405)

  **Форма вызова [`cmp_object_is_array`](../../docs/core_catalog/bindings/document.lm2#L2405):**

  ```lm2
  document\binary\cmp\cmp_object_is_array(input_obj)
  ```

  **Реализация C:** [cmp.c:3185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3185)

  Источник: [cmp.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_91b77528e98c2eed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:527 (cmp: cmp_object_is_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L2456)

  **Форма вызова [`cmp_object_is_map`](../../docs/core_catalog/bindings/document.lm2#L2456):**

  ```lm2
  document\binary\cmp\cmp_object_is_map(input_obj)
  ```

  **Реализация C:** [cmp.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3196)

  Источник: [cmp.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_21d879cc75dcaa27).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:528 (cmp: cmp_object_is_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3355)

  Возвращает узел данного array по заданному index. Если узел не является array, возникает `mpack_error_type` и возвращается нулевой узел. Если данный index выходит за пределы, возникает `mpack_error_data` и возвращается нулевой узел.

  **Форма вызова [`mpack_node_array_at`](../../docs/core_catalog/bindings/document.lm2#L3355):**

  ```lm2
  document\binary\mpack\mpack_node_array_at(input_node input_index)
  ```

  **Реализация C:** [mpack-node.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2347)

  Источник: [mpack-node.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1241) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345) · [mpack-node.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1247) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_79df40cf6e596f3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1247 (mpack: mpack_node_array_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1247) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

- [`document\binary\mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5972)

  Возвращает длину данного узла array. Вызывает mpack_error_type и возвращает 0, если данный узел не является array.

  **Форма вызова [`mpack_node_array_length`](../../docs/core_catalog/bindings/document.lm2#L5972):**

  ```lm2
  document\binary\mpack\mpack_node_array_length(input_node)
  ```

  **Реализация C:** [mpack-node.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2335)

  Источник: [mpack-node.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1235) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7dae45329ca425ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1239 (mpack: mpack_node_array_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1239) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

- [`document\binary\mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5784)

  Возвращает pointer на данные, содержащиеся в этом узле интервала.

  **Форма вызова [`mpack_node_bin_data`](../../docs/core_catalog/bindings/document.lm2#L5784):**

  ```lm2
  document\binary\mpack\mpack_node_bin_data(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pointer действителен, пока действительны данные, лежащие в основе дерева.

  Если этот узел не является контейнером, возникает `mpack_error_type` и возвращается `NULL`.

  </details>

  **Реализация C:** [mpack-node.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2313)

  Источник: [mpack-node.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1037) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778) · [mpack-node.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_93f14c8e733b5d77).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1045 (mpack: mpack_node_bin_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1045) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

- [`document\binary\mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5978)

  Возвращает количество byte в данном узле интервала.

  **Форма вызова [`mpack_node_bin_size`](../../docs/core_catalog/bindings/document.lm2#L5978):**

  ```lm2
  document\binary\mpack\mpack_node_bin_size(input_node)
  ```

  <a id="worked-capi_af3c39b2306fc97e"></a>
  **Пример на LMX · `mpack_node_bin_size`**

  Сравним результат `mpack_node_bin_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\binary\mpack\mpack_node_bin_size(givenNode)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает ноль, если дерево находится в состоянии ошибки.

  Если этот узел не является интервалом, возникает `mpack_error_type` и возвращается ноль.

  </details>

  **Реализация C:** [mpack-node.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2324)

  Источник: [mpack-node.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-974) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_af3c39b2306fc97e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:981 (mpack: mpack_node_bin_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

- [`document\binary\mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L6081)

  Проверяет, что данный узел содержит действительную string UTF-8 .

  **Форма вызова [`mpack_node_check_utf8`](../../docs/core_catalog/bindings/document.lm2#L6081):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если string недействительна, это сигнализирует об ошибке, которая приведет к тому, что последующие вызовы mpack_node_str() вернут NULL, а mpack_node_strlen() вернут ноль. Таким образом, вы можете проверить узел на наличие ошибок сразу после вызова этого или вы можете вызвать эти function, чтобы в любом случае использовать данные и проверить наличие ошибок позже.

  mpack_error_type Если этот узел не является string или не содержит допустимых function данных UTF-8.

  Node

  см.: mpack_node_str()
  см.: mpack_node_strlen()

  </details>

  **Реализация C:** [mpack-node.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1488)

  Источник: [mpack-node.c:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1484) · [mpack-node.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-923) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b2b9103f80b2e8fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:938 (mpack: mpack_node_check_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-938) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L6087)

  Проверяет, что данный узел содержит действительную string UTF-8  без byte NUL.

  **Форма вызова [`mpack_node_check_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L6087):**

  ```lm2
  document\binary\mpack\mpack_node_check_utf8_cstr(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом не проверяется наличие в string нулевого терминатора! Он только проверяет, может ли string быть безопасно представлена как C-string, путем добавления нулевого терминатора.
  (Если string уже содержит нуль-терминатор, это будет сигнализировать об ошибке.)

  Это выполняется автоматически другими вспомогательными function UTF-8 cstr. Вызовите это только в том случае, если вы собираетесь напрямую делать с данными что-то еще, но при этом хотите убедиться, что они будут действительными как string UTF-8 C.

  mpack_error_type Если этот узел не является string, не содержит допустимого UTF-8,
   или содержит byte NUL.

  см.: mpack_node_str()
  см.: mpack_node_strlen()
  см.: mpack_node_copy_utf8_cstr()
  см.: mpack_node_utf8_cstr_alloc()

  </details>

  **Реализация C:** [mpack-node.c:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1496)

  Источник: [mpack-node.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-940) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cb484e513fece29f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:961 (mpack: mpack_node_check_utf8_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3341)

  **Форма вызова [`mpack_node_child`](../../docs/core_catalog/bindings/document.lm2#L3341):**

  ```lm2
  document\binary\mpack\mpack_node_child(input_node input_child)
  ```

  **Реализация в заголовке:** [mpack-node.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3334)

  Источник: [mpack-node.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3334)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_00d8b877bd248087).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:284 (mpack: mpack_node_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-284) · [Адаптер LMX: document.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3334)

- [`document\binary\mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3320)

  Проверяет, что данный узел содержит string без byte NUL, копирует string в заданный buffer и добавляет нулевой признак завершения.

  **Форма вызова [`mpack_node_copy_cstr`](../../docs/core_catalog/bindings/document.lm2#L3320):**

  ```lm2
  document\binary\mpack\mpack_node_copy_cstr(input_node input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если этот узел не имеет строкового type, возникает `mpack_error_type`. Если string не подходит, выдается `mpack_error_data`.

  Если произойдет какая-либо ошибка, buffer будет содержать пустую string с нулевым завершением.

  </details>

  **Реализация C:** [mpack-node.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1555)

  Источник: [mpack-node.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1077) · [Адаптер LMX: document.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310) · [mpack-node.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1090) · [Адаптер LMX: document.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ffdfde5972b41143).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1090 (mpack: mpack_node_copy_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1090) · [Адаптер LMX: document.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)

- [`document\binary\mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3296)

  Копирует byte, содержащиеся в этом узле, в заданный buffer, возвращая количество byte в узле.

  **Результат:** Число byte в узле или ноль в случае возникновения ошибки.

  **Форма вызова [`mpack_node_copy_data`](../../docs/core_catalog/bindings/document.lm2#L3296):**

  ```lm2
  document\binary\mpack\mpack_node_copy_data(input_node input_buffer input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type Если этот узел не является type str, bin или ext mpack_error_too_big Если string не помещается в заданный buffer

  </details>

  **Реализация C:** [mpack-node.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1504)

  Источник: [mpack-node.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1047) · [Адаптер LMX: document.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285) · [mpack-node.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c8a4f37271c30ed7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1060 (mpack: mpack_node_copy_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1060) · [Адаптер LMX: document.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)

- [`document\binary\mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3306)

  Проверяет, что данный узел содержит действительную string UTF-8 , и копирует string в заданный buffer, возвращая количество byte в string.

  **Результат:** Число byte в узле или ноль в случае возникновения ошибки.

  **Форма вызова [`mpack_node_copy_utf8`](../../docs/core_catalog/bindings/document.lm2#L3306):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8(input_node input_buffer input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type Если этот узел не является string mpack_error_too_big Если string не помещается в заданный buffer

  </details>

  **Реализация C:** [mpack-node.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1529)

  Источник: [mpack-node.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1062) · [Адаптер LMX: document.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285) · [mpack-node.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1075) · [Адаптер LMX: document.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8f9c982eb98e40a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1075 (mpack: mpack_node_copy_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1075) · [Адаптер LMX: document.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3285)

- [`document\binary\mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3329)

  Проверяет, что данный узел содержит действительную string UTF-8  без byte NUL, копирует string в заданный buffer и добавляет нулевой признак завершения.

  **Форма вызова [`mpack_node_copy_utf8_cstr`](../../docs/core_catalog/bindings/document.lm2#L3329):**

  ```lm2
  document\binary\mpack\mpack_node_copy_utf8_cstr(input_node input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если этот узел не имеет строкового type, возникает `mpack_error_type`. Если string не подходит, выдается `mpack_error_data`.

  Если произойдет какая-либо ошибка, buffer будет содержать пустую string с нулевым завершением.

  </details>

  **Реализация C:** [mpack-node.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1589)

  Источник: [mpack-node.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1092) · [Адаптер LMX: document.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310) · [mpack-node.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1105) · [Адаптер LMX: document.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_480aa80db5d7062f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1105 (mpack: mpack_node_copy_utf8_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1105) · [Адаптер LMX: document.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3310)

- [`document\binary\mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3382)

  Выделяет новую string с нулевым завершением с помощью MPACK_MALLOC() со string, содержащейся в этом узле.

  **Результат:** Выделенная string или NULL в случае возникновения ошибки.

  **Форма вызова [`mpack_node_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3382):**

  ```lm2
  document\binary\mpack\mpack_node_cstr_alloc(input_node input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

  mpack_error_type Если этот узел не является string или содержит byte NUL mpack_error_too_big Если размер string плюс нулевой знак-терминатор превышает заданный максимальный размер mpack_error_memory Если произошел сбой выделения

  </details>

  **Реализация C:** [mpack-node.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1654)

  Источник: [mpack-node.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1127) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373) · [mpack-node.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8d0c2fe08085358d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1144 (mpack: mpack_node_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1144) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

- [`document\binary\mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5790)

  Возвращает pointer на данные, содержащиеся в этом узле.

  **Форма вызова [`mpack_node_data`](../../docs/core_catalog/bindings/document.lm2#L5790):**

  ```lm2
  document\binary\mpack\mpack_node_data(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL возвращается.

  Примечание. string не завершаются нулем! Используйте одну из function cstr для получения string, завершающейся нулем.

  pointer действителен, пока действительны данные, лежащие в основе дерева.

  Если этот узел не принадлежит к str, bin или ext, возникает `mpack_error_type`, и
  см.: mpack_node_copy_cstr()
  см.: mpack_node_cstr_alloc()
  см.: mpack_node_utf8_cstr_alloc()

  </details>

  **Реализация C:** [mpack-node.c:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2297)

  Источник: [mpack-node.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1020) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778) · [mpack-node.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f4196c915908a2a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1035 (mpack: mpack_node_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

- [`document\binary\mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3390)

  Выделяет новый фрагмент данных с помощью MPACK_MALLOC() с byte, содержащимися в этом узле.

  **Результат:** Выделенные данные или NULL в случае возникновения ошибки.

  **Форма вызова [`mpack_node_data_alloc`](../../docs/core_catalog/bindings/document.lm2#L3390):**

  ```lm2
  document\binary\mpack\mpack_node_data_alloc(input_node input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделенные данные должны быть освобождены с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

  mpack_error_type Если этот узел не имеет type str, bin или ext mpack_error_too_big Если размер данных превышает заданный максимальный размер mpack_error_memory Если происходит сбой выделения

  </details>

  **Реализация C:** [mpack-node.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1624)

  Источник: [mpack-node.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1108) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373) · [mpack-node.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ccd7288e2051b7f7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1125 (mpack: mpack_node_data_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

- [`document\binary\mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L6022)

  Возвращает длину заданного узла str, bin или ext.

  **Форма вызова [`mpack_node_data_len`](../../docs/core_catalog/bindings/document.lm2#L6022):**

  ```lm2
  document\binary\mpack\mpack_node_data_len(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает ноль, если дерево находится в состоянии ошибки.

  Если этот узел не является строкой, bin или ext, возникает `mpack_error_type` и возвращается ноль.

  </details>

  **Реализация C:** [mpack-node.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2258)

  Источник: [mpack-node.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-983) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-991) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_20f98a896add7a56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:991 (mpack: mpack_node_data_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-991) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

- [`document\binary\mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3140)

  Ищет в заданном array string string, соответствующую данному узлу, и возвращает ее index.

  **Результат:** index совпавшей string или `count` в случае ошибки.

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum(node, fruits, COUNT);
  ```

  **Форма вызова [`mpack_node_enum`](../../docs/core_catalog/bindings/document.lm2#L3140):**

  ```lm2
  document\binary\mpack\mpack_node_enum(input_node input_strings input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если узел не соответствует ни одной из заданных string, помечается mpack_error_type. Используйте mpack_node_enum_optional(), если вы хотите разрешить значения, отличные от заданных string.

  Если возникает какая-либо ошибка или дерево находится в состоянии ошибки, возвращается `count`.

  Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

  </details>

  **Реализация C:** [mpack-node.c:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1927)

  Источник: [mpack-node.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1167) · [Адаптер LMX: document.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129) · [mpack-node.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_16ca5f6cda78d682).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1195 (mpack: mpack_node_enum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1195) · [Адаптер LMX: document.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)

- [`document\binary\mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3150)

  Ищет в заданном array string string, соответствующую данному узлу, возвращая его index или `count`, если ни одна string не соответствует.

  **Результат:** index совпавшей string или `count` в случае ошибки.

  **Пример из документации:**

  ```c
  typedef enum           { APPLE ,  BANANA ,  ORANGE , COUNT} fruit_t;
  const char* fruits[] = {"apple", "banana", "orange"};

  fruit_t fruit = (fruit_t)mpack_node_enum_optional(node, fruits, COUNT);
  ```

  **Форма вызова [`mpack_node_enum_optional`](../../docs/core_catalog/bindings/document.lm2#L3150):**

  ```lm2
  document\binary\mpack\mpack_node_enum_optional(input_node input_strings input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение не является string или не соответствует ни одной из заданных string, возвращается `count` и ошибка не помечается.

  Если возникает какая-либо ошибка или дерево находится в состоянии ошибки, возвращается `count`.

  Это можно использовать для быстрого анализа string в перечислении, когда значения перечисления находятся в диапазоне от 0 до `count`-1. . Если последнее значение в перечислении является специальным значением "count", его можно передать как счетчик, а return value можно привести непосредственно к type перечисления.

  </details>

  **Реализация C:** [mpack-node.c:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1901)

  Источник: [mpack-node.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1197) · [Адаптер LMX: document.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129) · [mpack-node.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1224) · [Адаптер LMX: document.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6f94fe316114a355).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1224 (mpack: mpack_node_enum_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1224) · [Адаптер LMX: document.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3129)

- [`document\binary\mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5908)

  Возвращает состояние ошибки дерева узла.

  **Форма вызова [`mpack_node_error`](../../docs/core_catalog/bindings/document.lm2#L5908):**

  ```lm2
  document\binary\mpack\mpack_node_error(input_node)
  ```

  **Реализация в заголовке:** [mpack-node.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902)

  Источник: [mpack-node.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:5902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902) · [mpack-node.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_530e32f60811d25b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:619 (mpack: mpack_node_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-619) · [Адаптер LMX: document.lm2:5902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5902)

- [`document\binary\mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5891)

  Возвращает type расширения данного узла ext.

  **Форма вызова [`mpack_node_exttype`](../../docs/core_catalog/bindings/document.lm2#L5891):**

  ```lm2
  document\binary\mpack\mpack_node_exttype(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает ноль, если дерево находится в состоянии ошибки.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-node.c:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2246)

  Источник: [mpack-node.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-964) · [Адаптер LMX: document.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885) · [mpack-node.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-971) · [Адаптер LMX: document.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_16da897cde454de5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:971 (mpack: mpack_node_exttype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-971) · [Адаптер LMX: document.lm2:5885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5885)

- [`document\binary\mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L6093)

  Проверяет, имеет ли данный узел type bool со значением false, в противном случае вызывает mpack_error_type.

  **Форма вызова [`mpack_node_false`](../../docs/core_catalog/bindings/document.lm2#L6093):**

  ```lm2
  document\binary\mpack\mpack_node_false(input_node)
  ```

  **Реализация C:** [mpack-node.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1986)

  Источник: [mpack-node.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-745) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-749) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_164f4814c9a716d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:749 (mpack: mpack_node_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-749) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3239)

  Помещает дерево узла в заданное состояние ошибки, вызывая callback ошибки, если он установлен.

  **Форма вызова [`mpack_node_flag_error`](../../docs/core_catalog/bindings/document.lm2#L3239):**

  ```lm2
  document\binary\mpack\mpack_node_flag_error(input_node input_error)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет вам помечать ошибки извне, например, если вы проверяете данные по мере их чтения.

  Если дерево уже находится в состоянии ошибки, этот вызов игнорируется и callback ошибки не вызывается.

  Различные function узла

  </details>

  **Реализация C:** [mpack-node.c:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1249)

  Источник: [mpack-node.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1245) · [mpack-node.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-604) · [Адаптер LMX: document.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3232)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_287311ae38ac5d6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:614 (mpack: mpack_node_flag_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-614) · [Адаптер LMX: document.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3232)

- [`document\binary\mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5955)

  Возвращает true, если данный handle узла указывает на отсутствующий узел; ложь в противном случае.

  **Форма вызова [`mpack_node_is_missing`](../../docs/core_catalog/bindings/document.lm2#L5955):**

  ```lm2
  document\binary\mpack\mpack_node_is_missing(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы убедиться, что узел отсутствует, и в противном случае отметить ошибку, используйте mpack_node_missing().

  </details>

  **Реализация C:** [mpack-node.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1948)

  Источник: [mpack-node.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-709) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942) · [mpack-node.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-715) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_80aa5a21cf072030).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:715 (mpack: mpack_node_is_missing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-715) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

- [`document\binary\mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5961)

  Возвращает true, если данный узел является нулевым узлом; ложь в противном случае.

  **Форма вызова [`mpack_node_is_nil`](../../docs/core_catalog/bindings/document.lm2#L5961):**

  ```lm2
  document\binary\mpack\mpack_node_is_nil(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы гарантировать, что узел равен нулю, и в противном случае пометить ошибку, используйте mpack_node_nil().

  </details>

  **Реализация C:** [mpack-node.c:1940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1940)

  Источник: [mpack-node.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-701) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942) · [mpack-node.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e215a315c702297c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:707 (mpack: mpack_node_is_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5942)

- [`document\binary\mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3124)

  Возвращает true, если данная карта узлов содержит ровно одну запись с заданным строковым ключом, завершающимся нулем.

  **Форма вызова [`mpack_node_map_contains_cstr`](../../docs/core_catalog/bindings/document.lm2#L3124):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_cstr(input_node input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1896)

  Источник: [mpack-node.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1444) · [Адаптер LMX: document.lm2:3116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3116) · [mpack-node.h:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1454) · [Адаптер LMX: document.lm2:3116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3116)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7aee2ef055431f3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1454 (mpack: mpack_node_map_contains_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1454) · [Адаптер LMX: document.lm2:3116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3116)

- [`document\binary\mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3191)

  Возвращает true, если данная карта узла содержит ровно одну запись с заданным строковым ключом.

  **Форма вызова [`mpack_node_map_contains_str`](../../docs/core_catalog/bindings/document.lm2#L3191):**

  ```lm2
  document\binary\mpack\mpack_node_map_contains_str(input_node input_str input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1892)

  Источник: [mpack-node.h:1432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1432) · [Адаптер LMX: document.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3181) · [mpack-node.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1442) · [Адаптер LMX: document.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3181)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9b48f7ccf16fea57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1442 (mpack: mpack_node_map_contains_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1442) · [Адаптер LMX: document.lm2:3181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3181)

- [`document\binary\mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L5985)

  Возвращает количество пар ключ/значение в данном узле карты. Вызывает mpack_error_type и возвращает 0, если данный узел не является картой.

  **Форма вызова [`mpack_node_map_count`](../../docs/core_catalog/bindings/document.lm2#L5985):**

  ```lm2
  document\binary\mpack\mpack_node_map_count(input_node)
  ```

  **Реализация C:** [mpack-node.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2364)

  Источник: [mpack-node.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1249) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1253) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e1688af0beb96e2f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1253 (mpack: mpack_node_map_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1253) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

- [`document\binary\mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3102)

  Возвращает узел значения в данной карте для заданного строкового ключа, завершающегося нулем.

  **Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_cstr`](../../docs/core_catalog/bindings/document.lm2#L3102):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr(input_node input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен существовать на карте. Используйте mpack_node_map_cstr_optional() для проверки дополнительных ключей.

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1874)

  Источник: [mpack-node.h:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1374) · [Адаптер LMX: document.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093) · [mpack-node.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1389) · [Адаптер LMX: document.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_62e5d3015c2fde2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1389 (mpack: mpack_node_map_cstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1389) · [Адаптер LMX: document.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

  <a id="scenario-data_mpack_record"></a>
  **Записать и прочитать запись MessagePack**

  Запишем имя и число попыток как бинарную таблицу MessagePack. После завершения записи построим дерево чтения и найдём значения по тем же строковым ключам.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/document.lm2"
  include: "../bindings/extensions/mpack.lm2"

  MpackRecord:
      return: int
      run:
          []char: nameKey := "name\0"
          []char: personName := "Ada\0"
          []char: retriesKey := "retries\0"
          document\binary\mpack\mpack_writer_t: writer
          document\binary\mpack\mpack_tree_t: tree
          @char: data := 0
          size_t: bytes := 0
          document\binary\mpack_writer_init_growable(@writer, @data, @bytes)
          document\binary\mpack_start_map(@writer, 2)
          document\binary\mpack_write_cstr(@writer, @nameKey[0])
          document\binary\mpack_write_cstr(@writer, @personName[0])
          document\binary\mpack_write_cstr(@writer, @retriesKey[0])
          document\binary\mpack_write_u32(@writer, 4)
          document\binary\mpack_finish_map(@writer)
          Standard\assert(document\binary\mpack_writer_destroy(@writer) = MpackNative\mpack_ok())
          Standard\assert(data != 0 && bytes > 0)
          document\binary\mpack_tree_init_data(@tree, data, bytes)
          document\binary\mpack_tree_parse(@tree)
          Standard\assert(document\binary\mpack_tree_error(@tree) = MpackNative\mpack_ok())
          document\binary\mpack\mpack_node_t: root := document\binary\mpack_tree_root(@tree)
          document\binary\mpack\mpack_node_t: name := document\binary\mpack_node_map_cstr(root, @nameKey[0])
          Standard\assert(document\binary\mpack_node_strlen(name) = 3)
          Standard\assert(Standard\memcmp(document\binary\mpack_node_str(name), "Ada", 3) = 0)
          Standard\assert(document\binary\mpack_node_u32(document\binary\mpack_node_map_cstr(root, @retriesKey[0])) = 4)
          Standard\assert(document\binary\mpack_tree_destroy(@tree) = MpackNative\mpack_ok())
          Standard\free(data)
          Standard\puts("record: Ada, retries: 4")
          return: 0
  ```

  Из восстановленной записи получаем имя Ada и число попыток 4. Сначала удаляем дерево, использующее исходный бинарный буфер, затем освобождаем сам буфер.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_mpack_record.lm3&lang=ru&ref=main#line-1)

- [`document\binary\mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3112)

  Возвращает узел значения в данной карте для заданного строкового ключа, завершающегося нулем, или отсутствующий узел, если карта не содержит заданный ключ.

  **Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_cstr_optional`](../../docs/core_catalog/bindings/document.lm2#L3112):**

  ```lm2
  document\binary\mpack\mpack_node_map_cstr_optional(input_node input_cstr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  см.: mpack_node_is_missing()

  </details>

  **Реализация C:** [mpack-node.c:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1879)

  Источник: [mpack-node.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1391) · [Адаптер LMX: document.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093) · [mpack-node.h:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1406) · [Адаптер LMX: document.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_5dbf72629ba11efd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1406 (mpack: mpack_node_map_cstr_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1406) · [Адаптер LMX: document.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3093)

- [`document\binary\mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3362)

  Возвращает ключевой узел на данной карте по заданному index.

  **Форма вызова [`mpack_node_map_key_at`](../../docs/core_catalog/bindings/document.lm2#L3362):**

  ```lm2
  document\binary\mpack\mpack_node_map_key_at(input_node input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае ошибки возвращается нулевой узел.

  mpack_error_type, если узел не является картой. mpack_error_data, если данный index выходит за пределы.

  </details>

  **Реализация C:** [mpack-node.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2394)

  Источник: [mpack-node.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1255) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345) · [mpack-node.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_50280feed42a49a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1263 (mpack: mpack_node_map_key_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1263) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

- [`document\binary\mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3166)

  Возвращает узел значения в данной карте для данного строкового ключа.

  **Результат:** Узел значения для данного ключа или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_str`](../../docs/core_catalog/bindings/document.lm2#L3166):**

  ```lm2
  document\binary\mpack\mpack_node_map_str(input_node input_str input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен существовать на карте. Используйте mpack_node_map_str_optional() для проверки дополнительных ключей.

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел не содержит ровно одну запись с данным ключом

  </details>

  **Реализация C:** [mpack-node.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1866)

  Источник: [mpack-node.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1341) · [Адаптер LMX: document.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155) · [mpack-node.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1355) · [Адаптер LMX: document.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_be5967df3d5709d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1355 (mpack: mpack_node_map_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1355) · [Адаптер LMX: document.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)

- [`document\binary\mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3177)

  Возвращает узел значения в данной карте для данного строкового ключа или отсутствующий узел, если карта не содержит заданный ключ.

  **Результат:** Узел значения для данного ключа или отсутствующий узел, если ключ не существует, или нулевой узел в случае ошибки.

  **Форма вызова [`mpack_node_map_str_optional`](../../docs/core_catalog/bindings/document.lm2#L3177):**

  ```lm2
  document\binary\mpack\mpack_node_map_str_optional(input_node input_str input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключ должен быть уникальным. Ошибка помечается, если узел имеет несколько записей с данным ключом.

  mpack_error_type Если узел не является картой mpack_error_data Если узел содержит более одной записи с данным ключом

  см.: mpack_node_is_missing()

  </details>

  **Реализация C:** [mpack-node.c:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1870)

  Источник: [mpack-node.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1357) · [Адаптер LMX: document.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155) · [mpack-node.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3bc6b4d00a11c600).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1372 (mpack: mpack_node_map_str_optional)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1372) · [Адаптер LMX: document.lm2:3155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3155)

- [`document\binary\mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3369)

  Возвращает узел значения на данной карте по заданному index.

  **Форма вызова [`mpack_node_map_value_at`](../../docs/core_catalog/bindings/document.lm2#L3369):**

  ```lm2
  document\binary\mpack\mpack_node_map_value_at(input_node input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В случае ошибки возвращается нулевой узел.

  mpack_error_type, если узел не является картой. mpack_error_data, если данный index выходит за пределы.

  </details>

  **Реализация C:** [mpack-node.c:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2398)

  Источник: [mpack-node.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1265) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345) · [mpack-node.h:1273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1273) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7e696fc0231a534e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1273 (mpack: mpack_node_map_value_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1273) · [Адаптер LMX: document.lm2:3345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3345)

- [`document\binary\mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L6099)

  Проверяет, что данный узел указывает на отсутствующий узел, в противном случае вызывает @ref mpack_error_type.

  **Форма вызова [`mpack_node_missing`](../../docs/core_catalog/bindings/document.lm2#L6099):**

  ```lm2
  document\binary\mpack\mpack_node_missing(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте mpack_node_is_missing(), чтобы узнать, отсутствует ли узел.

  </details>

  **Реализация C:** [mpack-node.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1963)

  Источник: [mpack-node.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-725) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2ac2e5d68a7d174d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:731 (mpack: mpack_node_missing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L6105)

  Проверяет, что данный узел имеет нулевой type, в противном случае вызывает `mpack_error_type`.

  **Форма вызова [`mpack_node_nil`](../../docs/core_catalog/bindings/document.lm2#L6105):**

  ```lm2
  document\binary\mpack\mpack_node_nil(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте mpack_node_is_nil(), чтобы узнать, равен ли узел нулю.

  </details>

  **Реализация C:** [mpack-node.c:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1956)

  Источник: [mpack-node.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_33554f47e6c5a28f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:723 (mpack: mpack_node_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5796)

  Возвращает pointer на данные, содержащиеся в этом узле, гарантируя, что узел является string.

  **Форма вызова [`mpack_node_str`](../../docs/core_catalog/bindings/document.lm2#L5796):**

  ```lm2
  document\binary\mpack\mpack_node_str(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: string не завершаются нулем! Используйте одну из function cstr для получения string, завершающейся нулем.

  pointer действителен, пока действительны данные, лежащие в основе дерева.

  Если этот узел не является string, возникает `mpack_error_type` и возвращается `NULL`.

  см.: mpack_node_copy_cstr()
  см.: mpack_node_cstr_alloc()
  см.: mpack_node_utf8_cstr_alloc()

  </details>

  **Реализация C:** [mpack-node.c:2285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2285)

  Источник: [mpack-node.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1003) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778) · [mpack-node.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1018) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_2a24971eefa6d957).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1018 (mpack: mpack_node_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1018) · [Адаптер LMX: document.lm2:5778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5778)

- [`document\binary\mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L5991)

  Возвращает длину в byte данного узла string. Это не включает нулевой терминатор.

  **Форма вызова [`mpack_node_strlen`](../../docs/core_catalog/bindings/document.lm2#L5991):**

  ```lm2
  document\binary\mpack\mpack_node_strlen(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает ноль, если дерево находится в состоянии ошибки.

  Если этот узел не является строкой, возникает `mpack_error_type` и возвращается ноль.

  </details>

  **Реализация C:** [mpack-node.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-2274)

  Источник: [mpack-node.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-993) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965) · [mpack-node.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f0d4c2e1e347c765).

  **По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1001 (mpack: mpack_node_strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:5965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5965)

- [`document\binary\mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5918)

  Возвращает тег, описывающий данный узел, или нулевой тег, если дерево находится в состоянии ошибки.

  **Форма вызова [`mpack_node_tag`](../../docs/core_catalog/bindings/document.lm2#L5918):**

  ```lm2
  document\binary\mpack\mpack_node_tag(input_node)
  ```

  **Реализация C:** [mpack-node.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1253)

  Источник: [mpack-node.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:5912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5912) · [mpack-node.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:5912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5912)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7656a7bc88de37c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:627 (mpack: mpack_node_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:5912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5912)

- [`document\binary\mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5928)

  Возвращает метку времени.

  **Форма вызова [`mpack_node_timestamp`](../../docs/core_catalog/bindings/document.lm2#L5928):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является меткой времени.

  function значений узла

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-node.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1429)

  Источник: [mpack-node.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1424) · [mpack-node.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:5922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5922)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_f6d20468db03edfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:892 (mpack: mpack_node_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-892) · [Адаптер LMX: document.lm2:5922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5922)

- [`document\binary\mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L6036)

  Возвращает дополнительные наносекунды метки времени.

  **Результат:** Отсчет наносекунд между 0 и 999,999,999  включительно.

  **Форма вызова [`mpack_node_timestamp_nanoseconds`](../../docs/core_catalog/bindings/document.lm2#L6036):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_nanoseconds(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является меткой времени.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-node.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1477)

  Источник: [mpack-node.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-903) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016) · [mpack-node.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-911) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_0a65e8900c78fc0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:911 (mpack: mpack_node_timestamp_nanoseconds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-911) · [Адаптер LMX: document.lm2:6016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6016)

- [`document\binary\mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5881)

  Возвращает (со знаком) секунды с момента 1970-01-01T00:00:00Z.

  **Форма вызова [`mpack_node_timestamp_seconds`](../../docs/core_catalog/bindings/document.lm2#L5881):**

  ```lm2
  document\binary\mpack\mpack_node_timestamp_seconds(input_node)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mpack_error_type, если базовое значение не является меткой времени.

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация C:** [mpack-node.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1473)

  Источник: [mpack-node.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-894) · [Адаптер LMX: document.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868) · [mpack-node.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-901) · [Адаптер LMX: document.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6aa02392b4941388).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:901 (mpack: mpack_node_timestamp_seconds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-901) · [Адаптер LMX: document.lm2:5868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5868)

- [`document\binary\mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L6123)

  Проверяет, имеет ли данный узел type bool со значением true, в противном случае вызывает mpack_error_type.

  **Форма вызова [`mpack_node_true`](../../docs/core_catalog/bindings/document.lm2#L6123):**

  ```lm2
  document\binary\mpack\mpack_node_true(input_node)
  ```

  **Реализация C:** [mpack-node.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1981)

  Источник: [mpack-node.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-739) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076) · [mpack-node.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-743) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_1fb98c999c4a5648).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:743 (mpack: mpack_node_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-743) · [Адаптер LMX: document.lm2:6076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6076)

- [`document\binary\mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5938)

  Возвращает type узла.

  **Форма вызова [`mpack_node_type`](../../docs/core_catalog/bindings/document.lm2#L5938):**

  ```lm2
  document\binary\mpack\mpack_node_type(input_node)
  ```

  **Реализация C:** [mpack-node.c:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1934)

  Источник: [mpack-node.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-696) · [Адаптер LMX: document.lm2:5932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5932) · [mpack-node.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-699) · [Адаптер LMX: document.lm2:5932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5932)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7de0e2ff9825e9f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:699 (mpack: mpack_node_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-699) · [Адаптер LMX: document.lm2:5932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5932)

- [`document\binary\mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3398)

  Выделяет новую string с нулевым завершением с помощью MPACK_MALLOC() со string UTF-8 , содержащейся в этом узле.

  **Результат:** Выделенная string или NULL в случае возникновения ошибки.

  **Форма вызова [`mpack_node_utf8_cstr_alloc`](../../docs/core_catalog/bindings/document.lm2#L3398):**

  ```lm2
  document\binary\mpack\mpack_node_utf8_cstr_alloc(input_node input_maxsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделенная string должна быть освобождена с помощью MPACK_FREE() (или просто free(), если allocator MPack не был настроен).

  mpack_error_type Если этот узел не является string, он недействителен UTF-8,
  или содержит byte NUL mpack_error_too_big Если размер string плюс нулевой знак-терминатор превышает заданный максимальный размер mpack_error_memory Если произошел сбой выделения

  </details>

  **Реализация C:** [mpack-node.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.c&lang=ru#line-1691)

  Источник: [mpack-node.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373) · [mpack-node.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b23aef466c03bc40).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:1164 (mpack: mpack_node_utf8_cstr_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-1164) · [Адаптер LMX: document.lm2:3373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3373)

- [`document\binary\mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2919)

  **Форма вызова [`mpack_tag_array`](../../docs/core_catalog/bindings/document.lm2#L2919):**

  ```lm2
  document\binary\mpack\mpack_tag_array(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_array().

  </details>

  **Реализация в заголовке:** [mpack-common.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

  Источник: [mpack-common.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-805) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914) · [mpack-common.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ab0a9b87d158aeeb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:806 (mpack: mpack_tag_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-806) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

- [`document\binary\mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6784)

  Получает количество элементов в теге array.

  **Форма вызова [`mpack_tag_array_count`](../../docs/core_catalog/bindings/document.lm2#L6784):**

  ```lm2
  document\binary\mpack\mpack_tag_array_count(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_array`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  см.: mpack_type_array

  </details>

  **Реализация в заголовке:** [mpack-common.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  Источник: [mpack-common.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-528) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_16462462601c975c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:536 (mpack: mpack_tag_array_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

- [`document\binary\mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L7091)

  Создает тег array.

  **Форма вызова [`mpack_tag_make_array`](../../docs/core_catalog/bindings/document.lm2#L7091):**

  ```lm2
  document\binary\mpack\mpack_tag_make_array(input_count)
  ```

  **Реализация в заголовке:** [mpack-common.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

  Источник: [mpack-common.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085) · [mpack-common.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_25667c6f7a638ca4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:374 (mpack: mpack_tag_make_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

- [`document\binary\mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L7097)

  Создает тег карты.

  **Форма вызова [`mpack_tag_make_map`](../../docs/core_catalog/bindings/document.lm2#L7097):**

  ```lm2
  document\binary\mpack\mpack_tag_make_map(input_count)
  ```

  **Реализация в заголовке:** [mpack-common.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

  Источник: [mpack-common.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085) · [mpack-common.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fa7175142e48da1b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:382 (mpack: mpack_tag_make_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:7085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7085)

- [`document\binary\mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2924)

  **Форма вызова [`mpack_tag_map`](../../docs/core_catalog/bindings/document.lm2#L2924):**

  ```lm2
  document\binary\mpack\mpack_tag_map(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_map().

  </details>

  **Реализация в заголовке:** [mpack-common.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

  Источник: [mpack-common.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-810) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914) · [mpack-common.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_d8276d3be225a146).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:811 (mpack: mpack_tag_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-811) · [Адаптер LMX: document.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2914)

- [`document\binary\mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6808)

  Получает количество пар ключ-значение в теге карты.

  **Форма вызова [`mpack_tag_map_count`](../../docs/core_catalog/bindings/document.lm2#L6808):**

  ```lm2
  document\binary\mpack\mpack_tag_map_count(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_map`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  см.: mpack_type_map

  </details>

  **Реализация в заголовке:** [mpack-common.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  Источник: [mpack-common.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_20d93423fcb376bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Ассоциативный массив](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%81%D0%BE%D1%86%D0%B8%D0%B0%D1%82%D0%B8%D0%B2%D0%BD%D1%8B%D0%B9_%D0%BC%D0%B0%D1%81%D1%81%D0%B8%D0%B2) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:549 (mpack: mpack_tag_map_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

<a id="example-capi_16462462601c975c"></a>
#### Пример на LMX · `mpack_tag_array_count`

Прочитаем из MessagePack заголовок массива. Когда тип уже известен, по заголовку можно узнать число элементов до чтения их значений.

```lm2
HasThreeItems:
    @document\binary\mpack\mpack_tag_t: arrayTag
    return: int
    run:
        uint32_t: count := document\binary\mpack\mpack_tag_array_count(arrayTag)
        return: count = 3
```

Для массива из трёх значений проверка пройдёт независимо от размера каждого. Для заголовка строки нужен другой метод.

[`mpack_tag_array_count`](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_16462462601c975c) · [Исходные данные](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/archives_mpack.help.lm2#L60)

**Практические примеры**

- [Сохранить нулевой байт в бинарном значении](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#scenario-data_mpack_binary)
- [Записать и прочитать запись MessagePack](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#scenario-data_mpack_record)

### Строки и двоичные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `value`, `obj`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `length`, `buffer`, `buflen`, `next`, `size`, `result` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `type`, `exttype`, `string`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16239)

  **Форма вызова [`cbor_value_begin_string_iteration`](../../docs/core_catalog/bindings/document.lm2#L16239):**

  ```lm2
  document\binary\tinycbor\cbor_value_begin_string_iteration(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:16234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

  Источник: [cbor.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:16234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_aad7518bc060bdde).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:533 (tinycbor: cbor_value_begin_string_iteration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:16234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16234)

- [`document\binary\cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L16083)

  Вычисляет длину byte или текстовой string, на которую указывает `value`, и сохраняет ее в `len.`. Если iterator `value` не указывает на текстовую string или string byte, поведение не определено, поэтому проверка осуществляется с помощью \ref cbor_value_get_type, с помощью `cbor_value_is_text_string` или \ref. Рекомендуется cbor_value_is_byte_string.

  **Форма вызова [`cbor_value_calculate_string_length`](../../docs/core_catalog/bindings/document.lm2#L16083):**

  ```lm2
  document\binary\tinycbor\cbor_value_calculate_string_length(input_value input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function отличается от cbor_value_get_string_length() тем, что она вычисляет длину даже для string, отправленных частями. По этой причине эта function не может выполняться за постоянное время (она будет выполняться за время O(n) в зависимости от количества фрагментов). Он использует постоянную memory (O(1)).

  Примечание. На платформах с bit 32 эта function вернет состояние ошибки \ref CborErrorDataTooLarge, если stream указывает длину, которая слишком велика для размещения в bit 32.

  са: cbor_value_get_string_length(), cbor_value_copy_text_string(), cbor_value_copy_byte_string(), cbor_value_is_length_known()

  </details>

  **Реализация C:** [cborparser.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-954)

  Источник: [cborparser.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-936) · [cbor.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_096c8c82958c03c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:491 (tinycbor: cbor_value_calculate_string_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:16073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16073)

- [`document\binary\cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16148)

  **Форма вызова [`cbor_value_copy_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16148):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_byte_string(input_value input_buffer input_buflen input_next)
  ```

  **Реализация в заголовке:** [cbor.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:16136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16136)

  Источник: [cbor.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:16136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16136)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_05cab97bd7031e86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:499 (tinycbor: cbor_value_copy_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-499) · [Адаптер LMX: document.lm2:16136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16136)

- [`document\binary\cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L15937)

  **Форма вызова [`cbor_value_copy_text_string`](../../docs/core_catalog/bindings/document.lm2#L15937):**

  ```lm2
  document\binary\tinycbor\cbor_value_copy_text_string(input_value input_buffer input_buflen input_next)
  ```

  **Реализация в заголовке:** [cbor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:15925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15925)

  Источник: [cbor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:15925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15925)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_d0c93f6cd720fd8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:493 (tinycbor: cbor_value_copy_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-493) · [Адаптер LMX: document.lm2:15925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15925)

- [`document\binary\cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16057)

  **Форма вызова [`cbor_value_dup_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16057):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_byte_string(input_value input_buffer input_buflen input_next)
  ```

  **Реализация в заголовке:** [cbor.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:16046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16046)

  Источник: [cbor.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:16046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16046)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e9508f1d1f19ca9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:512 (tinycbor: cbor_value_dup_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:16046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16046)

- [`document\binary\cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L16041)

  **Форма вызова [`cbor_value_dup_text_string`](../../docs/core_catalog/bindings/document.lm2#L16041):**

  ```lm2
  document\binary\tinycbor\cbor_value_dup_text_string(input_value input_buffer input_buflen input_next)
  ```

  **Реализация в заголовке:** [cbor.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506) · [Адаптер LMX: document.lm2:16030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16030)

  Источник: [cbor.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506) · [Адаптер LMX: document.lm2:16030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16030)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_02b53f8dda3c1959).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:506 (tinycbor: cbor_value_dup_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-506) · [Адаптер LMX: document.lm2:16030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16030)

- [`document\binary\cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16321)

  Струны

  **Форма вызова [`cbor_value_is_byte_string`](../../docs/core_catalog/bindings/document.lm2#L16321):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_byte_string(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-467) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_a67b2cea9c83f642).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:468 (tinycbor: cbor_value_is_byte_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L16381)

  **Форма вызова [`cbor_value_is_text_string`](../../docs/core_catalog/bindings/document.lm2#L16381):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_text_string(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_ca664bb3647a78a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:470 (tinycbor: cbor_value_is_text_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-470) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L16401)

  **Форма вызова [`cbor_value_string_iteration_at_end`](../../docs/core_catalog/bindings/document.lm2#L16401):**

  ```lm2
  document\binary\tinycbor\cbor_value_string_iteration_at_end(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_015f229ff25f7b26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:526 (tinycbor: cbor_value_string_iteration_at_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L15864)

  Сравнивает запись `value` со string `string` и сохраняет результат в `result.`. Если значение отличается от `string` `result` , будет содержать `false.`.

  **Форма вызова [`cbor_value_text_string_equals`](../../docs/core_catalog/bindings/document.lm2#L15864):**

  ```lm2
  document\binary\tinycbor\cbor_value_text_string_equals(input_value input_string input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запись по адресу `value` может быть string с тегами. Если `value` не является string или string с тегами, результат сравнения будет ложным.

  CBOR требует, чтобы текстовые string были закодированы в UTF-8, , но эта function не проверяет соответствие ни string в stream, ни string `string`. Более того, сравнение выполняется при строгом сравнении кодовых точек без какой-либо нормализации Unicode.

  Эта function не может выполняться за постоянное время (она будет выполняться за время O(n) в зависимости от количества фрагментов). Для этого требуется постоянная memory (O(1)).

  са: cbor_value_skip_tag(), cbor_value_copy_text_string()

  </details>

  **Реализация C:** [cborparser.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1314)

  Источник: [cborparser.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-1296) · [cbor.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15853)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_71903a288229a3c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:562 (tinycbor: cbor_value_text_string_equals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:15853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15853)

- [`document\binary\cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L15439)

  Преобразует текущий type CBOR, на который указывает `value`, в его текстовое представление и записывает его в stream, вызывая `streamFunction.`. В случае возникновения ошибки эта function возвращает error code, аналогичный CborParsing.

  **Форма вызова [`cbor_value_to_pretty_stream`](../../docs/core_catalog/bindings/document.lm2#L15439):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty_stream(input_streamFunction input_token input_value input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Текстовым представлением можно управлять с помощью parameter `flags` (дополнительную информацию см. в разделе CborPrettyFlags).

  Если ошибок не произошло, эта function перемещает `value` к следующему элементу.
  Часто объединение текстового представления нескольких элементов можно выполнить путем добавления запятой к output stream между вызовами этой function.

  function `streamFunction` будет вызываться со значением `token` в качестве первого parameter и string format в стиле printf в качестве второго, с переменным количеством дополнительных parameter.

  са: cbor_value_to_pretty(), cbor_value_to_json_advance()

  </details>

  **Реализация C:** [cborpretty.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=ru#line-578)

  Источник: [cborpretty.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborpretty.c&lang=ru#line-558) · [cbor.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:15424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15424)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_2074081b3bf81f81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:706 (tinycbor: cbor_value_to_pretty_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:15424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15424)

- [`document\binary\cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L2283)

  **Форма вызова [`cmp_object_as_bin`](../../docs/core_catalog/bindings/document.lm2#L2283):**

  ```lm2
  document\binary\cmp\cmp_object_as_bin(input_obj input_size)
  ```

  **Реализация C:** [cmp.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3455)

  Источник: [cmp.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3f4e9f8a777e8c8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:545 (cmp: cmp_object_as_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

- [`document\binary\cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L2228)

  **Форма вызова [`cmp_object_as_ext`](../../docs/core_catalog/bindings/document.lm2#L2228):**

  ```lm2
  document\binary\cmp\cmp_object_as_ext(input_obj input_type input_size)
  ```

  **Реализация C:** [cmp.c:3491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3491)

  Источник: [cmp.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:2219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2219)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_099616cade140962).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:548 (cmp: cmp_object_as_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:2219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2219)

- [`document\binary\cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L2295)

  **Форма вызова [`cmp_object_as_str`](../../docs/core_catalog/bindings/document.lm2#L2295):**

  ```lm2
  document\binary\cmp\cmp_object_as_str(input_obj input_size)
  ```

  **Реализация C:** [cmp.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3442)

  Источник: [cmp.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-544) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_fa39518565586329).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:544 (cmp: cmp_object_as_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-544) · [Адаптер LMX: document.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2270)

- [`document\binary\cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L2410)

  **Форма вызова [`cmp_object_is_bin`](../../docs/core_catalog/bindings/document.lm2#L2410):**

  ```lm2
  document\binary\cmp\cmp_object_is_bin(input_obj)
  ```

  **Реализация C:** [cmp.c:3174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3174)

  Источник: [cmp.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_f72b4aa6c9a1cfce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:526 (cmp: cmp_object_is_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L2430)

  **Форма вызова [`cmp_object_is_ext`](../../docs/core_catalog/bindings/document.lm2#L2430):**

  ```lm2
  document\binary\cmp\cmp_object_is_ext(input_obj)
  ```

  **Реализация C:** [cmp.c:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3207)

  Источник: [cmp.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_01aefe347850432f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:529 (cmp: cmp_object_is_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L2476)

  **Форма вызова [`cmp_object_is_str`](../../docs/core_catalog/bindings/document.lm2#L2476):**

  ```lm2
  document\binary\cmp\cmp_object_is_str(input_obj)
  ```

  **Реализация C:** [cmp.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3162)

  Источник: [cmp.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-525) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_1ac5dff37f26a81e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:525 (cmp: cmp_object_is_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-525) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1312)

  **Форма вызова [`cmp_object_to_bin`](../../docs/core_catalog/bindings/document.lm2#L1312):**

  ```lm2
  document\binary\cmp\cmp_object_to_bin(input_ctx input_obj input_data input_buf_size)
  ```

  **Реализация C:** [cmp.c:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3536)

  Источник: [cmp.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1300)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_e546ee344773b4e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:551 (cmp: cmp_object_to_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1300)

- [`document\binary\cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1329)

  **Форма вызова [`cmp_object_to_str`](../../docs/core_catalog/bindings/document.lm2#L1329):**

  ```lm2
  document\binary\cmp\cmp_object_to_str(input_ctx input_obj input_data input_buf_size)
  ```

  **Реализация C:** [cmp.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3509)

  Источник: [cmp.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-550) · [Адаптер LMX: document.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1317)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_052002edec359ef7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:550 (cmp: cmp_object_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-550) · [Адаптер LMX: document.lm2:1317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1317)

- [`document\binary\mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2933)

  **Форма вызова [`mpack_tag_bin`](../../docs/core_catalog/bindings/document.lm2#L2933):**

  ```lm2
  document\binary\mpack\mpack_tag_bin(input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_bin().

  </details>

  **Реализация в заголовке:** [mpack-common.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

  Источник: [mpack-common.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-820) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928) · [mpack-common.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_45a6f9a1a3683af5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:821 (mpack: mpack_tag_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-821) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

- [`document\binary\mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6790)

  Получает длину в byte тега type bin.

  **Форма вызова [`mpack_tag_bin_length`](../../docs/core_catalog/bindings/document.lm2#L6790):**

  ```lm2
  document\binary\mpack\mpack_tag_bin_length(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_bin`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  см.: mpack_type_bin

  </details>

  **Реализация в заголовке:** [mpack-common.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  Источник: [mpack-common.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_ddda060de90c8e35).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:575 (mpack: mpack_tag_bin_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

- [`document\binary\mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6796)

  Получает длину в byte тега type str, bin или ext.

  **Форма вызова [`mpack_tag_bytes`](../../docs/core_catalog/bindings/document.lm2#L6796):**

  ```lm2
  document\binary\mpack\mpack_tag_bytes(input_tag)
  ```

  <a id="worked-capi_11dc1d7811d71460"></a>
  **Пример на LMX · `mpack_tag_bytes`**

  Сравним результат `mpack_tag_bytes` с порогом 16, включая саму границу.

  ```lm2
  uint32_t: measured := document\binary\mpack\mpack_tag_bytes(tag)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_str`, @ref mpack_type_bin или `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  см.: mpack_type_str
  см.: mpack_type_bin
  см.: mpack_type_ext

  </details>

  **Реализация в заголовке:** [mpack-common.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  Источник: [mpack-common.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-612) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_11dc1d7811d71460).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:623 (mpack: mpack_tag_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-623) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

- [`document\binary\mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3075)

  **Форма вызова [`mpack_tag_ext`](../../docs/core_catalog/bindings/document.lm2#L3075):**

  ```lm2
  document\binary\mpack\mpack_tag_ext(input_exttype input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_ext().

  </details>

  **Реализация в заголовке:** [mpack-common.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:3068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068)

  Источник: [mpack-common.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-826) · [Адаптер LMX: document.lm2:3068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068) · [mpack-common.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:3068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cc52c2d0211f2529).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:827 (mpack: mpack_tag_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-827) · [Адаптер LMX: document.lm2:3068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3068)

- [`document\binary\mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6754)

  Получает type расширения (exttype) тега ext-type.

  **Форма вызова [`mpack_tag_ext_exttype`](../../docs/core_catalog/bindings/document.lm2#L6754):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_exttype(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  см.: mpack_type_ext

  </details>

  **Реализация в заголовке:** [mpack-common.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748)

  Источник: [mpack-common.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748) · [mpack-common.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_45c40b305d178bf6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:606 (mpack: mpack_tag_ext_exttype)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6748)

- [`document\binary\mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6802)

  Получает длину в byte тега type ext.

  **Форма вызова [`mpack_tag_ext_length`](../../docs/core_catalog/bindings/document.lm2#L6802):**

  ```lm2
  document\binary\mpack\mpack_tag_ext_length(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_ext`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  см.: mpack_type_ext

  </details>

  **Реализация в заголовке:** [mpack-common.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  Источник: [mpack-common.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-581) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_b413c11326296a00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:591 (mpack: mpack_tag_ext_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-591) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

- [`document\binary\mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L7107)

  Генерирует тег bin.

  **Форма вызова [`mpack_tag_make_bin`](../../docs/core_catalog/bindings/document.lm2#L7107):**

  ```lm2
  document\binary\mpack\mpack_tag_make_bin(input_length)
  ```

  **Реализация в заголовке:** [mpack-common.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

  Источник: [mpack-common.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101) · [mpack-common.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_6fa76d440c8a4648).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:398 (mpack: mpack_tag_make_bin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

- [`document\binary\mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3088)

  Создает тег ext.

  **Форма вызова [`mpack_tag_make_ext`](../../docs/core_catalog/bindings/document.lm2#L3088):**

  ```lm2
  document\binary\mpack\mpack_tag_make_ext(input_exttype input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: для этого требуется `MPACK_EXTENSIONS`.

  </details>

  **Реализация в заголовке:** [mpack-common.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080)

  Источник: [mpack-common.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080) · [mpack-common.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_e42ccc50ac8d0c5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:411 (mpack: mpack_tag_make_ext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:3080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3080)

- [`document\binary\mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L7113)

  Создает тег str.

  **Форма вызова [`mpack_tag_make_str`](../../docs/core_catalog/bindings/document.lm2#L7113):**

  ```lm2
  document\binary\mpack\mpack_tag_make_str(input_length)
  ```

  **Реализация в заголовке:** [mpack-common.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

  Источник: [mpack-common.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101) · [mpack-common.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9e5a20e66dc63617).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:390 (mpack: mpack_tag_make_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:7101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-7101)

- [`document\binary\mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2938)

  **Форма вызова [`mpack_tag_str`](../../docs/core_catalog/bindings/document.lm2#L2938):**

  ```lm2
  document\binary\mpack\mpack_tag_str(input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_str().

  </details>

  **Реализация в заголовке:** [mpack-common.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

  Источник: [mpack-common.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-815) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928) · [mpack-common.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_28f0124a4cd12f88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:816 (mpack: mpack_tag_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-816) · [Адаптер LMX: document.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2928)

- [`document\binary\mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6814)

  Получает длину в byte тега type str.

  **Форма вызова [`mpack_tag_str_length`](../../docs/core_catalog/bindings/document.lm2#L6814):**

  ```lm2
  document\binary\mpack\mpack_tag_str_length(input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это утверждает, что type тега — `mpack_type_str`. (Проверка не выполняется, если MPACK_DEBUG не установлен.)

  см.: mpack_type_str

  </details>

  **Реализация в заголовке:** [mpack-common.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  Источник: [mpack-common.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778) · [mpack-common.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_525e780db4f15c6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:562 (mpack: mpack_tag_str_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-562) · [Адаптер LMX: document.lm2:6778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6778)

- [`document\binary\mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L6311)

  Преобразует type MPack в string. Эта function возвращает пустую string, если MPACK_DEBUG не установлен.

  **Форма вызова [`mpack_type_to_string`](../../docs/core_catalog/bindings/document.lm2#L6311):**

  ```lm2
  document\binary\mpack\mpack_type_to_string(input_type)
  ```

  **Реализация C:** [mpack-common.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-52)

  Источник: [mpack-common.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6305) · [mpack-common.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6305)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_fc0210441f572c98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:214 (mpack: mpack_type_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6305)

### Типы, теги и пустые значения

| Аргументы | Назначение и использование |
| --- | --- |
| `it`, `ctx`, `tree`, `pUOutBuf` | Контекст кодирования/декодирования, reader/writer или текущая позиция обхода. Каждый объект продолжают операциями того формата, для которого он создан. |
| `obj`, `value`, `it`, `tag` | Узел, значение или тег формата. Итератор выбирает текущий элемент, а child/element задаёт вложенный элемент при обходе. |
| `buffer`, `buffer_size`, `out` | Индекс/число элементов контейнера либо буфер результата с длиной. next принимает позицию после прочитанной строки/значения в API TinyCBOR. |
| `data`, `uValue`, `prefix`, `prefix_size`, `limit`, `flags` | Строка/байты и их тип, код extension или семантический тег. Флаги и пределы выбирают представление и допустимый диапазон. |

- [`document\binary\UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L8735)

  Проверьте, пуст ли `UsefulBuf` или нет.

  **Результат:** 1, если он пуст, 0, если нет.

  "empty" `UsefulBuf`  — это тот, который имеет значение и может считаться установленным, но это значение имеет нулевую длину.  Он пуст, когда `len` равен нулю. Неважно, что такое `ptr`.

  Во многих случаях не требуется четко отличать `NULL` @ref UsefulBuf от пустого, и они могут иметь `ptr` `NULL`  и

  **Форма вызова [`UsefulBuf_IsEmpty`](../../docs/core_catalog/bindings/document.lm2#L8735):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmpty(input_UB)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  лен 0.  Однако если при использовании `UsefulBuf` необходимо провести различие, тогда `ptr` не должен быть `NULL`, когда @ref UsefulBuf считается пустым, но не `NULL.`.

  </details>

  **Реализация в заголовке:** [UsefulBuf.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1794) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

  Источник: [UsefulBuf.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725) · [UsefulBuf.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_240580e68d9c26ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:372 (qcbor: UsefulBuf_IsEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

- [`document\binary\UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8706)

  Проверьте, пуст ли `UsefulBufC` или нет.

  **Результат:** 1, если он пуст, 0, если нет.

  **Форма вызова [`UsefulBuf_IsEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8706):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1800) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

  Источник: [UsefulBuf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699) · [UsefulBuf.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_e14c215edcdfe043).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:382 (qcbor: UsefulBuf_IsEmptyC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

- [`document\binary\UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L8742)

  Проверьте, является ли `UsefulBuf` `NULLUsefulBuf` или нет.

  **Результат:** 1, если это `NULLUsefulBuf`, 0 , если нет.

  **Форма вызова [`UsefulBuf_IsNULL`](../../docs/core_catalog/bindings/document.lm2#L8742):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULL(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1782) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

  Источник: [UsefulBuf.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725) · [UsefulBuf.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_ff1bab28f9e7be11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:342 (qcbor: UsefulBuf_IsNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

- [`document\binary\UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L8713)

  Проверьте, является ли `UsefulBufC` `NULLUsefulBufC` или нет.

  **Результат:** 1, если это `NULLUsefulBufC`, 0 , если нет.

  **Форма вызова [`UsefulBuf_IsNULLC`](../../docs/core_catalog/bindings/document.lm2#L8713):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLC(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1788) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

  Источник: [UsefulBuf.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699) · [UsefulBuf.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_c1c0284a609bdf33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:352 (qcbor: UsefulBuf_IsNULLC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

- [`document\binary\UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L8749)

  Проверьте, является ли `UsefulBuf` `NULLUsefulBuf` или пустым.

  **Результат:** 1, если он `NULLUsefulBuf` или пустой, 0, если нет.

  **Форма вызова [`UsefulBuf_IsNULLOrEmpty`](../../docs/core_catalog/bindings/document.lm2#L8749):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1806) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

  Источник: [UsefulBuf.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725) · [UsefulBuf.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_d8e717f5f0a78fda).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:392 (qcbor: UsefulBuf_IsNULLOrEmpty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:8725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8725)

- [`document\binary\UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8720)

  Проверьте, является ли `UsefulBufC` `NULLUsefulBufC` или пустым.

  **Результат:** 1, если он `NULLUsefulBufC` или пустой, 0, если нет.

  **Форма вызова [`UsefulBuf_IsNULLOrEmptyC`](../../docs/core_catalog/bindings/document.lm2#L8720):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1812) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

  Источник: [UsefulBuf.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699) · [UsefulBuf.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_4958fcbcba68b184).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:402 (qcbor: UsefulBuf_IsNULLOrEmptyC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-402) · [Адаптер LMX: document.lm2:8699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8699)

- [`document\binary\UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L9012)

  Найдите первый byte, который не является конкретным значением byte.

  **Результат:** offset первого byte, отличное от `uValue` или

  **Форма вызова [`UsefulBuf_IsValue`](../../docs/core_catalog/bindings/document.lm2#L9012):**

  ```lm2
  document\binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SIZE_MAX, если все byte равны `uValue.`.

  Обратите внимание, что в отличие от большинства function сравнения, 0 не указывает на успешное сравнение, поэтому проверка на совпадение выглядит следующим образом:

  UsefulBuf_IsValue(...) == SIZE_MAX

  Если `UB` имеет значение NULL или пусто, совпадений нет и возвращается 0.

  Открытая function — см. UsefulBuf.h.

  </details>

  **Реализация C:** [UsefulBuf.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-113)

  Источник: [UsefulBuf.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-110) · [UsefulBuf.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-629) · [Адаптер LMX: document.lm2:9003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9003)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_740c9239e8013182).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:647 (qcbor: UsefulBuf_IsValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-647) · [Адаптер LMX: document.lm2:9003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9003)

- [`document\binary\UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14437)

  Возвращает 1, если buffer, переданный в UsefulOutBuf_Init(), был `NULL.`.

  **Результат:** 1, если buffer, переданный UsefulOutBuf_Init(), был `NULL.`

  Передача output buffer `NULL` функции UsefulOutBuf_Init() используется при простом вычислении длины закодированных данных.

  **Форма вызова [`UsefulOutBuf_IsBufferNULL`](../../docs/core_catalog/bindings/document.lm2#L14437):**

  ```lm2
  document\binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
  ```

  **Реализация в заголовке:** [UsefulBuf.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2260) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411)

  Источник: [UsefulBuf.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1301) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411) · [UsefulBuf.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1311) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_qcbor.ru.md#method-capi_18ecc524cbac5131).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: UsefulBuf.h:1311 (qcbor: UsefulOutBuf_IsBufferNULL)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1311) · [Адаптер LMX: document.lm2:14411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14411)

- [`document\binary\cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L16285)

  **Форма вызова [`cbor_value_at_end`](../../docs/core_catalog/bindings/document.lm2#L16285):**

  ```lm2
  document\binary\tinycbor\cbor_value_at_end(input_it)
  ```

  **Реализация в заголовке:** [cbor.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

  Источник: [cbor.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_1af0653482f65322).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:360 (tinycbor: cbor_value_at_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-360) · [Адаптер LMX: document.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16280)

- [`document\binary\cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L16348)

  **Форма вызова [`cbor_value_is_length_known`](../../docs/core_catalog/bindings/document.lm2#L16348):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_length_known(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_c1957140e474c03a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:453 (tinycbor: cbor_value_is_length_known)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-453) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L16364)

  Нулевой и неопределенный type

  **Форма вызова [`cbor_value_is_null`](../../docs/core_catalog/bindings/document.lm2#L16364):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_null(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_af63011461e99dd4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:385 (tinycbor: cbor_value_is_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16370)

  Простые type

  **Форма вызова [`cbor_value_is_simple_type`](../../docs/core_catalog/bindings/document.lm2#L16370):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_simple_type(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-400) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_ebcbf7e0173784de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:401 (tinycbor: cbor_value_is_simple_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L16376)

  Теги

  **Форма вызова [`cbor_value_is_tag`](../../docs/core_catalog/bindings/document.lm2#L16376):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_tag(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303) · [cbor.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_71b4abcc695ccfdd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:457 (tinycbor: cbor_value_is_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-457) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L16386)

  **Форма вызова [`cbor_value_is_undefined`](../../docs/core_catalog/bindings/document.lm2#L16386):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_undefined(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_c9809536c609ebe4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:387 (tinycbor: cbor_value_is_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L16396)

  **Форма вызова [`cbor_value_is_valid`](../../docs/core_catalog/bindings/document.lm2#L16396):**

  ```lm2
  document\binary\tinycbor\cbor_value_is_valid(input_value)
  ```

  **Реализация в заголовке:** [cbor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  Источник: [cbor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_e5d715e8e5b394f8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:379 (tinycbor: cbor_value_is_valid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:16303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16303)

- [`document\binary\cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L16223)

  const uint8_t *cbor_value_get_next_byte(const CborValue *it)

  **Форма вызова [`cbor_value_reparse`](../../docs/core_catalog/bindings/document.lm2#L16223):**

  ```lm2
  document\binary\tinycbor\cbor_value_reparse(input_it)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает pointer на следующий byte, который был бы декодирован, если бы этот object CborValue был расширен.

  Эта function полезна, если cbor_value_at_end() возвращает true для самого внешнего значения CborValue: возвращаемый pointer представляет собой первый byte данных, оставшихся в buffer, если таковой имеется. Код может решить, начинать ли декодирование нового stream данных CBOR с этой точки или анализировать некоторые другие данные, добавленные в тот же buffer.

  Эту function можно использовать даже после ошибки синтаксического анализа. Если это произошло, то эта function возвращает pointer на место, где произошла ошибка синтаксического анализа.
  Обратите внимание, что восстановление ошибок не является точным, и pointer может не указывать точный byte, содержащий неверные данные.

  Эта function имеет смысл только при использовании линейного buffer (то есть, когда parser инициализируется с помощью cbor_parser_init()). При использовании внешнего источника эта function может возвращать мусор; вместо этого обратитесь к самому внешнему источнику, чтобы узнать более подробную информацию о наличии дополнительных данных.

  са: cbor_value_at_end()

  </details>

  **Реализация C:** [cborparser.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-397)

  Источник: [cborparser.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-372) · [cbor.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_fe7dea9d4c6a1870).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:364 (tinycbor: cbor_value_reparse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

- [`document\binary\cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L16230)

  Перемещает значение CBOR `it` до тех пор, пока оно не перестанет указывать на тег. Если `it` уже не указывает на тег, то эта function возвращает его без изменений.

  **Форма вызова [`cbor_value_skip_tag`](../../docs/core_catalog/bindings/document.lm2#L16230):**

  ```lm2
  document\binary\tinycbor\cbor_value_skip_tag(input_it)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не работает за постоянное время: она будет работать за O(n), где n — количество тегов. Он использует постоянную memory (требования к memory O(1)).

  са: cbor_value_advance_fixed(), cbor_value_advance()

  </details>

  **Реализация C:** [cborparser.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-542)

  Источник: [cborparser.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-533) · [cbor.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-465) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_87b6c7149ae690cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:465 (tinycbor: cbor_value_skip_tag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-465) · [Адаптер LMX: document.lm2:16201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16201)

- [`document\binary\cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15803)

  **Форма вызова [`cbor_value_to_pretty`](../../docs/core_catalog/bindings/document.lm2#L15803):**

  ```lm2
  document\binary\tinycbor\cbor_value_to_pretty(input_out input_value)
  ```

  **Реализация в заголовке:** [cbor.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:15796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15796)

  Источник: [cbor.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:15796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15796)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_49b1d2618442d29d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:712 (tinycbor: cbor_value_to_pretty)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:15796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-15796)

- [`document\binary\cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L16163)

  Выполняет полную проверку, управляемую параметрами `flags`, stream CBOR, на который указывает `it`, и возвращает найденную ошибку. Если ошибка не обнаружена, возвращается CborNoError, и приложение может перебирать элементы с уверенностью, что во время анализа не возникнет никаких ошибок.

  **Форма вызова [`cbor_value_validate`](../../docs/core_catalog/bindings/document.lm2#L16163):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate(input_it input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `flags` — CborValidateBasic, результат должен быть таким же, как cbor_value_validate_basic().

  Эта function имеет те же требования к времени и memory, что и cbor_value_advance() и cbor_value_validate_basic().

  sa: CborValidationFlags, cbor_value_validate_basic(), cbor_value_advance()

  </details>

  **Реализация C:** [cborvalidation.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=ru#line-640)

  Источник: [cborvalidation.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborvalidation.c&lang=ru#line-626) · [cbor.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:16153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16153)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_d1d1b3736292a29c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:680 (tinycbor: cbor_value_validate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-680) · [Адаптер LMX: document.lm2:16153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16153)

- [`document\binary\cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L16267)

  Выполняет базовую проверку stream CBOR, на который указывает `it`, и возвращает найденную ошибку. Если ошибка не обнаружена, возвращается CborNoError, и приложение может перебирать элементы с уверенностью, что во время анализа не возникнет никаких других ошибок.

  **Форма вызова [`cbor_value_validate_basic`](../../docs/core_catalog/bindings/document.lm2#L16267):**

  ```lm2
  document\binary\tinycbor\cbor_value_validate_basic(input_it)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Базовая проверка проверяет:
  - отсутствие неопределенных byte дополнительной информации;
  - правильность формирования всех чисел, длин и простых значений;
  - содержимое string соответствует заявленным размерам;
  - array и карты содержат количество элементов, о которых они сообщают;

  Дополнительные проверки см. в cbor_value_validate().

  Эта function имеет те же требования к времени и memory, что и cbor_value_advance().

  са: cbor_value_validate(), cbor_value_advance()

  </details>

  **Реализация C:** [cborparser.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-433)

  Источник: [cborparser.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcborparser.c&lang=ru#line-414) · [cbor.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:16259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16259)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_tinycbor.ru.md#method-capi_f6842a0b06e031f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: CBOR (англ.)](https://en.wikipedia.org/wiki/CBOR) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cbor.h:358 (tinycbor: cbor_value_validate_basic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycbor%2Fsrc%2Fcbor.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:16259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-16259)

- [`document\binary\cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L2214)

  **Форма вызова [`cmp_object_as_char`](../../docs/core_catalog/bindings/document.lm2#L2214):**

  ```lm2
  document\binary\cmp\cmp_object_as_char(input_obj input_c)
  ```

  **Реализация C:** [cmp.c:3223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3223)

  Источник: [cmp.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:2206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2206)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b55fc75e15ec4e10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:531 (cmp: cmp_object_as_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-531) · [Адаптер LMX: document.lm2:2206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2206)

- [`document\binary\cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L2194)

  **Форма вызова [`cmp_object_as_long`](../../docs/core_catalog/bindings/document.lm2#L2194):**

  ```lm2
  document\binary\cmp\cmp_object_as_long(input_obj input_d)
  ```

  **Реализация C:** [cmp.c:3301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3301)

  Источник: [cmp.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_0fc31368ad0faa54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:534 (cmp: cmp_object_as_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:2186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2186)

- [`document\binary\cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L2168)

  **Форма вызова [`cmp_object_as_short`](../../docs/core_catalog/bindings/document.lm2#L2168):**

  ```lm2
  document\binary\cmp\cmp_object_as_short(input_obj input_s)
  ```

  **Реализация C:** [cmp.c:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3243)

  Источник: [cmp.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:2160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2160)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d654b1afb8f02b91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:532 (cmp: cmp_object_as_short)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:2160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2160)

- [`document\binary\cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L2328)

  **Форма вызова [`cmp_object_as_uchar`](../../docs/core_catalog/bindings/document.lm2#L2328):**

  ```lm2
  document\binary\cmp\cmp_object_as_uchar(input_obj input_c)
  ```

  **Реализация C:** [cmp.c:3343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3343)

  Источник: [cmp.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:2320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2320)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_3007fc834a02c3ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:536 (cmp: cmp_object_as_uchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:2320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2320)

- [`document\binary\cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L2315)

  **Форма вызова [`cmp_object_as_ulong`](../../docs/core_catalog/bindings/document.lm2#L2315):**

  ```lm2
  document\binary\cmp\cmp_object_as_ulong(input_obj input_u)
  ```

  **Реализация C:** [cmp.c:3385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3385)

  Источник: [cmp.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:2300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6d6babbc95cdf40b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:539 (cmp: cmp_object_as_ulong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-539) · [Адаптер LMX: document.lm2:2300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2300)

- [`document\binary\cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L2253)

  **Форма вызова [`cmp_object_as_ushort`](../../docs/core_catalog/bindings/document.lm2#L2253):**

  ```lm2
  document\binary\cmp\cmp_object_as_ushort(input_obj input_s)
  ```

  **Реализация C:** [cmp.c:3354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3354)

  Источник: [cmp.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2245)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6a6599d19c1ae86e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:537 (cmp: cmp_object_as_ushort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2245)

- [`document\binary\cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L2420)

  **Форма вызова [`cmp_object_is_char`](../../docs/core_catalog/bindings/document.lm2#L2420):**

  ```lm2
  document\binary\cmp\cmp_object_is_char(input_obj)
  ```

  **Реализация C:** [cmp.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3033)

  Источник: [cmp.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ad8d08967e7cc141).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:511 (cmp: cmp_object_is_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L2451)

  Проверьте тег type уже декодированного object MessagePack. Предикат принимает integer кодировки со знаком NEGATIVE_FIXNUM, SINT8, SINT16, SINT32  и SINT64. Он не считывает byte из stream и не преобразует сохраненное значение.

  **Результат:** true для пяти кодировок целых чисел со знаком, перечисленных выше; false для всех остальных тегов type, включая unsigned кодировки.

  **Пример использования C:**

  ```c
  cmp_object_t object = {0};
  object.type = CMP_TYPE_SINT32;
  object.as.s32 = 42;
  bool is_signed = cmp_object_is_long(&object); /* true */
  ```

  Перед чтением заполните все используемые поля объекта.

  **Форма вызова [`cmp_object_is_long`](../../docs/core_catalog/bindings/document.lm2#L2451):**

  ```lm2
  document\binary\cmp\cmp_object_is_long(input_obj)
  ```

  <a id="worked-capi_46221a274e9be8e1"></a>
  **Пример на LMX · `cmp_object_is_long`**

  Сохраним ответ `cmp_object_is_long` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := document\binary\cmp\cmp_object_is_long(obj)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [cmp.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3066)

  Источник: [cmp.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3066) · [cmp.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-514) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_46221a274e9be8e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:514 (cmp: cmp_object_is_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-514) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2461)

  **Форма вызова [`cmp_object_is_nil`](../../docs/core_catalog/bindings/document.lm2#L2461):**

  ```lm2
  document\binary\cmp\cmp_object_is_nil(input_obj)
  ```

  **Реализация C:** [cmp.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3148)

  Источник: [cmp.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-523) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_6a53fb22002fd686).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:523 (cmp: cmp_object_is_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-523) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L2466)

  **Форма вызова [`cmp_object_is_short`](../../docs/core_catalog/bindings/document.lm2#L2466):**

  ```lm2
  document\binary\cmp\cmp_object_is_short(input_obj)
  ```

  **Реализация C:** [cmp.c:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3043)

  Источник: [cmp.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_b1f5869b26b1c635).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:512 (cmp: cmp_object_is_short)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L2481)

  **Форма вызова [`cmp_object_is_uchar`](../../docs/core_catalog/bindings/document.lm2#L2481):**

  ```lm2
  document\binary\cmp\cmp_object_is_uchar(input_obj)
  ```

  **Реализация C:** [cmp.c:3083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3083)

  Источник: [cmp.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-516) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_7bba487c44e95017).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:516 (cmp: cmp_object_is_uchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-516) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L2496)

  **Форма вызова [`cmp_object_is_ulong`](../../docs/core_catalog/bindings/document.lm2#L2496):**

  ```lm2
  document\binary\cmp\cmp_object_is_ulong(input_obj)
  ```

  **Реализация C:** [cmp.c:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3117)

  Источник: [cmp.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_ff0157105cb8d1d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:519 (cmp: cmp_object_is_ulong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L2501)

  **Форма вызова [`cmp_object_is_ushort`](../../docs/core_catalog/bindings/document.lm2#L2501):**

  ```lm2
  document\binary\cmp\cmp_object_is_ushort(input_obj)
  ```

  **Реализация C:** [cmp.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-3093)

  Источник: [cmp.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_d1e4a15e0b84f446).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:517 (cmp: cmp_object_is_ushort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:2400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2400)

- [`document\binary\cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1245)

  Пропускает следующий object из серверной части. Если этот object является array или картой, эта function: - Если `obj` не `NULL`, заполните `obj` этим object - Установите для `ctx->error` значение `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Верните `false` В противном случае: - (Не трогайте `obj`) - Верните `true`

  **Форма вызова [`cmp_skip_object`](../../docs/core_catalog/bindings/document.lm2#L1245):**

  ```lm2
  document\binary\cmp\cmp_skip_object(input_ctx input_obj)
  ```

  **Реализация C:** [cmp.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2715)

  Источник: [cmp.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-326) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226) · [cmp.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_5b63fc542c28038f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:336 (cmp: cmp_skip_object)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

- [`document\binary\cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1256)

  Это похоже на `cmp_skip_object`, за исключением того, что он допускает плоские array и карты. Если при пропуске такого array или карты эта function встретит другой array/карту, она: - Если `obj` не `NULL`, заполните `obj` этим (вложенным) object - Установите для `ctx->error` значение `SKIP_DEPTH_LIMIT_EXCEEDED_ERROR` - Верните `false` В противном случае: - (Не трогайте `obj`) - Возврат `true`

  **Форма вызова [`cmp_skip_object_flat`](../../docs/core_catalog/bindings/document.lm2#L1256):**

  ```lm2
  document\binary\cmp\cmp_skip_object_flat(input_ctx input_obj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это может привести к тому, что ваше приложение потратит неограниченное количество времени на чтение вложенных structure данных.  Если вы полностью не доверяете источнику данных, вам следует использовать `cmp_skip_object`.

  </details>

  **Реализация C:** [cmp.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2773)

  Источник: [cmp.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226) · [cmp.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_493d9dc6212d2306).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:353 (cmp: cmp_skip_object_flat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1226)

- [`document\binary\cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1272)

  предупреждение: этот FUNCTION IS  устарел AND WILL BE REMOVED IN A FUTURE RELEASE

  **Форма вызова [`cmp_skip_object_limit`](../../docs/core_catalog/bindings/document.lm2#L1272):**

  ```lm2
  document\binary\cmp\cmp_skip_object_limit(input_ctx input_obj input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Без allocation невозможно отслеживать depth при переходе между elements.
  Например, array `[ [] [] [] [] [] [] [] [] [] [] ]` должен допускать пропуск
  через `cmp_skip_object_limit(&cmp, &obj, 2)`. Но без отслеживания depth между
  elements невозможно сбрасывать его после спуска в каждый element.

  Работает подобно `cmp_skip_object`, но допускает до `limit` уровней вложенности.
  Например, чтобы пропустить array, содержащий map, вызовите
  `cmp_skip_object_limit(ctx, &obj, 2)`. Вызов `cmp_skip_object(ctx, &obj)`
  действует подобно `cmp_skip_object_limit(ctx, &obj, 0)`.

  `limit` задаёт depth, а не breadth. Для array, содержащего два array по 3 strings,
  вызывается `cmp_skip_object_limit(ctx, &obj, 2)`. Для array, содержащего
  4 arrays по 1 string, вызывается тот же `cmp_skip_object_limit(ctx, &obj, 2)`.

  </details>

  **Реализация C:** [cmp.c:2941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2941)

  Источник: [cmp.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1261) · [cmp.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1261)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_9526864fafb9fcc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:386 (cmp: cmp_skip_object_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-1261)

- [`document\binary\cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2374)

  Это похоже на `cmp_skip_object`, за исключением того, что он постоянно пропускает вложенные structure данных.

  **Форма вызова [`cmp_skip_object_no_limit`](../../docs/core_catalog/bindings/document.lm2#L2374):**

  ```lm2
  document\binary\cmp\cmp_skip_object_no_limit(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это может привести к тому, что ваше приложение потратит неограниченное количество времени на чтение вложенных structure данных.  Если вы полностью не доверяете источнику данных, вам следует использовать `cmp_skip_object`.

  </details>

  **Реализация C:** [cmp.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.c&lang=ru#line-2864)

  Источник: [cmp.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-355) · [Адаптер LMX: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360) · [cmp.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_cmp.ru.md#method-capi_0db799b62e5aa7c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: cmp.h:363 (cmp: cmp_skip_object_no_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcmp%2Fcmp.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:2360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-2360)

- [`document\binary\mpack_node`](../../docs/core_catalog/bindings/document.lm2#L5102)

  внутренние function

  **Форма вызова [`mpack_node`](../../docs/core_catalog/bindings/document.lm2#L5102):**

  ```lm2
  document\binary\mpack\mpack_node(input_tree input_data)
  ```

  **Реализация в заголовке:** [mpack-node.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093)

  Источник: [mpack-node.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093) · [mpack-node.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_9ba97b3760a75dc0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:277 (mpack: mpack_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:5093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-5093)

- [`document\binary\mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L6217)

  Сравнивает два тега с произвольным фиксированным порядком. Возвращает 0, если теги равны, отрицательное integer, если левое идет раньше правого, или положительное integer в противном случае.

  **Форма вызова [`mpack_tag_cmp`](../../docs/core_catalog/bindings/document.lm2#L6217):**

  ```lm2
  document\binary\mpack\mpack_tag_cmp(input_left input_right)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: сохранение порядка в разных версиях MPack не гарантируется; не полагайтесь на него в постоянных данных.

  предупреждение: числа с плавающей запятой сравниваются побитово, без использования operator языка ==. Это означает, что NaN с совпадающим представлением будут сравниваться равными.
  Такое поведение подлежит обсуждению; см. комментарии в определении mpack_tag_cmp().

  См. mpack_tag_equal() для получения дополнительной информации о том, когда теги считаются равными.

  </details>

  **Реализация C:** [mpack-common.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-80)

  Источник: [mpack-common.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-652) · [Адаптер LMX: document.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6208) · [mpack-common.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-666) · [Адаптер LMX: document.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6208)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_bbc083addf5f7e75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:666 (mpack: mpack_tag_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-666) · [Адаптер LMX: document.lm2:6208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6208)

- [`document\binary\mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3448)

  Генерирует описание string отладки данного тега в указанный buffer.

  **Форма вызова [`mpack_tag_debug_describe`](../../docs/core_catalog/bindings/document.lm2#L3448):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_describe(input_tag input_buffer input_buffer_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  </details>

  **Реализация C:** [mpack-common.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-345)

  Источник: [mpack-common.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-701) · [Адаптер LMX: document.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3439) · [mpack-common.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3439)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_a667dfe9e86dceb4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:707 (mpack: mpack_tag_debug_describe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-707) · [Адаптер LMX: document.lm2:3439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3439)

- [`document\binary\mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3466)

  Генерирует JSON-описание отладки данного тега в заданный buffer.

  **Форма вызова [`mpack_tag_debug_pseudo_json`](../../docs/core_catalog/bindings/document.lm2#L3466):**

  ```lm2
  document\binary\mpack\mpack_tag_debug_pseudo_json(input_tag input_buffer input_buffer_size input_prefix input_prefix_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это доступно только в режиме отладки и только если доступен stdio (поскольку он использует snprintf()). Это строго для целей отладки.

  Префикс используется для печати первых нескольких шестнадцатеричных byte type bin или ext. Передайте NULL, если не бин или доб.

  </details>

  **Реализация C:** [mpack-common.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.c&lang=ru#line-278)

  Источник: [mpack-common.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-689) · [Адаптер LMX: document.lm2:3453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3453) · [mpack-common.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-698) · [Адаптер LMX: document.lm2:3453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3453)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_cf9a7b54e64b30b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:698 (mpack: mpack_tag_debug_pseudo_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-698) · [Адаптер LMX: document.lm2:3453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-3453)

- [`document\binary\mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L6230)

  Сравнивает два тега на равенство. Теги считаются равными, если type совместимы и значения (для несоставных type) равны.

  **Форма вызова [`mpack_tag_equal`](../../docs/core_catalog/bindings/document.lm2#L6230):**

  ```lm2
  document\binary\mpack\mpack_tag_equal(input_left input_right)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ширина field переменной ширины игнорируется (и фактически не сохраняется в теге), а положительные числа в integer со знаком считаются равными своим unsigned аналогам. Так, например, значение 1, сохраненное как положительный фиксинт, равно значению 1, сохраненному в 64-битном integer field без знака.

  "extension type" object расширения считается частью значения и должен точно совпадать.

  предупреждение: числа с плавающей запятой сравниваются побитово, без использования operator языка ==. Это означает, что NaN с совпадающим представлением будут сравниваться равными.
  Такое поведение подлежит обсуждению; см. комментарии в определении mpack_tag_cmp().

  </details>

  **Реализация в заголовке:** [mpack-common.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684) · [Адаптер LMX: document.lm2:6221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221)

  Источник: [mpack-common.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-668) · [Адаптер LMX: document.lm2:6221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221) · [mpack-common.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684) · [Адаптер LMX: document.lm2:6221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_8496173febf5ce3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:684 (mpack: mpack_tag_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-684) · [Адаптер LMX: document.lm2:6221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6221)

- [`document\binary\mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L6386)

  **Форма вызова [`mpack_tag_false`](../../docs/core_catalog/bindings/document.lm2#L6386):**

  ```lm2
  document\binary\mpack\mpack_tag_false()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_false().

  </details>

  **Реализация в заголовке:** [mpack-common.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  Источник: [mpack-common.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-776) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_3e3b359fa1ff6edb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:777 (mpack: mpack_tag_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-777) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

- [`document\binary\mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L6392)

  Создает тег bool со значением false.

  **Форма вызова [`mpack_tag_make_false`](../../docs/core_catalog/bindings/document.lm2#L6392):**

  ```lm2
  document\binary\mpack\mpack_tag_make_false()
  ```

  **Реализация в заголовке:** [mpack-common.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  Источник: [mpack-common.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_37ccd14beaa52601).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:322 (mpack: mpack_tag_make_false)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

- [`document\binary\mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L6398)

  Генерирует нулевой тег.

  **Форма вызова [`mpack_tag_make_nil`](../../docs/core_catalog/bindings/document.lm2#L6398):**

  ```lm2
  document\binary\mpack\mpack_tag_make_nil()
  ```

  **Реализация в заголовке:** [mpack-common.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  Источник: [mpack-common.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_c9bee7f0232b73dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:299 (mpack: mpack_tag_make_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

- [`document\binary\mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L6404)

  Создает тег bool со значением true.

  **Форма вызова [`mpack_tag_make_true`](../../docs/core_catalog/bindings/document.lm2#L6404):**

  ```lm2
  document\binary\mpack\mpack_tag_make_true()
  ```

  **Реализация в заголовке:** [mpack-common.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  Источник: [mpack-common.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_7dff2d38203a9da4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:314 (mpack: mpack_tag_make_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

- [`document\binary\mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L6409)

  **Форма вызова [`mpack_tag_nil`](../../docs/core_catalog/bindings/document.lm2#L6409):**

  ```lm2
  document\binary\mpack\mpack_tag_nil()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_nil().

  </details>

  **Реализация в заголовке:** [mpack-common.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  Источник: [mpack-common.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-761) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_697b1e7ee1fb1eb2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:762 (mpack: mpack_tag_nil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-762) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

- [`document\binary\mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L6414)

  **Форма вызова [`mpack_tag_true`](../../docs/core_catalog/bindings/document.lm2#L6414):**

  ```lm2
  document\binary\mpack\mpack_tag_true()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: переименован в mpack_tag_make_true().

  </details>

  **Реализация в заголовке:** [mpack-common.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  Источник: [mpack-common.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-771) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381) · [mpack-common.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_644e65908d26219e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:772 (mpack: mpack_tag_true)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-772) · [Адаптер LMX: document.lm2:6381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6381)

- [`document\binary\mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6764)

  Получает type тега.

  **Форма вызова [`mpack_tag_type`](../../docs/core_catalog/bindings/document.lm2#L6764):**

  ```lm2
  document\binary\mpack\mpack_tag_type(input_tag)
  ```

  **Реализация в заголовке:** [mpack-common.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758)

  Источник: [mpack-common.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-429) · [Адаптер LMX: document.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758) · [mpack-common.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_36bb2744bc542fe2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-common.h:432 (mpack: mpack_tag_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-common.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:6758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6758)

- [`document\binary\mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6872)

  **Форма вызова [`mpack_tree_missing_node`](../../docs/core_catalog/bindings/document.lm2#L6872):**

  ```lm2
  document\binary\mpack\mpack_tree_missing_node(input_tree)
  ```

  **Реализация в заголовке:** [mpack-node.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:6867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

  Источник: [mpack-node.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:6867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_40a8a008a7b13620).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:292 (mpack: mpack_tree_missing_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:6867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

- [`document\binary\mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6877)

  **Форма вызова [`mpack_tree_nil_node`](../../docs/core_catalog/bindings/document.lm2#L6877):**

  ```lm2
  document\binary\mpack\mpack_tree_nil_node(input_tree)
  ```

  **Реализация в заголовке:** [mpack-node.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:6867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

  Источник: [mpack-node.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:6867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_mpack.ru.md#method-capi_101e00d5a988acb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MessagePack (англ.)](https://en.wikipedia.org/wiki/MessagePack) · [Википедия: Сериализация](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: mpack-node.h:288 (mpack: mpack_tree_nil_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpack%2Fsrc%2Fmpack%2Fmpack-node.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:6867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-6867)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
