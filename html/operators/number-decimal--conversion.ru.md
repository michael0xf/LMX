# Преобразование и форматирование

Преобразование и форматирование — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Выберите исходное и целевое представления: текст, целое число, упакованный десятичный формат или значение с управляемой точностью. Размер выходного буфера и контекст округления относятся к выбранному преобразованию.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L3673) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6981) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-conversion"></a>
## Преобразование и форматирование


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | Контекст для чтения/изменения режима округления и состояния. |
| `arg2` | Новое округление, флаги состояния либо их текстовое имя согласно `Set*`. |

- [`number\decimal\decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6467)

  **Форма вызова [`decContextGetRounding`](../../docs/core_catalog/bindings/number.lm2#L6467):**

  ```lm2
  number\decimal\decnumber\decContextGetRounding(input_arg1)
  ```

  **Реализация C:** [decContext.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-137)

  Источник: [decContext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:6462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6462) · [decContext.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d5e2cb9251bf7022).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6476)

  **Форма вызова [`decContextGetStatus`](../../docs/core_catalog/bindings/number.lm2#L6476):**

  ```lm2
  number\decimal\decnumber\decContextGetStatus(input_arg1)
  ```

  **Реализация C:** [decContext.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-149)

  Источник: [decContext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:6471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6471) · [decContext.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_674e4e21cf941e37).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4368)

  **Форма вызова [`decContextSetRounding`](../../docs/core_catalog/bindings/number.lm2#L4368):**

  ```lm2
  number\decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-195)

  Источник: [decContext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:4361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4361) · [decContext.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6fe45db96b355dd1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4403)

  **Форма вызова [`decContextSetStatus`](../../docs/core_catalog/bindings/number.lm2#L4403):**

  ```lm2
  number\decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-211)

  Источник: [decContext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-244) · [Адаптер LMX: number.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4386) · [decContext.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91c6a5d7ad010199).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4350)

  **Форма вызова [`decContextSetStatusFromString`](../../docs/core_catalog/bindings/number.lm2#L4350):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-230)

  Источник: [decContext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-245) · [Адаптер LMX: number.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4343) · [decContext.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a5387950c4e0e44a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4356)

  **Форма вызова [`decContextSetStatusFromStringQuiet`](../../docs/core_catalog/bindings/number.lm2#L4356):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-281)

  Источник: [decContext.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:4343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4343) · [decContext.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d2bb62770d6c37c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4411)

  **Форма вызова [`decContextSetStatusQuiet`](../../docs/core_catalog/bindings/number.lm2#L4411):**

  ```lm2
  number\decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-327)

  Источник: [decContext.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-247) · [Адаптер LMX: number.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4386) · [decContext.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1a94f002b7163f6e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L6147)

  **Форма вызова [`decContextStatusToString`](../../docs/core_catalog/bindings/number.lm2#L6147):**

  ```lm2
  number\decimal\decnumber\decContextStatusToString(input_arg1)
  ```

  **Реализация C:** [decContext.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-339)

  Источник: [decContext.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:6142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6142) · [decContext.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c71bc50fc8d7dca2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6543)

  **Форма вызова [`decContextTestEndian`](../../docs/core_catalog/bindings/number.lm2#L6543):**

  ```lm2
  number\decimal\decnumber\decContextTestEndian(input_arg1)
  ```

  <a id="worked-capi_ccd6f7c45cce979e"></a>
  **Пример на LMX · `decContextTestEndian`**

  Сверим ответ `decContextTestEndian` с контрольным значением `expected` того же типа.

  ```lm2
  int32_t: observed := number\decimal\decnumber\decContextTestEndian(inputUint8T1)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-377)

  Источник: [decContext.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:6538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6538) · [decContext.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ccd6f7c45cce979e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal64"></a>
### Формат decimal64

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L6167)

  **Форма вызова [`decDoubleClassString`](../../docs/core_catalog/bindings/number.lm2#L6167):**

  ```lm2
  number\decimal\decnumber\decDoubleClassString(input_arg1)
  ```

  **Реализация C:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1653)

  Источник: [decDouble.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:6162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6162) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_58a8fdece990688d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4534)

  Утилиты и конвертации, экстракторы и т.д.)

  **Форма вызова [`decDoubleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L4534):**

  ```lm2
  number\decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

  Источник: [decDouble.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decDouble.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_524743201b16b06f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4486)

  **Форма вызова [`decDoubleFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4486):**

  ```lm2
  number\decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  Источник: [decDouble.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-60) · [Адаптер LMX: number.lm2:4479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4479) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_36cf41fa25818e0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4504)

  **Форма вызова [`decDoubleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L4504):**

  ```lm2
  number\decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

  Источник: [decDouble.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:4491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4491) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_af51c4a249ca3684).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4514)

  **Форма вызова [`decDoubleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L4514):**

  ```lm2
  number\decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

  Источник: [decDouble.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-62) · [Адаптер LMX: number.lm2:4491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4491) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_26f5079771c4c267).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4459)

  **Форма вызова [`decDoubleFromString`](../../docs/core_catalog/bindings/number.lm2#L4459):**

  ```lm2
  number\decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

  Источник: [decDouble.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:4449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4449) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d435912bf867284d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4918)

  **Форма вызова [`decDoubleFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L4918):**

  ```lm2
  number\decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  Источник: [decDouble.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-64) · [Адаптер LMX: number.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4911) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5119b9490698e524).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4892)

  **Форма вызова [`decDoubleFromWider`](../../docs/core_catalog/bindings/number.lm2#L4892):**

  ```lm2
  number\decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1018)

  Источник: [decDouble.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-65) · [Адаптер LMX: number.lm2:4883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4883) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3616e30f80687432).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3971)

  **Форма вызова [`decDoubleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L3971):**

  ```lm2
  number\decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

  Источник: [decDouble.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:3963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3963) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8cc4a09f027a89d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6186)

  **Форма вызова [`decDoubleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6186):**

  ```lm2
  number\decimal\decnumber\decDoubleGetExponent(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

  Источник: [decDouble.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:6181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6181) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4e3e66e0357ed90f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4474)

  **Форма вызова [`decDoubleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4474):**

  ```lm2
  number\decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

  Источник: [decDouble.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:4464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4464) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_021b94c1761dfde4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4906)

  **Форма вызова [`decDoubleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L4906):**

  ```lm2
  number\decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

  Источник: [decDouble.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4897) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e40b02f1737c3cf6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3853)

  **Форма вызова [`decDoubleShow`](../../docs/core_catalog/bindings/number.lm2#L3853):**

  ```lm2
  number\decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

  Источник: [decDouble.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:3847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3847) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_109c66eb999af4c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3948)

  **Форма вызова [`decDoubleToBCD`](../../docs/core_catalog/bindings/number.lm2#L3948):**

  ```lm2
  number\decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

  Источник: [decDouble.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3937) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_290e0a6c1e585755).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3865)

  **Форма вызова [`decDoubleToEngString`](../../docs/core_catalog/bindings/number.lm2#L3865):**

  ```lm2
  number\decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

  Источник: [decDouble.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:3858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3858) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6a82adc9ec62aa01).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3887)

  **Форма вызова [`decDoubleToInt32`](../../docs/core_catalog/bindings/number.lm2#L3887):**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  Источник: [decDouble.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-73) · [Адаптер LMX: number.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3876) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2fb30dd9fa691868).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3896)

  **Форма вызова [`decDoubleToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3896):**

  ```lm2
  number\decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  Источник: [decDouble.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-74) · [Адаптер LMX: number.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3876) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cde5c427736c1c1b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4860)

  **Форма вызова [`decDoubleToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L4860):**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  Источник: [decDouble.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:4793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4793) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cfc16077f99843a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4878)

  **Форма вызова [`decDoubleToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L4878):**

  ```lm2
  number\decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  Источник: [decDouble.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:4865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4865) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_233eabadce4a6f8e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3958)

  **Форма вызова [`decDoubleToPacked`](../../docs/core_catalog/bindings/number.lm2#L3958):**

  ```lm2
  number\decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

  Источник: [decDouble.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3937) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_61af29be22baee9a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3871)

  **Форма вызова [`decDoubleToString`](../../docs/core_catalog/bindings/number.lm2#L3871):**

  ```lm2
  number\decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

  Источник: [decDouble.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:3858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3858) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4e935c1108fb259f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3911)

  **Форма вызова [`decDoubleToUInt32`](../../docs/core_catalog/bindings/number.lm2#L3911):**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  Источник: [decDouble.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3900) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b4240de2602d6544).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3920)

  **Форма вызова [`decDoubleToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L3920):**

  ```lm2
  number\decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  Источник: [decDouble.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:3900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3900) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c92702c116dc820c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3932)

  **Форма вызова [`decDoubleToWider`](../../docs/core_catalog/bindings/number.lm2#L3932):**

  ```lm2
  number\decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1714)

  Источник: [decDouble.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:3925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3925) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91b2d0614845c9f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L6084)

  Преобразования decNumber

  **Форма вызова [`decimal64FromNumber`](../../docs/core_catalog/bindings/number.lm2#L6084):**

  ```lm2
  number\decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal64.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-80)

  Источник: [decimal64.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-74) · [Адаптер LMX: number.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6073) · [decimal64.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:6073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4aafd1953b532f3b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L6068)

  Преобразования string

  **Форма вызова [`decimal64FromString`](../../docs/core_catalog/bindings/number.lm2#L6068):**

  ```lm2
  number\decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal64.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-439)

  Источник: [decimal64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:6056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6056) · [decimal64.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:6056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6056)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9dbe4699655c028c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4320)

  **Форма вызова [`decimal64ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4320):**

  ```lm2
  number\decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-285)

  Источник: [decimal64.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4313) · [decimal64.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bcceacd8f4e689f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4338)

  **Форма вызова [`decimal64ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4338):**

  ```lm2
  number\decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_2a15a16da9f5038a"></a>
  **Пример на LMX · `decimal64ToNumber`**

  Сохраним адрес, возвращённый `decimal64ToNumber`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal64ToNumber(inputDecimal641 inputDecNumber2)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal64.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-206)

  Источник: [decimal64.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4331) · [decimal64.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2a15a16da9f5038a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4326)

  **Форма вызова [`decimal64ToString`](../../docs/core_catalog/bindings/number.lm2#L4326):**

  ```lm2
  number\decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-292)

  Источник: [decimal64.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:4313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4313) · [decimal64.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f18520962ce3fbbc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |
| `result`, `a`, `dec` | В mpdecimal `result` получает преобразованное число; `a`/`dec` задают исходное число. |
| `s`, `src`, `srcdata`, `srclen`, `srcsign`, `rdata`, `rlen`, `dest`, `fmt`, `base` | Строка или массив цифр, их длина/знак, выходной буфер и формат/основание преобразования. |
| `ctx` | Контекст определяет десятичную точность, округление и диапазон экспоненты. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3801)

  **Форма вызова [`decNumberClassToString`](../../docs/core_catalog/bindings/number.lm2#L3801):**

  ```lm2
  number\decimal\decnumber\decNumberClassToString(input_arg1)
  ```

  **Реализация C:** [decNumber.c:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3325)

  Источник: [decNumber.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3796) · [decNumber.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bd038f274daf88e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4961)

  Конверсии

  **Форма вызова [`decNumberFromInt32`](../../docs/core_catalog/bindings/number.lm2#L4961):**

  ```lm2
  number\decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-334)

  Источник: [decNumber.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4953) · [decNumber.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a11de71ff6110661).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4934)

  **Форма вызова [`decNumberFromString`](../../docs/core_catalog/bindings/number.lm2#L4934):**

  ```lm2
  number\decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-478)

  Источник: [decNumber.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:4923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4923) · [decNumber.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-462)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cd925b4b9fb536c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5395)

  **Форма вызова [`decNumberFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5395):**

  ```lm2
  number\decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-347)

  Источник: [decNumber.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:5388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5388) · [decNumber.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_085f6cd256db992e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L4051)

  **Форма вызова [`decNumberGetBCD`](../../docs/core_catalog/bindings/number.lm2#L4051):**

  ```lm2
  number\decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3455)

  Источник: [decNumber.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4044) · [decNumber.c:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_59ebd4d203e4d590).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4948)

  **Форма вызова [`decNumberSetBCD`](../../docs/core_catalog/bindings/number.lm2#L4948):**

  ```lm2
  number\decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3489)

  Источник: [decNumber.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4939) · [decNumber.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7618bd67b05fd75a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3983)

  **Форма вызова [`decNumberToEngString`](../../docs/core_catalog/bindings/number.lm2#L3983):**

  ```lm2
  number\decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-453)

  Источник: [decNumber.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:3976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3976) · [decNumber.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_808fa7a4ed45747b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L4027)

  **Форма вызова [`decNumberToInt32`](../../docs/core_catalog/bindings/number.lm2#L4027):**

  ```lm2
  number\decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-369)

  Источник: [decNumber.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4006) · [decNumber.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_950d09c9247538d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5375)

  **Форма вызова [`decNumberToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5375):**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3176)

  Источник: [decNumber.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5266) · [decNumber.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7b2f0ce86c8ecfa2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5383)

  **Форма вызова [`decNumberToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5383):**

  ```lm2
  number\decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3206)

  Источник: [decNumber.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:5266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5266) · [decNumber.c:3206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7baff53195532044).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3989)

  **Форма вызова [`decNumberToString`](../../docs/core_catalog/bindings/number.lm2#L3989):**

  ```lm2
  number\decimal\decnumber\decNumberToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-448)

  Источник: [decNumber.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:3976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3976) · [decNumber.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e6d2118bf042bb2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L4039)

  **Форма вызова [`decNumberToUInt32`](../../docs/core_catalog/bindings/number.lm2#L4039):**

  ```lm2
  number\decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-405)

  Источник: [decNumber.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4031) · [decNumber.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b25980f4583e47c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L6113)

  Конверсии

  **Форма вызова [`decPackedFromNumber`](../../docs/core_catalog/bindings/number.lm2#L6113):**

  ```lm2
  number\decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decPacked.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-59)

  Источник: [decPacked.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-46) · [Адаптер LMX: number.lm2:6101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6101) · [decPacked.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:6101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_695c0b8d0368871a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3830)

  **Форма вызова [`decPackedToNumber`](../../docs/core_catalog/bindings/number.lm2#L3830):**

  ```lm2
  number\decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-147)

  Источник: [decPacked.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-49) · [Адаптер LMX: number.lm2:3818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3818) · [decPacked.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f60686a060749105).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3842)

  Частная универсальная (служебная) процедура

  **Форма вызова [`decShowNum`](../../docs/core_catalog/bindings/number.lm2#L3842):**

  ```lm2
  number\decimal\decnumber\decShowNum(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1784)

  Источник: [decNumberLocal.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-352) · [Адаптер LMX: number.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3835) · [decNumberLocal.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-354) · [Адаптер LMX: number.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3835)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_39c38906bbbe35dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10911)

  **Форма вызова [`mpd_as_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10911):**

  ```lm2
  number\decimal\mpdecimal\as_uint128_triple(input_a)
  ```

  **Реализация C:** [mpdecimal.c:9140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-9140)

  Источник: [mpdecimal.h.in:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-346) · [Адаптер LMX: number.lm2:10905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10905) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a40066e5124980e8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10694)

  размер коэффициента, необходимый для хранения 'digits'

  **Форма вызова [`mpd_digits_to_size`](../../docs/core_catalog/bindings/number.lm2#L10694):**

  ```lm2
  number\decimal\mpdecimal\digits_to_size(input_digits)
  ```

  <a id="worked-capi_d2ebf9001f6855f8"></a>
  **Пример на LMX · `mpd_digits_to_size`**

  Соберём входные данные для `digits_to_size` в одном описании метода.

  ```lm2
  ReadDigitsToSize:
      number\decimal\mpdecimal\mpd_ssize_t: digits
      return: number\decimal\mpdecimal\mpd_ssize_t
      run:
          return: number\decimal\mpdecimal\digits_to_size(digits)
  ```

  При вызове `run` получим значение типа `mpd_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размер коэффициента, необходимый для хранения 'digits'

  </details>

  **Реализация C:** [mpdecimal.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-247)

  Источник: [mpdecimal.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-245) · [mpdecimal.h.in:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-687) · [Адаптер LMX: number.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d2ebf9001f6855f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\export_u16`](../../docs/core_catalog/bindings/number.lm2#L10535)

  **Форма вызова [`mpd_export_u16`](../../docs/core_catalog/bindings/number.lm2#L10535):**

  ```lm2
  number\decimal\mpdecimal\export_u16(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **Реализация C:** [mpsignal.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-66)

  Источник: [mpdecimal.h.in:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-553) · [Адаптер LMX: number.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10519) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13ce664c69c3655c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\export_u32`](../../docs/core_catalog/bindings/number.lm2#L10580)

  **Форма вызова [`mpd_export_u32`](../../docs/core_catalog/bindings/number.lm2#L10580):**

  ```lm2
  number\decimal\mpdecimal\export_u32(input_rdata input_rlen input_base input_src input_ctx)
  ```

  **Реализация C:** [mpsignal.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-77)

  Источник: [mpdecimal.h.in:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-554) · [Адаптер LMX: number.lm2:10564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10564) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6a144a1d01f65d62).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\format`](../../docs/core_catalog/bindings/number.lm2#L7092)

  Сигнальные оболочки для тихих function в mpdecimal.c.

  **Форма вызова [`mpd_format`](../../docs/core_catalog/bindings/number.lm2#L7092):**

  ```lm2
  number\decimal\mpdecimal\format(input_dec input_fmt input_ctx)
  ```

  **Реализация C:** [mpsignal.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-38)

  Источник: [mpsignal.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-34) · [mpdecimal.h.in:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-550) · [Адаптер LMX: number.lm2:7080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7080)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7b783662234827b7).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\fprint`](../../docs/core_catalog/bindings/number.lm2#L6992)

  вывод в файл

  **Форма вызова [`mpd_fprint`](../../docs/core_catalog/bindings/number.lm2#L6992):**

  ```lm2
  number\decimal\mpdecimal\fprint(input_file input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие две function в основном предназначены для отладки.

  </details>

  **Реализация C:** [io.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1583)

  Источник: [io.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1581) · [mpdecimal.h.in:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-385) · [Адаптер LMX: number.lm2:6984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d38f4f547251826e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10236)

  **Форма вызова [`mpd_from_uint128_triple`](../../docs/core_catalog/bindings/number.lm2#L10236):**

  ```lm2
  number\decimal\mpdecimal\from_uint128_triple(input_result input_triple input_status)
  ```

  **Реализация C:** [mpdecimal.c:8916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8916)

  Источник: [mpdecimal.h.in:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-345) · [Адаптер LMX: number.lm2:10224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10224) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1bbb20a34c40ade4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_i32`](../../docs/core_catalog/bindings/number.lm2#L7220)

  **Форма вызова [`mpd_get_i32`](../../docs/core_catalog/bindings/number.lm2#L7220):**

  ```lm2
  number\decimal\mpdecimal\get_i32(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254)

  Источник: [mpdecimal.h.in:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-575) · [Адаптер LMX: number.lm2:7211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7211) · [mpsignal.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_435e1aecebe478d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_i64`](../../docs/core_catalog/bindings/number.lm2#L7233)

  **Форма вызова [`mpd_get_i64`](../../docs/core_catalog/bindings/number.lm2#L7233):**

  ```lm2
  number\decimal\mpdecimal\get_i64(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266)

  Источник: [mpdecimal.h.in:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-578) · [Адаптер LMX: number.lm2:7224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7224) · [mpsignal.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0afad6e2901594f6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7247)

  преобразовать mpd в integer со знаком

  **Форма вызова [`mpd_get_ssize`](../../docs/core_catalog/bindings/number.lm2#L7247):**

  ```lm2
  number\decimal\mpdecimal\get_ssize(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-243)

  Источник: [mpsignal.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-241) · [mpdecimal.h.in:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-572) · [Адаптер LMX: number.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5242fb07e1bc2329).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_u32`](../../docs/core_catalog/bindings/number.lm2#L7282)

  **Форма вызова [`mpd_get_u32`](../../docs/core_catalog/bindings/number.lm2#L7282):**

  ```lm2
  number\decimal\mpdecimal\get_u32(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300)

  Источник: [mpdecimal.h.in:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-576) · [Адаптер LMX: number.lm2:7273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7273) · [mpsignal.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5b6b75c11601fb0b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_u64`](../../docs/core_catalog/bindings/number.lm2#L7295)

  **Форма вызова [`mpd_get_u64`](../../docs/core_catalog/bindings/number.lm2#L7295):**

  ```lm2
  number\decimal\mpdecimal\get_u64(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312)

  Источник: [mpdecimal.h.in:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-579) · [Адаптер LMX: number.lm2:7286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7286) · [mpsignal.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_712d27a88a56aeaa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\get_uint`](../../docs/core_catalog/bindings/number.lm2#L7269)

  **Форма вызова [`mpd_get_uint`](../../docs/core_catalog/bindings/number.lm2#L7269):**

  ```lm2
  number\decimal\mpdecimal\get_uint(input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278)

  Источник: [mpdecimal.h.in:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-573) · [Адаптер LMX: number.lm2:7251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7251) · [mpsignal.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_70c1fc322c4abf05).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getclamp`](../../docs/core_catalog/bindings/number.lm2#L10836)

  **Форма вызова [`mpd_getclamp`](../../docs/core_catalog/bindings/number.lm2#L10836):**

  ```lm2
  number\decimal\mpdecimal\getclamp(input_ctx)
  ```

  **Реализация C:** [context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-184)

  Источник: [mpdecimal.h.in:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-282) · [Адаптер LMX: number.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10830) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10830)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13172771ffe6e2ab).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getcr`](../../docs/core_catalog/bindings/number.lm2#L10842)

  **Форма вызова [`mpd_getcr`](../../docs/core_catalog/bindings/number.lm2#L10842):**

  ```lm2
  number\decimal\mpdecimal\getcr(input_ctx)
  ```

  **Реализация C:** [context.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-190)

  Источник: [mpdecimal.h.in:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-283) · [Адаптер LMX: number.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10830) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10830)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_145070c7718f46fe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getemax`](../../docs/core_catalog/bindings/number.lm2#L10872)

  **Форма вызова [`mpd_getemax`](../../docs/core_catalog/bindings/number.lm2#L10872):**

  ```lm2
  number\decimal\mpdecimal\getemax(input_ctx)
  ```

  **Реализация C:** [context.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-154)

  Источник: [mpdecimal.h.in:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-277) · [Адаптер LMX: number.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10852) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6fedd5139b965241).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getemin`](../../docs/core_catalog/bindings/number.lm2#L10878)

  **Форма вызова [`mpd_getemin`](../../docs/core_catalog/bindings/number.lm2#L10878):**

  ```lm2
  number\decimal\mpdecimal\getemin(input_ctx)
  ```

  **Реализация C:** [context.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-160)

  Источник: [mpdecimal.h.in:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-278) · [Адаптер LMX: number.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10852) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4a1f18758f1a2cb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getprec`](../../docs/core_catalog/bindings/number.lm2#L10884)

  **Форма вызова [`mpd_getprec`](../../docs/core_catalog/bindings/number.lm2#L10884):**

  ```lm2
  number\decimal\mpdecimal\getprec(input_ctx)
  ```

  **Реализация C:** [context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-148)

  Источник: [mpdecimal.h.in:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-276) · [Адаптер LMX: number.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10852) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_08b7c7e3c17d284b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getround`](../../docs/core_catalog/bindings/number.lm2#L10848)

  **Форма вызова [`mpd_getround`](../../docs/core_catalog/bindings/number.lm2#L10848):**

  ```lm2
  number\decimal\mpdecimal\getround(input_ctx)
  ```

  **Реализация C:** [context.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-166)

  Источник: [mpdecimal.h.in:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-279) · [Адаптер LMX: number.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10830) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10830)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7c729c39c08813ba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\getstatus`](../../docs/core_catalog/bindings/number.lm2#L10894)

  **Форма вызова [`mpd_getstatus`](../../docs/core_catalog/bindings/number.lm2#L10894):**

  ```lm2
  number\decimal\mpdecimal\getstatus(input_ctx)
  ```

  **Реализация C:** [context.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-178)

  Источник: [mpdecimal.h.in:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-281) · [Адаптер LMX: number.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10888) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10888)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff82cbb5d5755068).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\gettraps`](../../docs/core_catalog/bindings/number.lm2#L10900)

  **Форма вызова [`mpd_gettraps`](../../docs/core_catalog/bindings/number.lm2#L10900):**

  ```lm2
  number\decimal\mpdecimal\gettraps(input_ctx)
  ```

  **Реализация C:** [context.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-172)

  Источник: [mpdecimal.h.in:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-280) · [Адаптер LMX: number.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10888) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10888)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_529227235a96e38d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\import_u16`](../../docs/core_catalog/bindings/number.lm2#L7642)

  **Форма вызова [`mpd_import_u16`](../../docs/core_catalog/bindings/number.lm2#L7642):**

  ```lm2
  number\decimal\mpdecimal\import_u16(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **Реализация C:** [mpsignal.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-48)

  Источник: [mpdecimal.h.in:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-551) · [Адаптер LMX: number.lm2:7626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7626) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_08e799d296751bd7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\import_u32`](../../docs/core_catalog/bindings/number.lm2#L7689)

  **Форма вызова [`mpd_import_u32`](../../docs/core_catalog/bindings/number.lm2#L7689):**

  ```lm2
  number\decimal\mpdecimal\import_u32(input_result input_srcdata input_srclen input_srcsign input_base input_ctx)
  ```

  **Реализация C:** [mpsignal.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-57)

  Источник: [mpdecimal.h.in:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-552) · [Адаптер LMX: number.lm2:7673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7673) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7673)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eccd2c01e9a87a8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L7040)

  условия печати в buffer в виде списка

  **Форма вызова [`mpd_lsnprint_flags`](../../docs/core_catalog/bindings/number.lm2#L7040):**

  ```lm2
  number\decimal\mpdecimal\lsnprint_flags(input_dest input_nmemb input_flags input_flag_string)
  ```

  **Реализация C:** [io.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1503)

  Источник: [io.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1501) · [mpdecimal.h.in:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-382) · [Адаптер LMX: number.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7028)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e760e0d7a553359f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L7056)

  вывести сигналы в buffer в виде списка

  **Форма вызова [`mpd_lsnprint_signals`](../../docs/core_catalog/bindings/number.lm2#L7056):**

  ```lm2
  number\decimal\mpdecimal\lsnprint_signals(input_dest input_nmemb input_flags input_signal_string)
  ```

  **Реализация C:** [io.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1539)

  Источник: [io.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1537) · [mpdecimal.h.in:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-383) · [Адаптер LMX: number.lm2:7044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_36313788b7d65c73).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7542)

  **Форма вызова [`mpd_parse_fmt_str`](../../docs/core_catalog/bindings/number.lm2#L7542):**

  ```lm2
  number\decimal\mpdecimal\parse_fmt_str(input_spec input_fmt input_caps)
  ```

  **Реализация C:** [io.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-790)

  Источник: [mpdecimal.h.in:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-373) · [Адаптер LMX: number.lm2:7532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7532) · [mpdecimal.h.in:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-354) · [Адаптер LMX: number.lm2:7532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a808ad21e2c84351).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\print`](../../docs/core_catalog/bindings/number.lm2#L11167)

  **Форма вызова [`mpd_print`](../../docs/core_catalog/bindings/number.lm2#L11167):**

  ```lm2
  number\decimal\mpdecimal\print(input_dec)
  ```

  **Реализация C:** [io.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1598)

  Источник: [mpdecimal.h.in:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-387) · [Адаптер LMX: number.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11162) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:11162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8aadd68b829eada2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10559)

  Преобразуйте integer mpd_t в integer множественной точности с основанием <= 2**16. . Наименьшее значащее слово результата — (*rdata)[0].

  **Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

  **Форма вызова [`mpd_qexport_u16`](../../docs/core_catalog/bindings/number.lm2#L10559):**

  ```lm2
  number\decimal\mpdecimal\qexport_u16(input_rdata input_rlen input_base input_src input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
  В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

  Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

  </details>

  **Реализация C:** [mpdecimal.c:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8522)

  Источник: [mpdecimal.c:8506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8506) · [mpdecimal.h.in:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-540) · [Адаптер LMX: number.lm2:10540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9647db99b3d1b28f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10604)

  Преобразуйте integer mpd_t в integer множественной точности с основанием <= UINT32_MAX. Наименее значимое слово результата — (*rdata)[0].

  **Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

  **Форма вызова [`mpd_qexport_u32`](../../docs/core_catalog/bindings/number.lm2#L10604):**

  ```lm2
  number\decimal\mpdecimal\qexport_u32(input_rdata input_rlen input_base input_src input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
  В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

  Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

  </details>

  **Реализация C:** [mpdecimal.c:8601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8601)

  Источник: [mpdecimal.c:8585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8585) · [mpdecimal.h.in:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-542) · [Адаптер LMX: number.lm2:10585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10585)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0805eaa8914e5267).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qformat`](../../docs/core_catalog/bindings/number.lm2#L7075)

  **Форма вызова [`mpd_qformat`](../../docs/core_catalog/bindings/number.lm2#L7075):**

  ```lm2
  number\decimal\mpdecimal\qformat(input_dec input_fmt input_ctx input_status)
  ```

  **Реализация C:** [io.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1413)

  Источник: [mpdecimal.h.in:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-375) · [Адаптер LMX: number.lm2:7061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7061) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9debdd19922f91b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7173)

  Возвращает строковое представление mpd_t, отформатированное в соответствии с 'spec'. Предполагается, что спецификация format действительна. Ошибки memory отображаются как обычно. Эта function работает тихо.

  **Форма вызова [`mpd_qformat_spec`](../../docs/core_catalog/bindings/number.lm2#L7173):**

  ```lm2
  number\decimal\mpdecimal\qformat_spec(input_dec input_spec input_ctx input_status)
  ```

  **Реализация C:** [io.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1256)

  Источник: [io.c:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1250) · [mpdecimal.h.in:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-374) · [Адаптер LMX: number.lm2:7156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_decd3c79bbfa1a25).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7310)

  спокойно получить int32_t из десятичной дроби

  **Форма вызова [`mpd_qget_i32`](../../docs/core_catalog/bindings/number.lm2#L7310):**

  ```lm2
  number\decimal\mpdecimal\qget_i32(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1557) · [mpdecimal.c:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1605)

  Источник: [mpdecimal.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1555) · [mpdecimal.h.in:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-424) · [Адаптер LMX: number.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e35051f12bc7545).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7324)

  спокойно получить int64_t из десятичной дроби

  **Форма вызова [`mpd_qget_i64`](../../docs/core_catalog/bindings/number.lm2#L7324):**

  ```lm2
  number\decimal\mpdecimal\qget_i64(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1531) · [mpdecimal.c:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1587)

  Источник: [mpdecimal.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1529) · [mpdecimal.h.in:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-427) · [Адаптер LMX: number.lm2:7314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7314)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_41254ebc3e87e90a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7338)

  спокойно получить integer type C из mpd_t

  **Форма вызова [`mpd_qget_ssize`](../../docs/core_catalog/bindings/number.lm2#L7338):**

  ```lm2
  number\decimal\mpdecimal\qget_ssize(input_dec input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  спокойно получить mpd_ssize_t из десятичной дроби

  </details>

  **Реализация C:** [mpdecimal.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1412)

  Источник: [mpdecimal.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1410) · [mpdecimal.h.in:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-419) · [Адаптер LMX: number.lm2:7328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_17241ea38e45538a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7375)

  спокойно получить uint32_t из десятичной дроби

  **Форма вызова [`mpd_qget_u32`](../../docs/core_catalog/bindings/number.lm2#L7375):**

  ```lm2
  number\decimal\mpdecimal\qget_u32(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1538) · [mpdecimal.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1598)

  Источник: [mpdecimal.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1536) · [mpdecimal.h.in:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-425) · [Адаптер LMX: number.lm2:7365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_dc79ed094fd93a9a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7389)

  спокойно получить uint64_t из десятичной дроби

  **Форма вызова [`mpd_qget_u64`](../../docs/core_catalog/bindings/number.lm2#L7389):**

  ```lm2
  number\decimal\mpdecimal\qget_u64(input_dec input_status)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1524) · [mpdecimal.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1577)

  Источник: [mpdecimal.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1522) · [mpdecimal.h.in:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-428) · [Адаптер LMX: number.lm2:7379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e1fc065c9085093b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7361)

  Устанавливает Invalid_operation для: - специальных чисел - отрицательных чисел (кроме отрицательного нуля) - нецелых чисел - переполнения

  **Форма вызова [`mpd_qget_uint`](../../docs/core_catalog/bindings/number.lm2#L7361):**

  ```lm2
  number\decimal\mpdecimal\qget_uint(input_dec input_status)
  ```

  **Реализация C:** [mpdecimal.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1398)

  Источник: [mpdecimal.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1390) · [mpdecimal.h.in:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-421) · [Адаптер LMX: number.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d90f35955c7ddbdf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7621)

  Преобразует integer множественной точности с основанием <= UINT16_MAX+1  в mpd_t. Наименее значимое слово источника — srcdata[0].

  **Форма вызова [`mpd_qimport_u16`](../../docs/core_catalog/bindings/number.lm2#L7621):**

  ```lm2
  number\decimal\mpdecimal\qimport_u16(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:8684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8684)

  Источник: [mpdecimal.c:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8679) · [mpdecimal.h.in:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-534) · [Адаптер LMX: number.lm2:7600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_28e1cc46235459ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7668)

  Преобразует integer множественной точности с основанием <= UINT32_MAX в mpd_t. Наименее значимое слово источника — srcdata[0].

  **Форма вызова [`mpd_qimport_u32`](../../docs/core_catalog/bindings/number.lm2#L7668):**

  ```lm2
  number\decimal\mpdecimal\qimport_u32(input_result input_srcdata input_srclen input_srcsign input_srcbase input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:8738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8738)

  Источник: [mpdecimal.c:8733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8733) · [mpdecimal.h.in:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-537) · [Адаптер LMX: number.lm2:7647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7647)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2d674b5c4eb091cc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8912)

  **Форма вызова [`mpd_qround_to_int`](../../docs/core_catalog/bindings/number.lm2#L8912):**

  ```lm2
  number\decimal\mpdecimal\qround_to_int(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483)

  Источник: [mpdecimal.h.in:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-469) · [Адаптер LMX: number.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8732) · [mpdecimal.c:7483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6ac06cb7ec3cc9c9).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8924)

  **Форма вызова [`mpd_qround_to_intx`](../../docs/core_catalog/bindings/number.lm2#L8924):**

  ```lm2
  number\decimal\mpdecimal\qround_to_intx(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476)

  Источник: [mpdecimal.h.in:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-468) · [Адаптер LMX: number.lm2:8732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8732) · [mpdecimal.c:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-7476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8956a9c8b7048a50).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7708)

  спокойно установите десятичную дробь из int32_t

  **Форма вызова [`mpd_qset_i32`](../../docs/core_catalog/bindings/number.lm2#L7708):**

  ```lm2
  number\decimal\mpdecimal\qset_i32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1183)

  Источник: [mpdecimal.c:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1181) · [mpdecimal.h.in:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-403) · [Адаптер LMX: number.lm2:7694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7694)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_30a11435d6e09686).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7765)

  спокойно установите десятичную дробь из int64_t

  **Форма вызова [`mpd_qset_i64`](../../docs/core_catalog/bindings/number.lm2#L7765):**

  ```lm2
  number\decimal\mpdecimal\qset_i64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1262)

  Источник: [mpdecimal.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1260) · [mpdecimal.h.in:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-407) · [Адаптер LMX: number.lm2:7751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e90730f1fcd7cc7e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7819)

  спокойно установите десятичную дробь из int64_t, используйте maxcontext для преобразования

  **Форма вызова [`mpd_qset_i64_exact`](../../docs/core_catalog/bindings/number.lm2#L7819):**

  ```lm2
  number\decimal\mpdecimal\qset_i64_exact(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1274)

  Источник: [mpdecimal.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1272) · [mpdecimal.h.in:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-409) · [Адаптер LMX: number.lm2:7808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7808)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c79286b082b0cf21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7853)

  спокойно присвойте integer type C mpd_t

  **Форма вызова [`mpd_qset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7853):**

  ```lm2
  number\decimal\mpdecimal\qset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  спокойно установите десятичную дробь из mpd_ssize_t

  </details>

  **Реализация C:** [mpdecimal.c:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1165)

  Источник: [mpdecimal.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1163) · [mpdecimal.h.in:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-401) · [Адаптер LMX: number.lm2:7839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a477bc711ace37b5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_string`](../../docs/core_catalog/bindings/number.lm2#L7562)

  присвоение из string

  **Форма вызова [`mpd_qset_string`](../../docs/core_catalog/bindings/number.lm2#L7562):**

  ```lm2
  number\decimal\mpdecimal\qset_string(input_dec input_s input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать string символов в десятичную дробь

  </details>

  **Реализация C:** [io.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-198)

  Источник: [io.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-196) · [mpdecimal.h.in:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-389) · [Адаптер LMX: number.lm2:7547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b790c46b3c00b5e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7595)

  преобразовать string символов в десятичную дробь, использовать maxcontext для преобразования

  **Форма вызова [`mpd_qset_string_exact`](../../docs/core_catalog/bindings/number.lm2#L7595):**

  ```lm2
  number\decimal\mpdecimal\qset_string_exact(input_dec input_s input_status)
  ```

  **Реализация C:** [io.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-330)

  Источник: [io.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-328) · [mpdecimal.h.in:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-391) · [Адаптер LMX: number.lm2:7583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c6a984297435eba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10312)

  спокойно установите десятичную дробь из uint32_t

  **Форма вызова [`mpd_qset_u32`](../../docs/core_catalog/bindings/number.lm2#L10312):**

  ```lm2
  number\decimal\mpdecimal\qset_u32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1191)

  Источник: [mpdecimal.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1189) · [mpdecimal.h.in:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-405) · [Адаптер LMX: number.lm2:10298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ac12e26543937568).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10386)

  спокойно установите десятичную дробь из uint64_t

  **Форма вызова [`mpd_qset_u64`](../../docs/core_catalog/bindings/number.lm2#L10386):**

  ```lm2
  number\decimal\mpdecimal\qset_u64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1295)

  Источник: [mpdecimal.c:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1293) · [mpdecimal.h.in:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-408) · [Адаптер LMX: number.lm2:10372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_beabe232dc00a5ce).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10440)

  спокойно установите десятичную дробь из uint64_t, используйте maxcontext для преобразования

  **Форма вызова [`mpd_qset_u64_exact`](../../docs/core_catalog/bindings/number.lm2#L10440):**

  ```lm2
  number\decimal\mpdecimal\qset_u64_exact(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1307)

  Источник: [mpdecimal.c:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1305) · [mpdecimal.h.in:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-410) · [Адаптер LMX: number.lm2:10429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b38e775e5300a3e0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7979)

  спокойно установите десятичную дробь из mpd_uint_t

  **Форма вызова [`mpd_qset_uint`](../../docs/core_catalog/bindings/number.lm2#L7979):**

  ```lm2
  number\decimal\mpdecimal\qset_uint(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1174)

  Источник: [mpdecimal.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1172) · [mpdecimal.h.in:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-404) · [Адаптер LMX: number.lm2:7965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9e47ba39072b00e2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7428)

  **Форма вызова [`mpd_qsetclamp`](../../docs/core_catalog/bindings/number.lm2#L7428):**

  ```lm2
  number\decimal\mpdecimal\qsetclamp(input_ctx input_c)
  ```

  **Реализация C:** [context.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-257)

  Источник: [mpdecimal.h.in:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-291) · [Адаптер LMX: number.lm2:7420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7420) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7bc1d0ca456c40b5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7435)

  **Форма вызова [`mpd_qsetcr`](../../docs/core_catalog/bindings/number.lm2#L7435):**

  ```lm2
  number\decimal\mpdecimal\qsetcr(input_ctx input_c)
  ```

  **Реализация C:** [context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-267)

  Источник: [mpdecimal.h.in:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-292) · [Адаптер LMX: number.lm2:7420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7420) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b3defecdc90d59ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7460)

  **Форма вызова [`mpd_qsetemax`](../../docs/core_catalog/bindings/number.lm2#L7460):**

  ```lm2
  number\decimal\mpdecimal\qsetemax(input_ctx input_emax)
  ```

  **Реализация C:** [context.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-207)

  Источник: [mpdecimal.h.in:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-286) · [Адаптер LMX: number.lm2:7452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7452) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_badf01ca7f5be8f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7472)

  **Форма вызова [`mpd_qsetemin`](../../docs/core_catalog/bindings/number.lm2#L7472):**

  ```lm2
  number\decimal\mpdecimal\qsetemin(input_ctx input_emin)
  ```

  **Реализация C:** [context.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-217)

  Источник: [mpdecimal.h.in:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-287) · [Адаптер LMX: number.lm2:7464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7464) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7464)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0dfc82c6c596b814).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7484)

  **Форма вызова [`mpd_qsetprec`](../../docs/core_catalog/bindings/number.lm2#L7484):**

  ```lm2
  number\decimal\mpdecimal\qsetprec(input_ctx input_prec)
  ```

  **Реализация C:** [context.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-197)

  Источник: [mpdecimal.h.in:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-285) · [Адаптер LMX: number.lm2:7476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7476) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5629f1f936262237).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetround`](../../docs/core_catalog/bindings/number.lm2#L7447)

  **Форма вызова [`mpd_qsetround`](../../docs/core_catalog/bindings/number.lm2#L7447):**

  ```lm2
  number\decimal\mpdecimal\qsetround(input_ctx input_newround)
  ```

  **Реализация C:** [context.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-227)

  Источник: [mpdecimal.h.in:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-288) · [Адаптер LMX: number.lm2:7439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7439) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7439)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_efb307872f0d6af7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7508)

  **Форма вызова [`mpd_qsetstatus`](../../docs/core_catalog/bindings/number.lm2#L7508):**

  ```lm2
  number\decimal\mpdecimal\qsetstatus(input_ctx input_flags)
  ```

  **Реализация C:** [context.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-247)

  Источник: [mpdecimal.h.in:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-290) · [Адаптер LMX: number.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7500) · [context.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_00050a387be62d53).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7515)

  **Форма вызова [`mpd_qsettraps`](../../docs/core_catalog/bindings/number.lm2#L7515):**

  ```lm2
  number\decimal\mpdecimal\qsettraps(input_ctx input_flags)
  ```

  **Реализация C:** [context.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-237)

  Источник: [mpdecimal.h.in:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-289) · [Адаптер LMX: number.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7500) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7500)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_33ac85a9f1945ec6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7721)

  спокойно установите статическую десятичную дробь из int32_t

  **Форма вызова [`mpd_qsset_i32`](../../docs/core_catalog/bindings/number.lm2#L7721):**

  ```lm2
  number\decimal\mpdecimal\qsset_i32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1131)

  Источник: [mpdecimal.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1129) · [mpdecimal.h.in:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-415) · [Адаптер LMX: number.lm2:7694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7694)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e163903178c6d215).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7778)

  спокойно установите статическую десятичную дробь из int64_t

  **Форма вызова [`mpd_qsset_i64`](../../docs/core_catalog/bindings/number.lm2#L7778):**

  ```lm2
  number\decimal\mpdecimal\qsset_i64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1148)

  Источник: [mpdecimal.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1146) · [mpdecimal.h.in:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-667) · [Адаптер LMX: number.lm2:7751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_13254895d9bdcdab).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7866)

  спокойно присвойте integer type C mpd_t со статическим коэффициентом

  **Форма вызова [`mpd_qsset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7866):**

  ```lm2
  number\decimal\mpdecimal\qsset_ssize(input_result input_a input_ctx input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  спокойно установите статическую десятичную дробь из mpd_ssize_t

  </details>

  **Реализация C:** [mpdecimal.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1097)

  Источник: [mpdecimal.c:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1095) · [mpdecimal.h.in:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-413) · [Адаптер LMX: number.lm2:7839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_0cebec6b55f2d282).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10325)

  спокойно установите статическую десятичную дробь из uint32_t

  **Форма вызова [`mpd_qsset_u32`](../../docs/core_catalog/bindings/number.lm2#L10325):**

  ```lm2
  number\decimal\mpdecimal\qsset_u32(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1139)

  Источник: [mpdecimal.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1137) · [mpdecimal.h.in:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-417) · [Адаптер LMX: number.lm2:10298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_811b08b4f675a6e2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10399)

  спокойно установите статическую десятичную дробь из uint64_t

  **Форма вызова [`mpd_qsset_u64`](../../docs/core_catalog/bindings/number.lm2#L10399):**

  ```lm2
  number\decimal\mpdecimal\qsset_u64(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1156)

  Источник: [mpdecimal.c:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1154) · [mpdecimal.h.in:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-668) · [Адаптер LMX: number.lm2:10372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10372)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e942bb9198ed978d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7992)

  спокойно установите статическую десятичную дробь из mpd_uint_t

  **Форма вызова [`mpd_qsset_uint`](../../docs/core_catalog/bindings/number.lm2#L7992):**

  ```lm2
  number\decimal\mpdecimal\qsset_uint(input_result input_a input_ctx input_status)
  ```

  **Реализация C:** [mpdecimal.c:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1122)

  Источник: [mpdecimal.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1120) · [mpdecimal.h.in:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-416) · [Адаптер LMX: number.lm2:7965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f37720e9e6a0f6bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9925)

  **Форма вызова [`mpd_round_to_int`](../../docs/core_catalog/bindings/number.lm2#L9925):**

  ```lm2
  number\decimal\mpdecimal\round_to_int(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921)

  Источник: [mpdecimal.h.in:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-644) · [Адаптер LMX: number.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9750) · [mpsignal.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-921)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_86352a1681e974ab).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9935)

  **Форма вызова [`mpd_round_to_intx`](../../docs/core_catalog/bindings/number.lm2#L9935):**

  ```lm2
  number\decimal\mpdecimal\round_to_intx(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913)

  Источник: [mpdecimal.h.in:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-643) · [Адаптер LMX: number.lm2:9750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9750) · [mpsignal.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b9c598e307f2610e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11257)

  Установить данные в константу

  **Форма вызова [`mpd_set_const_data`](../../docs/core_catalog/bindings/number.lm2#L11257):**

  ```lm2
  number\decimal\mpdecimal\set_const_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-717)

  Источник: [mpdecimal.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-715) · [mpdecimal.h.in:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-748) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7cdd6d59b4a78de9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11264)

  Установить динамический

  **Форма вызова [`mpd_set_dynamic`](../../docs/core_catalog/bindings/number.lm2#L11264):**

  ```lm2
  number\decimal\mpdecimal\set_dynamic(input_result)
  ```

  **Реализация C:** [mpdecimal.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-680)

  Источник: [mpdecimal.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-678) · [mpdecimal.h.in:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-743) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_696c1de3b48d09ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11271)

  Установите динамические данные

  **Форма вызова [`mpd_set_dynamic_data`](../../docs/core_catalog/bindings/number.lm2#L11271):**

  ```lm2
  number\decimal\mpdecimal\set_dynamic_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-694)

  Источник: [mpdecimal.c:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-692) · [mpdecimal.h.in:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-745) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7fa2e124afca33ec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_flags`](../../docs/core_catalog/bindings/number.lm2#L10453)

  Установите flag, сохраняющие атрибуты memory.

  **Форма вызова [`mpd_set_flags`](../../docs/core_catalog/bindings/number.lm2#L10453):**

  ```lm2
  number\decimal\mpdecimal\set_flags(input_result input_flags)
  ```

  **Реализация C:** [mpdecimal.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-732)

  Источник: [mpdecimal.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-730) · [mpdecimal.h.in:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-750) · [Адаптер LMX: number.lm2:10445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10445)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4a879a9d551a11b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_i32`](../../docs/core_catalog/bindings/number.lm2#L7736)

  **Форма вызова [`mpd_set_i32`](../../docs/core_catalog/bindings/number.lm2#L7736):**

  ```lm2
  number\decimal\mpdecimal\set_i32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197)

  Источник: [mpdecimal.h.in:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-565) · [Адаптер LMX: number.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7726) · [mpsignal.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_06e17d7748be1163).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_i64`](../../docs/core_catalog/bindings/number.lm2#L7793)

  **Форма вызова [`mpd_set_i64`](../../docs/core_catalog/bindings/number.lm2#L7793):**

  ```lm2
  number\decimal\mpdecimal\set_i64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206)

  Источник: [mpdecimal.h.in:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-569) · [Адаптер LMX: number.lm2:7783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7783) · [mpsignal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eb87744862b1323b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11278)

  Установить бесконечность

  **Форма вызова [`mpd_set_infinity`](../../docs/core_catalog/bindings/number.lm2#L11278):**

  ```lm2
  number\decimal\mpdecimal\set_infinity(input_result)
  ```

  **Реализация C:** [mpdecimal.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-642)

  Источник: [mpdecimal.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-640) · [mpdecimal.h.in:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-738) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9c9572159f27bf97).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_negative`](../../docs/core_catalog/bindings/number.lm2#L11285)

  Установить на отрицательный

  **Форма вызова [`mpd_set_negative`](../../docs/core_catalog/bindings/number.lm2#L11285):**

  ```lm2
  number\decimal\mpdecimal\set_negative(input_result)
  ```

  **Реализация C:** [mpdecimal.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-666)

  Источник: [mpdecimal.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-664) · [mpdecimal.h.in:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-741) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fb680819e2214c44).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_positive`](../../docs/core_catalog/bindings/number.lm2#L11292)

  Настройтесь на позитив

  **Форма вызова [`mpd_set_positive`](../../docs/core_catalog/bindings/number.lm2#L11292):**

  ```lm2
  number\decimal\mpdecimal\set_positive(input_result)
  ```

  **Реализация C:** [mpdecimal.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-673)

  Источник: [mpdecimal.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-671) · [mpdecimal.h.in:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-742) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_62db07bba1f38cc0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11299)

  Установить qNaN

  **Форма вызова [`mpd_set_qnan`](../../docs/core_catalog/bindings/number.lm2#L11299):**

  ```lm2
  number\decimal\mpdecimal\set_qnan(input_result)
  ```

  **Реализация C:** [mpdecimal.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-650)

  Источник: [mpdecimal.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-648) · [mpdecimal.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-739) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c2f97f04a02f75a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11306)

  Сделать данные общими

  **Форма вызова [`mpd_set_shared_data`](../../docs/core_catalog/bindings/number.lm2#L11306):**

  ```lm2
  number\decimal\mpdecimal\set_shared_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-709)

  Источник: [mpdecimal.c:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-707) · [mpdecimal.h.in:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-747) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_845fb43957813535).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_sign`](../../docs/core_catalog/bindings/number.lm2#L10465)

  Установить знак

  **Форма вызова [`mpd_set_sign`](../../docs/core_catalog/bindings/number.lm2#L10465):**

  ```lm2
  number\decimal\mpdecimal\set_sign(input_result input_sign)
  ```

  **Реализация C:** [mpdecimal.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-624)

  Источник: [mpdecimal.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-622) · [mpdecimal.h.in:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-735) · [Адаптер LMX: number.lm2:10457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bcabcce5036cb73e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_snan`](../../docs/core_catalog/bindings/number.lm2#L11313)

  Установить sNaN

  **Форма вызова [`mpd_set_snan`](../../docs/core_catalog/bindings/number.lm2#L11313):**

  ```lm2
  number\decimal\mpdecimal\set_snan(input_result)
  ```

  **Реализация C:** [mpdecimal.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-658)

  Источник: [mpdecimal.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-656) · [mpdecimal.h.in:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-740) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_6f0371a9040fc06d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7882)

  установить mpd из integer со знаком

  **Форма вызова [`mpd_set_ssize`](../../docs/core_catalog/bindings/number.lm2#L7882):**

  ```lm2
  number\decimal\mpdecimal\set_ssize(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-189)

  Источник: [mpsignal.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-187) · [mpdecimal.h.in:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-564) · [Адаптер LMX: number.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7871)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a209d3fa84fe84a6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_static`](../../docs/core_catalog/bindings/number.lm2#L11320)

  Статический

  **Форма вызова [`mpd_set_static`](../../docs/core_catalog/bindings/number.lm2#L11320):**

  ```lm2
  number\decimal\mpdecimal\set_static(input_result)
  ```

  **Реализация C:** [mpdecimal.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-687)

  Источник: [mpdecimal.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-685) · [mpdecimal.h.in:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-744) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fe43a77da9c31e6d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11327)

  Установить статические данные

  **Форма вызова [`mpd_set_static_data`](../../docs/core_catalog/bindings/number.lm2#L11327):**

  ```lm2
  number\decimal\mpdecimal\set_static_data(input_result)
  ```

  **Реализация C:** [mpdecimal.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-701)

  Источник: [mpdecimal.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-699) · [mpdecimal.h.in:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-746) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_99cd67865d0c4ad2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_string`](../../docs/core_catalog/bindings/number.lm2#L7578)

  **Форма вызова [`mpd_set_string`](../../docs/core_catalog/bindings/number.lm2#L7578):**

  ```lm2
  number\decimal\mpdecimal\set_string(input_result input_s input_ctx)
  ```

  **Реализация C:** [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118)

  Источник: [mpdecimal.h.in:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-558) · [Адаптер LMX: number.lm2:7567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7567) · [mpsignal.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_eb39b3f1d3245c8c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_u32`](../../docs/core_catalog/bindings/number.lm2#L10340)

  **Форма вызова [`mpd_set_u32`](../../docs/core_catalog/bindings/number.lm2#L10340):**

  ```lm2
  number\decimal\mpdecimal\set_u32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224)

  Источник: [mpdecimal.h.in:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-567) · [Адаптер LMX: number.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10330) · [mpsignal.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_fa9d843549a2d233).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_u64`](../../docs/core_catalog/bindings/number.lm2#L10414)

  **Форма вызова [`mpd_set_u64`](../../docs/core_catalog/bindings/number.lm2#L10414):**

  ```lm2
  number\decimal\mpdecimal\set_u64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233)

  Источник: [mpdecimal.h.in:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-570) · [Адаптер LMX: number.lm2:10404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10404) · [mpsignal.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ed1508852758315e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\set_uint`](../../docs/core_catalog/bindings/number.lm2#L8008)

  установить mpd из unsigned integer

  **Форма вызова [`mpd_set_uint`](../../docs/core_catalog/bindings/number.lm2#L8008):**

  ```lm2
  number\decimal\mpdecimal\set_uint(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-216)

  Источник: [mpsignal.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-214) · [mpdecimal.h.in:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-566) · [Адаптер LMX: number.lm2:7997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7997)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c061783771108727).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\setdigits`](../../docs/core_catalog/bindings/number.lm2#L11334)

  установить количество десятичных цифр в коэффициенте

  **Форма вызова [`mpd_setdigits`](../../docs/core_catalog/bindings/number.lm2#L11334):**

  ```lm2
  number\decimal\mpdecimal\setdigits(input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите цифры. Предположение: result->len инициализирован и > 0.

  </details>

  **Реализация C:** [mpdecimal.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-616)

  Источник: [mpdecimal.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-614) · [mpdecimal.h.in:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-733) · [Адаптер LMX: number.lm2:11235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11235)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_20c51e6173227caf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\seterror`](../../docs/core_catalog/bindings/number.lm2#L10367)

  установлен в NaN с flag ошибок

  **Форма вызова [`mpd_seterror`](../../docs/core_catalog/bindings/number.lm2#L10367):**

  ```lm2
  number\decimal\mpdecimal\seterror(input_result input_flags input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить результат NaN со статусом ошибки

  </details>

  **Реализация C:** [mpdecimal.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1086)

  Источник: [mpdecimal.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1084) · [mpdecimal.h.in:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-393) · [Адаптер LMX: number.lm2:10355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10355)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d984798d3580c9d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10715)

  Установите гарантированное минимальное количество слов-коэффициентов. function можно использовать один раз при запуске программы. Установка MPD_MINALLOC значений, выходящих за пределы допустимого диапазона, является катастрофической ошибкой, поэтому в этом случае function завершается, а не полагается на то, что пользователь проверит return value.

  **Форма вызова [`mpd_setminalloc`](../../docs/core_catalog/bindings/number.lm2#L10715):**

  ```lm2
  number\decimal\mpdecimal\setminalloc(input_n)
  ```

  **Реализация C:** [context.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-50)

  Источник: [context.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-45) · [mpdecimal.h.in:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-268) · [Адаптер LMX: number.lm2:10708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_449b5b3db138e472).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\setspecial`](../../docs/core_catalog/bindings/number.lm2#L10479)

  установить специальное значение со знаком и type

  **Форма вызова [`mpd_setspecial`](../../docs/core_catalog/bindings/number.lm2#L10479):**

  ```lm2
  number\decimal\mpdecimal\setspecial(input_result input_sign input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить специальный номер из тройки

  </details>

  **Реализация C:** [mpdecimal.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1076)

  Источник: [mpdecimal.c:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1074) · [mpdecimal.h.in:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-395) · [Адаптер LMX: number.lm2:10470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_73e9658e26b13252).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L7023)

  условия печати в buffer, разделенные пробелами

  **Форма вызова [`mpd_snprint_flags`](../../docs/core_catalog/bindings/number.lm2#L7023):**

  ```lm2
  number\decimal\mpdecimal\snprint_flags(input_dest input_nmemb input_flags)
  ```

  **Реализация C:** [io.c:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1478)

  Источник: [io.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-1476) · [mpdecimal.h.in:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-381) · [Адаптер LMX: number.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_2f8fb6fa09f49f91).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7746)

  **Форма вызова [`mpd_sset_i32`](../../docs/core_catalog/bindings/number.lm2#L7746):**

  ```lm2
  number\decimal\mpdecimal\sset_i32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143)

  Источник: [mpdecimal.h.in:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-561) · [Адаптер LMX: number.lm2:7726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7726) · [mpsignal.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_99e68c4ab8f4d054).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7803)

  **Форма вызова [`mpd_sset_i64`](../../docs/core_catalog/bindings/number.lm2#L7803):**

  ```lm2
  number\decimal\mpdecimal\sset_i64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152)

  Источник: [mpdecimal.h.in:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-669) · [Адаптер LMX: number.lm2:7783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7783) · [mpsignal.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-152)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_43d6f20a463f848f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7893)

  установить статический mpd из integer со знаком

  **Форма вызова [`mpd_sset_ssize`](../../docs/core_catalog/bindings/number.lm2#L7893):**

  ```lm2
  number\decimal\mpdecimal\sset_ssize(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-135)

  Источник: [mpsignal.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-133) · [mpdecimal.h.in:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-560) · [Адаптер LMX: number.lm2:7871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7871)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3d124cfe6ed39ab2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10350)

  **Форма вызова [`mpd_sset_u32`](../../docs/core_catalog/bindings/number.lm2#L10350):**

  ```lm2
  number\decimal\mpdecimal\sset_u32(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170)

  Источник: [mpdecimal.h.in:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-563) · [Адаптер LMX: number.lm2:10330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10330) · [mpsignal.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_db361987e08c9cc8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10424)

  **Форма вызова [`mpd_sset_u64`](../../docs/core_catalog/bindings/number.lm2#L10424):**

  ```lm2
  number\decimal\mpdecimal\sset_u64(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179)

  Источник: [mpdecimal.h.in:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-670) · [Адаптер LMX: number.lm2:10404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10404) · [mpsignal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_03cd21ef3f5b8a7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sset_uint`](../../docs/core_catalog/bindings/number.lm2#L8019)

  установить статический mpd из unsigned integer

  **Форма вызова [`mpd_sset_uint`](../../docs/core_catalog/bindings/number.lm2#L8019):**

  ```lm2
  number\decimal\mpdecimal\sset_uint(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-162)

  Источник: [mpsignal.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-160) · [mpdecimal.h.in:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-562) · [Адаптер LMX: number.lm2:7997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7997)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c380eb506f2570ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_eng`](../../docs/core_catalog/bindings/number.lm2#L7105)

  **Форма вызова [`mpd_to_eng`](../../docs/core_catalog/bindings/number.lm2#L7105):**

  ```lm2
  number\decimal\mpdecimal\to_eng(input_dec input_fmt)
  ```

  **Реализация C:** [io.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-660)

  Источник: [mpdecimal.h.in:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-369) · [Адаптер LMX: number.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7097) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_be3b64fd80f351ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10506)

  **Форма вызова [`mpd_to_eng_size`](../../docs/core_catalog/bindings/number.lm2#L10506):**

  ```lm2
  number\decimal\mpdecimal\to_eng_size(input_res input_dec input_fmt)
  ```

  **Реализация C:** [io.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-680)

  Источник: [mpdecimal.h.in:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-371) · [Адаптер LMX: number.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10496) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_27bc65fbb08e2ac4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_sci`](../../docs/core_catalog/bindings/number.lm2#L7113)

  вывод в string

  **Форма вызова [`mpd_to_sci`](../../docs/core_catalog/bindings/number.lm2#L7113):**

  ```lm2
  number\decimal\mpdecimal\to_sci(input_dec input_fmt)
  ```

  **Реализация C:** [io.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-649)

  Источник: [mpdecimal.h.in:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-367) · [Адаптер LMX: number.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7097) · [mpdecimal.h.in:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-368) · [Адаптер LMX: number.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c66a0b2cee26d33b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10514)

  **Форма вызова [`mpd_to_sci_size`](../../docs/core_catalog/bindings/number.lm2#L10514):**

  ```lm2
  number\decimal\mpdecimal\to_sci_size(input_res input_dec input_fmt)
  ```

  **Реализация C:** [io.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-671)

  Источник: [mpdecimal.h.in:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-370) · [Адаптер LMX: number.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10496) · [mpdecimal.h.in:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-300) · [Адаптер LMX: number.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bb338f5ca9b58195).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="family-decimal128"></a>
### Формат decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6291)

  **Форма вызова [`decQuadClassString`](../../docs/core_catalog/bindings/number.lm2#L6291):**

  ```lm2
  number\decimal\decnumber\decQuadClassString(input_arg1)
  ```

  **Реализация C:** [decBasic.c:1653 (decFloatClassString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1653)

  Источник: [decQuad.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:6286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6286) · [decBasic.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1650)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_922396eebd770d02).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5485)

  Утилиты и конвертации, экстракторы и т.д.)

  **Форма вызова [`decQuadFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5485):**

  ```lm2
  number\decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

  Источник: [decQuad.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-82) · [Адаптер LMX: number.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5470) · [decQuad.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-83) · [Адаптер LMX: number.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_72816b36f55f256d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5437)

  **Форма вызова [`decQuadFromInt32`](../../docs/core_catalog/bindings/number.lm2#L5437):**

  ```lm2
  number\decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2274 (decFloatFromInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  Источник: [decQuad.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-84) · [Адаптер LMX: number.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5430) · [decBasic.c:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d384c570acc8ebe3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5455)

  **Форма вызова [`decQuadFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5455):**

  ```lm2
  number\decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

  Источник: [decQuad.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:5442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5442) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_dc732c1322a4da4c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5465)

  **Форма вызова [`decQuadFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5465):**

  ```lm2
  number\decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

  Источник: [decQuad.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-86) · [Адаптер LMX: number.lm2:5442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5442) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_49daef7eacc123c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5410)

  **Форма вызова [`decQuadFromString`](../../docs/core_catalog/bindings/number.lm2#L5410):**

  ```lm2
  number\decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

  Источник: [decQuad.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-87) · [Адаптер LMX: number.lm2:5400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5400) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_05207857cfaa479e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5855)

  **Форма вызова [`decQuadFromUInt32`](../../docs/core_catalog/bindings/number.lm2#L5855):**

  ```lm2
  number\decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:2309 (decFloatFromUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  Источник: [decQuad.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:5848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5848) · [decBasic.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a1c7d2bb66cd75c5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4168)

  **Форма вызова [`decQuadGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4168):**

  ```lm2
  number\decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

  Источник: [decQuad.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-89) · [Адаптер LMX: number.lm2:4160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4160) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_6832a3cedc6ae7c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6310)

  **Форма вызова [`decQuadGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6310):**

  ```lm2
  number\decimal\decnumber\decQuadGetExponent(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

  Источник: [decQuad.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6305) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3d485108e85aacfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5425)

  **Форма вызова [`decQuadSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5425):**

  ```lm2
  number\decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

  Источник: [decQuad.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-91) · [Адаптер LMX: number.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5415) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e873aac6e620efdd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5843)

  **Форма вызова [`decQuadSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5843):**

  ```lm2
  number\decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

  Источник: [decQuad.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:5834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5834) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4d4ee9961f2b3304).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L4062)

  **Форма вызова [`decQuadShow`](../../docs/core_catalog/bindings/number.lm2#L4062):**

  ```lm2
  number\decimal\decnumber\decQuadShow(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

  Источник: [decQuad.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-93) · [Адаптер LMX: number.lm2:4056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4056) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_33473a4a5ecaf158).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L4145)

  **Форма вызова [`decQuadToBCD`](../../docs/core_catalog/bindings/number.lm2#L4145):**

  ```lm2
  number\decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

  Источник: [decQuad.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4134) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d4aabec026564d22).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L4074)

  **Форма вызова [`decQuadToEngString`](../../docs/core_catalog/bindings/number.lm2#L4074):**

  ```lm2
  number\decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

  Источник: [decQuad.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-95) · [Адаптер LMX: number.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4067) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_37dde2db560afc79).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L4096)

  **Форма вызова [`decQuadToInt32`](../../docs/core_catalog/bindings/number.lm2#L4096):**

  ```lm2
  number\decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3488 (decFloatToInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  Источник: [decQuad.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:4085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4085) · [decBasic.c:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7b5dc7f8c8dc8a87).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L4105)

  **Форма вызова [`decQuadToInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L4105):**

  ```lm2
  number\decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3492 (decFloatToInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  Источник: [decQuad.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-97) · [Адаптер LMX: number.lm2:4085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4085) · [decBasic.c:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ac8274b712698ae7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5811)

  **Форма вызова [`decQuadToIntegralExact`](../../docs/core_catalog/bindings/number.lm2#L5811):**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3512 (decFloatToIntegralExact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  Источник: [decQuad.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5744) · [decBasic.c:3512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bba5e66210bf5b1c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5829)

  **Форма вызова [`decQuadToIntegralValue`](../../docs/core_catalog/bindings/number.lm2#L5829):**

  ```lm2
  number\decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decBasic.c:3508 (decFloatToIntegralValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  Источник: [decQuad.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:5816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5816) · [decBasic.c:3508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7a3af058ae375a9d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L4155)

  **Форма вызова [`decQuadToPacked`](../../docs/core_catalog/bindings/number.lm2#L4155):**

  ```lm2
  number\decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

  Источник: [decQuad.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4134) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_575d78feb4daf59f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L4080)

  **Форма вызова [`decQuadToString`](../../docs/core_catalog/bindings/number.lm2#L4080):**

  ```lm2
  number\decimal\decnumber\decQuadToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

  Источник: [decQuad.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:4067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4067) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_418ecba25574ac32).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L4120)

  **Форма вызова [`decQuadToUInt32`](../../docs/core_catalog/bindings/number.lm2#L4120):**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3480 (decFloatToUInt32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  Источник: [decQuad.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4109) · [decBasic.c:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_82b8da62336bfa72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L4129)

  **Форма вызова [`decQuadToUInt32Exact`](../../docs/core_catalog/bindings/number.lm2#L4129):**

  ```lm2
  number\decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decBasic.c:3484 (decFloatToUInt32Exact)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  Источник: [decQuad.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:4109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4109) · [decBasic.c:3484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b7a12e2de3a5afd1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5994)

  Преобразования decNumber

  **Форма вызова [`decimal128FromNumber`](../../docs/core_catalog/bindings/number.lm2#L5994):**

  ```lm2
  number\decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal128.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-74)

  Источник: [decimal128.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5983) · [decimal128.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-73) · [Адаптер LMX: number.lm2:5983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5983)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_95431fe9de508da7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5978)

  Преобразования string

  **Форма вызова [`decimal128FromString`](../../docs/core_catalog/bindings/number.lm2#L5978):**

  ```lm2
  number\decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal128.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-451)

  Источник: [decimal128.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5966) · [decimal128.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c38a5d3b10539a7b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4260)

  **Форма вызова [`decimal128ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4260):**

  ```lm2
  number\decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-269)

  Источник: [decimal128.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:4253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4253) · [decimal128.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b9586f949d78839a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4278)

  **Форма вызова [`decimal128ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4278):**

  ```lm2
  number\decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_91a0d1217b142049"></a>
  **Пример на LMX · `decimal128ToNumber`**

  Сохраним адрес, возвращённый `decimal128ToNumber`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal128ToNumber(inputDecimal1281 inputDecNumber2)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal128.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-189)

  Источник: [decimal128.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:4271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4271) · [decimal128.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_91a0d1217b142049).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4266)

  **Форма вызова [`decimal128ToString`](../../docs/core_catalog/bindings/number.lm2#L4266):**

  ```lm2
  number\decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-276)

  Источник: [decimal128.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4253) · [decimal128.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e2f2e264928b8e15).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### Формат decimal32

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `From*` `arg1` — число назначения, `arg2` — исходная строка/число. В `ToString`/`ToEngString` `arg1` — исходное число, `arg2` — выходной текстовый буфер. |
| `arg3`, `arg4` | Дополнительные параметры представления: контекст/округление либо массив цифр для BCD/packed-форм согласно точной сигнатуре адаптера. |

- [`number\decimal\decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5933)

  Утилиты (двоичные argument или результат, экстракторы и т. д.)

  **Форма вызова [`decSingleFromBCD`](../../docs/core_catalog/bindings/number.lm2#L5933):**

  ```lm2
  number\decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

  Источник: [decSingle.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-56) · [Адаптер LMX: number.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5918) · [decSingle.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5918)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_cf976dca26a472ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5903)

  **Форма вызова [`decSingleFromPacked`](../../docs/core_catalog/bindings/number.lm2#L5903):**

  ```lm2
  number\decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

  Источник: [decSingle.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:5890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5890) · [decCommon.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2bcdf1cfccd7c656).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5913)

  **Форма вызова [`decSingleFromPackedChecked`](../../docs/core_catalog/bindings/number.lm2#L5913):**

  ```lm2
  number\decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

  Источник: [decSingle.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:5890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5890) · [decCommon.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_602b65b8b50cf3a9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5870)

  **Форма вызова [`decSingleFromString`](../../docs/core_catalog/bindings/number.lm2#L5870):**

  ```lm2
  number\decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:776 (decFloatFromString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

  Источник: [decSingle.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-60) · [Адаптер LMX: number.lm2:5860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5860) · [decCommon.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_ad0fd95341f5dd91).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5947)

  **Форма вызова [`decSingleFromWider`](../../docs/core_catalog/bindings/number.lm2#L5947):**

  ```lm2
  number\decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1018 (decFloatFromWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1018)

  Источник: [decSingle.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:5938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5938) · [decCommon.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_03a60060eb3b26b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4248)

  **Форма вызова [`decSingleGetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L4248):**

  ```lm2
  number\decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

  Источник: [decSingle.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-62) · [Адаптер LMX: number.lm2:4240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4240) · [decCommon.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_f93ff981eb41c900).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6405)

  **Форма вызова [`decSingleGetExponent`](../../docs/core_catalog/bindings/number.lm2#L6405):**

  ```lm2
  number\decimal\decnumber\decSingleGetExponent(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

  Источник: [decSingle.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:6400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6400) · [decCommon.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8520f675cf5f8b55).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5885)

  **Форма вызова [`decSingleSetCoefficient`](../../docs/core_catalog/bindings/number.lm2#L5885):**

  ```lm2
  number\decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

  Источник: [decSingle.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-64) · [Адаптер LMX: number.lm2:5875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5875) · [decCommon.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_bc20bf1a11dcc32e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5961)

  **Форма вызова [`decSingleSetExponent`](../../docs/core_catalog/bindings/number.lm2#L5961):**

  ```lm2
  number\decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

  Источник: [decSingle.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-65) · [Адаптер LMX: number.lm2:5952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5952) · [decCommon.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_19b6ab2c1f7a875d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L4179)

  **Форма вызова [`decSingleShow`](../../docs/core_catalog/bindings/number.lm2#L4179):**

  ```lm2
  number\decimal\decnumber\decSingleShow(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1156 (decFloatShow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

  Источник: [decSingle.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4173) · [decCommon.c:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0eb08595f8565dbe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4225)

  **Форма вызова [`decSingleToBCD`](../../docs/core_catalog/bindings/number.lm2#L4225):**

  ```lm2
  number\decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

  Источник: [decSingle.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4214) · [decCommon.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0113dadab6370ce3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4191)

  **Форма вызова [`decSingleToEngString`](../../docs/core_catalog/bindings/number.lm2#L4191):**

  ```lm2
  number\decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

  Источник: [decSingle.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4184) · [decCommon.c:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_9559c02dfa211e84).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4235)

  **Форма вызова [`decSingleToPacked`](../../docs/core_catalog/bindings/number.lm2#L4235):**

  ```lm2
  number\decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

  Источник: [decSingle.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4214) · [decCommon.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_079be26c5df97cb1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4197)

  **Форма вызова [`decSingleToString`](../../docs/core_catalog/bindings/number.lm2#L4197):**

  ```lm2
  number\decimal\decnumber\decSingleToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1500 (decFloatToString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

  Источник: [decSingle.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:4184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4184) · [decCommon.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_2263f3ddd7255a59).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4209)

  **Форма вызова [`decSingleToWider`](../../docs/core_catalog/bindings/number.lm2#L4209):**

  ```lm2
  number\decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
  ```

  **Реализация C:** [decCommon.c:1714 (decFloatToWider)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1714)

  Источник: [decSingle.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:4202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4202) · [decCommon.c:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1703)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_a112334e94791ebc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L6039)

  Преобразования decNumber

  **Форма вызова [`decimal32FromNumber`](../../docs/core_catalog/bindings/number.lm2#L6039):**

  ```lm2
  number\decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal32.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-74)

  Источник: [decimal32.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:6028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6028) · [decimal32.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-73) · [Адаптер LMX: number.lm2:6028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6028)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_0efa4c72367f9cdb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L6023)

  Преобразования string

  **Форма вызова [`decimal32FromString`](../../docs/core_catalog/bindings/number.lm2#L6023):**

  ```lm2
  number\decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decimal32.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-378)

  Источник: [decimal32.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6011) · [decimal32.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:6011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6011)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d5a7e94343a976f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4290)

  **Форма вызова [`decimal32ToEngString`](../../docs/core_catalog/bindings/number.lm2#L4290):**

  ```lm2
  number\decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-240)

  Источник: [decimal32.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4283) · [decimal32.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1a14a53fe85953cb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4308)

  **Форма вызова [`decimal32ToNumber`](../../docs/core_catalog/bindings/number.lm2#L4308):**

  ```lm2
  number\decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
  ```

  <a id="worked-capi_8efa091a8ee2e453"></a>
  **Пример на LMX · `decimal32ToNumber`**

  Сохраним адрес, возвращённый `decimal32ToNumber`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal32ToNumber(inputDecimal321 inputDecNumber2)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decimal32.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-179)

  Источник: [decimal32.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4301) · [decimal32.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8efa091a8ee2e453).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4296)

  **Форма вызова [`decimal32ToString`](../../docs/core_catalog/bindings/number.lm2#L4296):**

  ```lm2
  number\decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
  ```

  **Реализация C:** [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-247)

  Источник: [decimal32.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4283) · [decimal32.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c2831c7d932e9b11).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
