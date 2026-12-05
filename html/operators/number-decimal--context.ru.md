# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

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

- `number\decimal\decContextZeroStatus`
- `number\decimal\decContextClearStatus`
- `number\decimal\decContextDefault`
- `number\decimal\decContextRestoreStatus`
- `number\decimal\decContextSaveStatus`
- `number\decimal\decContextTestSavedStatus`
- `number\decimal\decContextTestStatus`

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

- `number\decimal\decDoubleCopy`
- `number\decimal\decDoubleCopyAbs`
- `number\decimal\decDoubleCopyNegate`
- `number\decimal\decDoubleDigits`
- `number\decimal\decDoubleRadix`
- `number\decimal\decDoubleVersion`


<a id="family-precision"></a>
### Управляемая точность

- `number\decimal\decNumberCopy`
- `number\decimal\decNumberCopyAbs`
- `number\decimal\decNumberCopyNegate`
- `number\decimal\decNumberVersion`
- `number\decimal\mpd_alloc`
- `number\decimal\mpd_basiccontext`
- `number\decimal\mpd_calloc`
- `number\decimal\mpd_callocfunc_em`
- `number\decimal\mpd_clear_flags`
- `number\decimal\mpd_copy`
- `number\decimal\mpd_copy_abs`
- `number\decimal\mpd_copy_flags`
- `number\decimal\mpd_copy_negate`
- `number\decimal\mpd_defaultcontext`
- `number\decimal\mpd_del`
- `number\decimal\mpd_dflt_traphandler`
- `number\decimal\mpd_etiny`
- `number\decimal\mpd_etop`
- `number\decimal\mpd_init`
- `number\decimal\mpd_lsd`
- `number\decimal\mpd_msd`
- `number\decimal\mpd_msword`
- `number\decimal\mpd_new`
- `number\decimal\mpd_qcopy`
- `number\decimal\mpd_qcopy_abs`
- `number\decimal\mpd_qcopy_cxx`
- `number\decimal\mpd_qcopy_negate`
- `number\decimal\mpd_qcopy_sign`
- `number\decimal\mpd_qncopy`
- `number\decimal\mpd_qnew`
- `number\decimal\mpd_qnew_size`
- `number\decimal\mpd_qresize`
- `number\decimal\mpd_qresize_zero`
- `number\decimal\mpd_radix`
- `number\decimal\mpd_realloc`
- `number\decimal\mpd_resize`
- `number\decimal\mpd_resize_zero`
- `number\decimal\mpd_sh_alloc`
- `number\decimal\mpd_sizeinbase`
- `number\decimal\mpd_trail_zeros`
- `number\decimal\mpd_validate_lconv`
- `number\decimal\mpd_version`
- `number\decimal\mpd_word_digits`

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

- `number\decimal\decQuadCopy`
- `number\decimal\decQuadCopyAbs`
- `number\decimal\decQuadCopyNegate`
- `number\decimal\decQuadDigits`
- `number\decimal\decQuadRadix`
- `number\decimal\decQuadVersion`


<a id="family-decimal32"></a>
### Формат decimal32

- `number\decimal\decSingleRadix`
- `number\decimal\decSingleVersion`


[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
