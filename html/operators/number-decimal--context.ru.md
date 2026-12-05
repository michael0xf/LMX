# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\decimal`.

Контекст готовят до вычислений: задают точность, границы показателя, округление и обработку ошибок. После операции можно прочитать накопленные флаги состояния, сохранить их или очистить перед следующей серией вычислений.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | Десятичная арифметика с явными контекстами точности, округления и состояния. |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | Десятичная арифметика произвольной точности с явными контекстами округления и состояния. |

<a id="purpose-context"></a>
## Контексты, память и диагностика


<a id="family-context"></a>
### Контекст и состояние

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1` | В `decContext*` — изменяемый/читаемый контекст. В `TestSavedStatus` — ранее сохранённые флаги. |
| `arg2`, `arg3` | Маска/сохраняемые флаги; `RestoreStatus` получает значение в `arg2` и маску в `arg3`. У `Default` `arg2` выбирает стандартный набор настроек. |

- [`number\decimal\decContextZeroStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2721)
- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2529)
- [`number\decimal\decContextDefault`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2542)
- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2579)
- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2593)
- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2695)
- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2708)

<a id="example-capi_29b390a260c00729"></a>
#### Пример: `number\decimal\decContextTestSavedStatus`

Проверка наличия в сохранённом состоянии хотя бы одного бита из маски.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_decnumber\capi_29b390a260c00729(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | `5` — Сохранённый набор битов состояния. |
| `arg2` | `1` — Маска младшего бита. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/base_decnumber.help.lmx#L65)


<a id="family-decimal64"></a>
### Формат decimal64

**Аргументы:** `arg1`, `arg2` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2872)
- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2885)
- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2898)
- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/bindings/base_decnumber.lm3#L2925)
- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3477)
- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3799)


<a id="family-precision"></a>
### Управляемая точность

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии. |
| `result`, `a`, `dec` | Число назначения, исходное число или изменяемый объект mpdecimal. |
| `nmemb`, `size`, `nwords`, `ptr` | Число элементов, размер в байтах/машинных словах и существующий блок для управления памятью. |
| `prec`, `ctx` | Точность в десятичных цифрах и контекст с округлением, пределами экспоненты и флагами состояния. |
| `status` | Место для флагов результата у quiet-форм `mpd_q*`; обычные формы обновляют состояние контекста. |

- [`number\decimal\decNumberCopy`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3966)
- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3979)
- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L3992)
- [`number\decimal\decNumberVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4672)
- [`number\decimal\mpd_alloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3208)
- [`number\decimal\mpd_basiccontext`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3260)
- [`number\decimal\mpd_calloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3272)
- [`number\decimal\mpd_callocfunc_em`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3285)
- [`number\decimal\mpd_clear_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3368)
- [`number\decimal\mpd_copy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3478)
- [`number\decimal\mpd_copy_abs`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3492)
- [`number\decimal\mpd_copy_flags`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3506)
- [`number\decimal\mpd_copy_negate`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3519)
- [`number\decimal\mpd_defaultcontext`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3548)
- [`number\decimal\mpd_del`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3560)
- [`number\decimal\mpd_dflt_traphandler`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3572)
- [`number\decimal\mpd_etiny`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3732)
- [`number\decimal\mpd_etop`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L3744)
- [`number\decimal\mpd_init`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4119)
- [`number\decimal\mpd_lsd`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4504)
- [`number\decimal\mpd_msd`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4657)
- [`number\decimal\mpd_msword`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4669)
- [`number\decimal\mpd_new`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L4786)
- [`number\decimal\mpd_qcopy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5175)
- [`number\decimal\mpd_qcopy_abs`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5189)
- [`number\decimal\mpd_qcopy_cxx`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5203)
- [`number\decimal\mpd_qcopy_negate`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5216)
- [`number\decimal\mpd_qcopy_sign`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5230)
- [`number\decimal\mpd_qncopy`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5921)
- [`number\decimal\mpd_qnew`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5933)
- [`number\decimal\mpd_qnew_size`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L5944)
- [`number\decimal\mpd_qresize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6161)
- [`number\decimal\mpd_qresize_zero`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6175)
- [`number\decimal\mpd_radix`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6840)
- [`number\decimal\mpd_realloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6851)
- [`number\decimal\mpd_resize`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6925)
- [`number\decimal\mpd_resize_zero`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L6939)
- [`number\decimal\mpd_sh_alloc`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7332)
- [`number\decimal\mpd_sizeinbase`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7431)
- [`number\decimal\mpd_trail_zeros`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7715)
- [`number\decimal\mpd_validate_lconv`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7754)
- [`number\decimal\mpd_version`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7766)
- [`number\decimal\mpd_word_digits`](../../docs/core_catalog/bindings/base_mpdecimal.lm3#L7777)

<a id="example-capi_f065b1982630f0cd"></a>
#### Пример: `number\decimal\mpd_radix`

Чтение основания арифметики.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_mpdecimal\capi_f065b1982630f0cd(request := activeRequest)
```

В проверке примера ожидается: `10`.

[Пример на LMX](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx#L62)


<a id="family-decimal128"></a>
### Формат decimal128

**Аргументы:** `arg1`, `arg2` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decQuadCopy`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4879)
- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4892)
- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4905)
- [`number\decimal\decQuadDigits`](../../docs/core_catalog/bindings/base_decnumber.lm3#L4932)
- [`number\decimal\decQuadRadix`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5470)
- [`number\decimal\decQuadVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5779)


<a id="family-decimal32"></a>
### Формат decimal32

**Аргументы:** `arg1` — В `Copy*`: `arg1` — назначение, `arg2` — источник. `Digits`/`Radix` читают `arg1`; `Version` вызывается без аргументов и возвращает строку версии.

- [`number\decimal\decSingleRadix`](../../docs/core_catalog/bindings/base_decnumber.lm3#L5926)
- [`number\decimal\decSingleVersion`](../../docs/core_catalog/bindings/base_decnumber.lm3#L6046)


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
