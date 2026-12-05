# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки decNumber и mpdecimal.

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)

Группа: `number\decimal`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| decNumber | [Справка](../../docs/core_catalog/bindings/base_decnumber.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_decnumber.lm3) | [Каталог](../../docs/core_catalog/catalog/base_decnumber.lmx) |
| mpdecimal | [Справка](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mpdecimal.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mpdecimal.lmx) |

<a id="purpose-context"></a>
## Контексты, память и диагностика

- [`number\decimal\decContextClearStatus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L111)
- [`number\decimal\decContextDefault`](../../docs/core_catalog/catalog/base_decnumber.lmx#L112)
- [`number\decimal\decContextRestoreStatus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L115)
- [`number\decimal\decContextSaveStatus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L116)
- [`number\decimal\decContextTestSavedStatus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L124)
- [`number\decimal\decContextTestStatus`](../../docs/core_catalog/catalog/base_decnumber.lmx#L125)
- [`number\decimal\decDoubleCopy`](../../docs/core_catalog/catalog/base_decnumber.lmx#L137)
- [`number\decimal\decDoubleCopyAbs`](../../docs/core_catalog/catalog/base_decnumber.lmx#L138)
- [`number\decimal\decDoubleCopyNegate`](../../docs/core_catalog/catalog/base_decnumber.lmx#L139)
- [`number\decimal\decDoubleDigits`](../../docs/core_catalog/catalog/base_decnumber.lmx#L141)
- [`number\decimal\decDoubleRadix`](../../docs/core_catalog/catalog/base_decnumber.lmx#L183)
- [`number\decimal\decDoubleVersion`](../../docs/core_catalog/catalog/base_decnumber.lmx#L207)
- [`number\decimal\decNumberCopy`](../../docs/core_catalog/catalog/base_decnumber.lmx#L219)
- [`number\decimal\decNumberCopyAbs`](../../docs/core_catalog/catalog/base_decnumber.lmx#L220)
- [`number\decimal\decNumberCopyNegate`](../../docs/core_catalog/catalog/base_decnumber.lmx#L221)
- [`number\decimal\decNumberVersion`](../../docs/core_catalog/catalog/base_decnumber.lmx#L279)
- [`number\decimal\decQuadCopy`](../../docs/core_catalog/catalog/base_decnumber.lmx#L294)
- [`number\decimal\decQuadCopyAbs`](../../docs/core_catalog/catalog/base_decnumber.lmx#L295)
- [`number\decimal\decQuadCopyNegate`](../../docs/core_catalog/catalog/base_decnumber.lmx#L296)
- [`number\decimal\decQuadDigits`](../../docs/core_catalog/catalog/base_decnumber.lmx#L298)
- [`number\decimal\decQuadRadix`](../../docs/core_catalog/catalog/base_decnumber.lmx#L339)
- [`number\decimal\decQuadVersion`](../../docs/core_catalog/catalog/base_decnumber.lmx#L362)
- [`number\decimal\decSingleRadix`](../../docs/core_catalog/catalog/base_decnumber.lmx#L374)
- [`number\decimal\decSingleVersion`](../../docs/core_catalog/catalog/base_decnumber.lmx#L384)
- [`number\decimal\mpd_alloc`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L68)
- [`number\decimal\mpd_basiccontext`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L72)
- [`number\decimal\mpd_calloc`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L73)
- [`number\decimal\mpd_callocfunc_em`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L75)
- [`number\decimal\mpd_clear_flags`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L81)
- [`number\decimal\mpd_copy`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L89)
- [`number\decimal\mpd_copy_abs`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L90)
- [`number\decimal\mpd_copy_flags`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L91)
- [`number\decimal\mpd_copy_negate`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L92)
- [`number\decimal\mpd_defaultcontext`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L94)
- [`number\decimal\mpd_del`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L95)
- [`number\decimal\mpd_dflt_traphandler`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L96)
- [`number\decimal\mpd_etiny`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L109)
- [`number\decimal\mpd_etop`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L110)
- [`number\decimal\mpd_init`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L139)
- [`number\decimal\mpd_lsd`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L170)
- [`number\decimal\mpd_msd`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L182)
- [`number\decimal\mpd_msword`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L183)
- [`number\decimal\mpd_new`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L191)
- [`number\decimal\mpd_qcopy`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L217)
- [`number\decimal\mpd_qcopy_abs`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L218)
- [`number\decimal\mpd_qcopy_cxx`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L219)
- [`number\decimal\mpd_qcopy_negate`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L220)
- [`number\decimal\mpd_qcopy_sign`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L221)
- [`number\decimal\mpd_qncopy`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L266)
- [`number\decimal\mpd_qnew`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L267)
- [`number\decimal\mpd_qnew_size`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L268)
- [`number\decimal\mpd_qresize`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L282)
- [`number\decimal\mpd_qresize_zero`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L283)
- [`number\decimal\mpd_radix`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L328)
- [`number\decimal\mpd_realloc`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L329)
- [`number\decimal\mpd_resize`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L335)
- [`number\decimal\mpd_resize_zero`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L336)
- [`number\decimal\mpd_sh_alloc`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L366)
- [`number\decimal\mpd_sizeinbase`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L373)
- [`number\decimal\mpd_trail_zeros`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L393)
- [`number\decimal\mpd_validate_lconv`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L397)
- [`number\decimal\mpd_version`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L398)
- [`number\decimal\mpd_word_digits`](../../docs/core_catalog/catalog/base_mpdecimal.lmx#L399)

<a id="example-capi_29b390a260c00729"></a>
### Пример: `number\decimal\decContextTestSavedStatus`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/base_decnumber.help.lmx)

<a id="example-capi_f065b1982630f0cd"></a>
### Пример: `number\decimal\mpd_radix`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/base_mpdecimal.help.lmx)

[Все группы операторов](../operators.ru.md) · [Десятичная арифметика](number-decimal.ru.md)
