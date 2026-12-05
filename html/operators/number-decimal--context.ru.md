# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Контекст готовят до вычислений: задают точность, границы показателя, округление и обработку ошибок. После операции можно прочитать накопленные флаги состояния, сохранить их или очистить перед следующей серией вычислений.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L5005) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L8901) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-context"></a>
## Контексты, память и диагностика


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В `decContext*` — изменяемый/читаемый контекст. В `TestSavedStatus` — ранее сохранённые флаги. |
| `arg2`, `arg3` | Маска/сохраняемые флаги; `RestoreStatus` получает значение в `arg2` и маску в `arg3`. У `Default` `arg2` выбирает стандартный набор настроек. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/number.lm2#L6495)
- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/number.lm2#L5100)
- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/number.lm2#L5012)
- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/number.lm2#L5133)
- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/number.lm2#L5105)
- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/number.lm2#L6610)
- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/number.lm2#L5120)

<a id="example-capi_29b390a260c00729"></a>
#### Пример: `number\decimal\decContextTestSavedStatus`

Проверка наличия в сохранённом состоянии хотя бы одного бита из маски.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\decimal\decnumber\prepared\decContextTestSavedStatus(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | `5` — Сохранённый набор битов состояния. |
| `arg2` | `1` — Маска младшего бита. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L66)


<a id="family-decimal64"></a>
### Формат decimal64

**Аргументы:** `arg1`, `arg2` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/number.lm2#L6346)
- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L6351)
- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L6356)
- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/number.lm2#L6120)
- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/number.lm2#L6200)
- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/number.lm2#L6084)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии. |
| `result`, `a`, `dec` | Число назначения, исходное число или изменяемый объект mpdecimal. |
| `nmemb`, `size`, `nwords`, `ptr` | Число элементов, размер в байтах/машинных словах и существующий блок для управления памятью. |
| `prec`, `ctx` | Точность в десятичных цифрах и контекст с округлением, пределами экспоненты и флагами состояния. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/number.lm2#L6371)
- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L6376)
- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L6381)
- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/number.lm2#L6089)
- [`number\decimal\alloc`](../../docs/core_catalog/bindings/number.lm2#L11396)
- [`number\decimal\basiccontext`](../../docs/core_catalog/bindings/number.lm2#L10627)
- [`number\decimal\calloc`](../../docs/core_catalog/bindings/number.lm2#L11401)
- [`number\decimal\callocfunc_em`](../../docs/core_catalog/bindings/number.lm2#L11406)
- [`number\decimal\clear_flags`](../../docs/core_catalog/bindings/number.lm2#L10918)
- [`number\decimal\copy`](../../docs/core_catalog/bindings/number.lm2#L11175)
- [`number\decimal\copy_abs`](../../docs/core_catalog/bindings/number.lm2#L11180)
- [`number\decimal\copy_flags`](../../docs/core_catalog/bindings/number.lm2#L10999)
- [`number\decimal\copy_negate`](../../docs/core_catalog/bindings/number.lm2#L11185)
- [`number\decimal\defaultcontext`](../../docs/core_catalog/bindings/number.lm2#L10632)
- [`number\decimal\del`](../../docs/core_catalog/bindings/number.lm2#L10712)
- [`number\decimal\dflt_traphandler`](../../docs/core_catalog/bindings/number.lm2#L10617)
- [`number\decimal\etiny`](../../docs/core_catalog/bindings/number.lm2#L10637)
- [`number\decimal\etop`](../../docs/core_catalog/bindings/number.lm2#L10642)
- [`number\decimal\init`](../../docs/core_catalog/bindings/number.lm2#L9196)
- [`number\decimal\lsd`](../../docs/core_catalog/bindings/number.lm2#L11374)
- [`number\decimal\msd`](../../docs/core_catalog/bindings/number.lm2#L11379)
- [`number\decimal\msword`](../../docs/core_catalog/bindings/number.lm2#L10827)
- [`number\decimal\new`](../../docs/core_catalog/bindings/number.lm2#L10692)
- [`number\decimal\qcopy`](../../docs/core_catalog/bindings/number.lm2#L9809)
- [`number\decimal\qcopy_abs`](../../docs/core_catalog/bindings/number.lm2#L9814)
- [`number\decimal\qcopy_cxx`](../../docs/core_catalog/bindings/number.lm2#L11004)
- [`number\decimal\qcopy_negate`](../../docs/core_catalog/bindings/number.lm2#L9819)
- [`number\decimal\qcopy_sign`](../../docs/core_catalog/bindings/number.lm2#L9888)
- [`number\decimal\qncopy`](../../docs/core_catalog/bindings/number.lm2#L10528)
- [`number\decimal\qnew`](../../docs/core_catalog/bindings/number.lm2#L10502)
- [`number\decimal\qnew_size`](../../docs/core_catalog/bindings/number.lm2#L11359)
- [`number\decimal\qresize`](../../docs/core_catalog/bindings/number.lm2#L9270)
- [`number\decimal\qresize_zero`](../../docs/core_catalog/bindings/number.lm2#L9275)
- [`number\decimal\radix`](../../docs/core_catalog/bindings/number.lm2#L10507)
- [`number\decimal\realloc`](../../docs/core_catalog/bindings/number.lm2#L8980)
- [`number\decimal\resize`](../../docs/core_catalog/bindings/number.lm2#L9252)
- [`number\decimal\resize_zero`](../../docs/core_catalog/bindings/number.lm2#L9257)
- [`number\decimal\sh_alloc`](../../docs/core_catalog/bindings/number.lm2#L11418)
- [`number\decimal\sizeinbase`](../../docs/core_catalog/bindings/number.lm2#L10335)
- [`number\decimal\trail_zeros`](../../docs/core_catalog/bindings/number.lm2#L10842)
- [`number\decimal\validate_lconv`](../../docs/core_catalog/bindings/number.lm2#L11318)
- [`number\decimal\version`](../../docs/core_catalog/bindings/number.lm2#L10512)
- [`number\decimal\word_digits`](../../docs/core_catalog/bindings/number.lm2#L11384)

<a id="example-capi_f065b1982630f0cd"></a>
#### Пример: `number\decimal\radix`

Чтение основания арифметики.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: number\decimal\mpdecimal\prepared\radix(request := activeRequest)
```

В проверке примера ожидается: `10`.

[Пример на LMX](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L63)


<a id="family-decimal128"></a>
### Формат decimal128

**Аргументы:** `arg1`, `arg2` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/number.lm2#L6391)
- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/number.lm2#L6396)
- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/number.lm2#L6401)
- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/number.lm2#L6230)
- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/number.lm2#L6310)
- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/number.lm2#L6094)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/number.lm2#L6325)
- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/number.lm2#L6099)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
