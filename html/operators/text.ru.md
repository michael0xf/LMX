# Текст

Текст — библиотеки Apache APR, Embedded Artistry libc, gb, LibWapcaplet, Ryū, SDL 3, stb, tiny-regex-c и utf8.h.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `text`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9250) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L1338) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3049) | Память, строки, контейнеры, файлы и системные службы. |
| Ryū | [Справка](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L7914) | Кратчайшая запись числа с плавающей точкой, восстанавливающая исходное значение, а также фиксированный и экспоненциальный форматы. |
| tiny-regex-c | [Справка](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L9328) | Сопоставление компактного подмножества регулярных выражений с возвратом позиции и длины совпадения. |
| LibWapcaplet | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3701) | Интернирование строк байтов в общей таблице со счётчиками ссылок: одинаковые строки используют одну запись. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L16) | Строки в пулах памяти, экранирование, разбиение и форматирование. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L8063) | Переносимые строковые функции, форматирование и преобразование UTF-8. |
| utf8.h | [Справка](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L11470) | Операции строк UTF-8 учитывают кодовую точку и число байтов её кодирования как отдельные величины. |

## Связанные группы

- [Шрифты](text-font.ru.md) — `text.font`.
- [Регулярные выражения](text-regex.ru.md) — `text.regex`.
- [Поиск в тексте](text-search.ru.md) — `text.search`.
- [Текст Unicode](text-unicode.ru.md) — `text.unicode`.

## Стандартные методы

### Поиск и преобразование текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text.compare`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L92) | `compare(first, second, order)` | Сравнить байтовые строки лексикографически и вернуть -1, 0 или 1. По умолчанию: `order` — `0`. |
| [`text.format`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L283) | `format(value, base)` | Записать точное целое в системе счисления с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text.indexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L47) | `indexOf(text, part, start, same)` | Найти первое вхождение байтовой подстроки с указанной позиции; вернуть -1 при отсутствии. По умолчанию: `start` — `0`, `same` — `0`. |
| [`text.lastIndexOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L57) | `lastIndexOf(text, part, start, same)` | Найти последнее вхождение байтовой подстроки не позже указанной позиции. По умолчанию: `start` — `length(text)`, `same` — `0`. |
| [`text.padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L203) | `padLeft(text, width, fill)` | Дополнить текст слева повторением заполнителя до заданной ширины. |
| [`text.padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L209) | `padRight(text, width, fill)` | Дополнить текст справа повторением заполнителя до заданной ширины. |
| [`text.parse`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L313) | `parse(text, base)` | Разобрать целую строку как точное знаковое целое с основанием от 2 до 36. По умолчанию: `base` — `10`. |
| [`text.removePrefix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L267) | `removePrefix(text, affix, same)` | Удалить один совпавший буквальный префикс. По умолчанию: `same` — `0`. |
| [`text.removeSuffix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L273) | `removeSuffix(text, affix, same)` | Удалить один совпавший буквальный суффикс. По умолчанию: `same` — `0`. |
| [`text.translate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L219) | `translate(text, from, to, same)` | Одновременно заменить байты по двум равным по длине алфавитам. По умолчанию: `same` — `0`. |
| [`text.trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L155) | `trim(text, chars, predicate, same)` | Удалить выбранные граничные символы с обоих концов текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text.trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L167) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста. По умолчанию: `predicate` — `0`, `same` — `0`. |
| [`text.trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx#L161) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста. По умолчанию: `predicate` — `0`, `same` — `0`. |

### Профили последовательностей и текста

| Метод | Форма | Действие |
| --- | --- | --- |
| [`text.cycle`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L106) (text) | `cycle(items, count, rejectNegative)` | Повторить текст заданное конечное число раз. По умолчанию: `rejectNegative` — `0`. |
| [`text.join`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L97) (text) | `join(parts, separator)` | Объединить текстовые части с заданным разделителем. |
| [`text.padLeft`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L86) (text) | `padLeft(text, width, fill)` | Дополнить текст слева до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text.padRight`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L89) (text) | `padRight(text, width, fill)` | Дополнить текст справа до заданной ширины; профиль предоставляет пробел по умолчанию. `fill` по умолчанию — один пробел. |
| [`text.trim`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L71) (text) | `trim(text, chars, predicate, same)` | Удалить выбранные символы с обоих концов текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text.trimEnd`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L77) (text) | `trimEnd(text, chars, predicate, same)` | Удалить выбранные символы в конце текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |
| [`text.trimStart`](../../docs/spec/patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx#L74) (text) | `trimStart(text, chars, predicate, same)` | Удалить выбранные символы в начале текста; профиль предоставляет пробельный набор по умолчанию. По умолчанию `chars` задаёт пробельные символы, `predicate` и `same` равны `0`. |

[Полные контракты методов](../../docs/core_catalog/core/inventory.lmx)

## Содержание

- [Строковые буферы и размеры](#purpose-storage)
- [Классы символов и регистр](#purpose-classification)
- [Сравнение и поиск](#purpose-comparison)
- [Копирование, соединение и изменение](#purpose-editing)
- [Разделение и разбор](#purpose-tokenization)
- [Форматирование и преобразование чисел](#purpose-format)
- [Кодировки и Unicode](#purpose-encoding)

<a id="purpose-storage"></a>
## Строковые буферы и размеры

Строковый буфер имеет длину и ёмкость; владеющая строка освобождает выделенную память. Интернирование объединяет равные строки в одной записи, а заимствованное представление зависит от исходного буфера.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `needle`, `prefix`, `haystack`, `suffix` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `slen`, `capacity`, `num_bytes`, `size` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `a`, `p`, `guid`, `pszGUID`, `cbGUID`, `pchGUID`, `size`, `capacity` | Аллокатор/пул, место строкового результата или GUID с буфером заданной ёмкости. Callback получает пользовательское pw при обходе интернированных строк. |

- [`text.GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8353)

  Получите строковое представление ASCII для данного SDL_GUID.

  **Форма вызова [`SDL_GUIDToString`](../../docs/core_catalog/bindings/text.lm2#L8353):**

  ```lm2
  text.sdl\GUIDToString(input_guid input_pszGUID input_cbGUID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать руководство в печатную string

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_StringToGUID

  </details>

  **Реализация C:** [SDL_guid.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=ru#line-24)

  Источник: [SDL_guid.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=ru#line-23) · [SDL_guid.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_guid.h&lang=ru#line-67) · [LMX adapter: text.lm2:8344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64fb8c7491bb3890).

  <a id="reading-method-capi_64fb8c7491bb3890"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8710)

  Сообщите предпочтительный языковой стандарт пользователя.

  **Результат:** завершенный array pointer локали NULL или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации. Это единственное выделение, которое следует освободить с помощью SDL_free(), когда оно больше не нужно.

  **Форма вызова [`SDL_GetPreferredLocales`](../../docs/core_catalog/bindings/text.lm2#L8710):**

  ```lm2
  text.sdl\GetPreferredLocales(input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемые string языка имеют format xx, где 'xx' — это спецификатор языка ISO-639
   (например, "en" для английского языка, "de" для немецкого языка и т. д.).
  string страны имеют format YY, где "YY" — это код страны ISO-3166  (например, "US" для США, "CA" для Канады и т. д.). Страна может быть NULL, если для них нет конкретных указаний (поэтому вы можете получить { "en", "US" } для американского английского, но { "en", NULL } означает «английский язык в общем»). Языковые string никогда не являются NULL, за исключением завершения array.

  Обратите внимание, что не все эти string являются символами 2; некоторые из них три и более.

  Возвращаемый список локалей находится в порядке предпочтений пользователя. Например, гражданин Германии, свободно владеющий английским языком US и знающий японский язык в достаточной степени, чтобы ориентироваться в Токио, может иметь такой список: { "de", "en_US",
  "jp", NULL }. Кто-то из Англии может предпочесть британский английский (где "color" пишется как "colour" и т. д.), но согласится на что-нибудь вроде этого: { "en_GB", "en", NULL }.

  Эта function возвращает NULL в случае ошибки, в том числе когда платформа вообще не предоставляет эту информацию.

  Это может быть вызов "slow", который должен запросить операционную систему. Лучше всего запросить это один раз и сохранить результаты. Однако этот список может измениться, обычно потому, что пользователь изменил системные настройки за пределами вашей программы; В этом случае SDL отправит событие SDL_EVENT_LOCALE_CHANGED, если это возможно, и вы можете вызвать эту function еще раз, чтобы получить обновленную копию предпочтительных локалей.

  thread-safe: эта function не является thread-safe.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_locale.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Flocale%2FSDL_locale.c&lang=ru#line-101)

  Источник: [SDL_locale.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_locale.h&lang=ru#line-66) · [LMX adapter: text.lm2:8702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8702) · [SDL_locale.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_locale.h&lang=ru#line-109) · [LMX adapter: text.lm2:8702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ce9f47b67ae0fb2).

  <a id="reading-method-capi_6ce9f47b67ae0fb2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8154)

  Преобразуйте string GUID в structure SDL_GUID.

  **Результат:** structure SDL_GUID.

  **Форма вызова [`SDL_StringToGUID`](../../docs/core_catalog/bindings/text.lm2#L8154):**

  ```lm2
  text.sdl\StringToGUID(input_pchGUID)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не выполняет проверку ошибок. Если этой function будет передана string, содержащая недопустимый GUID, function выполнится автоматически, но сгенерированный GUID не будет полезен.

  преобразовать строковую версию руководства в структуру

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GUIDToString

  </details>

  **Реализация C:** [SDL_guid.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=ru#line-69)

  Источник: [SDL_guid.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2FSDL_guid.c&lang=ru#line-68) · [SDL_guid.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_guid.h&lang=ru#line-82) · [LMX adapter: text.lm2:8147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9f475d96619e219).

  <a id="reading-method-capi_a9f475d96619e219"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\strlen`](../../docs/core_catalog/bindings/text.lm2#L8236)

  Это работает точно так же, как strlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в byte, исключая нулевой терминатор) `src`.

  **Форма вызова [`SDL_strlen`](../../docs/core_catalog/bindings/text.lm2#L8236):**

  ```lm2
  text.sdl\strlen(input_str)
  ```

  <a id="worked-capi_5e6e3e983070e685"></a>
  **Пример на LMX · `SDL_strlen`**

  Измерим строку C LMX перед копированием. Для завершающего нуля нужно выделить ещё один байт.

  ```lm2
  TitleStorage:
      const: title :@char
      return: size_t
      run:
          length :size_t text.sdl\strlen(title)
          return: length + 1
  ```

  Длина текста 3 байта, размер буфера 4 байта.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подсчитывает byte в `str`, исключая нулевой терминатор.

  Если вам нужна длина string UTF-8 , рассмотрите возможность использования SDL_utf8strlen().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strnlen
  са: SDL_utf8strlen
  са: SDL_utf8strnlen

  </details>

  **Реализация C:** [SDL_string.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-724)

  Источник: [SDL_stdinc.h:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3019) · [LMX adapter: text.lm2:8229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8229) · [SDL_stdinc.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3037) · [LMX adapter: text.lm2:8229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e6e3e983070e685).

  <a id="reading-method-capi_5e6e3e983070e685"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strlwr`](../../docs/core_catalog/bindings/text.lm2#L8683)

  Преобразовать string в нижний регистр.

  **Результат:** в эту function передан pointer `str`.

  **Форма вызова [`SDL_strlwr`](../../docs/core_catalog/bindings/text.lm2#L8683):**

  ```lm2
  text.sdl\strlwr(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'A' до 'Z' в нижний регистр.

  Эта function работает с string byte с нулевым завершением - даже если она имеет неверный формат UTF-8! - и преобразует символы ASCII от 'A' до 'Z' в их эквиваленты в нижнем регистре на месте, возвращая исходный pointer `str`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strupr

  </details>

  **Реализация C:** [SDL_string.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1057)

  Источник: [SDL_stdinc.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3233) · [LMX adapter: text.lm2:8676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8676) · [SDL_stdinc.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3252) · [LMX adapter: text.lm2:8676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ef971e09b8ea2b8).

  <a id="reading-method-capi_1ef971e09b8ea2b8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\strnlen`](../../docs/core_catalog/bindings/text.lm2#L8542)

  Это работает точно так же, как strnlen(), но не требует доступа к среде выполнения C.

  **Результат:** длина (в byte, исключая нулевой терминатор) `src`, но не более `maxlen`.

  **Форма вызова [`SDL_strnlen`](../../docs/core_catalog/bindings/text.lm2#L8542):**

  ```lm2
  text.sdl\strnlen(input_str input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считает максимум до `maxlen` byte в `str`, исключая нулевой терминатор.

  Если вам нужна длина string UTF-8 , рассмотрите возможность использования SDL_utf8strnlen().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlen
  са: SDL_utf8strlen
  са: SDL_utf8strnlen

  </details>

  **Реализация C:** [SDL_string.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-737)

  Источник: [SDL_stdinc.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3039) · [LMX adapter: text.lm2:8533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8533) · [SDL_stdinc.h:3061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3061) · [LMX adapter: text.lm2:8533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8533)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ba9a6cc0aff561f).

  <a id="reading-method-capi_9ba9a6cc0aff561f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strnstr`](../../docs/core_catalog/bindings/text.lm2#L8368)

  Найдите в string длиной до n byte первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strnstr`](../../docs/core_catalog/bindings/text.lm2#L8368):**

  ```lm2
  text.sdl\strnstr(input_haystack input_needle input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдена запрошенная подстрока или null terminator-терминатор, завершающий string, или будут проверены byte `maxlen`. Эту function можно использовать для string без нулевого терминатора.

  Обратите внимание, что при этом ищутся string _bytes_, а не _characters_, поэтому поиск неверных и неполных последовательностей UTF-8  разрешен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1105)

  Источник: [SDL_stdinc.h:3313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3313) · [LMX adapter: text.lm2:8358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8358) · [SDL_stdinc.h:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3334) · [LMX adapter: text.lm2:8358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8358)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87cd76834fe8600b).

  <a id="reading-method-capi_87cd76834fe8600b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8192)

  Ищет в string первое вхождение любого символа, содержащегося в наборе разрывов, и возвращает pointer из string на этот символ.

  **Результат:** pointer на местоположение в строке первого появления символа, присутствующего в наборе разрывов, или NULL, если он не найден.

  **Форма вызова [`SDL_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L8192):**

  ```lm2
  text.sdl\strpbrk(input_str input_breakset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2479)

  Источник: [SDL_stdinc.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3954) · [LMX adapter: text.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8180) · [SDL_stdinc.h:3970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3970) · [LMX adapter: text.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8af9146a5dc659b5).

  <a id="reading-method-capi_8af9146a5dc659b5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\strrev`](../../docs/core_catalog/bindings/text.lm2#L8690)

  Перевернуть содержимое string.

  **Результат:** `str`.

  **Форма вызова [`SDL_strrev`](../../docs/core_catalog/bindings/text.lm2#L8690):**

  ```lm2
  text.sdl\strrev(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это переворачивает string с нулевым завершением на месте. Меняется только содержимое string; null terminator-терминатор остается в конце перевернутой string.

  **предупреждение**: эта function меняет местами _bytes_ string, а не кодовые точки. Если `str` представляет собой string UTF-8  с кодовыми точками Unicode > 127, это приведет к порче строковых данных. Эту function следует использовать только для string, полностью состоящих из младших символов ASCII.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1029)

  Источник: [SDL_stdinc.h:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3191) · [LMX adapter: text.lm2:8676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8676) · [SDL_stdinc.h:3210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3210) · [LMX adapter: text.lm2:8676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02806256cc84c5fc).

  <a id="reading-method-capi_02806256cc84c5fc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strupr`](../../docs/core_catalog/bindings/text.lm2#L8697)

  Преобразовать string в верхний регистр.

  **Результат:** в эту function передан pointer `str`.

  **Форма вызова [`SDL_strupr`](../../docs/core_catalog/bindings/text.lm2#L8697):**

  ```lm2
  text.sdl\strupr(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'A' до 'Z' в верхний регистр.

  Эта function работает с string byte с нулевым завершением - даже если она имеет неверный формат UTF-8! - и преобразует символы ASCII от 'a' до 'z' в их эквиваленты в верхнем регистре на месте, возвращая исходный pointer `str`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlwr

  </details>

  **Реализация C:** [SDL_string.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1047)

  Источник: [SDL_stdinc.h:3212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3212) · [LMX adapter: text.lm2:8676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8676) · [SDL_stdinc.h:3231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3231) · [LMX adapter: text.lm2:8676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbb5fa5fe0f3a90b).

  <a id="reading-method-capi_bbb5fa5fe0f3a90b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L1201)

  Разберите string C `str` на unsigned битовое число 32 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoui`](../../docs/core_catalog/bindings/text.lm2#L1201):**

  ```lm2
  text.apr\cstr_atoui(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoui64(), включая верхний предел APR_INT64_MAX.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-345)

  Источник: [apr_cstr.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-264) · [LMX adapter: text.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1192) · [apr_cstr.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-274) · [LMX adapter: text.lm2:1192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_11cb29a87809e0b1).

  <a id="reading-method-capi_11cb29a87809e0b1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L882)

  Разберите string C `str` на unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoui64`](../../docs/core_catalog/bindings/text.lm2#L882):**

  ```lm2
  text.apr\cstr_atoui64(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoui64(), включая верхний предел APR_INT64_MAX.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-340)

  Источник: [apr_cstr.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-252) · [LMX adapter: text.lm2:873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-873) · [apr_cstr.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-262) · [LMX adapter: text.lm2:873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-873)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ccf274db4b6e1781).

  <a id="reading-method-capi_ccf274db4b6e1781"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L180)

  Возвращает количество разрывов строк в `msg`, допуская любой вид завершения новой строки (CR, LF, CRLF,  или LFCR), даже несовместимый.

  **Форма вызова [`apr_cstr_count_newlines`](../../docs/core_catalog/bindings/text.lm2#L180):**

  ```lm2
  text.apr\cstr_count_newlines(input_msg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-150)

  Источник: [apr_cstr.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-127) · [LMX adapter: text.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-173) · [apr_cstr.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-133) · [LMX adapter: text.lm2:173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-173)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce193ffa5ddc0802).

  <a id="reading-method-capi_ce193ffa5ddc0802"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L227)

  Пропустите общий префикс `prefix` из string C `str` и верните pointer на следующий символ после префикса. Верните `NULL`, если `str` не начинается с `prefix.`.

  **Форма вызова [`apr_cstr_skip_prefix`](../../docs/core_catalog/bindings/text.lm2#L227):**

  ```lm2
  text.apr\cstr_skip_prefix(input_str input_prefix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-390)

  Источник: [apr_cstr.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-276) · [LMX adapter: text.lm2:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-219) · [apr_cstr.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-283) · [LMX adapter: text.lm2:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_75435625dd422052).

  <a id="reading-method-capi_75435625dd422052"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L191)

  вернуть последний элемент пути

  **Результат:** последний элемент пути

  **Форма вызова [`apr_filepath_name_get`](../../docs/core_catalog/bindings/text.lm2#L191):**

  ```lm2
  text.apr\filepath_name_get(input_pathname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Например:
  "/foo/bar/gum"    -> "gum"
  "/foo/bar/gum/"   -> ""
  "gum"             -> "gum"
  "bs\\path\\stuff" -> "stuff"

  </details>

  **Реализация C:** [apr_cpystrn.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-198)

  Источник: [apr_lib.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_lib.h&lang=ru#line-71) · [LMX adapter: text.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-184) · [apr_lib.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_lib.h&lang=ru#line-84) · [LMX adapter: text.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f37ebe768a936a24).

  <a id="reading-method-capi_f37ebe768a936a24"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`text.off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L573)

  создать строковое представление apr_off_t, выделенное из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_off_t_toa`](../../docs/core_catalog/bindings/text.lm2#L573):**

  ```lm2
  text.apr\off_t_toa(input_p input_n)
  ```

  **Реализация C:** [apr_strings.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-408)

  Источник: [apr_strings.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-311) · [LMX adapter: text.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-564) · [apr_strings.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-317) · [LMX adapter: text.lm2:564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-564)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2ef87a3e55c4c66f).

  <a id="reading-method-capi_2ef87a3e55c4c66f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.strfsize`](../../docs/core_catalog/bindings/text.lm2#L243)

  Отформатируйте двоичный размер (величины 2^10, а не 10^3) из apr_off_t, как byte, K, M, T и т. д., в четырехсимвольную сжатую удобочитаемую string. Обо всех отрицательных размерах сообщается '-', apr_strfsize форматирует только положительные значения.

  **Результат:** Буф передан в apr_strfsize().

  **Форма вызова [`apr_strfsize`](../../docs/core_catalog/bindings/text.lm2#L243):**

  ```lm2
  text.apr\strfsize(input_size input_buf)
  ```

  **Реализация C:** [apr_strings.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-432)

  Источник: [apr_strings.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-364) · [LMX adapter: text.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-232) · [apr_strings.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-372) · [LMX adapter: text.lm2:232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-232)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_179fb7f14ebef23d).

  <a id="reading-method-capi_179fb7f14ebef23d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3089)

  **Форма вызова [`gb_str_has_prefix`](../../docs/core_catalog/bindings/text.lm2#L3089):**

  ```lm2
  text.gb\str_has_prefix(input_str input_prefix)
  ```

  **Реализация в заголовке:** [gb.h:6239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6239) · [LMX adapter: text.lm2:3083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3083)

  Источник: [gb.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1378) · [LMX adapter: text.lm2:3083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3083)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_57ec3afb230fcc1a).

  <a id="reading-method-capi_57ec3afb230fcc1a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3099)

  **Форма вызова [`gb_str_has_suffix`](../../docs/core_catalog/bindings/text.lm2#L3099):**

  ```lm2
  text.gb\str_has_suffix(input_str input_suffix)
  ```

  **Реализация в заголовке:** [gb.h:6248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6248) · [LMX adapter: text.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3093)

  Источник: [gb.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1379) · [LMX adapter: text.lm2:3093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3093)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8dba916a44c03beb).

  <a id="reading-method-capi_8dba916a44c03beb"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3203)

  **Форма вызова [`gb_str_to_f32`](../../docs/core_catalog/bindings/text.lm2#L3203):**

  ```lm2
  text.gb\str_to_f32(input_str input_end_ptr)
  ```

  **Реализация в заголовке:** [gb.h:6445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6445) · [LMX adapter: text.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3196)

  Источник: [gb.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1390) · [LMX adapter: text.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3196)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e0a79d9ca70bd0e9).

  <a id="reading-method-capi_e0a79d9ca70bd0e9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3214)

  **Форма вызова [`gb_str_to_f64`](../../docs/core_catalog/bindings/text.lm2#L3214):**

  ```lm2
  text.gb\str_to_f64(input_str input_end_ptr)
  ```

  **Реализация в заголовке:** [gb.h:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6451) · [LMX adapter: text.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3207)

  Источник: [gb.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1391) · [LMX adapter: text.lm2:3207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3207)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_18c392bb3b23d5f9).

  <a id="reading-method-capi_18c392bb3b23d5f9"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3228)

  **Форма вызова [`gb_str_to_i64`](../../docs/core_catalog/bindings/text.lm2#L3228):**

  ```lm2
  text.gb\str_to_i64(input_str input_end_ptr input_base)
  ```

  **Реализация в заголовке:** [gb.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6379) · [LMX adapter: text.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3219)

  Источник: [gb.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1389) · [LMX adapter: text.lm2:3219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3219)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_09c2eeffd17a9b50).

  <a id="reading-method-capi_09c2eeffd17a9b50"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3242)

  Сделать лучше

  **Форма вызова [`gb_str_to_u64`](../../docs/core_catalog/bindings/text.lm2#L3242):**

  ```lm2
  text.gb\str_to_u64(input_str input_end_ptr input_base)
  ```

  **Реализация в заголовке:** [gb.h:6362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6362) · [LMX adapter: text.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3232)

  Источник: [gb.h:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6361) · [LMX adapter: text.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3232) · [gb.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1388) · [LMX adapter: text.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3232)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_33bbfba2dc5ca20f).

  <a id="reading-method-capi_33bbfba2dc5ca20f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3161)

  **Форма вызова [`gb_string_capacity`](../../docs/core_catalog/bindings/text.lm2#L3161):**

  ```lm2
  text.gb\string_capacity(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6581) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  Источник: [gb.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1530) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_b8862383050ce3d6).

  <a id="reading-method-capi_b8862383050ce3d6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_clear`](../../docs/core_catalog/bindings/text.lm2#L3126)

  **Форма вызова [`gb_string_clear`](../../docs/core_catalog/bindings/text.lm2#L3126):**

  ```lm2
  text.gb\string_clear(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6592) · [LMX adapter: text.lm2:3122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3122)

  Источник: [gb.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1532) · [LMX adapter: text.lm2:3122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3122)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e81e03c7f682a3b1).

  <a id="reading-method-capi_e81e03c7f682a3b1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_free`](../../docs/core_catalog/bindings/text.lm2#L3131)

  **Форма вызова [`gb_string_free`](../../docs/core_catalog/bindings/text.lm2#L3131):**

  ```lm2
  text.gb\string_free(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6570) · [LMX adapter: text.lm2:3122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3122)

  Источник: [gb.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1527) · [LMX adapter: text.lm2:3122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3122)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_c8e3e369da87deb5).

  <a id="reading-method-capi_c8e3e369da87deb5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_length`](../../docs/core_catalog/bindings/text.lm2#L3166)

  **Форма вызова [`gb_string_length`](../../docs/core_catalog/bindings/text.lm2#L3166):**

  ```lm2
  text.gb\string_length(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6580) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  Источник: [gb.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1529) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_cf1b3d794194c742).

  <a id="reading-method-capi_cf1b3d794194c742"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_make`](../../docs/core_catalog/bindings/text.lm2#L3283)

  **Форма вызова [`gb_string_make`](../../docs/core_catalog/bindings/text.lm2#L3283):**

  ```lm2
  text.gb\string_make(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:6542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6542) · [LMX adapter: text.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3276)

  Источник: [gb.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1525) · [LMX adapter: text.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3276)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_49cac947d39ce7ab).

  <a id="reading-method-capi_49cac947d39ce7ab"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-more_systems_gb_string_growth"></a>
  **Нарастить строку с принадлежащей ей памятью**

  Создадим строку «Moon» распределителем памяти gb и допишем « base». При увеличении строка может переместиться, поэтому сохраним возвращённый адрес.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsGbStringGrowth:
      return: int
      run:
          caption :text.gb\gbString text.gb\string_make(os.memory\gb\heap_allocator() "Moon")
          standard.assert(caption != 0)
          caption := text.gb\string_appendc(caption " base")
          standard.assert(caption != 0 && text.gb\string_length(caption) = 9)
          standard.assert(standard.strcmp(caption "Moon base") = 0)
          text.gb\string_free(caption)
          standard.puts("gb string = Moon base; length = 9")
          return: 0
  ```

  Результат — «Moon base» длиной 9 байтов. Освободим строку функцией gb_string_free, которая использует сохранённый распределитель.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.lm3&lang=ru&ref=main#line-1)

- [`text.string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3297)

  **Форма вызова [`gb_string_make_length`](../../docs/core_catalog/bindings/text.lm2#L3297):**

  ```lm2
  text.gb\string_make_length(input_a input_str input_num_bytes)
  ```

  **Реализация в заголовке:** [gb.h:6547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6547) · [LMX adapter: text.lm2:3288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3288)

  Источник: [gb.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1526) · [LMX adapter: text.lm2:3288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3288)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d98125c1d20d1e5a).

  <a id="reading-method-capi_d98125c1d20d1e5a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3321)

  **Форма вызова [`gb_string_make_reserve`](../../docs/core_catalog/bindings/text.lm2#L3321):**

  ```lm2
  text.gb\string_make_reserve(input_a input_capacity)
  ```

  **Реализация в заголовке:** [gb.h:6521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6521) · [LMX adapter: text.lm2:3314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3314)

  Источник: [gb.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1524) · [LMX adapter: text.lm2:3314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3314)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a43dbb961e55faa3).

  <a id="reading-method-capi_a43dbb961e55faa3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_set`](../../docs/core_catalog/bindings/text.lm2#L3345)

  **Форма вызова [`gb_string_set`](../../docs/core_catalog/bindings/text.lm2#L3345):**

  ```lm2
  text.gb\string_set(input_str input_cstr)
  ```

  **Реализация в заголовке:** [gb.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6637) · [LMX adapter: text.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3338)

  Источник: [gb.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1538) · [LMX adapter: text.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3338)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_d7619a4dec9efe60).

  <a id="reading-method-capi_d7619a4dec9efe60"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strlen`](../../docs/core_catalog/bindings/text.lm2#L3108)

  **Форма вызова [`gb_strlen`](../../docs/core_catalog/bindings/text.lm2#L3108):**

  ```lm2
  text.gb\strlen(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6085) · [LMX adapter: text.lm2:3103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3103)

  Источник: [gb.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1366) · [LMX adapter: text.lm2:3103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3103)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a6600473b2590246).

  <a id="reading-method-capi_a6600473b2590246"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strnlen`](../../docs/core_catalog/bindings/text.lm2#L3191)

  **Форма вызова [`gb_strnlen`](../../docs/core_catalog/bindings/text.lm2#L3191):**

  ```lm2
  text.gb\strnlen(input_str input_max_len)
  ```

  **Реализация в заголовке:** [gb.h:6107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6107) · [LMX adapter: text.lm2:3184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3184)

  Источник: [gb.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1367) · [LMX adapter: text.lm2:3184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3184)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ffb6610e92d49c9f).

  <a id="reading-method-capi_ffb6610e92d49c9f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strrev`](../../docs/core_catalog/bindings/text.lm2#L3516)

  **Форма вызова [`gb_strrev`](../../docs/core_catalog/bindings/text.lm2#L3516):**

  ```lm2
  text.gb\strrev(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6202) · [LMX adapter: text.lm2:3511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3511)

  Источник: [gb.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1373) · [LMX adapter: text.lm2:3511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3511)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ff9f806096e28d68).

  <a id="reading-method-capi_ff9f806096e28d68"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1354)

  **Форма вызова [`lmx_ea_strcoll`](../../docs/core_catalog/bindings/text.lm2#L1354):**

  ```lm2
  text.ea_libc\lmx_ea_strcoll(input_a input_b)
  ```

  **Реализация C:** [strcoll.c:3 (strcoll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcoll.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-45) · [LMX adapter: text.lm2:1342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1342)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b424c41a817776bd).

  <a id="reading-method-capi_b424c41a817776bd"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1412)

  **Форма вызова [`lmx_ea_strlen`](../../docs/core_catalog/bindings/text.lm2#L1412):**

  ```lm2
  text.ea_libc\lmx_ea_strlen(input_s)
  ```

  **Реализация C:** [strlen.c:77 (strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrlen.c&lang=ru#line-77)

  Источник: [lmx_ea_libc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-41) · [LMX adapter: text.lm2:1407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1407)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_0dafa6ac0fc5efb1).

  <a id="reading-method-capi_0dafa6ac0fc5efb1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1585)

  **Форма вызова [`lmx_ea_strnlen`](../../docs/core_catalog/bindings/text.lm2#L1585):**

  ```lm2
  text.ea_libc\lmx_ea_strnlen(input_s input_max_n)
  ```

  **Реализация C:** [strnlen.c:21 (strnlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnlen.c&lang=ru#line-21)

  Источник: [lmx_ea_libc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-42) · [LMX adapter: text.lm2:1578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1578)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b65c4b69b25773d0).

  <a id="reading-method-capi_b65c4b69b25773d0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1522)

  **Форма вызова [`lmx_ea_strnstr`](../../docs/core_catalog/bindings/text.lm2#L1522):**

  ```lm2
  text.ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
  ```

  **Реализация C:** [strnstr.c:48 (strnstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnstr.c&lang=ru#line-48)

  Источник: [lmx_ea_libc.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-50) · [LMX adapter: text.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1514)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_b87fbb57672d5fc6).

  <a id="reading-method-capi_b87fbb57672d5fc6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1364)

  **Форма вызова [`lmx_ea_strpbrk`](../../docs/core_catalog/bindings/text.lm2#L1364):**

  ```lm2
  text.ea_libc\lmx_ea_strpbrk(input_s input_accept)
  ```

  **Реализация C:** [strpbrk.c:3 (strpbrk)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrpbrk.c&lang=ru#line-3)

  Источник: [lmx_ea_libc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-53) · [LMX adapter: text.lm2:1358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1358)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a052a2f5cfd18d9c).

  <a id="reading-method-capi_a052a2f5cfd18d9c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3716)

  Интернировать string.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_intern_string`](../../docs/core_catalog/bindings/text.lm2#L3716):**

  ```lm2
  text.libwapcaplet\lwc_intern_string(input_s input_slen input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возьмите копию строковых данных, на которые ссылаются `s` и `slen`, и интернируйте их.  Полученный результат ::lwc_string можно использовать для простых и безрегистровых сравнений с помощью ::lwc_string_isequal и ::lwc_string_caseless_isequal соответственно.

  примечание: результат не ссылается на memory, на которую указывает `s`.
  Примечание. Если string уже присутствовала, ее reference count увеличивается, а не выделяется дополнительная memory.

  примечание: возвращаемая string в настоящее время завершается NULL, но это не обязательно будет иметь место в будущем.  Постарайтесь не полагаться на это.

  </details>

  **Реализация C:** [libwapcaplet.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-143)

  Источник: [libwapcaplet.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-67) · [LMX adapter: text.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3705) · [libwapcaplet.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-90) · [LMX adapter: text.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3705)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6ed903f5d6d05d4f).

  <a id="reading-method-capi_6ed903f5d6d05d4f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-more_data_wapcaplet_intern"></a>
  **Сопоставить интернированные имена**

  Интернирование хранит одинаковые строки в общей записи. Получим два имени color и одно COLOR, затем сравним имена без учёта регистра.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libwapcaplet.lm2"

  WapcapletIntern:
      return: int
      run:
          @text.libwapcaplet\lwc_string: first again upper
          equal :native_bool false
          standard.assert(text.lwc_intern_string("color", 5, @first) = netsurf_extra_libwapcaplet.lwc_error_ok())
          standard.assert(text.lwc_intern_string("color", 5, @again) = netsurf_extra_libwapcaplet.lwc_error_ok())
          standard.assert(text.lwc_intern_string("COLOR", 5, @upper) = netsurf_extra_libwapcaplet.lwc_error_ok())
          standard.assert(first = again)
          standard.assert(text.lwc_string_caseless_isequal(first, upper, @equal) = netsurf_extra_libwapcaplet.lwc_error_ok() && equal)
          netsurf_extra_libwapcaplet.unref(first)
          netsurf_extra_libwapcaplet.unref(again)
          netsurf_extra_libwapcaplet.unref(upper)
          standard.puts("shared name: color; case-insensitive match")
          return: 0
  ```

  Одинаковые имена имеют один адрес, а сравнение с COLOR возвращает истину. Каждую полученную ссылку освобождаем; общая запись удаляется при последней ссылке.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_wapcaplet_intern.lm3&lang=ru&ref=main#line-1)

- [`text.lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3728)

  Переберите context и верните каждую string в нем.

  **Форма вызова [`lwc_iterate_strings`](../../docs/core_catalog/bindings/text.lm2#L3728):**

  ```lm2
  text.libwapcaplet\lwc_iterate_strings(input_cb input_pw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если в context не найдено ни одной string, то это имеет побочный эффект удаления глобального context, что уменьшит вероятность ложных срабатываний при проверке утечек.

  * Итерация ***

  </details>

  **Реализация C:** [libwapcaplet.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-270)

  Источник: [libwapcaplet.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-267) · [libwapcaplet.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-323) · [LMX adapter: text.lm2:3721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3721)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_e1a5f51567a009c5).

  <a id="reading-method-capi_e1a5f51567a009c5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L3809)

  Уничтожьте необработанный lwc_string.

  **Форма вызова [`lwc_string_destroy`](../../docs/core_catalog/bindings/text.lm2#L3809):**

  ```lm2
  text.libwapcaplet\lwc_string_destroy(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это уничтожает lwc_string, reference count которого указывает, что это должно быть так.

  </details>

  **Реализация C:** [libwapcaplet.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-187)

  Источник: [libwapcaplet.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-170) · [LMX adapter: text.lm2:3804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3804) · [libwapcaplet.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-177) · [LMX adapter: text.lm2:3804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3804)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_5c3711198e4ab1eb).

  <a id="reading-method-capi_5c3711198e4ab1eb"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L3800)

  Увеличьте reference count на lwc_string.

  **Результат:** Строковый pointer, который будет использоваться в новой structure данных.

  **Пример из документации:**

  ```c
    myobject->str = lwc_string_ref(myparent->str);
  ```

  **Форма вызова [`lwc_string_ref`](../../docs/core_catalog/bindings/text.lm2#L3800):**

  ```lm2
  text.libwapcaplet\lwc_string_ref(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это увеличивает количество ссылок на данную string. Вы должны использовать это при копировании pointer string в постоянную structure данных.

  Примечание. Используйте это, если копируете string и хотите, чтобы обе стороны сохранили право собственности.

  </details>

  **Реализация в заголовке:** [libwapcaplet.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [LMX adapter: text.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3793)

  Источник: [libwapcaplet.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-119) · [LMX adapter: text.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3793) · [libwapcaplet.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-140) · [LMX adapter: text.lm2:3793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3793)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_2f48884dda930af0).

  <a id="reading-method-capi_2f48884dda930af0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="example-capi_6ed903f5d6d05d4f"></a>
### Пример на LMX · `lwc_intern_string`

Передадим три байта `LMX` и место под пустой указатель. Библиотека сохранит общее представление строки, чтобы одинаковые имена могли использовать его повторно.

```lm2
SharedName:
    const: letters :@char
    result :@@text.libwapcaplet\lwc_string
    return: text.libwapcaplet\lwc_error
    run:
        length :size_t 3
        return: text.libwapcaplet\lwc_intern_string(letters length result)
```

Код 0 означает, что в `result` записана ссылка на строку. Верните её вызовом `lwc_string_unref`, когда имя больше не нужно.

[`lwc_intern_string`](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6ed903f5d6d05d4f) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L63) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libwapcaplet.help.lm2#L90)

**Практические примеры**

- [Сопоставить интернированные имена](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#scenario-more_data_wapcaplet_intern)

<a id="purpose-classification"></a>
## Классы символов и регистр

Предикаты определяют класс символа: цифра, буква, пробел или знак. Байтовые и Unicode-интерфейсы принимают разные единицы; преобразование регистра следует правилам выбранного семейства.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `ch`, `x`, `dest`, `src`, `add_len`, `hash`, `ret` | Проверяемый символ или исходная/целевая строка при изменении регистра; hash/ret получает результат соответствующего строкового запроса. |

- [`text.isalnum`](../../docs/core_catalog/bindings/text.lm2#L8248)

  Запрос, является ли символ буквенным (буквой) или цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isalnum`](../../docs/core_catalog/bindings/text.lm2#L8248):**

  ```lm2
  text.sdl\isalnum(input_x)
  ```

  <a id="worked-capi_a9bfb391305fb3ac"></a>
  **Пример на LMX · `SDL_isalnum`**

  Для цифры 7 передадим её код ASCII 55. Проверим, относится ли символ к буквам или цифрам.

  ```lm2
  WordCharacter:
      return: int
      run:
          int:
              code := 55, result := text.sdl\isalnum(code)
          return: result != 0
  ```

  Для 7 проверка даёт истину. Пробел в эту группу не входит.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII для английского языка 'a-z', 'A-Z',  и «0-9».

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-512)

  Источник: [SDL_stdinc.h:2198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2198) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2211) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9bfb391305fb3ac).

  <a id="reading-method-capi_a9bfb391305fb3ac"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isalpha`](../../docs/core_catalog/bindings/text.lm2#L8255)

  Запрос, является ли символ буквенным (буквой).

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isalpha`](../../docs/core_catalog/bindings/text.lm2#L8255):**

  ```lm2
  text.sdl\isalpha(input_x)
  ```

  <a id="worked-capi_e645c52567fb6a75"></a>
  **Пример на LMX · `SDL_isalpha`**

  Допустимы только буквы. Проверим дефис с кодом 45.

  ```lm2
  LetterCheck:
      return: int
      run:
          ascii :int 45
          return: text.sdl\isalpha(ascii)
  ```

  Ответ равен нулю, поэтому дефис не подходит.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII для английского языка 'a-z' и 'A-Z'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-511)

  Источник: [SDL_stdinc.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2183) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2196) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e645c52567fb6a75).

  <a id="reading-method-capi_e645c52567fb6a75"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isblank`](../../docs/core_catalog/bindings/text.lm2#L8262)

  Сообщите, если символ пуст (пробел или табуляция).

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isblank`](../../docs/core_catalog/bindings/text.lm2#L8262):**

  ```lm2
  text.sdl\isblank(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII 0x20 (пробел) или 0x9 (табуляция).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-524)

  Источник: [SDL_stdinc.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2213) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2226) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aefc4708b2ead90a).

  <a id="reading-method-capi_aefc4708b2ead90a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8269)

  Сообщите, является ли персонаж управляющим персонажем.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L8269):**

  ```lm2
  text.sdl\iscntrl(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 0 до 0x1F и 0x7F.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-521)

  Источник: [SDL_stdinc.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2228) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2241) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d3839f39892d142).

  <a id="reading-method-capi_8d3839f39892d142"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isdigit`](../../docs/core_catalog/bindings/text.lm2#L8276)

  Сообщите, является ли символ числовой цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isdigit`](../../docs/core_catalog/bindings/text.lm2#L8276):**

  ```lm2
  text.sdl\isdigit(input_x)
  ```

  <a id="worked-capi_49ec1769a1b6a84b"></a>
  **Пример на LMX · `SDL_isdigit`**

  Получили байт 55. Проверим, обозначает ли он десятичную цифру.

  ```lm2
  DigitCheck:
      return: int
      run:
          ascii :int 55
          return: text.sdl\isdigit(ascii)
  ```

  Это код символа `7`. Результат ненулевой.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от '0' (0x30) до '9' (0x39).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-513)

  Источник: [SDL_stdinc.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2243) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2256) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49ec1769a1b6a84b).

  <a id="reading-method-capi_49ec1769a1b6a84b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isgraph`](../../docs/core_catalog/bindings/text.lm2#L8283)

  Сообщает, является ли символ любым "printable", кроме пробела.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isgraph`](../../docs/core_catalog/bindings/text.lm2#L8283):**

  ```lm2
  text.sdl\isgraph(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имейте в виду, что "printable" имеет определение, которое восходит к текстовым терминалам с зарождения компьютеров, что делает эту function своего рода особым случаем, которая не подходит для управления текстом в Unicode (или для большинства других).

  **предупреждение**: независимо от языкового стандарта системы это эквивалентно `(SDL_isprint(x)) && ((x) != ' ')`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isprint

  </details>

  **Реализация C:** [SDL_stdlib.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-520)

  Источник: [SDL_stdinc.h:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2362) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2381) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f69944795af7c45c).

  <a id="reading-method-capi_f69944795af7c45c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.islower`](../../docs/core_catalog/bindings/text.lm2#L8290)

  Сообщить, если символ в нижнем регистре.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_islower`](../../docs/core_catalog/bindings/text.lm2#L8290):**

  ```lm2
  text.sdl\islower(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 'a' до 'z'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-518)

  Источник: [SDL_stdinc.h:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2328) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2341) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dce6d7d93f491222).

  <a id="reading-method-capi_dce6d7d93f491222"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isprint`](../../docs/core_catalog/bindings/text.lm2#L8297)

  Сообщите, если персонаж "printable".

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isprint`](../../docs/core_catalog/bindings/text.lm2#L8297):**

  ```lm2
  text.sdl\isprint(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имейте в виду, что "printable" имеет определение, которое восходит к текстовым терминалам с зарождения компьютеров, что делает эту function своего рода особым случаем, которая не подходит для управления текстом в Unicode (или для большинства других).

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от ' ' (0x20) до '~' (0x7E).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-519)

  Источник: [SDL_stdinc.h:2343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2343) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2360) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fb2598ea2d618c2).

  <a id="reading-method-capi_0fb2598ea2d618c2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.ispunct`](../../docs/core_catalog/bindings/text.lm2#L8304)

  Сообщить, является ли символ знаком препинания.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_ispunct`](../../docs/core_catalog/bindings/text.lm2#L8304):**

  ```lm2
  text.sdl\ispunct(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **предупреждение**: независимо от языкового стандарта системы, это эквивалентно `((SDL_isgraph(x)) && (!SDL_isalnum(x)))`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_isgraph
  са: SDL_isalnum

  </details>

  **Реализация C:** [SDL_stdlib.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-515)

  Источник: [SDL_stdinc.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2273) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2289) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_949dbb37f55efcb8).

  <a id="reading-method-capi_949dbb37f55efcb8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isspace`](../../docs/core_catalog/bindings/text.lm2#L8311)

  Сообщить, является ли символ пробелом.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isspace`](../../docs/core_catalog/bindings/text.lm2#L8311):**

  ```lm2
  text.sdl\isspace(input_x)
  ```

  <a id="worked-capi_139e67dc32d16993"></a>
  **Пример на LMX · `SDL_isspace`**

  Нужно распознать табуляцию между полями. Её код равен 9.

  ```lm2
  FieldSpace:
      return: int
      run:
          ascii :int 9
          return: text.sdl\isspace(ascii)
  ```

  Функция возвращает ненулевое значение. Табуляция относится к пробельным символам.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **предупреждение**: независимо от языкового стандарта системы, как истинные будут считаться только следующие значения ASCII:

  - пробел (0x20)
  - вкладка (0x09)
  - новая строка (0x0A)
  - вертикальная вкладка (0x0B)
  - подача формы (0x0C)
  - возврат (0x0D)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-516)

  Источник: [SDL_stdinc.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2291) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2311) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_139e67dc32d16993).

  <a id="reading-method-capi_139e67dc32d16993"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isupper`](../../docs/core_catalog/bindings/text.lm2#L8318)

  Сообщите, если символ находится в верхнем регистре.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isupper`](../../docs/core_catalog/bindings/text.lm2#L8318):**

  ```lm2
  text.sdl\isupper(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 'A' до 'Z'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-517)

  Источник: [SDL_stdinc.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2313) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2326) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b75543ca3c56666).

  <a id="reading-method-capi_9b75543ca3c56666"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8325)

  Сообщает, является ли символ шестнадцатеричной цифрой.

  **Результат:** ненулевое значение, если x попадает в class символов, и ноль в противном случае.

  **Форма вызова [`SDL_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L8325):**

  ```lm2
  text.sdl\isxdigit(input_x)
  ```

  <a id="worked-capi_b0462f057799f0c6"></a>
  **Пример на LMX · `SDL_isxdigit`**

  В шестнадцатеричном числе встретилась буква `F` с кодом 70.

  ```lm2
  HexCheck:
      return: int
      run:
          ascii :int 70
          return: text.sdl\isxdigit(ascii)
  ```

  Ненулевой ответ подтверждает, что буква допустима.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, это будет считать истинными только значения ASCII от 'A' до 'F', 'a'  до 'f' и от '0' до '9'.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-514)

  Источник: [SDL_stdinc.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2258) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2271) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0462f057799f0c6).

  <a id="reading-method-capi_b0462f057799f0c6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8135)

  Найдите в string UTF-8  первый instance определенной подстроки без учета регистра.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strcasestr`](../../docs/core_catalog/bindings/text.lm2#L8135):**

  ```lm2
  text.sdl\strcasestr(input_haystack input_needle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  Поскольку он обрабатывает Unicode, он ожидает, что string будут правильно сформированы UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество символов замены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1134)

  Источник: [SDL_stdinc.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3336) · [LMX adapter: text.lm2:8127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8127) · [SDL_stdinc.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3362) · [LMX adapter: text.lm2:8127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3d2b4d83ffb1f3c).

  <a id="reading-method-capi_e3d2b4d83ffb1f3c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.tolower`](../../docs/core_catalog/bindings/text.lm2#L8332)

  Преобразуйте строчные английские буквы ASCII в строчные.

  **Результат:** версия x в нижнем регистре или x, если преобразование недоступно.

  **Форма вызова [`SDL_tolower`](../../docs/core_catalog/bindings/text.lm2#L8332):**

  ```lm2
  text.sdl\tolower(input_x)
  ```

  <a id="worked-capi_fac8fd49f6cb5dbe"></a>
  **Пример на LMX · `SDL_tolower`**

  Переведём латинскую букву `A` в нижний регистр.

  ```lm2
  LowercaseInitial:
      return: int
      run:
          ascii :int 65
          return: text.sdl\tolower(ascii)
  ```

  Получаем код 97, соответствующий букве `a`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'A' до 'Z' в нижний регистр.

  Эта function возвращает эквивалент `x` в нижнем регистре. Если символ невозможно преобразовать или он уже записан в нижнем регистре, эта function возвращает `x`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-523)

  Источник: [SDL_stdinc.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2401) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2417) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fac8fd49f6cb5dbe).

  <a id="reading-method-capi_fac8fd49f6cb5dbe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.toupper`](../../docs/core_catalog/bindings/text.lm2#L8339)

  Преобразуйте строчные английские буквы ASCII в прописные.

  **Результат:** версия x с заглавной буквы или x, если преобразование недоступно.

  **Форма вызова [`SDL_toupper`](../../docs/core_catalog/bindings/text.lm2#L8339):**

  ```lm2
  text.sdl\toupper(input_x)
  ```

  <a id="worked-capi_46fb09b6926885c5"></a>
  **Пример на LMX · `SDL_toupper`**

  Переведём латинскую букву `z` в верхний регистр.

  ```lm2
  UppercaseInitial:
      return: int
      run:
          ascii :int 122
          return: text.sdl\toupper(ascii)
  ```

  Результат равен 90. Это код буквы `Z`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**: независимо от языкового стандарта системы, при этом будут преобразованы только значения ASCII от 'a' до 'z' в верхний регистр.

  Эта function возвращает эквивалент `x` в верхнем регистре. Если символ невозможно преобразовать или он уже записан в верхнем регистре, эта function возвращает `x`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_stdlib.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=ru#line-522)

  Источник: [SDL_stdinc.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2383) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241) · [SDL_stdinc.h:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-2399) · [LMX adapter: text.lm2:8241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46fb09b6926885c5).

  <a id="reading-method-capi_46fb09b6926885c5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L933)

  Удалить все пробелы из string

  **Результат:** pointer на нулевой ограничитель целевой string.

  **Форма вызова [`apr_collapse_spaces`](../../docs/core_catalog/bindings/text.lm2#L933):**

  ```lm2
  text.apr\collapse_spaces(input_dest input_src)
  ```

  **Реализация C:** [apr_cpystrn.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-220)

  Источник: [apr_strings.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-210) · [LMX adapter: text.lm2:924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-924) · [apr_strings.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-217) · [LMX adapter: text.lm2:924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-924)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ac42ff0a28855383).

  <a id="reading-method-capi_ac42ff0a28855383"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3525)

  Только ASCII

  **Форма вызова [`gb_str_to_lower`](../../docs/core_catalog/bindings/text.lm2#L3525):**

  ```lm2
  text.gb\str_to_lower(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6068) · [LMX adapter: text.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3520)

  Источник: [gb.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1362) · [LMX adapter: text.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3520) · [gb.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1363) · [LMX adapter: text.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_ae75548ca9d4ef6b).

  <a id="reading-method-capi_ae75548ca9d4ef6b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3530)

  **Форма вызова [`gb_str_to_upper`](../../docs/core_catalog/bindings/text.lm2#L3530):**

  ```lm2
  text.gb\str_to_upper(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6076) · [LMX adapter: text.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3520)

  Источник: [gb.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1364) · [LMX adapter: text.lm2:3520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3520)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_2aa812a11733b99e).

  <a id="reading-method-capi_2aa812a11733b99e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3156)

  **Форма вызова [`gb_string_available_space`](../../docs/core_catalog/bindings/text.lm2#L3156):**

  ```lm2
  text.gb\string_available_space(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6583) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  Источник: [gb.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1531) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_78e6105312da72fc).

  <a id="reading-method-capi_78e6105312da72fc"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3405)

  **Форма вызова [`gb_string_make_space_for`](../../docs/core_catalog/bindings/text.lm2#L3405):**

  ```lm2
  text.gb\string_make_space_for(input_str input_add_len)
  ```

  **Реализация в заголовке:** [gb.h:6655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6655) · [LMX adapter: text.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3398)

  Источник: [gb.h:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1539) · [LMX adapter: text.lm2:3398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3398)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_13fffaa52c3e8748).

  <a id="reading-method-capi_13fffaa52c3e8748"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1422)

  **Форма вызова [`lmx_ea_isalnum`](../../docs/core_catalog/bindings/text.lm2#L1422):**

  ```lm2
  text.ea_libc\lmx_ea_isalnum(input_ch)
  ```

  **Реализация C:** [isalnum.c:5 (isalnum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalnum.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-18) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_e5bc4b24504078cb).

  <a id="reading-method-capi_e5bc4b24504078cb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1427)

  **Форма вызова [`lmx_ea_isalpha`](../../docs/core_catalog/bindings/text.lm2#L1427):**

  ```lm2
  text.ea_libc\lmx_ea_isalpha(input_ch)
  ```

  **Реализация C:** [isalpha.c:5 (isalpha)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalpha.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-19) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3b4535afa504ce1c).

  <a id="reading-method-capi_3b4535afa504ce1c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1432)

  **Форма вызова [`lmx_ea_isascii`](../../docs/core_catalog/bindings/text.lm2#L1432):**

  ```lm2
  text.ea_libc\lmx_ea_isascii(input_ch)
  ```

  **Реализация C:** [isascii.c:5 (isascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisascii.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-20) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_cd2e82028847f303).

  <a id="reading-method-capi_cd2e82028847f303"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1437)

  **Форма вызова [`lmx_ea_isblank`](../../docs/core_catalog/bindings/text.lm2#L1437):**

  ```lm2
  text.ea_libc\lmx_ea_isblank(input_ch)
  ```

  **Реализация C:** [isblank.c:5 (isblank)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisblank.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-21) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_387a25d37a5c0768).

  <a id="reading-method-capi_387a25d37a5c0768"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1442)

  **Форма вызова [`lmx_ea_iscntrl`](../../docs/core_catalog/bindings/text.lm2#L1442):**

  ```lm2
  text.ea_libc\lmx_ea_iscntrl(input_ch)
  ```

  **Реализация C:** [iscntrl.c:5 (iscntrl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fiscntrl.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-22) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_68c5efc446c2355c).

  <a id="reading-method-capi_68c5efc446c2355c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1447)

  **Форма вызова [`lmx_ea_isdigit`](../../docs/core_catalog/bindings/text.lm2#L1447):**

  ```lm2
  text.ea_libc\lmx_ea_isdigit(input_ch)
  ```

  **Реализация C:** [isdigit.c:5 (isdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisdigit.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-23) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_9a2aed75c5c48fc4).

  <a id="reading-method-capi_9a2aed75c5c48fc4"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1452)

  **Форма вызова [`lmx_ea_isgraph`](../../docs/core_catalog/bindings/text.lm2#L1452):**

  ```lm2
  text.ea_libc\lmx_ea_isgraph(input_ch)
  ```

  **Реализация C:** [isgraph.c:5 (isgraph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisgraph.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-24) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_88d2a49b6601dc3d).

  <a id="reading-method-capi_88d2a49b6601dc3d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1457)

  **Форма вызова [`lmx_ea_islower`](../../docs/core_catalog/bindings/text.lm2#L1457):**

  ```lm2
  text.ea_libc\lmx_ea_islower(input_ch)
  ```

  **Реализация C:** [islower.c:5 (islower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fislower.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-25) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_dae5ed49158f2718).

  <a id="reading-method-capi_dae5ed49158f2718"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1462)

  **Форма вызова [`lmx_ea_isprint`](../../docs/core_catalog/bindings/text.lm2#L1462):**

  ```lm2
  text.ea_libc\lmx_ea_isprint(input_ch)
  ```

  **Реализация C:** [isprint.c:5 (isprint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisprint.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-26) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_444249b92f83877b).

  <a id="reading-method-capi_444249b92f83877b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1467)

  **Форма вызова [`lmx_ea_ispunct`](../../docs/core_catalog/bindings/text.lm2#L1467):**

  ```lm2
  text.ea_libc\lmx_ea_ispunct(input_ch)
  ```

  **Реализация C:** [ispunct.c:5 (ispunct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fispunct.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-27) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4837bc69ae28d6db).

  <a id="reading-method-capi_4837bc69ae28d6db"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1472)

  **Форма вызова [`lmx_ea_isspace`](../../docs/core_catalog/bindings/text.lm2#L1472):**

  ```lm2
  text.ea_libc\lmx_ea_isspace(input_ch)
  ```

  **Реализация C:** [isspace.c:5 (isspace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisspace.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-28) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_70b7e7aaec43040c).

  <a id="reading-method-capi_70b7e7aaec43040c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1477)

  **Форма вызова [`lmx_ea_isupper`](../../docs/core_catalog/bindings/text.lm2#L1477):**

  ```lm2
  text.ea_libc\lmx_ea_isupper(input_ch)
  ```

  **Реализация C:** [isupper.c:5 (isupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisupper.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-29) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c06fee2119988cf1).

  <a id="reading-method-capi_c06fee2119988cf1"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1482)

  **Форма вызова [`lmx_ea_isxdigit`](../../docs/core_catalog/bindings/text.lm2#L1482):**

  ```lm2
  text.ea_libc\lmx_ea_isxdigit(input_ch)
  ```

  **Реализация C:** [isxdigit.c:5 (isxdigit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisxdigit.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-30) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_a0ad1e46f99deb5a).

  <a id="reading-method-capi_a0ad1e46f99deb5a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1487)

  **Форма вызова [`lmx_ea_toascii`](../../docs/core_catalog/bindings/text.lm2#L1487):**

  ```lm2
  text.ea_libc\lmx_ea_toascii(input_ch)
  ```

  **Реализация C:** [toascii.c:5 (toascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoascii.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-31) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_83bf3228014ee731).

  <a id="reading-method-capi_83bf3228014ee731"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1492)

  **Форма вызова [`lmx_ea_tolower`](../../docs/core_catalog/bindings/text.lm2#L1492):**

  ```lm2
  text.ea_libc\lmx_ea_tolower(input_ch)
  ```

  **Реализация C:** [tolower.c:5 (tolower)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftolower.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-32) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_5ade8e04ec5676be).

  <a id="reading-method-capi_5ade8e04ec5676be"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1497)

  **Форма вызова [`lmx_ea_toupper`](../../docs/core_catalog/bindings/text.lm2#L1497):**

  ```lm2
  text.ea_libc\lmx_ea_toupper(input_ch)
  ```

  **Реализация C:** [toupper.c:5 (toupper)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoupper.c&lang=ru#line-5)

  Источник: [lmx_ea_libc.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-33) · [LMX adapter: text.lm2:1417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_d2556c868cc855f7).

  <a id="reading-method-capi_d2556c868cc855f7"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3742)

  Получите хэш-значение для безрегистрового содержимого string.

  **Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_caseless_hash_value`](../../docs/core_catalog/bindings/text.lm2#L3742):**

  ```lm2
  text.libwapcaplet\lwc_string_caseless_hash_value(input_str input_hash)
  ```

  **Реализация в заголовке:** [libwapcaplet.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [LMX adapter: text.lm2:3733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3733)

  Источник: [libwapcaplet.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-300) · [LMX adapter: text.lm2:3733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3733) · [libwapcaplet.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-308) · [LMX adapter: text.lm2:3733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3733)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_7995c4ac604c4f7b).

  <a id="reading-method-capi_7995c4ac604c4f7b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L3771)

  Получите строчную букву lwc_string от заданного lwc_string.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_tolower`](../../docs/core_catalog/bindings/text.lm2#L3771):**

  ```lm2
  text.libwapcaplet\lwc_string_tolower(input_str input_ret)
  ```

  **Реализация C:** [libwapcaplet.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-168)

  Источник: [libwapcaplet.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-109) · [LMX adapter: text.lm2:3762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3762) · [libwapcaplet.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-117) · [LMX adapter: text.lm2:3762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3762)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_f0ca87d2c53bdd5c).

  <a id="reading-method-capi_f0ca87d2c53bdd5c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="purpose-comparison"></a>
## Сравнение и поиск

Сравнение определяет порядок строк, поиск — позицию символа или подстроки. Варианты с ограничением длины читают заданный диапазон; регистронезависимое сравнение выбирают явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `pattern`, `str`, `text`, `needle`, `haystack` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `str1`, `str2`, `c`, `a`, `b`, `s1`, `s2`, `matchlength` | Сравниваемые строки, искомый символ или множество разрешённых/запрещённых символов. Flags выбирает режим сопоставления, matchlength получает длину найденного участка. |

- [`text.strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8167)

  Сравните две string UTF-8  с нулевым завершением, без учета регистра.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strcasecmp`](../../docs/core_catalog/bindings/text.lm2#L8167):**

  ```lm2
  text.sdl\strcasecmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  Поскольку это обрабатывает Unicode, ожидается, что string будет правильно сформированной UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество символов замены.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1381)

  Источник: [SDL_stdinc.h:3886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3886) · [LMX adapter: text.lm2:8158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8158) · [SDL_stdinc.h:3912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3912) · [LMX adapter: text.lm2:8158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c5412a4a933e780).

  <a id="reading-method-capi_4c5412a4a933e780"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strchr`](../../docs/core_catalog/bindings/text.lm2#L8407)

  Найдите в string первый instance определенного byte.

  **Результат:** pointer на первый instance `c` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strchr`](../../docs/core_catalog/bindings/text.lm2#L8407):**

  ```lm2
  text.sdl\strchr(input_str input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдено запрошенное значение byte или null terminator-терминатор, завершающий string.

  Обратите внимание, что это ищет _bytes_, а не _characters_, поэтому вы не можете сопоставить код Unicode > 255, независимо от кодировки символов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1067)

  Источник: [SDL_stdinc.h:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3254) · [LMX adapter: text.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8398) · [SDL_stdinc.h:3272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3272) · [LMX adapter: text.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae8d062bc7667be0).

  <a id="reading-method-capi_ae8d062bc7667be0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\strcmp`](../../docs/core_catalog/bindings/text.lm2#L8176)

  Сравните две string UTF-8  с нулевым завершением.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strcmp`](../../docs/core_catalog/bindings/text.lm2#L8176):**

  ```lm2
  text.sdl\strcmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за особенностей кодирования UTF-8 encoding это будет работать со string Unicode, поскольку по сути эта function просто сравнивает byte, пока не встретит символ, заканчивающийся нулем. Также из-за особенностей UTF-8,  это можно использовать с SDL_qsort() для размещения string (примерно) в алфавитном порядке.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1342)

  Источник: [SDL_stdinc.h:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3836) · [LMX adapter: text.lm2:8158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8158) · [SDL_stdinc.h:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3854) · [LMX adapter: text.lm2:8158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8158)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbd3656442acc778).

  <a id="reading-method-capi_bbd3656442acc778"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8383)

  Сравните две string UTF-8  без учета регистра, вплоть до количества byte.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strncasecmp`](../../docs/core_catalog/bindings/text.lm2#L8383):**

  ```lm2
  text.sdl\strncasecmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать со string Unicode, используя метод "case-folding" для обработки подавляющего большинства человеческих языков с учетом регистра независимо от языкового стандарта системы. Он может иметь дело с расширением значений: например, немецкий символ Eszett может сравниваться с двумя символами ASCII 's'  и считаться совпадающим. Заметное исключение: он не обрабатывает турецкий символ 'i'; человеческий язык сложен!

  Поскольку он обрабатывает Unicode, он ожидает, что string будет правильно сформированной UTF-8
  , а не string произвольных byte с нулевым завершением. Недопустимые byte UTF-8 a рассматриваются как символ Юникода U+FFFD (REPLACEMENT
  CHARACTER), , то есть две string случайных bit могут оказаться совпадающими, если они преобразуются в одинаковое количество символов замены.

  Обратите внимание: хотя эта function предназначена для использования с UTF-8, `maxlen`
  , указано ограничение _byte_! Если предел попадает в середину многобайтовой последовательности UTF-8 , он может преобразовать часть последнего символа в один или несколько символов Юникода U+FFFD (REPLACEMENT CHARACTER) , чтобы не переполнять buffer.

  `maxlen` указывает максимальное количество byte для сравнения; если string соответствуют этому количеству byte (или обе соответствуют null terminator-терминатору до этого количества byte), они будут считаться равными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1386)

  Источник: [SDL_stdinc.h:3915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3915) · [LMX adapter: text.lm2:8372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8372) · [SDL_stdinc.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3952) · [LMX adapter: text.lm2:8372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_562063819a1d6e7e).

  <a id="reading-method-capi_562063819a1d6e7e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\strncmp`](../../docs/core_catalog/bindings/text.lm2#L8393)

  Сравните две string UTF-8  длиной до нескольких byte.

  **Результат:** меньше нуля, если str1 "less than" str2, больше нуля, если str1 "greater than" str2, и ноль, если string совпадают точно.

  **Форма вызова [`SDL_strncmp`](../../docs/core_catalog/bindings/text.lm2#L8393):**

  ```lm2
  text.sdl\strncmp(input_str1 input_str2 input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за особенностей кодирования UTF-8 encoding это будет работать со string Unicode, поскольку по сути эта function просто сравнивает byte, пока не встретит символ, заканчивающийся нулем. Также из-за особенностей UTF-8,  это можно использовать с SDL_qsort() для размещения string (примерно) в алфавитном порядке.

  Обратите внимание: хотя эта function предназначена для использования с UTF-8, , она выполняет побайтовое сравнение, а `maxlen` задает предел _byte_! Если предел оказывается в середине многобайтовой последовательности UTF-8 , сравниваться будет только часть последнего символа.

  `maxlen` указывает максимальное количество byte для сравнения; если string соответствуют этому количеству byte (или обе соответствуют null terminator-терминатору до этого количества byte), они будут считаться равными.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1361)

  Источник: [SDL_stdinc.h:3856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3856) · [LMX adapter: text.lm2:8372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8372) · [SDL_stdinc.h:3884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3884) · [LMX adapter: text.lm2:8372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e444bc77700641b0).

  <a id="reading-method-capi_e444bc77700641b0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strrchr`](../../docs/core_catalog/bindings/text.lm2#L8415)

  Найдите в string последний instance определенного byte.

  **Результат:** pointer на последний instance `c` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strrchr`](../../docs/core_catalog/bindings/text.lm2#L8415):**

  ```lm2
  text.sdl\strrchr(input_str input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск должен продолжаться до тех пор, пока не будет найден null terminator-терминатор, завершающий string.

  Обратите внимание, что это ищет _bytes_, а не _characters_, поэтому вы не можете сопоставить код Unicode > 255, независимо от кодировки символов.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1087)

  Источник: [SDL_stdinc.h:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3274) · [LMX adapter: text.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8398) · [SDL_stdinc.h:3291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3291) · [LMX adapter: text.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37898827164a8027).

  <a id="reading-method-capi_37898827164a8027"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strstr`](../../docs/core_catalog/bindings/text.lm2#L8143)

  Найдите в string первый instance определенной подстроки.

  **Результат:** pointer на первый instance `needle` в string или NULL, если он не найден.

  **Форма вызова [`SDL_strstr`](../../docs/core_catalog/bindings/text.lm2#L8143):**

  ```lm2
  text.sdl\strstr(input_haystack input_needle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поиск заканчивается, как только будет найдена запрошенная подстрока или null terminator-терминатор, завершающий string.

  Обратите внимание, что при этом ищутся string _bytes_, а не _characters_, поэтому поиск неверных и неполных последовательностей UTF-8  разрешен.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1125)

  Источник: [SDL_stdinc.h:3293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3293) · [LMX adapter: text.lm2:8127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8127) · [SDL_stdinc.h:3311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3311) · [LMX adapter: text.lm2:8127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abe86cc98825c506).

  <a id="reading-method-capi_abe86cc98825c506"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L215)

  Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

  **Форма вызова [`apr_cstr_casecmp`](../../docs/core_catalog/bindings/text.lm2#L215):**

  ```lm2
  text.apr\cstr_casecmp(input_str1 input_str2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает integer больше, равно или меньше 0 в зависимости от того, считается ли `str1` большим, равным или меньшим, чем `str2.`.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-283)

  Источник: [apr_cstr.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-149) · [LMX adapter: text.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-206) · [apr_cstr.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-161) · [LMX adapter: text.lm2:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_44941b95dfee448e).

  <a id="reading-method-capi_44941b95dfee448e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L276)

  Выполните сравнение двух string `atr1` и `atr2` без учета регистра, рассматривая значения верхнего и нижнего регистра буквенных символов стандарта 26 C/POSIX как эквивалентные. Расширенные латинские символы за пределами этого набора рассматриваются как уникальные октеты, независимо от текущей локали.

  **Форма вызова [`apr_cstr_casecmpn`](../../docs/core_catalog/bindings/text.lm2#L276):**

  ```lm2
  text.apr\cstr_casecmpn(input_str1 input_str2 input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает integer больше, равно или меньше 0 в зависимости от того, считается ли `str1` большим, равным или меньшим, чем `str2.`.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-300)

  Источник: [apr_cstr.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-163) · [LMX adapter: text.lm2:265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-265) · [apr_cstr.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-175) · [LMX adapter: text.lm2:265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_25c75f872f774a49).

  <a id="reading-method-capi_25c75f872f774a49"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L340)

  Возвращает `TRUE`, если `str` соответствует любому из элементов `list`, списка из нуля или более шаблонов glob.

  **Форма вызова [`apr_cstr_match_glob_list`](../../docs/core_catalog/bindings/text.lm2#L340):**

  ```lm2
  text.apr\cstr_match_glob_list(input_str input_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-78)

  Источник: [apr_cstr.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-99) · [LMX adapter: text.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-331) · [apr_cstr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-104) · [LMX adapter: text.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_62136220c38a4d21).

  <a id="reading-method-capi_62136220c38a4d21"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L348)

  Возвращает `TRUE` тогда и только тогда, когда `str` точно соответствует любому из элементов `list.`.

  **Форма вызова [`apr_cstr_match_list`](../../docs/core_catalog/bindings/text.lm2#L348):**

  ```lm2
  text.apr\cstr_match_list(input_str input_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-94)

  Источник: [apr_cstr.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-107) · [LMX adapter: text.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-331) · [apr_cstr.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-111) · [LMX adapter: text.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a7de0f68b5cca661).

  <a id="reading-method-capi_a7de0f68b5cca661"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.fnmatch`](../../docs/core_catalog/bindings/text.lm2#L293)

  Попробуйте сопоставить string с заданным шаблоном, верните APR_SUCCESS, если соответствует, иначе верните APR_FNM_NOMATCH. Обратите внимание, что не существует такого понятия, как незаконный шаблон.

  **Форма вызова [`apr_fnmatch`](../../docs/core_catalog/bindings/text.lm2#L293):**

  ```lm2
  text.apr\fnmatch(input_pattern input_strings input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если все flag не установлены, шаблон интерпретируется следующим образом:

  PATTERN: обратная косая черта, за которой следует любой символ, включая еще одну обратную косую черту.
  MATCHES: Именно этот персонаж.

  PATTERN: ?
  MATCHES: Любой одиночный символ.

  PATTERN: *
  MATCHES: Любая последовательность из нуля или более символов. (Обратите внимание, что несколько
  *s в строке эквивалентны единице.)

  PATTERN: Любой символ, кроме \?*[ или \ в конце шаблона. MATCHES: Именно этот символ. (С учетом регистра.)

  PATTERN: [за которым следует описание class, а затем ] MATCHES: один символ, описываемый описанием class.
  (Никогда не совпадает, если описание class доходит до конца строки без символа ].) Если первым символом описания class является ^ или !, смысл описания меняется на противоположный. Остальная часть описания class представляет собой список отдельных символов или пар символов, разделенных знаком -. Перед любым из этих символов может стоять обратная косая черта, которая игнорируется; это позволяет вам использовать символы ] и - в class символов, а также ^ и ! в начале.

  Шаблон соответствует одному символу, если он является одним из перечисленных символов или попадает в один из перечисленных диапазонов (включительно, с учетом регистра). Диапазоны, в которых первый символ больше второго, допустимы, но никогда не совпадают. Краевые случаи: [] никогда не соответствует, а [^] и [!] всегда совпадают, не потребляя символ.

  Обратите внимание, что эти шаблоны пытаются найти всю строку, а не просто найти подстроку, соответствующую шаблону.

  </details>

  **Реализация C:** [apr_fnmatch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=ru#line-194)

  Источник: [apr_fnmatch.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_fnmatch.h&lang=ru#line-65) · [LMX adapter: text.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-281) · [apr_fnmatch.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_fnmatch.h&lang=ru#line-120) · [LMX adapter: text.lm2:281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-281)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c503ed2843a35086).

  <a id="reading-method-capi_c503ed2843a35086"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L202)

  Определите, является ли данный шаблон регулярным выражением.

  **Результат:** ненулевое значение, если в шаблоне есть какие-либо символы-шарики

  **Форма вызова [`apr_fnmatch_test`](../../docs/core_catalog/bindings/text.lm2#L202):**

  ```lm2
  text.apr\fnmatch_test(input_pattern)
  ```

  <a id="worked-capi_02268407ea42fabc"></a>
  **Пример на LMX · `apr_fnmatch_test`**

  Сверим ответ `fnmatch_test` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := text.apr\fnmatch_test(pattern), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [apr_fnmatch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=ru#line-405)

  Источник: [apr_fnmatch.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_fnmatch.h&lang=ru#line-123) · [LMX adapter: text.lm2:195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-195) · [apr_fnmatch.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_fnmatch.h&lang=ru#line-128) · [LMX adapter: text.lm2:195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-195)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_02268407ea42fabc).

  <a id="reading-method-capi_02268407ea42fabc"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.match_glob`](../../docs/core_catalog/bindings/text.lm2#L367)

  Найдите в каталоге все файлы, соответствующие указанному шаблону. Возвращенный array может быть пустым, даже если был возвращен APR_SUCCESS.

  **Результат:** APR_SUCCESS, если ошибок обработки не произошло, в противном случае error code APR.

  **Форма вызова [`apr_match_glob`](../../docs/core_catalog/bindings/text.lm2#L367):**

  ```lm2
  text.apr\match_glob(input_dir_pattern input_result input_p)
  ```

  **Реализация C:** [apr_fnmatch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_fnmatch.c&lang=ru#line-438)

  Источник: [apr_fnmatch.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_fnmatch.h&lang=ru#line-130) · [LMX adapter: text.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-353) · [apr_fnmatch.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_fnmatch.h&lang=ru#line-143) · [LMX adapter: text.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1b1e1cff6f6941f6).

  <a id="reading-method-capi_1b1e1cff6f6941f6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L149)

  Выполните сравнение двух string в естественном порядке, игнорируя регистр string.

  **Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

  **Форма вызова [`apr_strnatcasecmp`](../../docs/core_catalog/bindings/text.lm2#L149):**

  ```lm2
  text.apr\strnatcasecmp(input_a input_b)
  ```

  **Реализация C:** [apr_strnatcmp.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strnatcmp.c&lang=ru#line-146)

  Источник: [apr_strings.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-78) · [LMX adapter: text.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-140) · [apr_strings.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-87) · [LMX adapter: text.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_632ed7047bb42203).

  <a id="reading-method-capi_632ed7047bb42203"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L158)

  Выполните естественное сравнение двух string.

  **Результат:** Либо <0, 0, или >0.  Если первая string меньше второй, возвращается <0, если они эквивалентны, возвращается 0, а если первая string больше второй, возвращается >0.

  **Форма вызова [`apr_strnatcmp`](../../docs/core_catalog/bindings/text.lm2#L158):**

  ```lm2
  text.apr\strnatcmp(input_a input_b)
  ```

  **Реализация C:** [apr_strnatcmp.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strnatcmp.c&lang=ru#line-139)

  Источник: [apr_strings.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-68) · [LMX adapter: text.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-140) · [apr_strings.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-76) · [LMX adapter: text.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f4e856cdebc56894).

  <a id="reading-method-capi_f4e856cdebc56894"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strcmp`](../../docs/core_catalog/bindings/text.lm2#L3079)

  **Форма вызова [`gb_strcmp`](../../docs/core_catalog/bindings/text.lm2#L3079):**

  ```lm2
  text.gb\strcmp(input_s1 input_s2)
  ```

  **Реализация в заголовке:** [gb.h:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6149) · [LMX adapter: text.lm2:3073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3073)

  Источник: [gb.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1368) · [LMX adapter: text.lm2:3073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3073)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1d5586ee8f9f0df3).

  <a id="reading-method-capi_1d5586ee8f9f0df3"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3142)

  **Форма вызова [`gb_string_are_equal`](../../docs/core_catalog/bindings/text.lm2#L3142):**

  ```lm2
  text.gb\string_are_equal(input_lhs input_rhs)
  ```

  **Реализация в заголовке:** [gb.h:6691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6691) · [LMX adapter: text.lm2:3136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3136)

  Источник: [gb.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1541) · [LMX adapter: text.lm2:3136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3136)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_8697b21451608327).

  <a id="reading-method-capi_8697b21451608327"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strncmp`](../../docs/core_catalog/bindings/text.lm2#L3179)

  **Форма вызова [`gb_strncmp`](../../docs/core_catalog/bindings/text.lm2#L3179):**

  ```lm2
  text.gb\strncmp(input_s1 input_s2 input_len)
  ```

  **Реализация в заголовке:** [gb.h:6217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6217) · [LMX adapter: text.lm2:3171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3171)

  Источник: [gb.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1369) · [LMX adapter: text.lm2:3171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3171)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_608a47ff2673f4f5).

  <a id="reading-method-capi_608a47ff2673f4f5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1534)

  **Форма вызова [`lmx_ea_strchr`](../../docs/core_catalog/bindings/text.lm2#L1534):**

  ```lm2
  text.ea_libc\lmx_ea_strchr(input_s input_c)
  ```

  **Реализация C:** [strchr.c:7 (strchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-46) · [LMX adapter: text.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_3a6fd19398f31ffe).

  <a id="reading-method-capi_3a6fd19398f31ffe"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1540)

  **Форма вызова [`lmx_ea_strchrnul`](../../docs/core_catalog/bindings/text.lm2#L1540):**

  ```lm2
  text.ea_libc\lmx_ea_strchrnul(input_s input_c)
  ```

  **Реализация C:** [strchrnul.c:13 (__strchrnul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchrnul.c&lang=ru#line-13)

  Источник: [lmx_ea_libc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-47) · [LMX adapter: text.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_0d5d07337858b7a6).

  <a id="reading-method-capi_0d5d07337858b7a6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1348)

  **Форма вызова [`lmx_ea_strcmp`](../../docs/core_catalog/bindings/text.lm2#L1348):**

  ```lm2
  text.ea_libc\lmx_ea_strcmp(input_a input_b)
  ```

  **Реализация C:** [strcmp.c:12 (strcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcmp.c&lang=ru#line-12)

  Источник: [lmx_ea_libc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-43) · [LMX adapter: text.lm2:1342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1342)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_f16b3223a7de23a8).

  <a id="reading-method-capi_f16b3223a7de23a8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1394)

  **Форма вызова [`lmx_ea_strcspn`](../../docs/core_catalog/bindings/text.lm2#L1394):**

  ```lm2
  text.ea_libc\lmx_ea_strcspn(input_s input_reject)
  ```

  **Реализация C:** [strcspn.c:8 (strcspn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcspn.c&lang=ru#line-8)

  Источник: [lmx_ea_libc.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-52) · [LMX adapter: text.lm2:1388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1388)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4b4594aaf822e48b).

  <a id="reading-method-capi_4b4594aaf822e48b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-more_systems_ea_overlap_move"></a>
  **Удалить префикс с перекрытием областей памяти**

  В строке «prefix:value» найдём двоеточие и сдвинем значение к началу. memmove корректно работает, когда исходная и целевая области перекрываются.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsEaOverlapMove:
      return: int
      run:
          buffer :[]char "prefix:value"
          prefix :size_t text.ea_libc\lmx_ea_strcspn(@buffer[0] ":")
          standard.assert(prefix = 6)
          remaining :size_t (text.ea_libc\lmx_ea_strlen(@buffer[0]) - prefix)
          standard.assert(os.memory\ea_libc\lmx_ea_memmove(@buffer[0] @buffer[prefix + 1] remaining) = @buffer[0])
          standard.assert(text.ea_libc\lmx_ea_strlen(@buffer[0]) = 5 && standard.strcmp(@buffer[0] "value") = 0)
          standard.puts("overlapping move: prefix:value -> value")
          return: 0
  ```

  Получится строка «value» длиной 5. Завершающий нулевой байт переносится вместе с содержимым.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.lm3&lang=ru&ref=main#line-1)

- [`text.lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1510)

  **Форма вызова [`lmx_ea_strncmp`](../../docs/core_catalog/bindings/text.lm2#L1510):**

  ```lm2
  text.ea_libc\lmx_ea_strncmp(input_a input_b input_n)
  ```

  <a id="worked-capi_893acb003324ce93"></a>
  **Пример на LMX · `lmx_ea_strncmp`**

  first и second — C strings «orbit» и «orbital». Сравним только первые пять bytes.

  ```lm2
  first :[]char "orbit"
  second :[]char "orbital"
  text.ea_libc\lmx_ea_strncmp(@first[0] @second[0] 5)
  ```

  Результат 0 означает равенство выбранного префикса. Полные строки различны: ограничение n является частью вопроса, который мы задали.

  **Реализация C:** [strncmp.c:12 (strncmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrncmp.c&lang=ru#line-12)

  Источник: [lmx_ea_libc.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-44) · [LMX adapter: text.lm2:1502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1502)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_893acb003324ce93).

  <a id="reading-method-capi_893acb003324ce93"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1546)

  **Форма вызова [`lmx_ea_strrchr`](../../docs/core_catalog/bindings/text.lm2#L1546):**

  ```lm2
  text.ea_libc\lmx_ea_strrchr(input_s input_c)
  ```

  **Реализация C:** [strrchr.c:7 (strrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrrchr.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-48) · [LMX adapter: text.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_fe23867f572ba5f5).

  <a id="reading-method-capi_fe23867f572ba5f5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1374)

  **Форма вызова [`lmx_ea_strspn`](../../docs/core_catalog/bindings/text.lm2#L1374):**

  ```lm2
  text.ea_libc\lmx_ea_strspn(input_s input_accept)
  ```

  **Реализация C:** [strspn.c:7 (strspn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrspn.c&lang=ru#line-7)

  Источник: [lmx_ea_libc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-51) · [LMX adapter: text.lm2:1368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1368)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4727878fa1459595).

  <a id="reading-method-capi_4727878fa1459595"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1384)

  **Форма вызова [`lmx_ea_strstr`](../../docs/core_catalog/bindings/text.lm2#L1384):**

  ```lm2
  text.ea_libc\lmx_ea_strstr(input_s input_needle)
  ```

  **Реализация C:** [strstr.c:38 (strstr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrstr.c&lang=ru#line-38)

  Источник: [lmx_ea_libc.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-49) · [LMX adapter: text.lm2:1378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1378)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_aed8f20708db2b49).

  <a id="reading-method-capi_aed8f20708db2b49"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3757)

  Проверьте, равны ли две интернированные string без учета регистра.

  **Результат:** Результат операции: если не все в порядке, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_string_caseless_isequal`](../../docs/core_catalog/bindings/text.lm2#L3757):**

  ```lm2
  text.libwapcaplet\lwc_string_caseless_isequal(input_str1 input_str2 input_ret)
  ```

  **Реализация в заголовке:** [libwapcaplet.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [LMX adapter: text.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3747)

  Источник: [libwapcaplet.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-233) · [LMX adapter: text.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3747) · [libwapcaplet.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-243) · [LMX adapter: text.lm2:3747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3747)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_f546403665630b2b).

  <a id="reading-method-capi_f546403665630b2b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.re_compile`](../../docs/core_catalog/bindings/text.lm2#L9338)

  Скомпилируйте шаблон string регулярного выражения в array regex_t.

  **Форма вызова [`re_compile`](../../docs/core_catalog/bindings/text.lm2#L9338):**

  ```lm2
  text.tiny_regex_c\re_compile(input_pattern)
  ```

  <a id="worked-capi_857e86208a906625"></a>
  **Пример на LMX · `re_compile`**

  digits — C string [0-9]+. Этот pattern принадлежит поддерживаемому tiny-regex-c подмножеству.

  ```lm2
  digits :[]char "[0-9]+\0"
  text.tiny_regex_c\re_compile(@digits[0])
  ```

  Результат использует static storage library: его не освобождают. Следующий re_compile или re_match перезаписывает этот compiled pattern; re_matchp должен использовать его раньше.

  **Реализация C:** [re.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-109)

  Источник: [re.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-49) · [LMX adapter: text.lm2:9332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9332) · [re.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-50) · [LMX adapter: text.lm2:9332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9332)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_857e86208a906625).

  <a id="reading-method-capi_857e86208a906625"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.re_match`](../../docs/core_catalog/bindings/text.lm2#L9352)

  Найдите совпадения с шаблоном txt внутри текста (сначала скомпилируется автоматически).

  **Форма вызова [`re_match`](../../docs/core_catalog/bindings/text.lm2#L9352):**

  ```lm2
  text.tiny_regex_c\re_match(input_pattern input_text input_matchlength)
  ```

  <a id="worked-capi_25f09bf8f4ed9160"></a>
  **Пример на LMX · `re_match`**

  whole — C string ^[0-9]+$; text по-прежнему moon42; length — writable int pointer.

  ```lm2
  whole :[]char "^[0-9]+$\0"
  sourceText :[]char "moon42\0"
  length :int 0
  text.tiny_regex_c\re_match(@whole[0] @sourceText[0] @length)
  ```

  Здесь результат — отсутствие совпадения: anchors ^ и $ требуют начала и конца строки. Для text = 42 этот вопрос имел бы другой ответ.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Публичные function:

  </details>

  **Реализация C:** [re.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-73)

  Источник: [re.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-72) · [re.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-57) · [LMX adapter: text.lm2:9343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_25f09bf8f4ed9160).

  <a id="reading-method-capi_25f09bf8f4ed9160"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

  <a id="scenario-data_regex_extract_price"></a>
  **Найти цену в строке**

  Регулярное выражение задаёт одну или несколько цифр, точку и ровно две цифры после неё. Поиск возвращает начало совпадения и записывает его длину в отдельную переменную.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  RegexExtractPrice:
      return: int
      run:
          []char:
              pricePattern := "[0-9]+\\.[0-9][0-9]\0"
              inputBytes := "price: 12.50 EUR\0"
          const: input :@char @inputBytes[0]
          int:
              length := 0
              offset := text.re_match(@pricePattern[0], input, @length)
          standard.assert(offset = 7 && length = 5)
          standard.assert(standard.memcmp(@inputBytes[offset], "12.50", length) = 0)
          standard.assert(standard.memcmp(@inputBytes[offset] "12.50" length) = 0)
          standard.puts("price: 12.50")
          return: 0
  ```

  В строке price: 12.50 EUR совпадение начинается с байта 7 и занимает 5 байт. Печатаем только найденный фрагмент: price: 12.50.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_extract_price.lm3&lang=ru&ref=main#line-1)

- [`text.re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9367)

  Найдите совпадения скомпилированного шаблона внутри текста.

  **Форма вызова [`re_matchp`](../../docs/core_catalog/bindings/text.lm2#L9367):**

  ```lm2
  text.tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
  ```

  <a id="worked-capi_c96d28a23380a292"></a>
  **Пример на LMX · `re_matchp`**

  compiled получен из [0-9]+; после этого re_compile и re_match ещё не вызывались. text — C string moon42; length указывает на writable int.

  ```lm2
  digits :[]char "[0-9]+\0"
  compiled :text.tiny_regex_c\re_t text.tiny_regex_c\re_compile(@digits[0])
  sourceText :[]char "moon42\0"
  length :int 0
  text.tiny_regex_c\re_matchp(compiled @sourceText[0] @length)
  ```

  Совпадение начинается с offset 4 и имеет length 2. Успешный search не утверждает, что вся строка состоит из цифр.

  **Реализация C:** [re.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-78)

  Источник: [re.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-53) · [LMX adapter: text.lm2:9357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9357) · [re.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.h&lang=ru#line-54) · [LMX adapter: text.lm2:9357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_c96d28a23380a292).

  <a id="reading-method-capi_c96d28a23380a292"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

  <a id="scenario-data_regex_reuse_pattern"></a>
  **Проверить несколько кодов одним шаблоном**

  Один раз подготовим шаблон кода из двух заглавных букв, дефиса и трёх цифр. Начало и конец строки включены в условие, поэтому лишний суффикс тоже считается ошибкой.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  RegexReusePattern:
      return: int
      run:
          []char:
              codePattern := "^[A-Z][A-Z]-[0-9][0-9][0-9]$\0"
              firstCode := "AB-123\0"
              secondCode := "ZX-009\0"
              lowercaseCode := "ab-123\0"
              extendedCode := "AB-123x\0"
          pattern :text.tiny_regex_c\re_t text.re_compile(@codePattern[0])
          length :int 0
          standard.assert(pattern != 0)
          standard.assert(text.re_matchp(pattern, @firstCode[0], @length) = 0 && length = 6)
          standard.assert(text.re_matchp(pattern, @secondCode[0], @length) = 0 && length = 6)
          standard.assert(text.re_matchp(pattern, @lowercaseCode[0], @length) = -1)
          standard.assert(text.re_matchp(pattern, @extendedCode[0], @length) = -1)
          standard.puts("codes: 2 accepted, 2 rejected")
          return: 0
  ```

  Коды AB-123 и ZX-009 проходят, ab-123 и AB-123x — нет. Используется один подготовленный шаблон tiny-regex-c; отдельного освобождения он не требует.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_regex_reuse_pattern.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_25f09bf8f4ed9160"></a>
### Пример на LMX · `re_match`

Найдём одно или несколько подряд идущих `a` в строке `caaab`. Передадим две строки C, `a+` и `caaab`, и место под длину совпадения.

```lm2
FindRun:
    const: pattern :@char
    const: subject :@char
    matchLength :@int
    return: int
    run:
        return: text.tiny_regex_c\re_match(pattern subject matchLength)
```

Функция возвращает смещение 1 и записывает в `matchLength` длину 3. Искомый участок — `aaa`.

[`re_match`](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#method-capi_25f09bf8f4ed9160) · [Исходные данные](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L59) · [Проверка вызова](../../docs/core_catalog/bindings/extras_tiny_regex_c.help.lm2#L79)

**Практические примеры**

- [Найти цену в строке](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#scenario-data_regex_extract_price)
- [Проверить несколько кодов одним шаблоном](../../docs/core_catalog/bindings/help/extras_tiny_regex_c.ru.md#scenario-data_regex_reuse_pattern)

<a id="purpose-editing"></a>
## Копирование, соединение и изменение

Копирование и соединение требуют достаточной ёмкости назначения. Функции выделения возвращают новый буфер, а ограниченные варианты отдельно сообщают длину или оставшееся место по своему контракту.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `src`, `source`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len`, `num_bytes`, `dst_size`, `dest_len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `dest`, `dst`, `src`, `other`, `src_a`, `src_a_len`, `src_b`, `src_b_len` | Назначение и источники копирования/соединения с длинами. Vec/nvec задаёт набор частей; sep_chars и chop_whitespace управляют разделением и обрезкой. |

- [`text.strdup`](../../docs/core_catalog/bindings/text.lm2#L8225)

  Выделить копию string.

  **Результат:** pointer на вновь выделенную string.

  **Форма вызова [`SDL_strdup`](../../docs/core_catalog/bindings/text.lm2#L8225):**

  ```lm2
  text.sdl\strdup(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом выделяется достаточно места для копии `str` с нулевым символом в конце, используя SDL_malloc, а затем копируется string в это пространство.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1008)

  Источник: [SDL_stdinc.h:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3148) · [LMX adapter: text.lm2:8218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8218) · [SDL_stdinc.h:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3164) · [LMX adapter: text.lm2:8218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8218)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61e0d5479bf73690).

  <a id="reading-method-capi_61e0d5479bf73690"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strlcat`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1d8465f49144ab5e)

  Объединить string.

  **Результат:** длина (в символах, исключая нулевой признак) string в `dst` плюс длина `src`.

  **Форма вызова `SDL_strlcat`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function добавляет до `maxlen` - SDL_strlen(dst) — символы 1 от `src` до конца string в `dst`, затем добавляет нулевой знак завершения.

  `src` и `dst` не должны перекрываться.

  Если `maxlen` - SDL_strlen(dst) - 1 меньше или равно 0, то `dst` не изменяется.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlcpy

  </details>

  **Реализация C:** [SDL_string.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-994)

  Источник: [SDL_stdinc.h:3120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3120) · [Описание LMX: platform_extra_sdl3.lmx:6354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6354) · [SDL_stdinc.h:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3146) · [Описание LMX: platform_extra_sdl3.lmx:6354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6354)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d8465f49144ab5e).

  <a id="reading-method-capi_1d8465f49144ab5e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\strlcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6bfecf8331e20cb2)

  Скопируйте string.

  **Результат:** длина (в символах, исключая нулевой знак-терминатор) `src`.

  **Форма вызова `SDL_strlcpy`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function копирует до `maxlen` - 1  символов из `src` в `dst`, а затем добавляет нулевой знак завершения.

  Если `maxlen` равен 0, символы не копируются и нулевой знак завершения не записывается.

  Если вы хотите скопировать string UTF-8 , но вам необходимо убедиться, что многобайтовые последовательности не обрезаются, рассмотрите возможность использования SDL_utf8strlcpy().

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_strlcat
  са: SDL_utf8strlcpy

  </details>

  **Реализация C:** [SDL_string.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-926)

  Источник: [SDL_stdinc.h:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3063) · [Описание LMX: platform_extra_sdl3.lmx:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6356) · [SDL_stdinc.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3090) · [Описание LMX: platform_extra_sdl3.lmx:6356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bfecf8331e20cb2).

  <a id="reading-method-capi_6bfecf8331e20cb2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strndup`](../../docs/core_catalog/bindings/text.lm2#L8529)

  Выделите копию string длиной до n символов.

  **Результат:** pointer на вновь выделенную string.

  **Форма вызова [`SDL_strndup`](../../docs/core_catalog/bindings/text.lm2#L8529):**

  ```lm2
  text.sdl\strndup(input_str input_maxlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом выделяется достаточно места для копии `str` с нулевым завершением, вплоть до `maxlen` byte, с использованием SDL_malloc, а затем копируется string в это пространство.

  Если длина string превышает `maxlen` byte, возвращаемая string будет иметь длину `maxlen` byte плюс null terminator-терминатор, который не включается в подсчет.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1018)

  Источник: [SDL_stdinc.h:3166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3166) · [LMX adapter: text.lm2:8520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8520) · [SDL_stdinc.h:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3189) · [LMX adapter: text.lm2:8520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb4b97f2346d72da).

  <a id="reading-method-capi_bb4b97f2346d72da"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.cpystrn`](../../docs/core_catalog/bindings/text.lm2#L951)

  Скопируйте до dst_size символов из src в dst; не копирует терминатор NUL в src, но всегда завершает dst с помощью NUL, несмотря ни на что.

  **Результат:** pointer на признак конца NUL string назначения, dst

  **Форма вызова [`apr_cpystrn`](../../docs/core_catalog/bindings/text.lm2#L951):**

  ```lm2
  text.apr\cpystrn(input_dst input_src input_dst_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание на различия между этой function и strncpy():
  1) strncpy() не всегда завершает работу NUL; apr_cpystrn() делает.
  2) strncpy() дополняет string назначения NUL, что часто не требуется; apr_cpystrn() — нет.
  3) strncpy() возвращает pointer на начало string dst; apr_cpystrn() возвращает pointer на терминатор NUL dst, чтобы разрешить проверку на усечение.

  </details>

  **Реализация C:** [apr_cpystrn.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-46)

  Источник: [apr_strings.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-185) · [LMX adapter: text.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-938) · [apr_strings.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-207) · [LMX adapter: text.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-938)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_19c1783d5f276695).

  <a id="reading-method-capi_19c1783d5f276695"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L455)

  Аналогично apr_cstr_split(), но добавляется к существующему `array` вместо создания нового. Выделите скопированные подстроки в `pool` (т. е. вызывающая сторона решает, передавать ли `array`->pool как `pool` или нет).

  **Форма вызова [`apr_cstr_split_append`](../../docs/core_catalog/bindings/text.lm2#L455):**

  ```lm2
  text.apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-30)

  Источник: [apr_cstr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-86) · [LMX adapter: text.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-442) · [apr_cstr.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-92) · [LMX adapter: text.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_fb196e7cfc44af2c).

  <a id="reading-method-capi_fb196e7cfc44af2c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.pmemdup`](../../docs/core_catalog/bindings/text.lm2#L785)

  Дублировать блок memory.

  **Результат:** Новый блок memory или NULL, если m == NULL.

  **Форма вызова [`apr_pmemdup`](../../docs/core_catalog/bindings/text.lm2#L785):**

  ```lm2
  text.apr\pmemdup(input_p input_m input_n)
  ```

  **Реализация C:** [apr_strings.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-112)

  Источник: [apr_strings.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-127) · [LMX adapter: text.lm2:774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-774) · [apr_strings.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-135) · [LMX adapter: text.lm2:774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-774)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f54519932b76938a).

  <a id="reading-method-capi_f54519932b76938a"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`text.pstrcat`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57214cabfddf0ade)

  Объединение нескольких string с выделением memory из пула... string для объединения. Последняя string должна быть NULL.

  **Результат:** Новая string

  **Форма вызова `apr_pstrcat`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_strings.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-123)

  Источник: [apr_strings.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-141) · [Описание LMX: platform_extra_apr.lmx:653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-653) · [apr_strings.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-147) · [Описание LMX: platform_extra_apr.lmx:653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_57214cabfddf0ade).

  <a id="reading-method-capi_57214cabfddf0ade"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L868)

  Объединить несколько string, указанных в векторе в стиле writev.

  **Результат:** Новая string

  **Форма вызова [`apr_pstrcatv`](../../docs/core_catalog/bindings/text.lm2#L868):**

  ```lm2
  text.apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
  ```

  **Реализация C:** [apr_strings.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-177)

  Источник: [apr_strings.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-153) · [LMX adapter: text.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-855) · [apr_strings.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-161) · [LMX adapter: text.lm2:855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-855)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5d4ac8c23534e143).

  <a id="reading-method-capi_5d4ac8c23534e143"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.pstrdup`](../../docs/core_catalog/bindings/text.lm2#L632)

  дублировать string в memory, выделенную из пула

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrdup`](../../docs/core_catalog/bindings/text.lm2#L632):**

  ```lm2
  text.apr\pstrdup(input_p input_s)
  ```

  **Реализация C:** [apr_strings.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-69)

  Источник: [apr_strings.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-89) · [LMX adapter: text.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-623) · [apr_strings.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-95) · [LMX adapter: text.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_10bbc57a0873c1a0).

  <a id="reading-method-capi_10bbc57a0873c1a0"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L650)

  Создайте string с нулевым завершением, скопировав последовательность символов и добавив нулевой byte. Это более быстрая альтернатива apr_pstrndup(), которую можно использовать, когда вы знаете, что дублируемая string действительно содержит 'n' или более символов. Если string может содержать меньше символов, используйте apr_pstrndup().

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrmemdup`](../../docs/core_catalog/bindings/text.lm2#L650):**

  ```lm2
  text.apr\pstrmemdup(input_p input_s input_n)
  ```

  **Реализация C:** [apr_strings.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-99)

  Источник: [apr_strings.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-97) · [LMX adapter: text.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-637) · [apr_strings.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-109) · [LMX adapter: text.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-637)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_70c18b1ef91f5938).

  <a id="reading-method-capi_70c18b1ef91f5938"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`text.pstrndup`](../../docs/core_catalog/bindings/text.lm2#L661)

  Дублировать не более n символов string в memory, выделенную из пула; новая string будет завершаться NUL. Объем memory, выделенной из пула, равен длине возвращаемой string, включая терминатор NUL.

  **Результат:** Новая string или NULL, если s == NULL.

  **Форма вызова [`apr_pstrndup`](../../docs/core_catalog/bindings/text.lm2#L661):**

  ```lm2
  text.apr\pstrndup(input_p input_s input_n)
  ```

  **Реализация C:** [apr_strings.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-82)

  Источник: [apr_strings.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-115) · [LMX adapter: text.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-637) · [apr_strings.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-125) · [LMX adapter: text.lm2:637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-637)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3fc2951dc009fa86).

  <a id="reading-method-capi_3fc2951dc009fa86"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.str_concat`](../../docs/core_catalog/bindings/text.lm2#L3476)

  **Форма вызова [`gb_str_concat`](../../docs/core_catalog/bindings/text.lm2#L3476):**

  ```lm2
  text.gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
  ```

  **Реализация в заголовке:** [gb.h:6284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6284) · [LMX adapter: text.lm2:3462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3462)

  Источник: [gb.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1384) · [LMX adapter: text.lm2:3462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3462)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_767bad30d6031f5e).

  <a id="reading-method-capi_767bad30d6031f5e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strcpy`](../../docs/core_catalog/bindings/text.lm2#L3417)

  **Форма вызова [`gb_strcpy`](../../docs/core_catalog/bindings/text.lm2#L3417):**

  ```lm2
  text.gb\strcpy(input_dest input_source)
  ```

  **Реализация в заголовке:** [gb.h:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6156) · [LMX adapter: text.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3410)

  Источник: [gb.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1370) · [LMX adapter: text.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3410)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a552847d2b016ece).

  <a id="reading-method-capi_a552847d2b016ece"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3151)

  **Форма вызова [`gb_string_allocation_size`](../../docs/core_catalog/bindings/text.lm2#L3151):**

  ```lm2
  text.gb\string_allocation_size(input_str)
  ```

  <a id="worked-capi_7ee94d32bf1689aa"></a>
  **Пример на LMX · `gb_string_allocation_size`**

  Соберём входные данные для `string_allocation_size` в одном описании метода.

  ```lm2
  ReadStringAllocationSize:
      const: str :text.gb\gbString
      return: text.gb\isize
      run:
          return: text.gb\string_allocation_size(str)
  ```

  При вызове `run` получим значение типа `isize`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [gb.h:6685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6685) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  Источник: [gb.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1540) · [LMX adapter: text.lm2:3146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3146)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7ee94d32bf1689aa).

  <a id="reading-method-capi_7ee94d32bf1689aa"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`text.string_append`](../../docs/core_catalog/bindings/text.lm2#L3393)

  **Форма вызова [`gb_string_append`](../../docs/core_catalog/bindings/text.lm2#L3393):**

  ```lm2
  text.gb\string_append(input_str input_other)
  ```

  **Реализация в заголовке:** [gb.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6594) · [LMX adapter: text.lm2:3386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3386)

  Источник: [gb.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1533) · [LMX adapter: text.lm2:3386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3386)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7e4aad9d53d1a70b).

  <a id="reading-method-capi_7e4aad9d53d1a70b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_append_fmt`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_65b4a0d41341f720)

  **Форма вызова `gb_string_append_fmt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:6625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6625) · [Описание LMX: bundles_extra_gb.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-633)

  Источник: [gb.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1537) · [Описание LMX: bundles_extra_gb.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_65b4a0d41341f720).

  <a id="reading-method-capi_65b4a0d41341f720"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3381)

  **Форма вызова [`gb_string_append_length`](../../docs/core_catalog/bindings/text.lm2#L3381):**

  ```lm2
  text.gb\string_append_length(input_str input_other input_num_bytes)
  ```

  **Реализация в заголовке:** [gb.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6596) · [LMX adapter: text.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3372)

  Источник: [gb.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1534) · [LMX adapter: text.lm2:3372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3372)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_606c6d997b2cd81f).

  <a id="reading-method-capi_606c6d997b2cd81f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3367)

  **Форма вызова [`gb_string_appendc`](../../docs/core_catalog/bindings/text.lm2#L3367):**

  ```lm2
  text.gb\string_appendc(input_str input_other)
  ```

  **Реализация в заголовке:** [gb.h:6612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6612) · [LMX adapter: text.lm2:3360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3360)

  Источник: [gb.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1535) · [LMX adapter: text.lm2:3360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3360)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_1a8916caeac40b05).

  <a id="reading-method-capi_1a8916caeac40b05"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3309)

  **Форма вызова [`gb_string_duplicate`](../../docs/core_catalog/bindings/text.lm2#L3309):**

  ```lm2
  text.gb\string_duplicate(input_a input_str)
  ```

  **Реализация в заголовке:** [gb.h:6578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6578) · [LMX adapter: text.lm2:3302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3302)

  Источник: [gb.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1528) · [LMX adapter: text.lm2:3302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3302)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_f0ec5dc28dff3e1d).

  <a id="reading-method-capi_f0ec5dc28dff3e1d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_trim`](../../docs/core_catalog/bindings/text.lm2#L3356)

  **Форма вызова [`gb_string_trim`](../../docs/core_catalog/bindings/text.lm2#L3356):**

  ```lm2
  text.gb\string_trim(input_str input_cut_set)
  ```

  **Реализация в заголовке:** [gb.h:6709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6709) · [LMX adapter: text.lm2:3349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3349)

  Источник: [gb.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1542) · [LMX adapter: text.lm2:3349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3349)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_12c22550d462ce20).

  <a id="reading-method-capi_12c22550d462ce20"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3118)

  **Форма вызова [`gb_string_trim_space`](../../docs/core_catalog/bindings/text.lm2#L3118):**

  ```lm2
  text.gb\string_trim_space(input_str)
  ```

  **Реализация в заголовке:** [gb.h:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6734) · [LMX adapter: text.lm2:3113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3113)

  Источник: [gb.h:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1543) · [LMX adapter: text.lm2:3113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3113)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_40565e9e92a13e7c).

  <a id="reading-method-capi_40565e9e92a13e7c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3457)

  **Форма вызова [`gb_strlcpy`](../../docs/core_catalog/bindings/text.lm2#L3457):**

  ```lm2
  text.gb\strlcpy(input_dest input_source input_len)
  ```

  **Реализация в заголовке:** [gb.h:6182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6182) · [LMX adapter: text.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3448)

  Источник: [gb.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1372) · [LMX adapter: text.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3448)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0d1429514e532727).

  <a id="reading-method-capi_0d1429514e532727"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strncpy`](../../docs/core_catalog/bindings/text.lm2#L3444)

  **Форма вызова [`gb_strncpy`](../../docs/core_catalog/bindings/text.lm2#L3444):**

  ```lm2
  text.gb\strncpy(input_dest input_source input_len)
  ```

  **Реализация в заголовке:** [gb.h:6166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6166) · [LMX adapter: text.lm2:3435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3435)

  Источник: [gb.h:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1371) · [LMX adapter: text.lm2:3435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3435)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_6a7064eff66fc27a).

  <a id="reading-method-capi_6a7064eff66fc27a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1403)

  **Форма вызова [`lmx_ea_strdup`](../../docs/core_catalog/bindings/text.lm2#L1403):**

  ```lm2
  text.ea_libc\lmx_ea_strdup(input_s)
  ```

  **Реализация C:** [strdup.c:42 (strdup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrdup.c&lang=ru#line-42)

  Источник: [lmx_ea_libc.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-56) · [LMX adapter: text.lm2:1398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1398)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_4c096699a7ad0c90).

  <a id="reading-method-capi_4c096699a7ad0c90"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1596)

  **Форма вызова [`lmx_ea_strndup`](../../docs/core_catalog/bindings/text.lm2#L1596):**

  ```lm2
  text.ea_libc\lmx_ea_strndup(input_s input_n)
  ```

  **Реализация C:** [strndup.c:41 (strndup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrndup.c&lang=ru#line-41)

  Источник: [lmx_ea_libc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-57) · [LMX adapter: text.lm2:1589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1589)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_af70e9b7496fadeb).

  <a id="reading-method-capi_af70e9b7496fadeb"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L3788)

  Интернировать подстроку.

  **Результат:** Результат операции: если не OK, то значение, указанное `ret`, не будет действительным.

  **Форма вызова [`lwc_intern_substring`](../../docs/core_catalog/bindings/text.lm2#L3788):**

  ```lm2
  text.libwapcaplet\lwc_intern_substring(input_str input_ssoffset input_sslen input_ret)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Интернировать подпоследовательность предоставленного ::lwc_string.

  </details>

  **Реализация C:** [libwapcaplet.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Fsrc%2Flibwapcaplet.c&lang=ru#line-152)

  Источник: [libwapcaplet.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-93) · [LMX adapter: text.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3776) · [libwapcaplet.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwapcaplet%2Finclude%2Flibwapcaplet%2Flibwapcaplet.h&lang=ru#line-105) · [LMX adapter: text.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3776)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libwapcaplet.ru.md#method-capi_6572edc5705ca087).

  <a id="reading-method-capi_6572edc5705ca087"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="purpose-tokenization"></a>
## Разделение и разбор

Разбиение выделяет части строки по разделителям. Экранирование готовит текст для конкретного формата — URI, XML, shell или LDAP; его правила выбирают по месту последующего использования.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `input` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `len`, `slen`, `srclen`, `bufsize` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `escaped`, `colon`, `dest`, `quote`, `reserved`, `forbid`, `plus`, `partial` | Результат экранирования/разбора, символы и флаги выбранного формата. Sep задаёт разделитель, token_context/cont сохраняет позицию между вызовами разбиения. |

- [`text.cstr_split`](../../docs/core_catalog/bindings/text.lm2#L309)

  Разделите `input` на подстроки, интерпретируя любой char из `sep` как разделитель token.

  **Форма вызова [`apr_cstr_split`](../../docs/core_catalog/bindings/text.lm2#L309):**

  ```lm2
  text.apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает array копий этих подстрок (простая константа char*), выделяя как array, так и копии в `pool.`.

  Ни один из элементов, добавленных в array, не содержит символов `sep_chars`, и ни один из новых элементов не является пустым (таким образом, возможно, что возвращаемый array будет иметь нулевую длину).

  Если `chop_whitespace` равен TRUE, удалите начальные и конечные пробелы из возвращаемых string.

  с: Новое в 1.6

  </details>

  **Реализация C:** [apr_cstr.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-67)

  Источник: [apr_cstr.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-65) · [LMX adapter: text.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-298) · [apr_cstr.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-81) · [LMX adapter: text.lm2:298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-298)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_da04f6f860128155).

  <a id="reading-method-capi_da04f6f860128155"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L382)

  Получите следующий token из `*str`, интерпретируя любой char из `sep` как разделитель token. Разделители в начале `str` будут пропущены. Возвращает pointer на начало первого token в `*str` или NULL, если token не осталось. Изменяет `str` таким образом, что следующий вызов вернет следующий token.

  **Форма вызова [`apr_cstr_tokenize`](../../docs/core_catalog/bindings/text.lm2#L382):**

  ```lm2
  text.apr\cstr_tokenize(input_sep input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: содержимое `*str` может быть изменено с помощью этой function.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-110)

  Источник: [apr_cstr.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-114) · [LMX adapter: text.lm2:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-372) · [apr_cstr.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-125) · [LMX adapter: text.lm2:372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-372)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a61220feb4e1dbd6).

  <a id="reading-method-capi_a61220feb4e1dbd6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.escape_echo`](../../docs/core_catalog/bindings/text.lm2#L1019)

  Экранирование управляющих символов в строке, как это выполняется командой оболочки 'echo'. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_echo`](../../docs/core_catalog/bindings/text.lm2#L1019):**

  ```lm2
  text.apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой символ, отличный от ascii, будет закодирован как «\\xHH», где HH — шестнадцатеричный код символа.

  Если кавычка не равна нулю, символ кавычки double также будет экранирован.

  </details>

  **Реализация C:** [apr_escape.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-831)

  Источник: [apr_escape.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-303) · [LMX adapter: text.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1002) · [apr_escape.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-322) · [LMX adapter: text.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c75ccc117ee11c48).

  <a id="reading-method-capi_c75ccc117ee11c48"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.escape_entity`](../../docs/core_catalog/bindings/text.lm2#L1039)

  Примените кодировку объекта к string. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_entity`](../../docs/core_catalog/bindings/text.lm2#L1039):**

  ```lm2
  text.apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если toasc не равен нулю, любой символ, отличный от ascii, будет закодирован как «%\#ddd;», где ddd — десятичный код символа.

  </details>

  **Реализация C:** [apr_escape.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-526)

  Источник: [apr_escape.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-237) · [LMX adapter: text.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1023) · [apr_escape.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-253) · [LMX adapter: text.lm2:1023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_f75cd60bbac14859).

  <a id="reading-method-capi_f75cd60bbac14859"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1135)

  Преобразование двоичных данных в шестнадцатеричную кодировку.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

  **Форма вызова [`apr_escape_hex`](../../docs/core_catalog/bindings/text.lm2#L1135):**

  ```lm2
  text.apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
  ```

  **Реализация C:** [apr_escape.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-980)

  Источник: [apr_escape.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-345) · [LMX adapter: text.lm2:1120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1120) · [apr_escape.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-354) · [LMX adapter: text.lm2:1120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1120)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9feb97c3afad6cd3).

  <a id="reading-method-capi_9feb97c3afad6cd3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1155)

  Примените экранирование LDAP к двоичным данным. Символы из RFC4514 и RFC4515 экранируются своими шестнадцатеричными эквивалентами.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL.

  **Форма вызова [`apr_escape_ldap`](../../docs/core_catalog/bindings/text.lm2#L1155):**

  ```lm2
  text.apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
  ```

  **Реализация C:** [apr_escape.c:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1144)

  Источник: [apr_escape.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-397) · [LMX adapter: text.lm2:1140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1140) · [apr_escape.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-408) · [LMX adapter: text.lm2:1140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ce0dbe7f794cfc9d).

  <a id="reading-method-capi_ce0dbe7f794cfc9d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.escape_path`](../../docs/core_catalog/bindings/text.lm2#L998)

  Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808. Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_path`](../../docs/core_catalog/bindings/text.lm2#L998):**

  ```lm2
  text.apr\escape_path(input_escaped input_path input_slen input_partial input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлен партиал, os_escape_path() предполагает, что путь будет добавлен к чему-то, содержащему '/' (и, следовательно, не имеет префикса "./").

  </details>

  **Реализация C:** [apr_escape.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-369)

  Источник: [apr_escape.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-168) · [LMX adapter: text.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-980) · [apr_escape.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-187) · [LMX adapter: text.lm2:980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1776000e12102593).

  <a id="reading-method-capi_1776000e12102593"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`text.escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L1057)

  Выход из сегмента пути, как определено в RFC1808.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L1057):**

  ```lm2
  text.apr\escape_path_segment(input_escaped input_str input_slen input_len)
  ```

  **Реализация C:** [apr_escape.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-301)

  Источник: [apr_escape.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-144) · [LMX adapter: text.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1044) · [apr_escape.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-154) · [LMX adapter: text.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_72e952d197f1cf64).

  <a id="reading-method-capi_72e952d197f1cf64"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`text.escape_shell`](../../docs/core_catalog/bindings/text.lm2#L1067)

  Выполните экранирование оболочки для предоставленной string.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_escape_shell`](../../docs/core_catalog/bindings/text.lm2#L1067):**

  ```lm2
  text.apr\escape_shell(input_escaped input_str input_slen input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экранирование оболочки приводит к тому, что перед символами ставится префикс «\».

  </details>

  **Реализация C:** [apr_escape.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-41)

  Источник: [apr_escape.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-73) · [LMX adapter: text.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1044) · [apr_escape.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-85) · [LMX adapter: text.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0460221c9d7632a6).

  <a id="reading-method-capi_0460221c9d7632a6"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L1077)

  Урленкодируйте string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1..

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или если движение было NULL.

  **Форма вызова [`apr_escape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L1077):**

  ```lm2
  text.apr\escape_urlencoded(input_escaped input_str input_slen input_len)
  ```

  **Реализация C:** [apr_escape.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-452)

  Источник: [apr_escape.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-211) · [LMX adapter: text.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1044) · [apr_escape.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-222) · [LMX adapter: text.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_bab85f5ed6b14f12).

  <a id="reading-method-capi_bab85f5ed6b14f12"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.getopt`](../../docs/core_catalog/bindings/text.lm2#L476)

  Разберите параметры, инициализированные apr_getopt_init().

  **Результат:** При выходе есть четыре потенциальных значения статуса. Они:

  APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

  **Форма вызова [`apr_getopt`](../../docs/core_catalog/bindings/text.lm2#L476):**

  ```lm2
  text.apr\getopt(input_os input_opts input_option_ch input_option_arg)
  ```

  **Реализация C:** [getopt.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=ru#line-71)

  Источник: [apr_getopt.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_getopt.h&lang=ru#line-106) · [LMX adapter: text.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-460) · [apr_getopt.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_getopt.h&lang=ru#line-122) · [LMX adapter: text.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cb3298ea05feb940).

  <a id="reading-method-capi_cb3298ea05feb940"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1187)

  Инициализируйте argument для анализа с помощью apr_getopt(). argument 3 и 4 чаще всего представляют собой argc и argv из main(argc, argv). Параметр (*os)->errfn инициализируется значением fprintf(stderr..., но может быть переопределен.

  **Форма вызова [`apr_getopt_init`](../../docs/core_catalog/bindings/text.lm2#L1187):**

  ```lm2
  text.apr\getopt_init(input_os input_cont input_argc input_argv)
  ```

  **Реализация C:** [getopt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=ru#line-40)

  Источник: [apr_getopt.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_getopt.h&lang=ru#line-94) · [LMX adapter: text.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1174) · [apr_getopt.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_getopt.h&lang=ru#line-103) · [LMX adapter: text.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2d9d7b53a30c3592).

  <a id="reading-method-capi_2d9d7b53a30c3592"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.getopt_long`](../../docs/core_catalog/bindings/text.lm2#L503)

  Анализируйте параметры, инициализированные функцией apr_getopt_init(), принимая длинные параметры, начинающиеся с "--", в дополнение к односимвольным параметрам, начинающимся с "-".

  **Результат:** При выходе есть четыре потенциальных значения статуса.   Они:

  APR_EOF -- Больше нет опций для анализа APR_BADCH -- Обнаружен неверный символ опции APR_BADARG -- За flag опции не следует argument APR_SUCCESS -- Найдена следующая опция.

  Когда возвращается APR_SUCCESS, os->ind возвращает index первого argument, не являющегося опцией.  В случае ошибки сообщение будет выведено на стандартный вывод, если для параметра os->err установлено значение 0.  Если для os->interleave установлено ненулевое значение, параметры могут идти после argument, а os->argv будет переставлен так, чтобы в конце оставались argument, не являющиеся параметрами (исходный argv не затрагивается).

  **Форма вызова [`apr_getopt_long`](../../docs/core_catalog/bindings/text.lm2#L503):**

  ```lm2
  text.apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
  ```

  **Реализация C:** [getopt.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmisc%2Funix%2Fgetopt.c&lang=ru#line-200)

  Источник: [apr_getopt.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_getopt.h&lang=ru#line-125) · [LMX adapter: text.lm2:481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-481) · [apr_getopt.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_getopt.h&lang=ru#line-150) · [LMX adapter: text.lm2:481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-481)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_0c1366c721fc4af2).

  <a id="reading-method-capi_0c1366c721fc4af2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.password_get`](../../docs/core_catalog/bindings/text.lm2#L326)

  Отобразите приглашение и прочитайте пароль со стандартного ввода. Если введенный пароль необходимо обрезать, чтобы он поместился в предоставленный buffer, будет возвращен APR_ENAMETOOLONG. Обратите внимание, что параметр bufsize передается по ссылке без причины; его значение никогда не будет изменено function apr_password_get().

  **Форма вызова [`apr_password_get`](../../docs/core_catalog/bindings/text.lm2#L326):**

  ```lm2
  text.apr\password_get(input_prompt input_pwbuf input_bufsize)
  ```

  **Реализация C:** [apr_getpass.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fpasswd%2Fapr_getpass.c&lang=ru#line-232)

  Источник: [apr_lib.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_lib.h&lang=ru#line-178) · [LMX adapter: text.lm2:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-314) · [apr_lib.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_lib.h&lang=ru#line-189) · [LMX adapter: text.lm2:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_08b2fd8c4cf62db8).

  <a id="reading-method-capi_08b2fd8c4cf62db8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L716)

  Экранируйте управляющие символы в строке, как это выполняется командой оболочки 'echo', и возвращайте результаты из пула. Символы заменяются следующим образом: \`alert` (колокольчик), \`backspace`, \\f перевод с новой строки, \\n новая строка, \\r возврат каретки, \\t горизонтальная табуляция, \\v вертикальная табуляция, \\ обратная косая черта.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_echo`](../../docs/core_catalog/bindings/text.lm2#L716):**

  ```lm2
  text.apr\pescape_echo(input_p input_str input_quote)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой символ, отличный от ascii, будет закодирован как «\\xHH», где HH — шестнадцатеричный код символа.

  Если кавычка не равна нулю, символ кавычки double также будет экранирован.

  </details>

  **Реализация C:** [apr_escape.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-961)

  Источник: [apr_escape.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-325) · [LMX adapter: text.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-702) · [apr_escape.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-342) · [LMX adapter: text.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_439c88530ec57253).

  <a id="reading-method-capi_439c88530ec57253"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L734)

  Примените кодировку объекта к string, возвращая результат из пула. Символы заменяются следующим образом: '<' становится '\<', '>'  становится '\>', '&'  становится '\&', кавычка double становится '\"", а одинарная кавычка становится '\''.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_entity`](../../docs/core_catalog/bindings/text.lm2#L734):**

  ```lm2
  text.apr\pescape_entity(input_p input_str input_toasc)
  ```

  **Реализация C:** [apr_escape.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-638)

  Источник: [apr_escape.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-256) · [LMX adapter: text.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-720) · [apr_escape.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-267) · [LMX adapter: text.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ef04623a076492de).

  <a id="reading-method-capi_ef04623a076492de"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L803)

  Преобразуйте двоичные данные в шестнадцатеричную кодировку и возвращайте результаты из пула.

  **Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

  **Форма вызова [`apr_pescape_hex`](../../docs/core_catalog/bindings/text.lm2#L803):**

  ```lm2
  text.apr\pescape_hex(input_p input_src input_slen input_colon)
  ```

  **Реализация C:** [apr_escape.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1013)

  Источник: [apr_escape.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-357) · [LMX adapter: text.lm2:790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-790) · [apr_escape.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-367) · [LMX adapter: text.lm2:790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8026b71bc847ee57).

  <a id="reading-method-capi_8026b71bc847ee57"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L822)

  Примените экранирование LDAP к двоичным данным и верните результаты из пула. Символы из RFC4514 и RFC4515 экранируются их шестнадцатеричными эквивалентами.

  **Результат:** buffer с нулевым заполнением, выделенный из пула в случае успеха, или NULL, если src был NULL.

  **Форма вызова [`apr_pescape_ldap`](../../docs/core_catalog/bindings/text.lm2#L822):**

  ```lm2
  text.apr\pescape_ldap(input_p input_src input_slen input_flags)
  ```

  **Реализация C:** [apr_escape.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1195)

  Источник: [apr_escape.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-411) · [LMX adapter: text.lm2:808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-808) · [apr_escape.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-423) · [LMX adapter: text.lm2:808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-808)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_98649d336583e089).

  <a id="reading-method-capi_98649d336583e089"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pescape_path`](../../docs/core_catalog/bindings/text.lm2#L698)

  Преобразует путь OS в URL зависимым от OS способом, как определено в RFC1808, возвращая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

  **Форма вызова [`apr_pescape_path`](../../docs/core_catalog/bindings/text.lm2#L698):**

  ```lm2
  text.apr\pescape_path(input_p input_str input_partial)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Во всех случаях, если ':' встречается перед первым '/' в URL, перед URL должен быть префикс "./" (или ':' должен быть экранирован). В случае Unix это означает оставить '/' в покое, а в остальном делать то, что делает escape_path_segment(). По соображениям эффективности мы не используем escape_path_segment(), который предоставлен для справки. Опять же, RFC 1808  — это место, где этот материал определен.

  Если установлен партиал, os_escape_path() предполагает, что путь будет добавлен к чему-то, содержащему '/' (и, следовательно, не имеет префикса "./").

  </details>

  **Реализация C:** [apr_escape.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-433)

  Источник: [apr_escape.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-190) · [LMX adapter: text.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-686) · [apr_escape.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-208) · [LMX adapter: text.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-686)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67f6e595732efb9f).

  <a id="reading-method-capi_67f6e595732efb9f"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`text.pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L588)

  Выход из сегмента пути, как определено в RFC1808, с возвратом результата из пула.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_pescape_path_segment`](../../docs/core_catalog/bindings/text.lm2#L588):**

  ```lm2
  text.apr\pescape_path_segment(input_p input_str)
  ```

  **Реализация C:** [apr_escape.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-350)

  Источник: [apr_escape.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-157) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578) · [apr_escape.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-165) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_5ec4c2fc29c4905b).

  <a id="reading-method-capi_5ec4c2fc29c4905b"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`text.pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L597)

  Выполните экранирование оболочки для предоставленной string, вернув результат из пула.

  **Результат:** закодированная string, выделенная из пула, или исходная string, если не было экранирования или string была NULL.

  **Форма вызова [`apr_pescape_shell`](../../docs/core_catalog/bindings/text.lm2#L597):**

  ```lm2
  text.apr\pescape_shell(input_p input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экранирование оболочки приводит к тому, что перед символами ставится префикс «\».

  Если ни один символ не был экранирован, возвращается исходная string.

  </details>

  **Реализация C:** [apr_escape.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-100)

  Источник: [apr_escape.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-88) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578) · [apr_escape.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-100) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_e3f5be933867d5a9).

  <a id="reading-method-capi_e3f5be933867d5a9"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L607)

  Urlencode — string, как определено в http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1,, возвращающая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если символы не закодированы или если string была NULL.

  **Форма вызова [`apr_pescape_urlencoded`](../../docs/core_catalog/bindings/text.lm2#L607):**

  ```lm2
  text.apr\pescape_urlencoded(input_p input_str)
  ```

  <a id="worked-capi_2f4f6874bb5ca484"></a>
  **Пример на LMX · `apr_pescape_urlencoded`**

  Сохраним адрес, возвращённый `pescape_urlencoded`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char text.apr\pescape_urlencoded(p str)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_escape.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-508)

  Источник: [apr_escape.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-225) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578) · [apr_escape.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-234) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_2f4f6874bb5ca484).

  <a id="reading-method-capi_2f4f6874bb5ca484"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L619)

  Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

  **Результат:** string, выделяемая из пула в случае успеха, исходная string, если символы не закодированы или string имеет вид NULL.

  **Форма вызова [`apr_punescape_entity`](../../docs/core_catalog/bindings/text.lm2#L619):**

  ```lm2
  text.apr\punescape_entity(input_p input_str)
  ```

  **Реализация C:** [apr_escape.c:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-813)

  Источник: [apr_escape.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-288) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578) · [apr_escape.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-300) · [LMX adapter: text.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_dfd8f651bff7f9bf).

  <a id="reading-method-capi_dfd8f651bff7f9bf"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L753)

  Преобразуйте шестнадцатеричную кодировку в двоичные данные и верните результаты из пула. Если между парами шестнадцатеричных цифр появляется символ двоеточия, он будет проигнорирован.

  **Результат:** buffer, выделенный из пула в случае успеха, или NULL, если src был NULL, или присутствовал неверный символ.

  **Форма вызова [`apr_punescape_hex`](../../docs/core_catalog/bindings/text.lm2#L753):**

  ```lm2
  text.apr\punescape_hex(input_p input_str input_colon input_len)
  ```

  **Реализация C:** [apr_escape.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1124)

  Источник: [apr_escape.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-383) · [LMX adapter: text.lm2:739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-739) · [apr_escape.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-394) · [LMX adapter: text.lm2:739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_4b6935b0cc14a460).

  <a id="reading-method-capi_4b6935b0cc14a460"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.punescape_url`](../../docs/core_catalog/bindings/text.lm2#L681)

  Отменяет экранирование URL, оставляя зарезервированные символы нетронутыми и возвращая результат из пула.

  **Результат:** string, выделенная из пула в случае успеха, исходная string, если никакие символы не декодированы, или NULL, если найдена неверная escape-последовательность или если найден символ в запрещенном списке, или если исходная string была NULL.

  **Форма вызова [`apr_punescape_url`](../../docs/core_catalog/bindings/text.lm2#L681):**

  ```lm2
  text.apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
  ```

  **Реализация C:** [apr_escape.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-252)

  Источник: [apr_escape.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-124) · [LMX adapter: text.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-666) · [apr_escape.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-140) · [LMX adapter: text.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-666)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_8911c3512dc69be3).

  <a id="reading-method-capi_8911c3512dc69be3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L417)

  Преобразуйте argument программы из одной string в array string, заканчивающийся pointer NULL.

  **Форма вызова [`apr_tokenize_to_argv`](../../docs/core_catalog/bindings/text.lm2#L417):**

  ```lm2
  text.apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
  ```

  **Реализация C:** [apr_cpystrn.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cpystrn.c&lang=ru#line-87)

  Источник: [apr_strings.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-219) · [LMX adapter: text.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-407) · [apr_strings.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-226) · [LMX adapter: text.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3ee8a3f6ef50feaa).

  <a id="reading-method-capi_3ee8a3f6ef50feaa"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L1097)

  Декодирует объекты HTML или ссылки на числовые символы в string. Если string, подлежащая экранированию, синтаксически некорректна, то будут внесены следующие исправления: неизвестные объекты останутся некодированными; ссылки на неиспользуемые цифровые символы будут удалены. В частности � не будет декодирован, а будет удален.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если изменений в string не обнаружено или string была NULL.

  **Форма вызова [`apr_unescape_entity`](../../docs/core_catalog/bindings/text.lm2#L1097):**

  ```lm2
  text.apr\unescape_entity(input_unescaped input_str input_slen input_len)
  ```

  **Реализация C:** [apr_escape.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-660)

  Источник: [apr_escape.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-270) · [LMX adapter: text.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1081) · [apr_escape.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-285) · [LMX adapter: text.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_a15ab67580cd2856).

  <a id="reading-method-capi_a15ab67580cd2856"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L437)

  Преобразование шестнадцатеричной string в двоичные данные.

  **Результат:** APR_SUCCESS или APR_NOTFOUND, если string была NULL, или APR_BADCH, если присутствует нешестнадцатеричный символ.

  **Форма вызова [`apr_unescape_hex`](../../docs/core_catalog/bindings/text.lm2#L437):**

  ```lm2
  text.apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
  ```

  **Реализация C:** [apr_escape.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-1032)

  Источник: [apr_escape.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-370) · [LMX adapter: text.lm2:422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-422) · [apr_escape.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-380) · [LMX adapter: text.lm2:422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-422)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_322dab08ab10f540).

  <a id="reading-method-capi_322dab08ab10f540"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.unescape_url`](../../docs/core_catalog/bindings/text.lm2#L975)

  Удаляет экранирование URL, оставляя зарезервированные символы нетронутыми.

  **Результат:** APR_SUCCESS в случае успеха, APR_NOTFOUND, если символы не декодированы или string имеет вид NULL, APR_EINVAL , если найдена неверная escape-последовательность, APR_BADCH, если найден символ в запрещенном списке.

  **Форма вызова [`apr_unescape_url`](../../docs/core_catalog/bindings/text.lm2#L975):**

  ```lm2
  text.apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
  ```

  **Реализация C:** [apr_escape.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fencoding%2Fapr_escape.c&lang=ru#line-139)

  Источник: [apr_escape.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-103) · [LMX adapter: text.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-956) · [apr_escape.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_escape.h&lang=ru#line-120) · [LMX adapter: text.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_9a334432cc364e84).

  <a id="reading-method-capi_9a334432cc364e84"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="purpose-format"></a>
## Форматирование и преобразование чисел

Число можно записать в строку или разобрать из неё с выбранным основанием и форматом. Ryū поддерживает кратчайшую запись, восстанавливающую исходное floating-point значение, и варианты с заданной точностью. Длина результата и завершающий NUL задаются интерфейсом.

### Разбор чисел

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `s`, `text`, `src` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `base`, `endp`, `end`, `minval`, `maxval`, `delimiters`, `delim`, `saveptr` | Основание числа, место конца разбора и допустимые границы. Delim/saveptr/state обслуживают отдельные операции последовательного разбиения текста. |

- [`text.atof`](../../docs/core_catalog/bindings/text.lm2#L8203)

  Разберите `double` из string.

  **Результат:** разобранный `double`.

  **Форма вызова [`SDL_atof`](../../docs/core_catalog/bindings/text.lm2#L8203):**

  ```lm2
  text.sdl\atof(input_str)
  ```

  <a id="worked-capi_0777016e825c90a8"></a>
  **Пример на LMX · `SDL_atof`**

  В строке C weight записано 2.75 килограмма. Переведём массу в граммы.

  ```lm2
  double:
      kilos := text.sdl\atof(weight), grams := kilos * 1000.0
  ```

  Получим 2750 г. Десятичный разделитель в исходной строке — точка.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат вызова `SDL_atof(str)` эквивалентен `SDL_strtod(str, NULL)`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_strtol
  са: SDL_strtoul
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod

  </details>

  **Реализация C:** [SDL_string.c:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1263)

  Источник: [SDL_stdinc.h:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3648) · [LMX adapter: text.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8196) · [SDL_stdinc.h:3668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3668) · [LMX adapter: text.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0777016e825c90a8).

  <a id="reading-method-capi_0777016e825c90a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.atoi`](../../docs/core_catalog/bindings/text.lm2#L8214)

  Разберите `int` из string.

  **Результат:** разобранный `int`.

  **Форма вызова [`SDL_atoi`](../../docs/core_catalog/bindings/text.lm2#L8214):**

  ```lm2
  text.sdl\atoi(input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Результат вызова `SDL_atoi(str)` эквивалентен `(int)SDL_strtol(str, NULL, 10)`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atof
  са: SDL_strtol
  са: SDL_strtoul
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_itoa

  </details>

  **Реализация C:** [SDL_string.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1254)

  Источник: [SDL_stdinc.h:3625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3625) · [LMX adapter: text.lm2:8207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8207) · [SDL_stdinc.h:3646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3646) · [LMX adapter: text.lm2:8207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8207)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7407eab5e5593636).

  <a id="reading-method-capi_7407eab5e5593636"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sscanf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6f03b9f72039052f)

  Это работает точно так же, как sscanf(), но не требует доступа к среде выполнения C.

  **Результат:** количество элементов, соответствующих string format.

  **Форма вызова `SDL_sscanf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сканируйте string, сопоставляя ее со string format, преобразуя каждый элемент '%' и сохраняя его в pointer, предоставленных через переменные argument.

  ... список pointer на значения, которые необходимо заполнить сканируемыми элементами.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1393)

  Источник: [SDL_stdinc.h:4092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4092) · [Описание LMX: platform_extra_sdl3.lmx:6343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6343) · [SDL_stdinc.h:4107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4107) · [Описание LMX: platform_extra_sdl3.lmx:6343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f03b9f72039052f).

  <a id="reading-method-capi_6f03b9f72039052f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strtod`](../../docs/core_catalog/bindings/text.lm2#L8446)

  Разберите `double` из string.

  **Результат:** проанализированный `double` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtod`](../../docs/core_catalog/bindings/text.lm2#L8446):**

  ```lm2
  text.sdl\strtod(input_str input_endp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function дает меньше гарантий, чем среда выполнения C `strtod`:

  - Гарантируется поддержка только десятичной записи. Обработка научной и шестнадцатеричной записи не определена.
  - Можно ли разобрать INF и NAN, не уточняется.
  - Точность результата не указана.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoll
  са: SDL_strtoul
  са: SDL_strtoull

  </details>

  **Реализация C:** [SDL_string.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1328)

  Источник: [SDL_stdinc.h:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3807) · [LMX adapter: text.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8436) · [SDL_stdinc.h:3834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3834) · [LMX adapter: text.lm2:8436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afbb07ff70dd9296).

  <a id="reading-method-capi_afbb07ff70dd9296"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8606)

  Это работает точно так же, как strtok_r(), но не требует доступа к среде выполнения C.

  **Результат:** pointer на следующий token или NULL, если token не осталось.

  **Форма вызова [`SDL_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L8606):**

  ```lm2
  text.sdl\strtok_r(input_str input_delim input_saveptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разбейте string на серию token.

  Чтобы начать токенизацию новой string, `str` должен быть адресом string, отличной от NULL, для начала токенизации. Будущие вызовы для получения следующего token из той же string должны указывать NULL.

  Обратите внимание, что эта function перезапишет фрагменты `str` нулевыми символами, чтобы разделить их на token. Эту function нельзя использовать с константными string/string, доступными read-only!

  `saveptr` просто должен указывать на `char *`, который можно перезаписать; SDL будет использовать это для сохранения состояния токенизации между вызовами. Он инициализируется, если `str` не является NULL, и используется для возобновления токенизации, когда `str` равен NULL.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_strtokr.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_strtokr.c&lang=ru#line-24)

  Источник: [SDL_stdinc.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3364) · [LMX adapter: text.lm2:8595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8595) · [SDL_stdinc.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3391) · [LMX adapter: text.lm2:8595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbc7a0273498042f).

  <a id="reading-method-capi_dbc7a0273498042f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strtol`](../../docs/core_catalog/bindings/text.lm2#L8464)

  Разберите `long` из string.

  **Результат:** проанализированный `long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtol`](../../docs/core_catalog/bindings/text.lm2#L8464):**

  ```lm2
  text.sdl\strtol(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `long`, результат ограничивается минимальным и максимальным представимыми значениями `long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtoul
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_ltoa
  са: SDL_wcstol

  </details>

  **Реализация C:** [SDL_string.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1272)

  Источник: [SDL_stdinc.h:3670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3670) · [LMX adapter: text.lm2:8451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8451) · [SDL_stdinc.h:3702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3702) · [LMX adapter: text.lm2:8451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a73dd07805b93c9).

  <a id="reading-method-capi_8a73dd07805b93c9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strtoll`](../../docs/core_catalog/bindings/text.lm2#L8481)

  Разберите `long long` из string.

  **Результат:** проанализированный `long long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoll`](../../docs/core_catalog/bindings/text.lm2#L8481):**

  ```lm2
  text.sdl\strtoll(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `long long`, результат ограничивается минимальным и максимальным представимыми значениями `long long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoul
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_lltoa

  </details>

  **Реализация C:** [SDL_string.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1300)

  Источник: [SDL_stdinc.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3739) · [LMX adapter: text.lm2:8468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8468) · [SDL_stdinc.h:3770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3770) · [LMX adapter: text.lm2:8468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8468)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c20edce08038cb6b).

  <a id="reading-method-capi_c20edce08038cb6b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strtoul`](../../docs/core_catalog/bindings/text.lm2#L8498)

  Разберите `unsigned long` из string.

  **Результат:** проанализированный `unsigned long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoul`](../../docs/core_catalog/bindings/text.lm2#L8498):**

  ```lm2
  text.sdl\strtoul(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `unsigned long`, результат ограничивается максимально представимым значением `unsigned long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoll
  са: SDL_strtoull
  са: SDL_strtod
  са: SDL_ultoa

  </details>

  **Реализация C:** [SDL_string.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1286)

  Источник: [SDL_stdinc.h:3704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3704) · [LMX adapter: text.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8485) · [SDL_stdinc.h:3735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3735) · [LMX adapter: text.lm2:8485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_302ef9ea76893ffa).

  <a id="reading-method-capi_302ef9ea76893ffa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.strtoull`](../../docs/core_catalog/bindings/text.lm2#L8515)

  Разберите `unsigned long long` из string.

  **Результат:** проанализированный `unsigned long long` или 0, если число не может быть проанализировано.

  **Форма вызова [`SDL_strtoull`](../../docs/core_catalog/bindings/text.lm2#L8515):**

  ```lm2
  text.sdl\strtoull(input_str input_endp input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `str` начинается с пробелов, то эти пробельные символы пропускаются перед попыткой анализа числа.

  Если проанализированное число не помещается в `unsigned long long`, результат ограничивается максимально представимым значением `unsigned long long`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_atoi
  са: SDL_atof
  са: SDL_strtol
  са: SDL_strtoll
  са: SDL_strtoul
  са: SDL_strtod
  са: SDL_ulltoa

  </details>

  **Реализация C:** [SDL_string.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1314)

  Источник: [SDL_stdinc.h:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3772) · [LMX adapter: text.lm2:8502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8502) · [SDL_stdinc.h:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3804) · [LMX adapter: text.lm2:8502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8502)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5bfa45d3c0e5a30c).

  <a id="reading-method-capi_5bfa45d3c0e5a30c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8431)

  Это работает точно так же, как vsscanf(), но не требует доступа к среде выполнения C.

  **Результат:** количество элементов, соответствующих string format.

  **Форма вызова [`SDL_vsscanf`](../../docs/core_catalog/bindings/text.lm2#L8431):**

  ```lm2
  text.sdl\vsscanf(input_text input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_sscanf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  NOLINTNEXTLINE(parameter читаемости, не являющийся константой)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_string.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1404) · [SDL_string.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1443)

  Источник: [SDL_string.c:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1442) · [SDL_stdinc.h:4109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4109) · [LMX adapter: text.lm2:8420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7b793038ed1152f).

  <a id="reading-method-capi_d7b793038ed1152f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.atoi64`](../../docs/core_catalog/bindings/text.lm2#L169)

  проанализировать числовую string по основанию 10 в числовое значение 64-bit. Эквивалент apr_strtoi64(buf, (char**)NULL, 10).

  **Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

  **Форма вызова [`apr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L169):**

  ```lm2
  text.apr\atoi64(input_buf)
  ```

  **Реализация C:** [apr_strings.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-355)

  Источник: [apr_strings.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-355) · [LMX adapter: text.lm2:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-162) · [apr_strings.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-362) · [LMX adapter: text.lm2:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-162)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_1816d53010ddb39e).

  <a id="reading-method-capi_1816d53010ddb39e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1169)

  Разберите string C `str` в битовое число 32 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoi`](../../docs/core_catalog/bindings/text.lm2#L1169):**

  ```lm2
  text.apr\cstr_atoi(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoi64().

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-379)

  Источник: [apr_cstr.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-214) · [LMX adapter: text.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1160) · [apr_cstr.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-223) · [LMX adapter: text.lm2:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1160)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_34cd3dcb19149a75).

  <a id="reading-method-capi_34cd3dcb19149a75"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L517)

  Разберите string C `str` в битовое число 64 и верните его в `*n.`. Предположим, что число представлено в базе 10. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения).

  **Форма вызова [`apr_cstr_atoi64`](../../docs/core_catalog/bindings/text.lm2#L517):**

  ```lm2
  text.apr\cstr_atoi64(input_n input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В остальном поведение такое же, как описано для apr_cstr_strtoi64().

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-374)

  Источник: [apr_cstr.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-203) · [LMX adapter: text.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-508) · [apr_cstr.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-212) · [LMX adapter: text.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_cfe5c5a79504024b).

  <a id="reading-method-capi_cfe5c5a79504024b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L537)

  Разберите string C `str` в битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

  **Форма вызова [`apr_cstr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L537):**

  ```lm2
  text.apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы в `str` пропускаются в зависимости от локали.
  После этого string может содержать необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе.
  Если после числовых цифр есть еще символы, возвращается ошибка.

  Если `base` равен нулю, то ведущий префикс «0x» или «0X» означает шестнадцатеричное число, в противном случае ведущий префикс '0' означает восьмеричное (реализовано, хотя и не документировано, в apr_strtoi64() в APR 0.9.0  через 1.5.0), , иначе используется десятичная система счисления.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-354)

  Источник: [apr_cstr.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-179) · [LMX adapter: text.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-522) · [apr_cstr.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-198) · [LMX adapter: text.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_67a569395887c8c2).

  <a id="reading-method-capi_67a569395887c8c2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L902)

  Разберите string C `str` в unsigned битовое число 64 и верните его в формате `*n.`. Предположим, что число представлено в базе `base.`. Вызовите ошибку, если преобразование не удалось (например, из-за переполнения), или если преобразованное число меньше, чем `minval`, или больше, чем `maxval.`

  **Форма вызова [`apr_cstr_strtoui64`](../../docs/core_catalog/bindings/text.lm2#L902):**

  ```lm2
  text.apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ведущие пробелы в `str` пропускаются в зависимости от локали.
  После этого string может содержать необязательный символ '+' (положительный, по умолчанию) или '-' (отрицательный), за которым следует необязательный префикс «0x», если базой является 0 или 16, за которым следуют числовые цифры, соответствующие базе.
  Если после числовых цифр есть еще символы, возвращается ошибка.

  Если `base` равен нулю, то ведущий префикс «0x» или «0X» означает шестнадцатеричное число, в противном случае ведущий '0' означает восьмеричное число (как это реализовано, хотя и не документировано, в apr_strtoi64(), в противном случае используйте десятичную систему счисления.

  предупреждение: реализация возвращает APR_ERANGE, если проанализированное число больше APR_INT64_MAX, даже если оно не больше `maxval.`.

  с: Новое в 1.6.

  </details>

  **Реализация C:** [apr_cstr.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_cstr.c&lang=ru#line-318)

  Источник: [apr_cstr.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-225) · [LMX adapter: text.lm2:887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-887) · [apr_cstr.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_cstr.h&lang=ru#line-247) · [LMX adapter: text.lm2:887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-887)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_edd19154dbe31d33).

  <a id="reading-method-capi_edd19154dbe31d33"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strtoff`](../../docs/core_catalog/bindings/text.lm2#L559)

  Преобразуйте числовую string в числовое значение apr_off_t. *безопасность type концевых разрывов; где *buf — константа, *end необходимо объявить как const в APR 2.0

  **Форма вызова [`apr_strtoff`](../../docs/core_catalog/bindings/text.lm2#L559):**

  ```lm2
  text.apr\strtoff(input_offset input_buf input_end input_base)
  ```

  **Реализация C:** [apr_strings.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-236)

  Источник: [apr_strings.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-319) · [LMX adapter: text.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-542) · [apr_strings.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-335) · [LMX adapter: text.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-542)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_3dd159736f622e34).

  <a id="reading-method-capi_3dd159736f622e34"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strtoi64`](../../docs/core_catalog/bindings/text.lm2#L402)

  проанализировать числовую string в числовое значение 64-bit

  **Результат:** Числовое значение string.  При переполнении errno устанавливается в ERANGE.  В случае успеха errno устанавливается на 0.

  **Форма вызова [`apr_strtoi64`](../../docs/core_catalog/bindings/text.lm2#L402):**

  ```lm2
  text.apr\strtoi64(input_buf input_end input_base)
  ```

  **Реализация C:** [apr_strings.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-244)

  Источник: [apr_strings.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-338) · [LMX adapter: text.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-387) · [apr_strings.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-353) · [LMX adapter: text.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_512a8872340ea112).

  <a id="reading-method-capi_512a8872340ea112"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.strtok`](../../docs/core_catalog/bindings/text.lm2#L1115)

  Разделите string на отдельные token с нулевым завершением. token в string разделяются одним или несколькими символами из argument sep.

  **Результат:** Следующий token из string

  **Форма вызова [`apr_strtok`](../../docs/core_catalog/bindings/text.lm2#L1115):**

  ```lm2
  text.apr\strtok(input_str input_sep input_last)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: состояние 'last' указывает на завершающий NUL char  последнего token, в противном случае оно указывает на символ, следующий за текущим token (все последовательные или пустые вхождения sep пропускаются при последующем вызове apr_strtok).  Поэтому можно избежать определения strlen(), следуя следующей логике; токлен = последний - ретвал; если (*последний) --toklen;

  </details>

  **Реализация C:** [apr_strtok.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strtok.c&lang=ru#line-27)

  Источник: [apr_strings.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-230) · [LMX adapter: text.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1102) · [apr_strings.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-247) · [LMX adapter: text.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_d47d5b4be968b85e).

  <a id="reading-method-capi_d47d5b4be968b85e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.gb\strtok`](../../docs/core_catalog/bindings/text.lm2#L3430)

  **Форма вызова [`gb_strtok`](../../docs/core_catalog/bindings/text.lm2#L3430):**

  ```lm2
  text.gb\strtok(input_output input_src input_delimit)
  ```

  **Реализация в заголовке:** [gb.h:6230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6230) · [LMX adapter: text.lm2:3422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3422)

  Источник: [gb.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1376) · [LMX adapter: text.lm2:3422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3422)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_03c141618fd14d3b).

  <a id="reading-method-capi_03c141618fd14d3b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1608)

  **Форма вызова [`lmx_ea_strtok`](../../docs/core_catalog/bindings/text.lm2#L1608):**

  ```lm2
  text.ea_libc\lmx_ea_strtok(input_s input_delimiters)
  ```

  **Реализация C:** [strtok.c:103 (strtok)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=ru#line-103)

  Источник: [lmx_ea_libc.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-54) · [LMX adapter: text.lm2:1601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1601)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c386dfe19cc64895).

  <a id="reading-method-capi_c386dfe19cc64895"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1622)

  **Форма вызова [`lmx_ea_strtok_r`](../../docs/core_catalog/bindings/text.lm2#L1622):**

  ```lm2
  text.ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
  ```

  **Реализация C:** [strtok.c:43 (__strtok_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=ru#line-43)

  Источник: [lmx_ea_libc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-55) · [LMX adapter: text.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1613)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_c9c6d0a2e021197d).

  <a id="reading-method-capi_c9c6d0a2e021197d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1560)

  **Форма вызова [`lmx_ea_strtoll`](../../docs/core_catalog/bindings/text.lm2#L1560):**

  ```lm2
  text.ea_libc\lmx_ea_strtoll(input_s input_end input_base)
  ```

  **Реализация C:** [strtoll.c:43 (strtoll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoll.c&lang=ru#line-43)

  Источник: [lmx_ea_libc.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-72) · [LMX adapter: text.lm2:1551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1551)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_200a47fe616baea8).

  <a id="reading-method-capi_200a47fe616baea8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1573)

  **Форма вызова [`lmx_ea_strtoull`](../../docs/core_catalog/bindings/text.lm2#L1573):**

  ```lm2
  text.ea_libc\lmx_ea_strtoull(input_s input_end input_base)
  ```

  **Реализация C:** [strtoull.c:44 (strtoull)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoull.c&lang=ru#line-44)

  Источник: [lmx_ea_libc.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-73) · [LMX adapter: text.lm2:1564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1564)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.ru.md#method-capi_6d1f6cefc50d5e7f).

  <a id="reading-method-capi_6d1f6cefc50d5e7f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

### Кратчайшие и точные десятичные формы

| Аргументы | Назначение и использование |
| --- | --- |
| `result`, `d`, `f`, `precision` | Преобразуемое floating-point число и буфер результата Ryū. Precision задаёт число десятичных разрядов у fixed/exp-вариантов; кратчайшие варианты выбирают запись автоматически. |

- [`text.d2exp`](../../docs/core_catalog/bindings/text.lm2#L7968)

  **Форма вызова [`d2exp`](../../docs/core_catalog/bindings/text.lm2#L7968):**

  ```lm2
  text.ryu\d2exp(input_d input_precision)
  ```

  **Реализация C:** [d2fixed.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-814)

  Источник: [ryu.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-40) · [LMX adapter: text.lm2:7961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7961)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_11025e2f6345f24a).

  <a id="reading-method-capi_11025e2f6345f24a"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`text.d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8009)

  **Форма вызова [`d2exp_buffered`](../../docs/core_catalog/bindings/text.lm2#L8009):**

  ```lm2
  text.ryu\d2exp_buffered(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-809)

  Источник: [ryu.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-39) · [LMX adapter: text.lm2:8001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8001)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_77ce8f061c5aaffe).

  <a id="reading-method-capi_77ce8f061c5aaffe"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`text.d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7989)

  **Форма вызова [`d2exp_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7989):**

  ```lm2
  text.ryu\d2exp_buffered_n(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-566)

  Источник: [ryu.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-38) · [LMX adapter: text.lm2:7979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7979)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_cdbcbe22a8a84fae).

  <a id="reading-method-capi_cdbcbe22a8a84fae"></a>

  [По теме: Как elementary functions связывают рост, масштаб и углы](../read.html?doc=html/reading/elementary-functions.ru.md&lang=ru)

- [`text.d2fixed`](../../docs/core_catalog/bindings/text.lm2#L7974)

  **Форма вызова [`d2fixed`](../../docs/core_catalog/bindings/text.lm2#L7974):**

  ```lm2
  text.ryu\d2fixed(input_d input_precision)
  ```

  **Реализация C:** [d2fixed.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-557)

  Источник: [ryu.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-36) · [LMX adapter: text.lm2:7961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7961)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_b5fb26a82ffe72f5).

  <a id="reading-method-capi_b5fb26a82ffe72f5"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8016)

  **Форма вызова [`d2fixed_buffered`](../../docs/core_catalog/bindings/text.lm2#L8016):**

  ```lm2
  text.ryu\d2fixed_buffered(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-552)

  Источник: [ryu.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-35) · [LMX adapter: text.lm2:8001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8001)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_72fc51554d93895d).

  <a id="reading-method-capi_72fc51554d93895d"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7997)

  **Форма вызова [`d2fixed_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7997):**

  ```lm2
  text.ryu\d2fixed_buffered_n(input_d input_precision input_result)
  ```

  **Реализация C:** [d2fixed.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-358)

  Источник: [ryu.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-34) · [LMX adapter: text.lm2:7979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7979)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_186a896bcd88ac05).

  <a id="reading-method-capi_186a896bcd88ac05"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

  <a id="scenario-more_data_ryu_decimal"></a>
  **Записать десятичную цену и малое число**

  Запишем цену с двумя цифрами после точки и отдельно представим малое число в краткой форме. Варианты buffered_n возвращают число записанных байтов без завершающего нуля.

  ```lm3
  include: "../bindings/text.lm2"
  include: "../bindings/standard.lm2"

  RyuDecimal:
      return: int
      run:
          [32]char: price small
          int:
              priceLength := text.d2fixed_buffered_n(12.5, 2, @price[0])
              smallLength := text.d2s_buffered_n(0.000000125, @small[0])
          standard.assert(priceLength > 0 && priceLength < 32)
          standard.assert(smallLength > 0 && smallLength < 32)
          price[priceLength] := 0
          small[smallLength] := 0
          standard.assert(standard.strcmp(@price[0], "12.50") = 0)
          standard.assert(standard.strcmp(@small[0], "1.25E-7") = 0)
          standard.puts("price 12.50; small 1.25E-7")
          return: 0
  ```

  Добавим нуль в свободную ячейку каждого буфера и проверим строки 12.50 и 1.25E-7. Фиксированная точность подходит для вывода цены, краткая запись сохраняет значение числа.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.lm3&lang=ru&ref=main#line-1)

- [`text.d2s`](../../docs/core_catalog/bindings/text.lm2#L7923)

  **Форма вызова [`d2s`](../../docs/core_catalog/bindings/text.lm2#L7923):**

  ```lm2
  text.ryu\d2s(input_f)
  ```

  <a id="worked-capi_fd0a3185c5797f11"></a>
  **Пример на LMX · `d2s`**

  Сохраним адрес, возвращённый `d2s`, и проверим его перед обращением к данным.

  ```lm2
  address :@char text.ryu\d2s(f)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [d2s.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-505)

  Источник: [ryu.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-28) · [LMX adapter: text.lm2:7918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7918)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_fd0a3185c5797f11).

  <a id="reading-method-capi_fd0a3185c5797f11"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7956)

  **Форма вызова [`d2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L7956):**

  ```lm2
  text.ryu\d2s_buffered(input_f input_result)
  ```

  **Реализация C:** [d2s.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-498)

  Источник: [ryu.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-27) · [LMX adapter: text.lm2:7950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7950)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_ff5cc0f5708b61df).

  <a id="reading-method-capi_ff5cc0f5708b61df"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7946)

  **Форма вызова [`d2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L7946):**

  ```lm2
  text.ryu\d2s_buffered_n(input_f input_result)
  ```

  **Реализация C:** [d2s.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-454)

  Источник: [ryu.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-26) · [LMX adapter: text.lm2:7938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7938)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_03546f11cfae0158).

  <a id="reading-method-capi_03546f11cfae0158"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.f2s`](../../docs/core_catalog/bindings/text.lm2#L7933)

  **Форма вызова [`f2s`](../../docs/core_catalog/bindings/text.lm2#L7933):**

  ```lm2
  text.ryu\f2s(input_f)
  ```

  **Реализация C:** [f2s.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-341)

  Источник: [ryu.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-32) · [LMX adapter: text.lm2:7928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7928)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_21c07d03e1e746aa).

  <a id="reading-method-capi_21c07d03e1e746aa"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8039)

  **Форма вызова [`f2s_buffered`](../../docs/core_catalog/bindings/text.lm2#L8039):**

  ```lm2
  text.ryu\f2s_buffered(input_f input_result)
  ```

  **Реализация C:** [f2s.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-334)

  Источник: [ryu.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-31) · [LMX adapter: text.lm2:8033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8033)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_8caf7ed9e43a3908).

  <a id="reading-method-capi_8caf7ed9e43a3908"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

- [`text.f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8029)

  **Форма вызова [`f2s_buffered_n`](../../docs/core_catalog/bindings/text.lm2#L8029):**

  ```lm2
  text.ryu\f2s_buffered_n(input_f input_result)
  ```

  **Реализация C:** [f2s.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-308)

  Источник: [ryu.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-30) · [LMX adapter: text.lm2:8021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8021)

  [Полная справка](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_f03718d55ca214de).

  <a id="reading-method-capi_f03718d55ca214de"></a>

  [По теме: Как floating-point, decimal и fixed-point ограничивают точность](../read.html?doc=html/reading/floating-point.ru.md&lang=ru)

<a id="example-capi_03546f11cfae0158"></a>
#### Пример на LMX · `d2s_buffered_n`

Запишем число 1 в научной форме. Подготовим доступный для записи буфер `buffer` не меньше 25 байтов.

```lm2
ScientificText:
    buffer :@char
    return: int
    run:
        value :double 1.0
        return: text.ryu\d2s_buffered_n(value buffer)
```

Первые три байта содержат `1E0`. Функция возвращает длину 3 и не дописывает нуль в конце.

[`d2s_buffered_n`](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#method-capi_03546f11cfae0158) · [Исходные данные](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/core_helpers_ryu.help.lm2#L76)

**Практические примеры**

- [Записать десятичную цену и малое число](../../docs/core_catalog/bindings/help/core_helpers_ryu.ru.md#scenario-more_data_ryu_decimal)

### Форматирование в буфер или новую строку

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `text` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `n`, `maxlen`, `len` | Длина данных либо ёмкость назначения. Для байтовых строк единица — байт; bounded-методы читают/пишут не больше указанной границы. |
| `fmt`, `varargs`, `va`, `buf`, `ap`, `value`, `radix`, `format` | Шаблон и значения форматирования либо число с основанием radix. Buf получает текст, strp — выделенную строку; callback/flush_func получает порции вывода и пользовательское состояние. |

- [`text.asprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_49ce7cb7384a3cb7)

  Это работает точно так же, как asprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte во вновь выделенной string, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_asprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_snprintf(), за исключением того, что он выделяет buffer, достаточно большой для хранения выходной string от имени вызывающего объекта.

  В случае успеха эта function возвращает количество byte (не символов), составляющих выходную string, не считая null terminator-терминатора, и устанавливает `*strp` в вновь выделенную string.

  В случае ошибки эта function возвращает отрицательное число, а значение `*strp` не определено.

  Возвращенная string принадлежит вызывающей стороне и должна быть передана SDL_free, когда она больше не нужна.

  ... список значений, которые будут использоваться со string format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2422)

  Источник: [SDL_stdinc.h:4236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4236) · [Описание LMX: platform_extra_sdl3.lmx:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6196) · [SDL_stdinc.h:4263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4263) · [Описание LMX: platform_extra_sdl3.lmx:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6196)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49ce7cb7384a3cb7).

  <a id="reading-method-capi_49ce7cb7384a3cb7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\itoa`](../../docs/core_catalog/bindings/text.lm2#L8558)

  Преобразовать integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_itoa`](../../docs/core_catalog/bindings/text.lm2#L8558):**

  ```lm2
  text.sdl\itoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о возможных отрицательных знаках, null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_uitoa
  са: SDL_ltoa
  са: SDL_lltoa

  </details>

  **Реализация C:** [SDL_string.c:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1161)

  Источник: [SDL_stdinc.h:3454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3454) · [LMX adapter: text.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8547) · [SDL_stdinc.h:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3480) · [LMX adapter: text.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8547)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f0bee43c199ca5f).

  <a id="reading-method-capi_4f0bee43c199ca5f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.lltoa`](../../docs/core_catalog/bindings/text.lm2#L8590)

  Преобразуйте длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_lltoa`](../../docs/core_catalog/bindings/text.lm2#L8590):**

  ```lm2
  text.sdl\lltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о возможных отрицательных знаках, null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ulltoa
  са: SDL_itoa
  са: SDL_ltoa

  </details>

  **Реализация C:** [SDL_string.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1212)

  Источник: [SDL_stdinc.h:3568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3568) · [LMX adapter: text.lm2:8579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8579) · [SDL_stdinc.h:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3594) · [LMX adapter: text.lm2:8579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94acb0d997a0e048).

  <a id="reading-method-capi_94acb0d997a0e048"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\ltoa`](../../docs/core_catalog/bindings/text.lm2#L8574)

  Преобразуйте длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ltoa`](../../docs/core_catalog/bindings/text.lm2#L8574):**

  ```lm2
  text.sdl\ltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о возможных отрицательных знаках, null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ultoa
  са: SDL_itoa
  са: SDL_lltoa

  </details>

  **Реализация C:** [SDL_string.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1170)

  Источник: [SDL_stdinc.h:3510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3510) · [LMX adapter: text.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8563) · [SDL_stdinc.h:3536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3536) · [LMX adapter: text.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87ab87e440bb8324).

  <a id="reading-method-capi_87ab87e440bb8324"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\snprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_dbb01960bda9cd5d)

  Это работает точно так же, как snprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte, которые необходимо записать, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отформатируйте string размером до `maxlen`-1 bytes, преобразуя каждый элемент '%' со значениями, предоставленными через переменные argument.

  Хотя некоторые среды выполнения C различаются в том, как обращаться со слишком большими string, эта function завершает вывод null terminator, рассматривая нулевой терминатор как часть счетчика `maxlen`. Обратите внимание: если `maxlen` равен нулю, byte не будут записаны вообще.

  Эта function возвращает число _bytes_ (не _characters_), которое необходимо записать, исключая null terminator-терминатор. Если возвращается число >= `maxlen`, это означает, что выходная string была усечена. Отрицательное return value означает, что произошла ошибка.

  Ссылка на pointer выходной string на элемент format является неопределенным поведением.

  ... список значений, которые будут использоваться со string format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1805)

  Источник: [SDL_stdinc.h:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4128) · [Описание LMX: platform_extra_sdl3.lmx:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6339) · [SDL_stdinc.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4159) · [Описание LMX: platform_extra_sdl3.lmx:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6339)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbb01960bda9cd5d).

  <a id="reading-method-capi_dbb01960bda9cd5d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.swprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d68fdac874a7683)

  Это работает точно так же, как swprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество широких символов, которые следует записать, не считая null terminator-терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_swprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отформатируйте широкую string значений до `maxlen`-1 wchar_t , преобразуя каждый элемент '%' со значениями, предоставленными через переменные argument.

  Хотя некоторые среды выполнения C различаются в том, как обращаться со слишком большими string, эта function завершает вывод null terminator, рассматривая нулевой терминатор как часть счетчика `maxlen`. Обратите внимание, что если `maxlen` равен нулю, широкие символы вообще не будут записаны.

  Эта function возвращает количество _wide characters_ (не _codepoints_), которое должно быть записано, исключая символ нулевого терминатора. Если возвращается число >= `maxlen`, это означает, что выходная string была усечена. Отрицательное return value означает, что произошла ошибка.

  Ссылка на pointer выходной string на элемент format является неопределенным поведением.

  ... список значений, которые будут использоваться со string format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1817)

  Источник: [SDL_stdinc.h:4161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4161) · [Описание LMX: platform_extra_sdl3.lmx:6377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6377) · [SDL_stdinc.h:4193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4193) · [Описание LMX: platform_extra_sdl3.lmx:6377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6377)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d68fdac874a7683).

  <a id="reading-method-capi_3d68fdac874a7683"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.uitoa`](../../docs/core_catalog/bindings/text.lm2#L8639)

  Преобразуйте integer без знака в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_uitoa`](../../docs/core_catalog/bindings/text.lm2#L8639):**

  ```lm2
  text.sdl\uitoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_itoa
  са: SDL_ultoa
  са: SDL_ulltoa

  </details>

  **Реализация C:** [SDL_string.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1156)

  Источник: [SDL_stdinc.h:3482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3482) · [LMX adapter: text.lm2:8628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8628) · [SDL_stdinc.h:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3508) · [LMX adapter: text.lm2:8628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a733801d82d10395).

  <a id="reading-method-capi_a733801d82d10395"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8671)

  Преобразуйте unsigned длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ulltoa`](../../docs/core_catalog/bindings/text.lm2#L8671):**

  ```lm2
  text.sdl\ulltoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_lltoa
  са: SDL_uitoa
  са: SDL_ultoa

  </details>

  **Реализация C:** [SDL_string.c:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1230)

  Источник: [SDL_stdinc.h:3596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3596) · [LMX adapter: text.lm2:8660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8660) · [SDL_stdinc.h:3622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3622) · [LMX adapter: text.lm2:8660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932f2d84567e4f19).

  <a id="reading-method-capi_932f2d84567e4f19"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.ultoa`](../../docs/core_catalog/bindings/text.lm2#L8655)

  Преобразуйте unsigned длинное integer в string.

  **Результат:** `str`.

  **Форма вызова [`SDL_ultoa`](../../docs/core_catalog/bindings/text.lm2#L8655):**

  ```lm2
  text.sdl\ultoa(input_value input_str input_radix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для этого необходимо указать систему счисления для строкового format. При указании 10 получается десятичное число, 16 - шестнадцатеричное и т. д. Должно быть в диапазоне от 2 до 36.

  Обратите внимание, что эта function переполнит buffer, если `str` недостаточно велик для хранения вывода! Возможно, безопаснее использовать SDL_snprintf для ограничения вывода или SDL_asprintf для выделения buffer. В противном случае не помешает выделить гораздо больше места, чем вы ожидаете использовать (и не забывайте о null terminator-терминаторах и т. д.).

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ltoa
  са: SDL_uitoa
  са: SDL_ulltoa

  </details>

  **Реализация C:** [SDL_string.c:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1188)

  Источник: [SDL_stdinc.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3538) · [LMX adapter: text.lm2:8644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8644) · [SDL_stdinc.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-3564) · [LMX adapter: text.lm2:8644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b6256644deb7a31).

  <a id="reading-method-capi_7b6256644deb7a31"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8623)

  Это работает точно так же, как vasprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte во вновь выделенной string, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова [`SDL_vasprintf`](../../docs/core_catalog/bindings/text.lm2#L8623):**

  ```lm2
  text.sdl\vasprintf(input_strp input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_asprintf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2434)

  Источник: [SDL_stdinc.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4265) · [LMX adapter: text.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8611) · [SDL_stdinc.h:4282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4282) · [LMX adapter: text.lm2:8611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8611)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d283a1daa3984a0).

  <a id="reading-method-capi_8d283a1daa3984a0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.sdl\vsnprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_184828ed6e1aa903)

  Это работает точно так же, как vsnprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество byte, которые необходимо записать, не считая нулевого терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_vsnprintf`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_snprintf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  NOLINTNEXTLINE(parameter читаемости, не являющийся константой)

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C — варианты исходников:** [SDL_string.c:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-1830) · [SDL_string.c:2132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2132)

  Источник: [SDL_string.c:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2131) · [SDL_stdinc.h:4195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4195) · [Описание LMX: platform_extra_sdl3.lmx:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_184828ed6e1aa903).

  <a id="reading-method-capi_184828ed6e1aa903"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.vswprintf`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d5ad8b140ee8bfab)

  Это работает точно так же, как vswprintf(), но не требует доступа к среде выполнения C.

  **Результат:** количество широких символов, которые следует записать, не считая null terminator-терминатора char или отрицательного значения в случае ошибки.

  **Форма вызова `SDL_vswprintf`:** Типы исходного объявления определены; тело native adapter и допуск к вызову для этого сохранённого контракта ещё не сформированы.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функционирует идентично SDL_swprintf(), за исключением того, что он принимает `va_list` вместо использования переменных argument `...`.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_string.c:2355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=ru#line-2355)

  Источник: [SDL_stdinc.h:4215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4215) · [Описание LMX: platform_extra_sdl3.lmx:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6394) · [SDL_stdinc.h:4234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=ru#line-4234) · [Описание LMX: platform_extra_sdl3.lmx:6394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=ru#line-6394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5ad8b140ee8bfab).

  <a id="reading-method-capi_d5ad8b140ee8bfab"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`text.itoa`](../../docs/core_catalog/bindings/text.lm2#L836)

  создать строковое представление int, выделенное из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_itoa`](../../docs/core_catalog/bindings/text.lm2#L836):**

  ```lm2
  text.apr\itoa(input_p input_n)
  ```

  <a id="worked-capi_169b2b30c2c15c0e"></a>
  **Пример на LMX · `apr_itoa`**

  Сохраним адрес, возвращённый `itoa`, и проверим его перед обращением к данным.

  ```lm2
  address :@char text.apr\itoa(p n)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_strings.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-360)

  Источник: [apr_strings.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-295) · [LMX adapter: text.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-827) · [apr_strings.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-301) · [LMX adapter: text.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_169b2b30c2c15c0e).

  <a id="reading-method-capi_169b2b30c2c15c0e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.ltoa`](../../docs/core_catalog/bindings/text.lm2#L850)

  создать строковое представление длинного объекта, выделенного из пула

  **Результат:** Строковое представление числа

  **Форма вызова [`apr_ltoa`](../../docs/core_catalog/bindings/text.lm2#L850):**

  ```lm2
  text.apr\ltoa(input_p input_n)
  ```

  **Реализация C:** [apr_strings.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_strings.c&lang=ru#line-384)

  Источник: [apr_strings.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-303) · [LMX adapter: text.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-841) · [apr_strings.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-309) · [LMX adapter: text.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_ba5a73ada0e04b16).

  <a id="reading-method-capi_ba5a73ada0e04b16"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.psprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b95e6bb5770b2c3d)

  Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула... argument, используемые при печати данных

  **Результат:** Новая string

  **Форма вызова `apr_psprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_pools.c:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2351)

  Источник: [apr_strings.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-174) · [Описание LMX: platform_extra_apr.lmx:652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-652) · [apr_strings.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-182) · [Описание LMX: platform_extra_apr.lmx:652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-652)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b95e6bb5770b2c3d).

  <a id="reading-method-capi_b95e6bb5770b2c3d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L769)

  Процедура печати в стиле printf. Данные выводятся в string, выделенную из пула.

  **Результат:** Новая string

  **Форма вызова [`apr_pvsprintf`](../../docs/core_catalog/bindings/text.lm2#L769):**

  ```lm2
  text.apr\pvsprintf(input_p input_fmt input_ap)
  ```

  **Реализация C — варианты исходников:** [apr_pools.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-1332) · [apr_pools.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=ru#line-2192)

  Источник: [apr_strings.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-164) · [LMX adapter: text.lm2:758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-758) · [apr_strings.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-172) · [LMX adapter: text.lm2:758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-758)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_b2950deafd0f3167).

  <a id="reading-method-capi_b2950deafd0f3167"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.snprintf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_991f4101bce15119)

  Процедура snprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения. ... argument, используемые для заполнения string format.

  **Форма вызова `apr_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_snprintf.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=ru#line-1355)

  Источник: [apr_strings.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-271) · [Описание LMX: platform_extra_apr.lmx:727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-727) · [apr_strings.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-279) · [Описание LMX: platform_extra_apr.lmx:727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=ru#line-727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_991f4101bce15119).

  <a id="reading-method-capi_991f4101bce15119"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.vformatter`](../../docs/core_catalog/bindings/text.lm2#L260)

  apr_vformatter() — это стандартная процедура форматирования в стиле printf с некоторыми расширениями.

  **Форма вызова [`apr_vformatter`](../../docs/core_catalog/bindings/text.lm2#L260):**

  ```lm2
  text.apr\vformatter(input_flush_func input_c input_fmt input_ap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширения:

  - %%pA принимает структуру in_addr * и печатает ее как a.b.c.d
  - %%pI принимает apr_sockaddr_t * и печатает его как abcd:port или \[ipv6-address\]:port
  - %%pT принимает apr_os_thread_t * и печатает его в десятичном format ('0' печатается, если !APR_HAS_THREADS)
  - %%pt принимает apr_os_thread_t * и печатает его в шестнадцатеричном format ('0' печатается, если !APR_HAS_THREADS)
  - %%pm принимает apr_status_t * и печатает соответствующую string ошибки (из apr_strerror), соответствующую этому error code.
  - %%pp принимает void * и выводит его в шестнадцатеричном виде
  - %%pB принимает apr_uint32_t * в качестве byte и выводит apr_strfsize
  - %%pF то же, что и выше, но принимает apr_off_t *
  - %%pS то же, что и выше, но принимает apr_size_t *

  %%pA, %%pI, %%pT, %%pp доступны начиная с APR 1.0.0  и далее (и в 0.9.x).
  %%pt доступен только с APR 1.2.0 onwards.
  %%pm, %%pB, %%pF и %%pS доступны только начиная с APR 1.3.0 .

  Хаки %%p предназначены для того, чтобы заставить код предупреждения printf gcc пропустить argument pointer без жалоб.  Это означает, что %%p в стиле ANSI (вывод void * в шестнадцатеричном format) вообще не будет работать должным образом, но это кажется справедливым компромиссом для повышения надежности работы printf-предупреждений.

  Кроме того, apr_vformatter позволяет использовать произвольные method вывода с использованием apr_vformatter_buff и flush_func.

  apr_vformatter_buff имеет два элемента curpos и endpos.
  curpos — это место, куда apr_vformatter будет записывать следующий byte вывода.
  Он продолжает записывать выходные данные в curpos и обновлять curpos до тех пор, пока не будет достигнут конец вывода или пока curpos == endpos (т. е. buffer не заполнится).

  Если достигнут конец вывода, apr_vformatter возвращает количество записанных byte.

  Когда buffer заполнен, вызывается flush_func.  flush_func
  может вернуть -1, чтобы указать, что дальнейший вывод предприниматься не должен, а apr_vformatter немедленно вернет -1.  В противном случае flush_func должен очистить buffer любым подходящим способом, заново apr_pool_t инициализировать curpos и endpos и вернуть 0.

  Обратите внимание, что flush_func вызывается только в результате попытки записи другого byte в curpos, когда curpos >= endpos.  Так, например, возможно, что выходные данные точно соответствуют доступному буферному пространству, что curpos == endpos будет истинным при возврате apr_vformatter.

  apr_vformatter не вызывает какой-либо другой код, он полностью автономен.  Это позволяет вызывающим сторонам делать вещи, которые в противном случае являются "unsafe".  Например, apr_psprintf использует пространство "scratch" в нераспределенном конце блока и фактически не завершает выделение до тех пор, пока не вернется apr_vformatter.  apr_psprintf был бы полностью сломан, если бы apr_vformatter вызывал что-либо, использующее этот же пул.  Аналогично, http_bprintf() использует пространство "scratch" в конце своего output buffer и фактически не замечает, что это пространство используется, пока ему не придется очистить buffer или пока apr_vformatter не вернется.

  </details>

  **Реализация C:** [apr_snprintf.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=ru#line-682)

  Источник: [apr_lib.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_lib.h&lang=ru#line-102) · [LMX adapter: text.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-248) · [apr_lib.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_lib.h&lang=ru#line-174) · [LMX adapter: text.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_c4088f2b6183da14).

  <a id="reading-method-capi_c4088f2b6183da14"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L919)

  Процедура vsnprintf, основанная на apr_vformatter. Это означает, что он понимает те же расширения.

  **Форма вызова [`apr_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L919):**

  ```lm2
  text.apr\vsnprintf(input_buf input_len input_format input_ap)
  ```

  **Реализация C:** [apr_snprintf.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fstrings%2Fapr_snprintf.c&lang=ru#line-1387)

  Источник: [apr_strings.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-283) · [LMX adapter: text.lm2:907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-907) · [apr_strings.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_strings.h&lang=ru#line-291) · [LMX adapter: text.lm2:907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-907)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr.ru.md#method-capi_85f9c69ce458b4d0).

  <a id="reading-method-capi_85f9c69ce458b4d0"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.bprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a4bd26179e4e6f15)

  **Форма вызова `gb_bprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8216) · [Описание LMX: bundles_extra_gb.lmx:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-424)

  Источник: [gb.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2093) · [Описание LMX: bundles_extra_gb.lmx:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-424)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a4bd26179e4e6f15).

  <a id="reading-method-capi_a4bd26179e4e6f15"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3271)

  **Форма вызова [`gb_bprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3271):**

  ```lm2
  text.gb\bprintf_va(input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8252) · [LMX adapter: text.lm2:3264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3264)

  Источник: [gb.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2094) · [LMX adapter: text.lm2:3264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3264)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_184b8d38dc4d0146).

  <a id="reading-method-capi_184b8d38dc4d0146"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.fprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7948c4b2f5180726)

  **Форма вызова `gb_fprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8207) · [Описание LMX: bundles_extra_gb.lmx:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-492)

  Источник: [gb.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2090) · [Описание LMX: bundles_extra_gb.lmx:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-492)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_7948c4b2f5180726).

  <a id="reading-method-capi_7948c4b2f5180726"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3506)

  **Форма вызова [`gb_fprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3506):**

  ```lm2
  text.gb\fprintf_va(input_f input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8244) · [LMX adapter: text.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3497)

  Источник: [gb.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2091) · [LMX adapter: text.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3497)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_a8e819d5b3dbe4a5).

  <a id="reading-method-capi_a8e819d5b3dbe4a5"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.printf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe8b9f640540bb87)

  /////////////////////////////////////////////////////////////

  **Форма вызова `gb_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Печать

  </details>

  **Реализация в заголовке:** [gb.h:8188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8188) · [Описание LMX: bundles_extra_gb.lmx:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578)

  Источник: [gb.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2080) · [Описание LMX: bundles_extra_gb.lmx:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578) · [gb.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2086) · [Описание LMX: bundles_extra_gb.lmx:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-578)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fe8b9f640540bb87).

  <a id="reading-method-capi_fe8b9f640540bb87"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.printf_err`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fb6e0e7cad74521d)

  **Форма вызова `gb_printf_err`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8198) · [Описание LMX: bundles_extra_gb.lmx:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-579)

  Источник: [gb.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2088) · [Описание LMX: bundles_extra_gb.lmx:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-579)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fb6e0e7cad74521d).

  <a id="reading-method-capi_fb6e0e7cad74521d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3254)

  **Форма вызова [`gb_printf_err_va`](../../docs/core_catalog/bindings/text.lm2#L3254):**

  ```lm2
  text.gb\printf_err_va(input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8240) · [LMX adapter: text.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3247)

  Источник: [gb.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2089) · [LMX adapter: text.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3247)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_e7b0847eb18b859d).

  <a id="reading-method-capi_e7b0847eb18b859d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.printf_va`](../../docs/core_catalog/bindings/text.lm2#L3260)

  **Форма вызова [`gb_printf_va`](../../docs/core_catalog/bindings/text.lm2#L3260):**

  ```lm2
  text.gb\printf_va(input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8236) · [LMX adapter: text.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3247)

  Источник: [gb.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2087) · [LMX adapter: text.lm2:3247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3247)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_fead2e0709cc710a).

  <a id="reading-method-capi_fead2e0709cc710a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.gb\snprintf`](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_74ffa131aa7d55ca)

  **Форма вызова `gb_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [gb.h:8225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8225) · [Описание LMX: bundles_extra_gb.lmx:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-615)

  Источник: [gb.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2095) · [Описание LMX: bundles_extra_gb.lmx:615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=ru#line-615)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_74ffa131aa7d55ca).

  <a id="reading-method-capi_74ffa131aa7d55ca"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3492)

  **Форма вызова [`gb_snprintf_va`](../../docs/core_catalog/bindings/text.lm2#L3492):**

  ```lm2
  text.gb\snprintf_va(input_str input_n input_fmt input_va)
  ```

  **Реализация в заголовке:** [gb.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-8461) · [LMX adapter: text.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3481)

  Источник: [gb.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-2096) · [LMX adapter: text.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3481)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_dcc9df44a241286a).

  <a id="reading-method-capi_dcc9df44a241286a"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9269)

  **Форма вызова [`stbsp_set_separators`](../../docs/core_catalog/bindings/text.lm2#L9269):**

  ```lm2
  text.stb\stbsp_set_separators(input_comma input_period)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-274) · [LMX adapter: text.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9264)

  Источник: [stb_sprintf.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-214) · [LMX adapter: text.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9264) · [stb_sprintf.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-274) · [LMX adapter: text.lm2:9264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c2548970fa8dcf88).

  <a id="reading-method-capi_c2548970fa8dcf88"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.stbsp_snprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_756a3c9aeecce38b)

  **Форма вызова `stbsp_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [stb_sprintf.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1460) · [Описание LMX: base_stb.lmx:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1500)

  Источник: [stb_sprintf.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-211) · [Описание LMX: base_stb.lmx:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1500) · [stb_sprintf.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1460) · [Описание LMX: base_stb.lmx:1500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1500)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_756a3c9aeecce38b).

  <a id="reading-method-capi_756a3c9aeecce38b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.stbsp_sprintf`](../../docs/core_catalog/bindings/help/base_stb.md#method-capi_92920780d2264111)

  **Форма вызова `stbsp_sprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация в заголовке:** [stb_sprintf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1376) · [Описание LMX: base_stb.lmx:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1501)

  Источник: [stb_sprintf.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-210) · [Описание LMX: base_stb.lmx:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1501) · [stb_sprintf.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1376) · [Описание LMX: base_stb.lmx:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_stb.lmx&lang=ru#line-1501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_92920780d2264111).

  <a id="reading-method-capi_92920780d2264111"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9317)

  **Форма вызова [`stbsp_vsnprintf`](../../docs/core_catalog/bindings/text.lm2#L9317):**

  ```lm2
  text.stb\stbsp_vsnprintf(input_buf input_count input_fmt input_va)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1430) · [LMX adapter: text.lm2:9306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9306)

  Источник: [stb_sprintf.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-209) · [LMX adapter: text.lm2:9306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9306) · [stb_sprintf.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1430) · [LMX adapter: text.lm2:9306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4f546e3a07ae66df).

  <a id="reading-method-capi_4f546e3a07ae66df"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9301)

  **Форма вызова [`stbsp_vsprintf`](../../docs/core_catalog/bindings/text.lm2#L9301):**

  ```lm2
  text.stb\stbsp_vsprintf(input_buf input_fmt input_va)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1472) · [LMX adapter: text.lm2:9292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9292)

  Источник: [stb_sprintf.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-208) · [LMX adapter: text.lm2:9292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9292) · [stb_sprintf.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-1472) · [LMX adapter: text.lm2:9292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_559c22560b0d2966).

  <a id="reading-method-capi_559c22560b0d2966"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`text.stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9287)

  **Форма вызова [`stbsp_vsprintfcb`](../../docs/core_catalog/bindings/text.lm2#L9287):**

  ```lm2
  text.stb\stbsp_vsprintfcb(input_callback input_user input_buf input_fmt input_va)
  ```

  **Реализация в заголовке:** [stb_sprintf.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-349) · [LMX adapter: text.lm2:9274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9274)

  Источник: [stb_sprintf.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-213) · [LMX adapter: text.lm2:9274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9274) · [stb_sprintf.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_sprintf.h&lang=ru#line-349) · [LMX adapter: text.lm2:9274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c77a61bc6bff860e).

  <a id="reading-method-capi_c77a61bc6bff860e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

<a id="purpose-encoding"></a>
## Кодировки и Unicode

UTF-8 представляет кодовую точку одним или несколькими байтами. Функции обхода, длины и копирования различают эти единицы; перед изменением строки проверяют доступную ёмкость в байтах.

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `src`, `haystack`, `needle` | Исходная строка или диапазон поиска. Haystack — просматриваемый текст, needle/pattern — искомая подстрока или шаблон. |
| `str`, `src`, `n`, `chr`, `src1`, `src2`, `dst`, `cp` | UTF-8, кодовая точка или строка назначения. Out_codepoint принимает декодированный символ, replacement задаёт символ/строку замены. |

- [`text.string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3333)

  **Форма вызова [`gb_string_append_rune`](../../docs/core_catalog/bindings/text.lm2#L3333):**

  ```lm2
  text.gb\string_append_rune(input_str input_r)
  ```

  **Реализация в заголовке:** [gb.h:6616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-6616) · [LMX adapter: text.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3326)

  Источник: [gb.h:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=ru#line-1536) · [LMX adapter: text.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3326)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_gb.ru.md#method-capi_0b53356c53fb5f1f).

  <a id="reading-method-capi_0b53356c53fb5f1f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L11736)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра.

  **Форма вызова [`utf8casecmp`](../../docs/core_catalog/bindings/text.lm2#L11736):**

  ```lm2
  text.utf8\utf8casecmp(input_src1 input_src2)
  ```

  **Реализация в заголовке:** [utf8.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-322) · [LMX adapter: text.lm2:11729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11729)

  Источник: [utf8.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-133) · [LMX adapter: text.lm2:11729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11729) · [utf8.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-136) · [LMX adapter: text.lm2:11729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11729)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_e6711380456bad58).

  <a id="reading-method-capi_e6711380456bad58"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L11718)

  Положение иглы string utf8 в стоге сена string utf8, без учета регистра.

  **Форма вызова [`utf8casestr`](../../docs/core_catalog/bindings/text.lm2#L11718):**

  ```lm2
  text.utf8\utf8casestr(input_haystack input_needle)
  ```

  **Реализация в заголовке:** [utf8.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-997) · [LMX adapter: text.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11711)

  Источник: [utf8.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-238) · [LMX adapter: text.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11711) · [utf8.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-241) · [LMX adapter: text.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11711)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_232a6c001a15f2c5).

  <a id="reading-method-capi_232a6c001a15f2c5"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8cat`](../../docs/core_catalog/bindings/text.lm2#L11671)

  Добавьте string utf8 src к string utf8 dst.

  **Форма вызова [`utf8cat`](../../docs/core_catalog/bindings/text.lm2#L11671):**

  ```lm2
  text.utf8\utf8cat(input_dst input_src)
  ```

  **Реализация в заголовке:** [utf8.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-352) · [LMX adapter: text.lm2:11662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11662)

  Источник: [utf8.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-138) · [LMX adapter: text.lm2:11662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11662) · [utf8.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-140) · [LMX adapter: text.lm2:11662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11662)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_2906612735113e7f).

  <a id="reading-method-capi_2906612735113e7f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11657)

  Запишите кодовую точку в данную string и верните адрес в следующее место после записанной кодовой точки. Передайте количество byte, оставшихся в buffer, в n. Если для кодовой точки недостаточно места, эта function возвращает значение null.

  **Форма вызова [`utf8catcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11657):**

  ```lm2
  text.utf8\utf8catcodepoint(input_str input_chr input_n)
  ```

  **Реализация в заголовке:** [utf8.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1265) · [LMX adapter: text.lm2:11645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11645)

  Источник: [utf8.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-270) · [LMX adapter: text.lm2:11645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11645) · [utf8.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-275) · [LMX adapter: text.lm2:11645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11645)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_4a78281581f3d204).

  <a id="reading-method-capi_4a78281581f3d204"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8chr`](../../docs/core_catalog/bindings/text.lm2#L11608)

  Найдите первое совпадение кодовой точки utf8 chr в string utf8 src.

  **Форма вызова [`utf8chr`](../../docs/core_catalog/bindings/text.lm2#L11608):**

  ```lm2
  text.utf8\utf8chr(input_src input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-371) · [LMX adapter: text.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11600)

  Источник: [utf8.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-142) · [LMX adapter: text.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11600) · [utf8.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-144) · [LMX adapter: text.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11600)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_886733e3c7c58baf).

  <a id="reading-method-capi_886733e3c7c58baf"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L11743)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно.

  **Форма вызова [`utf8cmp`](../../docs/core_catalog/bindings/text.lm2#L11743):**

  ```lm2
  text.utf8\utf8cmp(input_src1 input_src2)
  ```

  **Реализация в заголовке:** [utf8.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-412) · [LMX adapter: text.lm2:11729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11729)

  Источник: [utf8.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-146) · [LMX adapter: text.lm2:11729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11729) · [utf8.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-148) · [LMX adapter: text.lm2:11729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11729)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_35d7f1dc07c470be).

  <a id="reading-method-capi_35d7f1dc07c470be"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L11484)

  Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес следующего кодового знака utf8 после текущего в str.

  **Форма вызова [`utf8codepoint`](../../docs/core_catalog/bindings/text.lm2#L11484):**

  ```lm2
  text.utf8\utf8codepoint(input_str input_out_codepoint)
  ```

  **Реализация в заголовке:** [utf8.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1212) · [LMX adapter: text.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11474)

  Источник: [utf8.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-257) · [LMX adapter: text.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11474) · [utf8.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-260) · [LMX adapter: text.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11474)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_39a4a737ac469144).

  <a id="reading-method-capi_39a4a737ac469144"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-data_utf8_walk"></a>
  **Пройти строку по кодовым точкам**

  Буква A, греческая омега и смайлик занимают разное число байтов в UTF-8. Декодер возвращает адрес следующей кодовой точки, поэтому вручную вычислять длину каждого символа не нужно.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Walk:
      return: int
      run:
          cursorBytes :[]char "AΩ🙂\0"
          cursor :@text.utf8\utf8_int8_t @cursorBytes[0]
          codepoint :text.utf8\utf8_int32_t 0
          standard.assert(text.utf8valid(cursor) = 0)
          cursor := text.utf8codepoint(cursor, @codepoint)
          standard.assert(codepoint = 0x41)
          cursor := text.utf8codepoint(cursor, @codepoint)
          standard.assert(codepoint = 0x3A9)
          cursor := text.utf8codepoint(cursor, @codepoint)
          standard.assert(codepoint = 0x1F642 && cursor[0] = 0)
          standard.puts("U+0041 U+03A9 U+1F642")
          return: 0
  ```

  Последовательно получаем U+0041, U+03A9 и U+1F642, после чего указатель достигает завершающего нуля. Строка при обходе не изменяется.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_walk.lm3&lang=ru&ref=main#line-1)

- [`text.utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L11810)

  Вычисляет размер следующего кода utf8 в str.

  **Форма вызова [`utf8codepointcalcsize`](../../docs/core_catalog/bindings/text.lm2#L11810):**

  ```lm2
  text.utf8\utf8codepointcalcsize(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1237) · [LMX adapter: text.lm2:11804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11804)

  Источник: [utf8.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-263) · [LMX adapter: text.lm2:11804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11804) · [utf8.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-265) · [LMX adapter: text.lm2:11804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11804)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_ccb68f0c180bb2ef).

  <a id="reading-method-capi_ccb68f0c180bb2ef"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L11859)

  Возвращает размер заданной кодовой точки в byte.

  **Форма вызова [`utf8codepointsize`](../../docs/core_catalog/bindings/text.lm2#L11859):**

  ```lm2
  text.utf8\utf8codepointsize(input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1253) · [LMX adapter: text.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11853)

  Источник: [utf8.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-267) · [LMX adapter: text.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11853) · [utf8.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-268) · [LMX adapter: text.lm2:11853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11853)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_53f1a42c1a9d876a).

  <a id="reading-method-capi_53f1a42c1a9d876a"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8coll`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_54e0658770c43c1e)

  **Форма вызова `utf8coll`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [utf8.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-429) · [Описание LMX: text_paths_utf8.lmx:55](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_54e0658770c43c1e).

  <a id="reading-method-capi_54e0658770c43c1e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L11678)

  Скопируйте string utf8 src в memory, выделенную в dst.

  **Форма вызова [`utf8cpy`](../../docs/core_catalog/bindings/text.lm2#L11678):**

  ```lm2
  text.utf8\utf8cpy(input_dst input_src)
  ```

  **Реализация в заголовке:** [utf8.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-432) · [LMX adapter: text.lm2:11662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11662)

  Источник: [utf8.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-151) · [LMX adapter: text.lm2:11662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11662) · [utf8.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-153) · [LMX adapter: text.lm2:11662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11662)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_fac68830b9d34f04).

  <a id="reading-method-capi_fac68830b9d34f04"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L11767)

  Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8, а не из отклоненной string utf8.

  **Форма вызова [`utf8cspn`](../../docs/core_catalog/bindings/text.lm2#L11767):**

  ```lm2
  text.utf8\utf8cspn(input_src input_reject)
  ```

  **Реализация в заголовке:** [utf8.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-448) · [LMX adapter: text.lm2:11759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11759)

  Источник: [utf8.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-155) · [LMX adapter: text.lm2:11759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11759) · [utf8.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-158) · [LMX adapter: text.lm2:11759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11759)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_635fb3bca4c57100).

  <a id="reading-method-capi_635fb3bca4c57100"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8dup`](../../docs/core_catalog/bindings/text.lm2#L11778)

  Дублируйте string utf8 src, получив ее размер, выделив новый buffer, скопировав данные, и вернув его. Или 0, если malloc не удалось.

  **Форма вызова [`utf8dup`](../../docs/core_catalog/bindings/text.lm2#L11778):**

  ```lm2
  text.utf8\utf8dup(input_src)
  ```

  **Реализация в заголовке:** [utf8.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-499) · [LMX adapter: text.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11771)

  Источник: [utf8.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-160) · [LMX adapter: text.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11771) · [utf8.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-162) · [LMX adapter: text.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11771)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_02dc4a6cd8914159).

  <a id="reading-method-capi_02dc4a6cd8914159"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L11625)

  Дублируйте string utf8 src, получив ее размер, вызвав alloc_func_ptr для копирования данных в новый buffer и вернув его. Или 0, если alloc_func_ptr вернул ноль.

  **Форма вызова [`utf8dup_ex`](../../docs/core_catalog/bindings/text.lm2#L11625):**

  ```lm2
  text.utf8\utf8dup_ex(input_src input_alloc_func_ptr input_user_data)
  ```

  **Реализация в заголовке:** [utf8.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-503) · [LMX adapter: text.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11613)

  Источник: [utf8.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-301) · [LMX adapter: text.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11613) · [utf8.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-304) · [LMX adapter: text.lm2:11613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11613)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_bf9266591a899e9c).

  <a id="reading-method-capi_bf9266591a899e9c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8fry`](../../docs/core_catalog/bindings/help/text_paths_utf8.md#method-capi_dc43988428ce0c5f)

  **Форма вызова `utf8fry`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

  Источник: [utf8.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-540) · [Описание LMX: text_paths_utf8.lmx:60](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_paths_utf8.lmx&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_dc43988428ce0c5f).

  <a id="reading-method-capi_dc43988428ce0c5f"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8islower`](../../docs/core_catalog/bindings/text.lm2#L11843)

  Возвращает 1, если заданный символ в нижнем регистре, или 0, если это не так.

  **Форма вызова [`utf8islower`](../../docs/core_catalog/bindings/text.lm2#L11843):**

  ```lm2
  text.utf8\utf8islower(input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1309) · [LMX adapter: text.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11837)

  Источник: [utf8.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-277) · [LMX adapter: text.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11837) · [utf8.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-278) · [LMX adapter: text.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11837)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6cdf68dd97272057).

  <a id="reading-method-capi_6cdf68dd97272057"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L11849)

  Возвращает 1, если заданный символ в верхнем регистре, или 0, если это не так.

  **Форма вызова [`utf8isupper`](../../docs/core_catalog/bindings/text.lm2#L11849):**

  ```lm2
  text.utf8\utf8isupper(input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1313) · [LMX adapter: text.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11837)

  Источник: [utf8.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-280) · [LMX adapter: text.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11837) · [utf8.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-281) · [LMX adapter: text.lm2:11837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11837)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_b5e22c2dc6c171c2).

  <a id="reading-method-capi_b5e22c2dc6c171c2"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8len`](../../docs/core_catalog/bindings/text.lm2#L11820)

  Количество кодовых точек utf8 в string utf8 str, исключая нулевой завершающий byte.

  **Форма вызова [`utf8len`](../../docs/core_catalog/bindings/text.lm2#L11820):**

  ```lm2
  text.utf8\utf8len(input_str)
  ```

  <a id="worked-capi_4fda53d8fdb7c33c"></a>
  **Пример на LMX · `utf8len`**

  accent — та же проверенная строка e с combining accent. Grapheme — воспринимаемый читателем цельный знак.

  ```lm2
  accentBytes :[]char [65 204 129 0]
  accent :@text.utf8\utf8_int8_t @accentBytes[0]
  text.utf8\utf8len(accent)
  ```

  Результат равен 2 code points. Перемещение caret, текстового курсора, обычно должно учитывать один grapheme, а не останавливаться между буквой и accent.

  **Реализация в заголовке:** [utf8.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-542) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814)

  Источник: [utf8.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-164) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814) · [utf8.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-166) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_4fda53d8fdb7c33c).

  <a id="reading-method-capi_4fda53d8fdb7c33c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-data_utf8_lengths"></a>
  **Различить число символов и байтов UTF-8**

  Сначала проверим корректность UTF-8, затем измерим строку двумя способами. Число кодовых точек нужно для обхода Unicode, а число байтов — для размера буфера.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Lengths:
      return: int
      run:
          inputBytes :[]char "Привет, LMX!\0"
          const: input :@text.utf8\utf8_int8_t @inputBytes[0]
          standard.assert(text.utf8valid(input) = 0)
          size_t:
              characters := text.utf8len(input)
              bytes := text.utf8size_lazy(input)
          standard.assert(characters = 12 && bytes = 18)
          standard.assert(characters = 12 && bytes = 18)
          standard.puts("code points: 12, bytes: 18")
          return: 0
  ```

  Привет, LMX! содержит 12 кодовых точек и занимает 18 байт без завершающего нуля. В этом примере каждая кодовая точка соответствует отдельному видимому символу.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_lengths.lm3&lang=ru&ref=main#line-1)

- [`text.utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L11887)

  Преобразуйте данную string во все кодовые точки нижнего регистра.

  **Форма вызова [`utf8lwr`](../../docs/core_catalog/bindings/text.lm2#L11887):**

  ```lm2
  text.utf8\utf8lwr(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1317) · [LMX adapter: text.lm2:11880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11880)

  Источник: [utf8.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-283) · [LMX adapter: text.lm2:11880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11880) · [utf8.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-284) · [LMX adapter: text.lm2:11880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11880)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_0e0831e3724ca341).

  <a id="reading-method-capi_0e0831e3724ca341"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

  <a id="scenario-data_utf8_case"></a>
  **Сравнить и привести регистр Unicode**

  Сначала сравним две кириллические строки без учёта регистра. Для изменения регистра создадим отдельную копию: исходная строковая константа остаётся только для чтения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/text.lm2"

  Utf8Case:
      return: int
      run:
          []char:
              upperWord := "ПРИВЕТ\0"
              lowerWord := "привет\0"
          lower :@text.utf8\utf8_int8_t text.utf8dup(@upperWord[0])
          standard.assert(lower != 0)
          standard.assert(text.utf8casecmp(@upperWord[0], @lowerWord[0]) = 0)
          text.utf8lwr(lower)
          standard.assert(text.utf8cmp(lower, @lowerWord[0]) = 0)
          standard.puts(lower)
          standard.free(lower)
          return: 0
  ```

  ПРИВЕТ и привет равны при таком сравнении. Копия после приведения к нижнему регистру содержит привет; после вывода освобождаем её.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_utf8_case.lm3&lang=ru&ref=main#line-1)

- [`text.utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11869)

  Если возможно, используйте строчные буквы кода.

  **Форма вызова [`utf8lwrcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11869):**

  ```lm2
  text.utf8\utf8lwrcodepoint(input_cp)
  ```

  **Реализация в заголовке:** [utf8.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1351) · [LMX adapter: text.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11863)

  Источник: [utf8.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-289) · [LMX adapter: text.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11863) · [utf8.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-290) · [LMX adapter: text.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_e81d3fcc84c908a8).

  <a id="reading-method-capi_e81d3fcc84c908a8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L11640)

  Учитывая string с нулевым завершением, делает string допустимой, заменяя недопустимые кодовые точки заменой 1-byte. В случае успеха возвращает 0.

  **Форма вызова [`utf8makevalid`](../../docs/core_catalog/bindings/text.lm2#L11640):**

  ```lm2
  text.utf8\utf8makevalid(input_str input_replacement)
  ```

  **Реализация в заголовке:** [utf8.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1146) · [LMX adapter: text.lm2:11630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11630)

  Источник: [utf8.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-252) · [LMX adapter: text.lm2:11630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11630) · [utf8.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-254) · [LMX adapter: text.lm2:11630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11630)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_972e0758a5a5fff8).

  <a id="reading-method-capi_972e0758a5a5fff8"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11521)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно, без учета регистра. Проверка не более n byte каждой string utf8.

  **Форма вызова [`utf8ncasecmp`](../../docs/core_catalog/bindings/text.lm2#L11521):**

  ```lm2
  text.utf8\utf8ncasecmp(input_src1 input_src2 input_n)
  ```

  **Реализация в заголовке:** [utf8.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-576) · [LMX adapter: text.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11511)

  Источник: [utf8.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-172) · [LMX adapter: text.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11511) · [utf8.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-176) · [LMX adapter: text.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11511)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_d41ec3b26ed672ad).

  <a id="reading-method-capi_d41ec3b26ed672ad"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L11695)

  Добавьте string utf8 src к string utf8 dst, записав не более n+1 byte. Может создать недопустимую string utf8, если n находится на середине кодовой точки utf8.

  **Форма вызова [`utf8ncat`](../../docs/core_catalog/bindings/text.lm2#L11695):**

  ```lm2
  text.utf8\utf8ncat(input_dst input_src input_n)
  ```

  **Реализация в заголовке:** [utf8.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-650) · [LMX adapter: text.lm2:11683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11683)

  Источник: [utf8.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-178) · [LMX adapter: text.lm2:11683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11683) · [utf8.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-182) · [LMX adapter: text.lm2:11683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11683)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_9ffd9125ac9cdca7).

  <a id="reading-method-capi_9ffd9125ac9cdca7"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L11530)

  Возвращает меньше, чем 0, 0, , больше, чем 0, если src1 < src2, src1 == src2, src1 > src2 соответственно. Проверка не более n byte каждой string utf8.

  **Форма вызова [`utf8ncmp`](../../docs/core_catalog/bindings/text.lm2#L11530):**

  ```lm2
  text.utf8\utf8ncmp(input_src1 input_src2 input_n)
  ```

  **Реализация в заголовке:** [utf8.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-671) · [LMX adapter: text.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11511)

  Источник: [utf8.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-185) · [LMX adapter: text.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11511) · [utf8.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-189) · [LMX adapter: text.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11511)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_cde14fea8273125d).

  <a id="reading-method-capi_cde14fea8273125d"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L11706)

  Скопируйте string utf8 src в memory, выделенную в dst. Копирует не более n byte. Если n попадает в кодовую точку utf8 или если в dst недостаточно места для нулевого терминатора, последняя string будет обрезана, чтобы сохранить валидность utf8.

  **Форма вызова [`utf8ncpy`](../../docs/core_catalog/bindings/text.lm2#L11706):**

  ```lm2
  text.utf8\utf8ncpy(input_dst input_src input_n)
  ```

  **Реализация в заголовке:** [utf8.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-688) · [LMX adapter: text.lm2:11683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11683)

  Источник: [utf8.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-191) · [LMX adapter: text.lm2:11683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11683) · [utf8.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-198) · [LMX adapter: text.lm2:11683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11683)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_aec90389b03506c1).

  <a id="reading-method-capi_aec90389b03506c1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L11544)

  Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

  **Форма вызова [`utf8ndup`](../../docs/core_catalog/bindings/text.lm2#L11544):**

  ```lm2
  text.utf8\utf8ndup(input_src input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает новую string в случае успеха, в противном случае — 0.

  </details>

  **Реализация в заголовке:** [utf8.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-725) · [LMX adapter: text.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11535)

  Источник: [utf8.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-201) · [LMX adapter: text.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11535) · [utf8.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-205) · [LMX adapter: text.lm2:11535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11535)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6b3da43c17b9d43c).

  <a id="reading-method-capi_6b3da43c17b9d43c"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L11595)

  Аналогично utf8dup, за исключением того, что копируется не более n byte src. Если src длиннее n, копируются только n byte и добавляется нулевой byte.

  **Форма вызова [`utf8ndup_ex`](../../docs/core_catalog/bindings/text.lm2#L11595):**

  ```lm2
  text.utf8\utf8ndup_ex(input_src input_n input_alloc_func_ptr input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает новую string в случае успеха, в противном случае — 0.

  </details>

  **Реализация в заголовке:** [utf8.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-729) · [LMX adapter: text.lm2:11581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11581)

  Источник: [utf8.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-309) · [LMX adapter: text.lm2:11581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11581) · [utf8.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-313) · [LMX adapter: text.lm2:11581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11581)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_f049d65b26e393db).

  <a id="reading-method-capi_f049d65b26e393db"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L11568)

  Аналогично utf8len, за исключением того, что просматривается не более n byte src.

  **Форма вызова [`utf8nlen`](../../docs/core_catalog/bindings/text.lm2#L11568):**

  ```lm2
  text.utf8\utf8nlen(input_str input_n)
  ```

  **Реализация в заголовке:** [utf8.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-546) · [LMX adapter: text.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11560)

  Источник: [utf8.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-168) · [LMX adapter: text.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11560) · [utf8.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-169) · [LMX adapter: text.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11560)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_c987edc43b55b993).

  <a id="reading-method-capi_c987edc43b55b993"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L11576)

  Аналогично utf8size, за исключением того, что просматривается не более n byte src и исключается нулевой завершающий byte.

  **Форма вызова [`utf8nsize_lazy`](../../docs/core_catalog/bindings/text.lm2#L11576):**

  ```lm2
  text.utf8\utf8nsize_lazy(input_str input_n)
  ```

  **Реализация в заголовке:** [utf8.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-900) · [LMX adapter: text.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11560)

  Источник: [utf8.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-224) · [LMX adapter: text.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11560) · [utf8.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-227) · [LMX adapter: text.lm2:11560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11560)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_b5f9fa92914e7c0e).

  <a id="reading-method-capi_b5f9fa92914e7c0e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L11556)

  Аналогично utf8valid, за исключением того, что просматривается не более n byte src.

  **Форма вызова [`utf8nvalid`](../../docs/core_catalog/bindings/text.lm2#L11556):**

  ```lm2
  text.utf8\utf8nvalid(input_str input_n)
  ```

  **Реализация в заголовке:** [utf8.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1047) · [LMX adapter: text.lm2:11548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11548)

  Источник: [utf8.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-248) · [LMX adapter: text.lm2:11548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11548) · [utf8.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-250) · [LMX adapter: text.lm2:11548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11548)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_1b75e8745ea98eec).

  <a id="reading-method-capi_1b75e8745ea98eec"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L11790)

  Находит в utf8 string str первое вхождение любого byte из utf8 string accept, либо возвращает 0, если совпадений нет.

  **Форма вызова [`utf8pbrk`](../../docs/core_catalog/bindings/text.lm2#L11790):**

  ```lm2
  text.utf8\utf8pbrk(input_str input_accept)
  ```

  **Реализация в заголовке:** [utf8.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-844) · [LMX adapter: text.lm2:11782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11782)

  Источник: [utf8.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-207) · [LMX adapter: text.lm2:11782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11782) · [utf8.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-210) · [LMX adapter: text.lm2:11782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11782)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6d5a7259e943a550).

  <a id="reading-method-capi_6d5a7259e943a550"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L11506)

  Найдите последнее совпадение кодовой точки utf8 chr в string utf8 src.

  **Форма вызова [`utf8rchr`](../../docs/core_catalog/bindings/text.lm2#L11506):**

  ```lm2
  text.utf8\utf8rchr(input_src input_chr)
  ```

  **Реализация в заголовке:** [utf8.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-772) · [LMX adapter: text.lm2:11498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11498)

  Источник: [utf8.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-212) · [LMX adapter: text.lm2:11498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11498) · [utf8.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-214) · [LMX adapter: text.lm2:11498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11498)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_8fd7400b89d99c6b).

  <a id="reading-method-capi_8fd7400b89d99c6b"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11493)

  Устанавливает out_codepoint в текущий код utf8 в str и возвращает адрес предыдущего кодового знака utf8 перед текущим в str.

  **Форма вызова [`utf8rcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11493):**

  ```lm2
  text.utf8\utf8rcodepoint(input_str input_out_codepoint)
  ```

  **Реализация в заголовке:** [utf8.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1678) · [LMX adapter: text.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11474)

  Источник: [utf8.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-295) · [LMX adapter: text.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11474) · [utf8.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-298) · [LMX adapter: text.lm2:11474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11474)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_7f0cca0d23648775).

  <a id="reading-method-capi_7f0cca0d23648775"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8size`](../../docs/core_catalog/bindings/text.lm2#L11826)

  Количество byte в string utf8 str, включая нулевой завершающий byte.

  **Форма вызова [`utf8size`](../../docs/core_catalog/bindings/text.lm2#L11826):**

  ```lm2
  text.utf8\utf8size(input_str)
  ```

  <a id="worked-capi_c88f69cfeff3c4d1"></a>
  **Пример на LMX · `utf8size`**

  accent — тот же buffer. utf8size считает bytes вместе с завершающим NUL.

  ```lm2
  accentBytes :[]char [65 204 129 0]
  accent :@text.utf8\utf8_int8_t @accentBytes[0]
  text.utf8\utf8size(accent)
  ```

  Получается 4 bytes: три bytes текста и один NUL. Это третье число, отличное и от двух code points, и от одного grapheme.

  **Реализация в заголовке:** [utf8.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-892) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814)

  Источник: [utf8.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-216) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814) · [utf8.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-218) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_c88f69cfeff3c4d1).

  <a id="reading-method-capi_c88f69cfeff3c4d1"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L11832)

  Аналогично utf8size, за исключением того, что нулевой завершающий byte исключается.

  **Форма вызова [`utf8size_lazy`](../../docs/core_catalog/bindings/text.lm2#L11832):**

  ```lm2
  text.utf8\utf8size_lazy(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-896) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814)

  Источник: [utf8.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-220) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814) · [utf8.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-222) · [LMX adapter: text.lm2:11814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11814)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_1cdde520273e7e30).

  <a id="reading-method-capi_1cdde520273e7e30"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8spn`](../../docs/core_catalog/bindings/text.lm2#L11755)

  Количество кодовых точек utf8 в string utf8 src, которая полностью состоит из кодовых точек utf8 из string utf8 Accept.

  **Форма вызова [`utf8spn`](../../docs/core_catalog/bindings/text.lm2#L11755):**

  ```lm2
  text.utf8\utf8spn(input_src input_accept)
  ```

  **Реализация в заголовке:** [utf8.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-908) · [LMX adapter: text.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11747)

  Источник: [utf8.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-229) · [LMX adapter: text.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11747) · [utf8.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-232) · [LMX adapter: text.lm2:11747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11747)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_2ac0db37a43cd112).

  <a id="reading-method-capi_2ac0db37a43cd112"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8str`](../../docs/core_catalog/bindings/text.lm2#L11725)

  Положение иглы string utf8 в стоге сена string utf8.

  **Форма вызова [`utf8str`](../../docs/core_catalog/bindings/text.lm2#L11725):**

  ```lm2
  text.utf8\utf8str(input_haystack input_needle)
  ```

  **Реализация в заголовке:** [utf8.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-962) · [LMX adapter: text.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11711)

  Источник: [utf8.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-234) · [LMX adapter: text.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11711) · [utf8.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-236) · [LMX adapter: text.lm2:11711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11711)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_f4cc4fb5c2d48869).

  <a id="reading-method-capi_f4cc4fb5c2d48869"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8upr`](../../docs/core_catalog/bindings/text.lm2#L11894)

  Преобразуйте данную string во все кодовые точки в верхнем регистре.

  **Форма вызова [`utf8upr`](../../docs/core_catalog/bindings/text.lm2#L11894):**

  ```lm2
  text.utf8\utf8upr(input_str)
  ```

  **Реализация в заголовке:** [utf8.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1334) · [LMX adapter: text.lm2:11880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11880)

  Источник: [utf8.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-286) · [LMX adapter: text.lm2:11880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11880) · [utf8.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-287) · [LMX adapter: text.lm2:11880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11880)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_7e21b60a12aeec03).

  <a id="reading-method-capi_7e21b60a12aeec03"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11875)

  Если возможно, используйте верхний регистр кода.

  **Форма вызова [`utf8uprcodepoint`](../../docs/core_catalog/bindings/text.lm2#L11875):**

  ```lm2
  text.utf8\utf8uprcodepoint(input_cp)
  ```

  **Реализация в заголовке:** [utf8.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1514) · [LMX adapter: text.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11863)

  Источник: [utf8.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-292) · [LMX adapter: text.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11863) · [utf8.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-293) · [LMX adapter: text.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_6a51423fc7c61027).

  <a id="reading-method-capi_6a51423fc7c61027"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`text.utf8valid`](../../docs/core_catalog/bindings/text.lm2#L11800)

  Возвращайте 0 в случае успеха или позицию недопустимого кода utf8 в случае неудачи.

  **Форма вызова [`utf8valid`](../../docs/core_catalog/bindings/text.lm2#L11800):**

  ```lm2
  text.utf8\utf8valid(input_str)
  ```

  <a id="worked-capi_35a450c3f204b811"></a>
  **Пример на LMX · `utf8valid`**

  accent — NUL-terminated bytes 65 CC 81 00: латинская e и combining acute accent, добавляемое ударение.

  ```lm2
  accentBytes :[]char [65 204 129 0]
  accent :@text.utf8\utf8_int8_t @accentBytes[0]
  text.utf8\utf8valid(accent)
  ```

  Для этой корректной UTF-8 строки результат null. При ошибке library возвращает pointer на проблемное место; это не то же самое, что число символов.

  **Реализация в заголовке:** [utf8.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-1043) · [LMX adapter: text.lm2:11794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11794)

  Источник: [utf8.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-243) · [LMX adapter: text.lm2:11794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11794) · [utf8.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Futf8%2Futf8.h&lang=ru#line-246) · [LMX adapter: text.lm2:11794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-11794)

  [Полная справка](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_35a450c3f204b811).

  <a id="reading-method-capi_35a450c3f204b811"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

<a id="example-capi_53f1a42c1a9d876a"></a>
### Пример на LMX · `utf8codepointsize`

Найдём размер строки UTF-8 из одного знака евро. Его номер в Unicode равен `U+20AC`.

```lm2
EuroSignStorage:
    return: size_t
    run:
        codePoint :text.utf8\utf8_int32_t 0x20AC
        bytes :size_t text.utf8\utf8codepointsize(codePoint)
        return: bytes + 1
```

Знак занимает 3 байта. Если строка должна заканчиваться нулём, для неё нужно 4 байта.

[`utf8codepointsize`](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#method-capi_53f1a42c1a9d876a) · [Исходные данные](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/text_paths_utf8.help.lm2#L61)

**Практические примеры**

- [Сравнить и привести регистр Unicode](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#scenario-data_utf8_case)
- [Различить число символов и байтов UTF-8](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#scenario-data_utf8_lengths)
- [Пройти строку по кодовым точкам](../../docs/core_catalog/bindings/help/text_paths_utf8.ru.md#scenario-data_utf8_walk)
