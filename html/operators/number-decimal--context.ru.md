# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Контекст готовят до вычислений: задают точность, границы показателя, округление и обработку ошибок. После операции можно прочитать накопленные флаги состояния, сохранить их или очистить перед следующей серией вычислений.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L3674) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L6937) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-context"></a>
## Контексты, память и диагностика


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В `decContext*` — изменяемый/читаемый контекст. В `TestSavedStatus` — ранее сохранённые флаги. |
| `arg2`, `arg3` | Маска/сохраняемые флаги; `RestoreStatus` получает значение в `arg2` и маску в `arg3`. У `Default` `arg2` выбирает стандартный набор настроек. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6452)

  **Форма вызова [`decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6452):**

  ```lm2
  number\decimal\decnumber\decContextZeroStatus(input_arg1)
  ```

  **Реализация C:** [decContext.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-433)

  Источник: [decContext.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-252) · [Адаптер LMX: number.lm2:6447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6447) · [decContext.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-428)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_8f521121c6d065f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L4374)

  decContext подпрограммы

  **Форма вызова [`decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L4374):**

  ```lm2
  number\decimal\decnumber\decContextClearStatus(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-54)

  Источник: [decContext.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-236) · [Адаптер LMX: number.lm2:4365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365) · [decContext.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:4365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_e168a2c7676bcdcf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L4360)

  **Форма вызова [`decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L4360):**

  ```lm2
  number\decimal\decnumber\decContextDefault(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-72)

  Источник: [decContext.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:4352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4352) · [decContext.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_b25d302a4f4d2d32).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L4424)

  **Форма вызова [`decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L4424):**

  ```lm2
  number\decimal\decnumber\decContextRestoreStatus(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [decContext.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-165)

  Источник: [decContext.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-241) · [Адаптер LMX: number.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4414) · [decContext.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_59fc33ed9502cdf6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L4402)

  **Форма вызова [`decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L4402):**

  ```lm2
  number\decimal\decnumber\decContextSaveStatus(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-182)

  Источник: [decContext.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-242) · [Адаптер LMX: number.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4394) · [decContext.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-182)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_064ff5fc33edb5ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6528)

  **Форма вызова [`decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6528):**

  ```lm2
  number\decimal\decnumber\decContextTestSavedStatus(input_arg1 input_arg2)
  ```

  **Реализация C:** [decContext.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-407)

  Источник: [decContext.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-250) · [Адаптер LMX: number.lm2:6521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6521) · [decContext.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_29b390a260c00729).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L4409)

  **Форма вызова [`decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L4409):**

  ```lm2
  number\decimal\decnumber\decContextTestStatus(input_arg1 input_arg2)
  ```

  <a id="worked-capi_fe75137035c1e9cb"></a>
  **Пример на LMX · `decContextTestStatus`**

  Сверим ответ `decContextTestStatus` с контрольным значением `expected` того же типа.

  ```lm2
  uint32_t: observed := number\decimal\decnumber\decContextTestStatus(inputDecContext1 inputUint32T2)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [decContext.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-421)

  Источник: [decContext.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-251) · [Адаптер LMX: number.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4394) · [decContext.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_fe75137035c1e9cb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="example-capi_29b390a260c00729"></a>
#### Пример на LMX · `decContextTestSavedStatus`

В сохранённом состоянии десятичного вычисления выставлены биты 0 и 2. Их сумма равна 5. Маска 1 оставляет только младший бит.

```lm2
SavedFlag:
    return: uint32_t
    run:
        uint32_t: status := 5
        uint32_t: mask := 1
        return: number\decimal\decnumber\decContextTestSavedStatus(status mask)
```

Результат 1 подтверждает, что этот флаг установлен. Для проверки второго из установленных битов подойдёт маска 4.

[`decContextTestSavedStatus`](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_29b390a260c00729) · [Исходные данные](../../docs/core_catalog/bindings/base_decnumber.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/base_decnumber.help.lm2#L66)

**Практические примеры**

- [Точная сумма десятичных цен](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#scenario-more_science_decimal_invoice)

<a id="family-decimal64"></a>
### Формат decimal64

**Аргументы:** `arg1`, `arg2` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L4533)

  **Форма вызова [`decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L4533):**

  ```lm2
  number\decimal\decnumber\decDoubleCopy(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:1817 (decFloatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1817)

  Источник: [decDouble.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1811)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_62b186fcc3abcae4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4539)

  **Форма вызова [`decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4539):**

  ```lm2
  number\decimal\decnumber\decDoubleCopyAbs(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:1831 (decFloatCopyAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1831)

  Источник: [decDouble.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_29bc7fb87f8142ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4545)

  **Форма вызова [`decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4545):**

  ```lm2
  number\decimal\decnumber\decDoubleCopyNegate(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:1846 (decFloatCopyNegate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1846)

  Источник: [decDouble.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:4519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7bf8ed02a46de527).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6188)

  **Форма вызова [`decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6188):**

  ```lm2
  number\decimal\decnumber\decDoubleDigits(input_arg1)
  ```

  **Реализация C:** [decBasic.c:1891 (decFloatDigits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

  Источник: [decDouble.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_7d69e9d849e87b9c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6264)

  **Форма вызова [`decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6264):**

  ```lm2
  number\decimal\decnumber\decDoubleRadix(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1142)

  Источник: [decDouble.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:6183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decCommon.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_20fbfc867f74baea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L6114)

  **Форма вызова [`decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L6114):**

  ```lm2
  number\decimal\decnumber\decDoubleVersion()
  ```

  <a id="worked-capi_4f60a11ef1901a7d"></a>
  **Пример на LMX · `decDoubleVersion`**

  Сохраним адрес, возвращённый `decDoubleVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := number\decimal\decnumber\decDoubleVersion()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1748)

  Источник: [decDouble.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:6109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_4f60a11ef1901a7d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии. |
| `result`, `a`, `dec` | Число назначения, исходное число или изменяемый объект mpdecimal. |
| `nmemb`, `size`, `nwords`, `ptr` | Число элементов, размер в байтах/машинных словах и существующий блок для управления памятью. |
| `prec`, `ctx` | Точность в десятичных цифрах и контекст с округлением, пределами экспоненты и флагами состояния. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L4957)

  **Форма вызова [`decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L4957):**

  ```lm2
  number\decimal\decnumber\decNumberCopy(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3350)

  Источник: [decNumber.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-153) · [Адаптер LMX: number.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4950) · [decNumber.c:3342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_567ad1de010d57de).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4963)

  **Форма вызова [`decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L4963):**

  ```lm2
  number\decimal\decnumber\decNumberCopyAbs(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3390)

  Источник: [decNumber.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4950) · [decNumber.c:3383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_5a86896751c0e88c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4969)

  **Форма вызова [`decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L4969):**

  ```lm2
  number\decimal\decnumber\decNumberCopyNegate(input_arg1 input_arg2)
  ```

  **Реализация C:** [decNumber.c:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3411)

  Источник: [decNumber.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4950) · [decNumber.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3404)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3b45f7cde7459643).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L6119)

  **Форма вызова [`decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L6119):**

  ```lm2
  number\decimal\decnumber\decNumberVersion()
  ```

  **Реализация C:** [decNumber.c:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3573)

  Источник: [decNumber.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:6109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_3ce24317240c3f25).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\alloc`](../../docs/core_catalog/bindings/number.lm2#L10622)

  malloc с проверкой переполнения

  **Форма вызова [`mpd_alloc`](../../docs/core_catalog/bindings/number.lm2#L10622):**

  ```lm2
  number\decimal\mpdecimal\alloc(input_nmemb input_size)
  ```

  **Реализация C:** [mpalloc.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-81)

  Источник: [mpalloc.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-79) · [mpdecimal.h.in:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-780) · [Адаптер LMX: number.lm2:10614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_5b44749eaae8e04f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\basiccontext`](../../docs/core_catalog/bindings/number.lm2#L11172)

  **Форма вызова [`mpd_basiccontext`](../../docs/core_catalog/bindings/number.lm2#L11172):**

  ```lm2
  number\decimal\mpdecimal\basiccontext(input_ctx)
  ```

  **Реализация C:** [context.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-114)

  Источник: [mpdecimal.h.in:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-273) · [Адаптер LMX: number.lm2:11167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_1fa56f95eb64471d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\calloc`](../../docs/core_catalog/bindings/number.lm2#L10629)

  calloc с проверкой переполнения

  **Форма вызова [`mpd_calloc`](../../docs/core_catalog/bindings/number.lm2#L10629):**

  ```lm2
  number\decimal\mpdecimal\calloc(input_nmemb input_size)
  ```

  **Реализация C:** [mpalloc.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-95)

  Источник: [mpalloc.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-93) · [mpdecimal.h.in:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-781) · [Адаптер LMX: number.lm2:10614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c6b7d5595383d43f).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11329)

  эмулировать calloc, если он недоступен

  **Форма вызова [`mpd_callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11329):**

  ```lm2
  number\decimal\mpdecimal\callocfunc_em(input_nmemb input_size)
  ```

  **Реализация C:** [mpalloc.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-56)

  Источник: [mpalloc.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-54) · [mpdecimal.h.in:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-778) · [Адаптер LMX: number.lm2:11321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_bedc06eac1fdc8ca).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\clear_flags`](../../docs/core_catalog/bindings/number.lm2#L11216)

  Очистить flag, сохранив атрибуты memory.

  **Форма вызова [`mpd_clear_flags`](../../docs/core_catalog/bindings/number.lm2#L11216):**

  ```lm2
  number\decimal\mpdecimal\clear_flags(input_result)
  ```

  **Реализация C:** [mpdecimal.c:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-725)

  Источник: [mpdecimal.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-723) · [mpdecimal.h.in:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-749) · [Адаптер LMX: number.lm2:11210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3ab4989bee4c367e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy`](../../docs/core_catalog/bindings/number.lm2#L9768)

  **Форма вызова [`mpd_copy`](../../docs/core_catalog/bindings/number.lm2#L9768):**

  ```lm2
  number\decimal\mpdecimal\copy(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-332)

  Источник: [mpdecimal.h.in:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-582) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b98bc7f7cfa2925c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_abs`](../../docs/core_catalog/bindings/number.lm2#L9777)

  **Форма вызова [`mpd_copy_abs`](../../docs/core_catalog/bindings/number.lm2#L9777):**

  ```lm2
  number\decimal\mpdecimal\copy_abs(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-347)

  Источник: [mpdecimal.h.in:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-584) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c9321b91f625da4d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_flags`](../../docs/core_catalog/bindings/number.lm2#L8034)

  Копировать flag, сохраняя атрибуты результата в memory.

  **Форма вызова [`mpd_copy_flags`](../../docs/core_catalog/bindings/number.lm2#L8034):**

  ```lm2
  number\decimal\mpdecimal\copy_flags(input_result input_a)
  ```

  **Реализация C:** [mpdecimal.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-740)

  Источник: [mpdecimal.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-738) · [mpdecimal.h.in:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-751) · [Адаптер LMX: number.lm2:8025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3e9e565af4d31c34).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\copy_negate`](../../docs/core_catalog/bindings/number.lm2#L9786)

  **Форма вызова [`mpd_copy_negate`](../../docs/core_catalog/bindings/number.lm2#L9786):**

  ```lm2
  number\decimal\mpdecimal\copy_negate(input_result input_a input_ctx)
  ```

  **Реализация C:** [mpsignal.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-356)

  Источник: [mpdecimal.h.in:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-585) · [Адаптер LMX: number.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9730) · [mpsignal.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpsignal.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_547d9548bddad85a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L11178)

  **Форма вызова [`mpd_defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L11178):**

  ```lm2
  number\decimal\mpdecimal\defaultcontext(input_ctx)
  ```

  **Реализация C:** [context.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-100)

  Источник: [mpdecimal.h.in:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-272) · [Адаптер LMX: number.lm2:11167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_65243e90af971d6b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\del`](../../docs/core_catalog/bindings/number.lm2#L11206)

  Бесплатная десятичная дробь

  **Форма вызова [`mpd_del`](../../docs/core_catalog/bindings/number.lm2#L11206):**

  ```lm2
  number\decimal\mpdecimal\del(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-463)

  Источник: [mpdecimal.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-461) · [mpdecimal.h.in:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-788) · [Адаптер LMX: number.lm2:11200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_61aef8140fda7f80).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L11152)

  **Форма вызова [`mpd_dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L11152):**

  ```lm2
  number\decimal\mpdecimal\dflt_traphandler(input_arg1)
  ```

  **Реализация C:** [context.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-36)

  Источник: [mpdecimal.h.in:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-266) · [Адаптер LMX: number.lm2:11147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11147) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:11147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_89dbb5502f148d02).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\etiny`](../../docs/core_catalog/bindings/number.lm2#L10833)

  Этини

  **Форма вызова [`mpd_etiny`](../../docs/core_catalog/bindings/number.lm2#L10833):**

  ```lm2
  number\decimal\mpdecimal\etiny(input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-208)

  Источник: [mpdecimal.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-206) · [mpdecimal.h.in:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-679) · [Адаптер LMX: number.lm2:10826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_4d622cdac52ff6a9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\etop`](../../docs/core_catalog/bindings/number.lm2#L10840)

  Etop: используется для складывания с зажимом IEEE.

  **Форма вызова [`mpd_etop`](../../docs/core_catalog/bindings/number.lm2#L10840):**

  ```lm2
  number\decimal\mpdecimal\etop(input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-215)

  Источник: [mpdecimal.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-213) · [mpdecimal.h.in:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-680) · [Адаптер LMX: number.lm2:10826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9af891476ec58b63).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\init`](../../docs/core_catalog/bindings/number.lm2#L7454)

  **Форма вызова [`mpd_init`](../../docs/core_catalog/bindings/number.lm2#L7454):**

  ```lm2
  number\decimal\mpdecimal\init(input_ctx input_prec)
  ```

  **Реализация C:** [context.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fcontext.c&lang=ru#line-67)

  Источник: [mpdecimal.h.in:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-269) · [Адаптер LMX: number.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7447) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a6f52e7342ecca20).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\lsd`](../../docs/core_catalog/bindings/number.lm2#L10747)

  младшая значащая цифра слова

  **Форма вызова [`mpd_lsd`](../../docs/core_catalog/bindings/number.lm2#L10747):**

  ```lm2
  number\decimal\mpdecimal\lsd(input_word)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Младшая значащая цифра слова

  </details>

  **Реализация C:** [mpdecimal.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-240)

  Источник: [mpdecimal.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-238) · [mpdecimal.h.in:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-685) · [Адаптер LMX: number.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_acb9bf6efca24a86).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\msd`](../../docs/core_catalog/bindings/number.lm2#L10754)

  самая значащая цифра слова

  **Форма вызова [`mpd_msd`](../../docs/core_catalog/bindings/number.lm2#L10754):**

  ```lm2
  number\decimal\mpdecimal\msd(input_word)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Самая значащая цифра слова

  </details>

  **Реализация C:** [mpdecimal.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-230)

  Источник: [mpdecimal.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-228) · [mpdecimal.h.in:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-683) · [Адаптер LMX: number.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_751febe7d1019078).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\msword`](../../docs/core_catalog/bindings/number.lm2#L11122)

  Самое значимое слово

  **Форма вызова [`mpd_msword`](../../docs/core_catalog/bindings/number.lm2#L11122):**

  ```lm2
  number\decimal\mpdecimal\msword(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-222)

  Источник: [mpdecimal.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-220) · [mpdecimal.h.in:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-681) · [Адаптер LMX: number.lm2:11115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e04b279200f89c9e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\new`](../../docs/core_catalog/bindings/number.lm2#L11163)

  Выделите новую десятичную дробь. Вызывающий абонент может проверить NULL или MPD_Malloc_error. Вызывается при ошибке.

  **Форма вызова [`mpd_new`](../../docs/core_catalog/bindings/number.lm2#L11163):**

  ```lm2
  number\decimal\mpdecimal\new(input_ctx)
  ```

  **Реализация C:** [mpalloc.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-189)

  Источник: [mpalloc.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-186) · [mpdecimal.h.in:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-786) · [Адаптер LMX: number.lm2:11156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_a5ecc508be7676bd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy`](../../docs/core_catalog/bindings/number.lm2#L9950)

  Скопируйте десятичную дробь. В случае ошибки статус устанавливается на MPD_Malloc_error.

  **Форма вызова [`mpd_qcopy`](../../docs/core_catalog/bindings/number.lm2#L9950):**

  ```lm2
  number\decimal\mpdecimal\qcopy(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2001)

  Источник: [mpdecimal.c:1997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-1997) · [mpdecimal.h.in:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-438) · [Адаптер LMX: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_9b320d3db0ab648d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9960)

  Скопируйте десятичную дробь и установите положительный знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

  **Форма вызова [`mpd_qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9960):**

  ```lm2
  number\decimal\mpdecimal\qcopy_abs(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2080)

  Источник: [mpdecimal.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2075) · [mpdecimal.h.in:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-441) · [Адаптер LMX: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_c5a62eca2e305b12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L8021)

  То же, что mpd_qcopy, но в случае ошибки не присваивайте результату значение NaN.

  **Форма вызова [`mpd_qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L8021):**

  ```lm2
  number\decimal\mpdecimal\qcopy_cxx(input_result input_a)
  ```

  **Реализация C:** [mpdecimal.c:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2020)

  Источник: [mpdecimal.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2018) · [mpdecimal.h.in:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-439) · [Адаптер LMX: number.lm2:8011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-8011)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_8659fee3d7ef72f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9970)

  Скопируйте десятичную дробь и отмените знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

  **Форма вызова [`mpd_qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9970):**

  ```lm2
  number\decimal\mpdecimal\qcopy_negate(input_result input_a input_status)
  ```

  **Реализация C:** [mpdecimal.c:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2094)

  Источник: [mpdecimal.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2089) · [mpdecimal.h.in:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-442) · [Адаптер LMX: number.lm2:9938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_75203af1e97af0bd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9709)

  Скопируйте десятичную дробь, установив знак первого операнда на знак второго операнда. В случае ошибки статус устанавливается на MPD_Malloc_error.

  **Форма вызова [`mpd_qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9709):**

  ```lm2
  number\decimal\mpdecimal\qcopy_sign(input_result input_a input_b input_status)
  ```

  **Реализация C:** [mpdecimal.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2108)

  Источник: [mpdecimal.c:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2103) · [mpdecimal.h.in:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-443) · [Адаптер LMX: number.lm2:9694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-9694)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_149f4d77a49a1627).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qncopy`](../../docs/core_catalog/bindings/number.lm2#L10897)

  Верните вновь выделенную копию операнда. В случае ошибки статус устанавливается на MPD_Malloc_error, а return value — NULL.

  **Форма вызова [`mpd_qncopy`](../../docs/core_catalog/bindings/number.lm2#L10897):**

  ```lm2
  number\decimal\mpdecimal\qncopy(input_a)
  ```

  **Реализация C:** [mpdecimal.c:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2059)

  Источник: [mpdecimal.c:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-2054) · [mpdecimal.h.in:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-440) · [Адаптер LMX: number.lm2:10889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_19c3ecc32242fd28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnew`](../../docs/core_catalog/bindings/number.lm2#L10799)

  Выделите новую десятичную дробь с коэффициентом длины MPD_MINALLOC. В случае ошибки return value — NULL.

  **Форма вызова [`mpd_qnew`](../../docs/core_catalog/bindings/number.lm2#L10799):**

  ```lm2
  number\decimal\mpdecimal\qnew()
  ```

  **Реализация C:** [mpalloc.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-181)

  Источник: [mpalloc.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-178) · [mpdecimal.h.in:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-785) · [Адаптер LMX: number.lm2:10793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10793)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_b31e30c78061e850).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qnew_size`](../../docs/core_catalog/bindings/number.lm2#L10705)

  Выделите новую десятичную дробь с коэффициентом длины 'nwords'. В случае ошибки return value — NULL.

  **Форма вызова [`mpd_qnew_size`](../../docs/core_catalog/bindings/number.lm2#L10705):**

  ```lm2
  number\decimal\mpdecimal\qnew_size(input_nwords)
  ```

  <a id="worked-capi_745e861197f94930"></a>
  **Пример на LMX · `mpd_qnew_size`**

  Сохраним адрес, возвращённый `qnew_size`, и проверим его перед обращением к данным.

  ```lm2
  @number\decimal\mpdecimal\mpd_t: address := number\decimal\mpdecimal\qnew_size(nwords)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [mpalloc.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-152)

  Источник: [mpalloc.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-149) · [mpdecimal.h.in:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-787) · [Адаптер LMX: number.lm2:10699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_745e861197f94930).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qresize`](../../docs/core_catalog/bindings/number.lm2#L7893)

  Измените размер коэффициента. Существующие данные до 'nwords' остаются нетронутыми. В случае успеха верните 1, в противном случае — 0.

  **Форма вызова [`mpd_qresize`](../../docs/core_catalog/bindings/number.lm2#L7893):**

  ```lm2
  number\decimal\mpdecimal\qresize(input_result input_nwords input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инвариант ввода: MPD_MINALLOC <= result->alloc.

  Случай nwords == result->alloc:
  'result' не изменен. Верните 1.

  Регистровые слова > результат->выделить:
  Успех перераспределения случая:
  Значение 'result' не меняется. Верните 1.
  Ошибка перераспределения регистра:
  'result' имеет значение NaN, статус обновляется с помощью MPD_Malloc_error. Верните 0.

  Регистр nwords < result->alloc:
  Случай is_static_data или сбой перераспределения [1]:
  'result'  не изменился. Верните 1.
  Успех перераспределения случая:
  Значение результата неопределенное (ожидаемое). Возврат 1.

  [1] В этом случае старая (теперь увеличенная) область все еще действительна.

  </details>

  **Реализация C:** [mpdecimal.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-498)

  Источник: [mpdecimal.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-473) · [mpdecimal.h.in:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-791) · [Адаптер LMX: number.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_920e4c6e112d2fa5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L7903)

  То же, что mpd_qresize, но полный коэффициент (включая старую область memory!) инициализируется нулем.

  **Форма вызова [`mpd_qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L7903):**

  ```lm2
  number\decimal\mpdecimal\qresize_zero(input_result input_nwords input_status)
  ```

  **Реализация C:** [mpdecimal.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-543)

  Источник: [mpdecimal.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-540) · [mpdecimal.h.in:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-792) · [Адаптер LMX: number.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3a751992f1d4af59).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\radix`](../../docs/core_catalog/bindings/number.lm2#L10790)

  Радикс

  **Форма вызова [`mpd_radix`](../../docs/core_catalog/bindings/number.lm2#L10790):**

  ```lm2
  number\decimal\mpdecimal\radix()
  ```

  **Реализация C:** [mpdecimal.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-398)

  Источник: [mpdecimal.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-396) · [mpdecimal.h.in:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-719) · [Адаптер LMX: number.lm2:10784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f065b1982630f0cd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\realloc`](../../docs/core_catalog/bindings/number.lm2#L6965)

  realloc с проверкой переполнения

  **Форма вызова [`mpd_realloc`](../../docs/core_catalog/bindings/number.lm2#L6965):**

  ```lm2
  number\decimal\mpdecimal\realloc(input_ptr input_nmemb input_size input_err)
  ```

  **Реализация C:** [mpalloc.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-109)

  Источник: [mpalloc.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-107) · [mpdecimal.h.in:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-782) · [Адаптер LMX: number.lm2:6953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_7432ef6918014c08).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\resize`](../../docs/core_catalog/bindings/number.lm2#L7867)

  **Форма вызова [`mpd_resize`](../../docs/core_catalog/bindings/number.lm2#L7867):**

  ```lm2
  number\decimal\mpdecimal\resize(input_result input_nwords input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-588)

  Источник: [mpdecimal.h.in:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-795) · [Адаптер LMX: number.lm2:7856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_01ef105f22ef7c50).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\resize_zero`](../../docs/core_catalog/bindings/number.lm2#L7876)

  **Форма вызова [`mpd_resize_zero`](../../docs/core_catalog/bindings/number.lm2#L7876):**

  ```lm2
  number\decimal\mpdecimal\resize_zero(input_result input_nwords input_ctx)
  ```

  **Реализация C:** [mpdecimal.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-599)

  Источник: [mpdecimal.h.in:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-796) · [Адаптер LMX: number.lm2:7856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856) · [mpdecimal.h.in:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-203) · [Адаптер LMX: number.lm2:7856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_887ddb8c87d29948).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L10643)

  struct hack malloc с проверкой переполнения

  **Форма вызова [`mpd_sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L10643):**

  ```lm2
  number\decimal\mpdecimal\sh_alloc(input_struct_size input_nmemb input_size)
  ```

  **Реализация C:** [mpalloc.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-131)

  Источник: [mpalloc.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpalloc.c&lang=ru#line-129) · [mpdecimal.h.in:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-783) · [Адаптер LMX: number.lm2:10633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ff500135bebfbb6d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L7362)

  Пространство, необходимое для представления integer mpd_t в базе 'base'.

  **Форма вызова [`mpd_sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L7362):**

  ```lm2
  number\decimal\mpdecimal\sizeinbase(input_a input_base)
  ```

  **Реализация C:** [mpdecimal.c:8225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8225)

  Источник: [mpdecimal.c:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-8223) · [mpdecimal.h.in:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-533) · [Адаптер LMX: number.lm2:7353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-7353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_ec944a3a3d0217e0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L11111)

  Возвращает количество конечных нулей. Никакие ошибки невозможны.

  **Форма вызова [`mpd_trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L11111):**

  ```lm2
  number\decimal\mpdecimal\trail_zeros(input_dec)
  ```

  **Реализация C:** [mpdecimal.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-927)

  Источник: [mpdecimal.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-925) · [mpdecimal.h.in:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-726) · [Адаптер LMX: number.lm2:11097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d473c0bb2cc674ce).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L11195)

  **Форма вызова [`mpd_validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L11195):**

  ```lm2
  number\decimal\mpdecimal\validate_lconv(input_spec)
  ```

  **Реализация C:** [io.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fio.c&lang=ru#line-767)

  Источник: [mpdecimal.h.in:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-372) · [Адаптер LMX: number.lm2:11189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11189) · [mpdecimal.h.in:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-354) · [Адаптер LMX: number.lm2:11189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-11189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_3f01da1f9709f10c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\version`](../../docs/core_catalog/bindings/number.lm2#L10781)

  **Форма вызова [`mpd_version`](../../docs/core_catalog/bindings/number.lm2#L10781):**

  ```lm2
  number\decimal\mpdecimal\version()
  ```

  **Реализация C:** [mpdecimal.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-129)

  Источник: [mpdecimal.h.in:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-76) · [Адаптер LMX: number.lm2:10776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_e8ef50354fd09630).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

- [`number\decimal\word_digits`](../../docs/core_catalog/bindings/number.lm2#L10772)

  Цифры в слове, в первую очередь, полезны для самого значимого слова.

  **Форма вызова [`mpd_word_digits`](../../docs/core_catalog/bindings/number.lm2#L10772):**

  ```lm2
  number\decimal\mpdecimal\word_digits(input_word)
  ```

  **Реализация C — варианты исходников:** [mpdecimal.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-142) · [mpdecimal.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-179)

  Источник: [mpdecimal.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.c&lang=ru#line-140) · [mpdecimal.h.in:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmpdecimal%2Flibmpdec%2Fmpdecimal.h.in&lang=ru#line-682) · [Адаптер LMX: number.lm2:10758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-10758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_d105d3542d797f06).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: mpdecimal](https://www.bytereef.org/mpdecimal/download.html)

<a id="example-capi_f065b1982630f0cd"></a>
#### Пример на LMX · `mpd_radix`

Сколько единиц даёт цифра 1 на две позиции левее разряда единиц? Узнаем основание системы счисления библиотеки mpdecimal.

```lm2
HundredsPlace:
    return: long
    run:
        long: base := number\decimal\mpdecimal\radix()
        return: base * base
```

Основание равно 10. Каждый шаг влево умножает вес разряда на 10, поэтому два шага дают 100.

[`mpd_radix`](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#method-capi_f065b1982630f0cd) · [Исходные данные](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2#L45) · [Проверка вызова](../../docs/core_catalog/bindings/base_mpdecimal.help.lm2#L57)

**Практические примеры**

- [Округление денежной суммы до сотых](../../docs/core_catalog/bindings/help/base_mpdecimal.ru.md#scenario-more_science_round_money_to_cents)

<a id="family-decimal128"></a>
### Формат decimal128

**Аргументы:** `arg1`, `arg2` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L5492)

  **Форма вызова [`decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L5492):**

  ```lm2
  number\decimal\decnumber\decQuadCopy(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:1817 (decFloatCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1817)

  Источник: [decQuad.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1811)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_311a1f9e2d2060e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L5498)

  **Форма вызова [`decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L5498):**

  ```lm2
  number\decimal\decnumber\decQuadCopyAbs(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:1831 (decFloatCopyAbs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1831)

  Источник: [decQuad.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_43990465891fc55e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L5504)

  **Форма вызова [`decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L5504):**

  ```lm2
  number\decimal\decnumber\decQuadCopyNegate(input_arg1 input_arg2)
  ```

  **Реализация C:** [decBasic.c:1846 (decFloatCopyNegate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1846)

  Источник: [decQuad.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_c4d90fb21ebffe82).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6313)

  **Форма вызова [`decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6313):**

  ```lm2
  number\decimal\decnumber\decQuadDigits(input_arg1)
  ```

  **Реализация C:** [decBasic.c:1891 (decFloatDigits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

  Источник: [decQuad.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_1614b84cbfc18272).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6389)

  **Форма вызова [`decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6389):**

  ```lm2
  number\decimal\decnumber\decQuadRadix(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1142)

  Источник: [decQuad.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-167) · [Адаптер LMX: number.lm2:6308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decCommon.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_588137a24a5c4945).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L6124)

  **Форма вызова [`decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L6124):**

  ```lm2
  number\decimal\decnumber\decQuadVersion()
  ```

  <a id="worked-capi_711a0c6df7239916"></a>
  **Пример на LMX · `decQuadVersion`**

  Сохраним адрес, возвращённый `decQuadVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := number\decimal\decnumber\decQuadVersion()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1748)

  Источник: [decQuad.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:6109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_711a0c6df7239916).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6409)

  Невычислительный

  **Форма вызова [`decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6409):**

  ```lm2
  number\decimal\decnumber\decSingleRadix(input_arg1)
  ```

  **Реализация C:** [decCommon.c:1142 (decFloatRadix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1142)

  Источник: [decSingle.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:6403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6403) · [decSingle.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:6403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6403)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_795af580c465a8b8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L6129)

  **Форма вызова [`decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L6129):**

  ```lm2
  number\decimal\decnumber\decSingleVersion()
  ```

  <a id="worked-capi_d3220ab9fa421e28"></a>
  **Пример на LMX · `decSingleVersion`**

  Сохраним адрес, возвращённый `decSingleVersion`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := number\decimal\decnumber\decSingleVersion()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [decCommon.c:1748 (decFloatVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1748)

  Источник: [decSingle.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:6109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_decnumber.ru.md#method-capi_d3220ab9fa421e28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
