# Декодирование и чтение — 1

Декодирование и чтение — библиотеки Apache APR-util, CMP, MPack, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| MPack | [Справка](../../docs/core_catalog/bindings/archives_mpack.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_mpack.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_mpack.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx) |

<a id="purpose-read"></a>
## Декодирование и чтение

- [`document\binary\QCBORDecode_EndCheck`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L99) — Проверить, находится ли курсор в конце входных данных.
- [`document\binary\QCBORDecode_EnterArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L100) — Войти в массив для декодирования в режиме с ограничением границ.
- [`document\binary\QCBORDecode_EnterArrayFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L101)
- [`document\binary\QCBORDecode_EnterArrayFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L102)
- [`document\binary\QCBORDecode_EnterBstrWrapped`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L103) — Декодировать CBOR внутри строки байтов.
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L104)
- [`document\binary\QCBORDecode_EnterBstrWrappedFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L105)
- [`document\binary\QCBORDecode_EnterMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L106) — Войти в словарь для декодирования и поиска.
- [`document\binary\QCBORDecode_EnterMapFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L107)
- [`document\binary\QCBORDecode_EnterMapFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L108)
- [`document\binary\QCBORDecode_ExitArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L109) — Выйти из ранее открытого для декодирования массива.
- [`document\binary\QCBORDecode_ExitBstrWrapped`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L110) — Выйти из ранее открытого CBOR, обёрнутого в строку байтов.
- [`document\binary\QCBORDecode_ExitMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L111) — Выйти из ранее открытого для декодирования словаря.
- [`document\binary\QCBORDecode_GetAndResetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L113) — Получить и сбросить ошибку декодирования.
- [`document\binary\QCBORDecode_GetArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L114) — Получить закодированные байты массива.
- [`document\binary\QCBORDecode_GetArrayFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L115)
- [`document\binary\QCBORDecode_GetArrayFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L116)
- [`document\binary\QCBORDecode_GetB64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L117) — Декодировать следующий элемент как текст base64.
- [`document\binary\QCBORDecode_GetB64InMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L118)
- [`document\binary\QCBORDecode_GetB64InMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L119)
- [`document\binary\QCBORDecode_GetB64URL`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L120) — Декодировать следующий элемент как текст base64URL.
- [`document\binary\QCBORDecode_GetB64URLInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L121)
- [`document\binary\QCBORDecode_GetB64URLInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L122)
- [`document\binary\QCBORDecode_GetBigFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L123) — Декодировать следующий элемент как большое число с плавающей точкой.
- [`document\binary\QCBORDecode_GetBigFloatBig`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L124) — Декодировать следующий элемент как большое число с плавающей точкой и мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetBigFloatBigInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L125)
- [`document\binary\QCBORDecode_GetBigFloatBigInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L126)
- [`document\binary\QCBORDecode_GetBigFloatInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L127)
- [`document\binary\QCBORDecode_GetBigFloatInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L128)
- [`document\binary\QCBORDecode_GetBignum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L129) — Декодировать следующий элемент как число произвольной точности.
- [`document\binary\QCBORDecode_GetBignumInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L130)
- [`document\binary\QCBORDecode_GetBignumInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L131)
- [`document\binary\QCBORDecode_GetBinaryUUID`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L132) — Декодировать следующий элемент как UUID.
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L133)
- [`document\binary\QCBORDecode_GetBinaryUUIDInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L134)
- [`document\binary\QCBORDecode_GetBool`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L135) — Декодировать следующий элемент как логическое значение.
- [`document\binary\QCBORDecode_GetBoolInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L136)
- [`document\binary\QCBORDecode_GetBoolInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L137)
- [`document\binary\QCBORDecode_GetByteString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L138) — Декодировать следующий элемент как строку байтов.
- [`document\binary\QCBORDecode_GetByteStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L139)
- [`document\binary\QCBORDecode_GetByteStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L140)
- [`document\binary\QCBORDecode_GetDateString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L141) — Декодировать следующий элемент как строку даты.
- [`document\binary\QCBORDecode_GetDateStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L142)
- [`document\binary\QCBORDecode_GetDateStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L143)
- [`document\binary\QCBORDecode_GetDaysString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L144) — Декодировать следующий элемент как строку даты без времени.
- [`document\binary\QCBORDecode_GetDaysStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L145)
- [`document\binary\QCBORDecode_GetDaysStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L146)
- [`document\binary\QCBORDecode_GetDecimalFraction`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L147) — Декодировать следующий элемент как десятичную дробь.
- [`document\binary\QCBORDecode_GetDecimalFractionBig`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L148) — Декодировать следующий элемент как десятичную дробь с мантиссой произвольной точности.
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L149)
- [`document\binary\QCBORDecode_GetDecimalFractionBigInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L150)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L151)
- [`document\binary\QCBORDecode_GetDecimalFractionInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L152)
- [`document\binary\QCBORDecode_GetDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L153) — Декодировать следующий элемент как число двойной точности.
- [`document\binary\QCBORDecode_GetDoubleConvert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L154) — Декодировать следующий элемент как число двойной точности с базовым преобразованием.
- [`document\binary\QCBORDecode_GetDoubleConvertAll`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L155) — Декодировать следующий элемент как число двойной точности с преобразованием.
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L156)
- [`document\binary\QCBORDecode_GetDoubleConvertAllInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L157)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L158)
- [`document\binary\QCBORDecode_GetDoubleConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L159)
- [`document\binary\QCBORDecode_GetDoubleInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L160)
- [`document\binary\QCBORDecode_GetDoubleInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L161)
- [`document\binary\QCBORDecode_GetEpochDate`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L162) — Декодировать следующий элемент как дату, отсчитываемую от эпохи.
- [`document\binary\QCBORDecode_GetEpochDateInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L163)
- [`document\binary\QCBORDecode_GetEpochDateInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L164)
- [`document\binary\QCBORDecode_GetEpochDays`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L165) — Декодировать следующий элемент как число дней от эпохи.
- [`document\binary\QCBORDecode_GetEpochDaysInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L166)
- [`document\binary\QCBORDecode_GetEpochDaysInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L167)
- [`document\binary\QCBORDecode_GetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L168) — Получить ошибку декодирования.
- [`document\binary\QCBORDecode_GetInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L169) — Декодировать следующий элемент как 64-битное целое число со знаком.
- [`document\binary\QCBORDecode_GetInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L170) — Декодировать следующий элемент как 64-битное целое число со знаком с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetInt64ConvertAll`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L171) — Декодировать следующий элемент как 64-битное целое число со знаком с преобразованиями.
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L172)
- [`document\binary\QCBORDecode_GetInt64ConvertAllInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L173)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L174)
- [`document\binary\QCBORDecode_GetInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L175)
- [`document\binary\QCBORDecode_GetInt64InMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L176)
- [`document\binary\QCBORDecode_GetInt64InMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L177)
- [`document\binary\QCBORDecode_GetItemInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L178) — Получить элемент словаря по метке и типу.
- [`document\binary\QCBORDecode_GetItemInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L179)
- [`document\binary\QCBORDecode_GetItemsInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L180) — Получить несколько помеченных элементов словаря CBOR.
- [`document\binary\QCBORDecode_GetItemsInMapWithCallback`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L181) — Получить сразу группу помеченных элементов словаря с помощью callback.
- [`document\binary\QCBORDecode_GetMIMEMessage`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L182) — Декодировать следующий элемент как сообщение MIME.
- [`document\binary\QCBORDecode_GetMIMEMessageInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L183)
- [`document\binary\QCBORDecode_GetMIMEMessageInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L184)
- [`document\binary\QCBORDecode_GetMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L185) — Получить байты, составляющие словарь.
- [`document\binary\QCBORDecode_GetMapFromMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L186)
- [`document\binary\QCBORDecode_GetMapFromMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L187)
- [`document\binary\QCBORDecode_GetNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L188) — Обойти дерево от родителя к потомкам, как QCBORDecode_VGetNext(), без внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_GetNextWithTags`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L189)
- [`document\binary\QCBORDecode_GetNthTag`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L190) — Получить номера тегов элемента.
- [`document\binary\QCBORDecode_GetNthTagOfLast`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L191) — Получить номера тегов последнего декодированного элемента.
- [`document\binary\QCBORDecode_GetNull`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L192) — Декодировать следующий элемент как `null`.
- [`document\binary\QCBORDecode_GetNullInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L193)
- [`document\binary\QCBORDecode_GetNullInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L194)
- [`document\binary\QCBORDecode_GetRegex`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L195) — Декодировать следующий элемент как регулярное выражение.
- [`document\binary\QCBORDecode_GetRegexInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L196)
- [`document\binary\QCBORDecode_GetRegexInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L197)
- [`document\binary\QCBORDecode_GetSimple`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L198) — Декодировать следующий элемент как простое значение CBOR.
- [`document\binary\QCBORDecode_GetSimpleInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L199)
- [`document\binary\QCBORDecode_GetSimpleInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L200)
- [`document\binary\QCBORDecode_GetTextString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L201) — Декодировать следующий элемент как текстовую строку.
- [`document\binary\QCBORDecode_GetTextStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L202)
- [`document\binary\QCBORDecode_GetTextStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L203)
- [`document\binary\QCBORDecode_GetUInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L204) — Декодировать следующий элемент как 64-битное беззнаковое целое число.
- [`document\binary\QCBORDecode_GetUInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L205) — Декодировать следующий элемент как 64-битное беззнаковое целое число с базовыми преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64ConvertAll`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L206) — Декодировать следующий элемент как 64-битное беззнаковое целое число с преобразованиями.
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L207)
- [`document\binary\QCBORDecode_GetUInt64ConvertAllInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L208)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L209)
- [`document\binary\QCBORDecode_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L210)
- [`document\binary\QCBORDecode_GetUInt64InMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L211)
- [`document\binary\QCBORDecode_GetUInt64InMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L212)
- [`document\binary\QCBORDecode_GetURI`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L213) — Декодировать следующий элемент как URI.
- [`document\binary\QCBORDecode_GetURIInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L214)
- [`document\binary\QCBORDecode_GetURIInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L215)
- [`document\binary\QCBORDecode_GetUndefined`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L216) — Декодировать следующий элемент как значение CBOR `undefined`.
- [`document\binary\QCBORDecode_GetUndefinedInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L217)
- [`document\binary\QCBORDecode_GetUndefinedInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L218)
- [`document\binary\QCBORDecode_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L219) — Инициализировать контекст декодера CBOR.
- [`document\binary\QCBORDecode_IsNotWellFormedError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L220) — Проверить, означает ли ошибка некорректную структуру CBOR.
- [`document\binary\QCBORDecode_IsTagged`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L221)
- [`document\binary\QCBORDecode_IsUnrecoverableError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L222) — Проверить, допускает ли ошибка декодирования восстановление.
- [`document\binary\QCBORDecode_PeekNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L224) — Посмотреть следующий элемент без его потребления и без использования внутреннего состояния ошибки.
- [`document\binary\QCBORDecode_Private_EnterBoundedMapOrArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L225)
- [`document\binary\QCBORDecode_Private_ExitBoundedMapOrArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L226)
- [`document\binary\QCBORDecode_Private_GetArrayOrMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L227)
- [`document\binary\QCBORDecode_Private_GetDoubleConvert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L228)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L229)
- [`document\binary\QCBORDecode_Private_GetDoubleConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L230)
- [`document\binary\QCBORDecode_Private_GetInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L231)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L232)
- [`document\binary\QCBORDecode_Private_GetInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L233)
- [`document\binary\QCBORDecode_Private_GetMIME`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L234)
- [`document\binary\QCBORDecode_Private_GetTaggedString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L235)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L236)
- [`document\binary\QCBORDecode_Private_GetTaggedStringInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L237)
- [`document\binary\QCBORDecode_Private_GetUInt64Convert`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L238)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L239)
- [`document\binary\QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L240)
- [`document\binary\QCBORDecode_Private_SearchAndGetArrayOrMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L241)
- [`document\binary\QCBORDecode_RetrieveUndecodedInput`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L242) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\QCBORDecode_Rewind`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L243) — Переместить курсор обхода в начало отображения, массива, CBOR в байтовой строке или входных данных.
- [`document\binary\QCBORDecode_SetCallerConfiguredTagList`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L244)
- [`document\binary\QCBORDecode_SetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L245) — Вручную установить состояние ошибки или пользовательскую ошибку.
- [`document\binary\QCBORDecode_SetMemPool`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L246) — Настроить MemPool для выделения памяти под строки неопределённой длины.
- [`document\binary\QCBORDecode_SetUpAllocator`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L247) — Задать пользовательское средство выделения памяти для строк неопределённой длины.
- [`document\binary\QCBORDecode_Tell`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L248) — Получить текущее смещение курсора обхода во входном CBOR.
- [`document\binary\QCBORDecode_VGetNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L249)
- [`document\binary\QCBORDecode_VGetNextConsume`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L250) — Получить следующий элемент, полностью прочитав его, если это словарь или массив.
- [`document\binary\QCBORDecode_VPeekNext`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L251) — Посмотреть следующий элемент без его потребления.
- [`document\binary\QCBOR_Int64ToInt16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L454)
- [`document\binary\QCBOR_Int64ToInt32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L455) — Безопасно преобразовать `int64_t` в целочисленные типы меньшего размера.
- [`document\binary\QCBOR_Int64ToInt8`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L456)
- [`document\binary\QCBOR_Int64ToUInt16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L457)
- [`document\binary\QCBOR_Int64ToUInt32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L458)
- [`document\binary\QCBOR_Int64ToUInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L459)
- [`document\binary\QCBOR_Int64ToUInt8`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L460)
- [`document\binary\UsefulInputBuf_GetBufferLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L496) — Получить длину входного буфера.
- [`document\binary\UsefulInputBuf_GetByte`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L497) — Прочитать байт из входного буфера.
- [`document\binary\UsefulInputBuf_GetBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L498) — Получить указатель на байты входного буфера.
- [`document\binary\UsefulInputBuf_GetDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L499) — Прочитать `double` из входного буфера.
- [`document\binary\UsefulInputBuf_GetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L500) — Получить состояние ошибки.
- [`document\binary\UsefulInputBuf_GetFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L501) — Прочитать `float` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L502) — Прочитать `uint16_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L503) — Прочитать `uint32_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUint64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L504) — Прочитать `uint64_t` из входного буфера.
- [`document\binary\UsefulInputBuf_GetUsefulBuf`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L505) — Прочитать `UsefulBuf` из входного буфера.
- [`document\binary\UsefulInputBuf_RetrieveUndecodedInput`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L509) — Получить ещё не декодированную часть входного буфера.
- [`document\binary\UsefulOutBuf_GetEndPosition`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L525) — Получить позицию конца данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_GetError`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L526) — Получить текущее состояние ошибки.
- [`document\binary\UsefulOutBuf_GetOutPlace`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L527) — Получить указатель и длину неиспользованной части выходного буфера.
- [`document\binary\apr_base64_decode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L145) — Декодировать строку в обычный текст.
- [`document\binary\apr_base64_decode_binary`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L146) — Декодировать Base64 в двоичные данные.
- [`document\binary\apr_base64_decode_len`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L147) — Получить максимальную длину буфера для декодирования заданной строки в обычный текст.
- [`document\binary\cbor_parser_init_reader`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L87)
- [`document\binary\cbor_value_get_array_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L99)
- [`document\binary\cbor_value_get_boolean`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L100)
- [`document\binary\cbor_value_get_byte_string_chunk`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L101)
- [`document\binary\cbor_value_get_double`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L102)
- [`document\binary\cbor_value_get_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L103)
- [`document\binary\cbor_value_get_half_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L104)
- [`document\binary\cbor_value_get_half_float_as_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L105)
- [`document\binary\cbor_value_get_int`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L106)
- [`document\binary\cbor_value_get_int64`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L107)
- [`document\binary\cbor_value_get_int64_checked`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L108)
- [`document\binary\cbor_value_get_int_checked`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L109)
- [`document\binary\cbor_value_get_map_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L110)
- [`document\binary\cbor_value_get_next_byte`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L111)
- [`document\binary\cbor_value_get_raw_integer`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L112)
- [`document\binary\cbor_value_get_simple_type`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L113)
- [`document\binary\cbor_value_get_string_chunk_size`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L114)
- [`document\binary\cbor_value_get_string_length`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L115)
- [`document\binary\cbor_value_get_tag`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L116)
- [`document\binary\cbor_value_get_text_string_chunk`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L117)
- [`document\binary\cbor_value_get_type`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L118)
- [`document\binary\cbor_value_get_uint64`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L119)
- [`document\binary\cmp_read_array`](../../docs/core_catalog/catalog/archives_cmp.lmx#L90)
- [`document\binary\cmp_read_bin`](../../docs/core_catalog/catalog/archives_cmp.lmx#L91)
- [`document\binary\cmp_read_bin_size`](../../docs/core_catalog/catalog/archives_cmp.lmx#L92)
- [`document\binary\cmp_read_bool`](../../docs/core_catalog/catalog/archives_cmp.lmx#L93)
- [`document\binary\cmp_read_bool_as_u8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L94)
- [`document\binary\cmp_read_char`](../../docs/core_catalog/catalog/archives_cmp.lmx#L95)
- [`document\binary\cmp_read_decimal`](../../docs/core_catalog/catalog/archives_cmp.lmx#L96)
- [`document\binary\cmp_read_double`](../../docs/core_catalog/catalog/archives_cmp.lmx#L97)
- [`document\binary\cmp_read_ext`](../../docs/core_catalog/catalog/archives_cmp.lmx#L98)
- [`document\binary\cmp_read_ext16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L99)
- [`document\binary\cmp_read_ext16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L100)
- [`document\binary\cmp_read_ext32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L101)
- [`document\binary\cmp_read_ext32_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L102)
- [`document\binary\cmp_read_ext8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L103)
- [`document\binary\cmp_read_ext8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L104)
- [`document\binary\cmp_read_ext_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L105)
- [`document\binary\cmp_read_fixext1`](../../docs/core_catalog/catalog/archives_cmp.lmx#L106)
- [`document\binary\cmp_read_fixext16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L107)
- [`document\binary\cmp_read_fixext16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L108)
- [`document\binary\cmp_read_fixext1_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L109)
- [`document\binary\cmp_read_fixext2`](../../docs/core_catalog/catalog/archives_cmp.lmx#L110)
- [`document\binary\cmp_read_fixext2_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L111)
- [`document\binary\cmp_read_fixext4`](../../docs/core_catalog/catalog/archives_cmp.lmx#L112)
- [`document\binary\cmp_read_fixext4_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L113)
- [`document\binary\cmp_read_fixext8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L114)
- [`document\binary\cmp_read_fixext8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L115)
- [`document\binary\cmp_read_float`](../../docs/core_catalog/catalog/archives_cmp.lmx#L116)
- [`document\binary\cmp_read_int`](../../docs/core_catalog/catalog/archives_cmp.lmx#L117)
- [`document\binary\cmp_read_integer`](../../docs/core_catalog/catalog/archives_cmp.lmx#L118)
- [`document\binary\cmp_read_long`](../../docs/core_catalog/catalog/archives_cmp.lmx#L119)
- [`document\binary\cmp_read_map`](../../docs/core_catalog/catalog/archives_cmp.lmx#L120)
- [`document\binary\cmp_read_nfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L121)
- [`document\binary\cmp_read_nil`](../../docs/core_catalog/catalog/archives_cmp.lmx#L122)
- [`document\binary\cmp_read_object`](../../docs/core_catalog/catalog/archives_cmp.lmx#L123)
- [`document\binary\cmp_read_pfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L124)
- [`document\binary\cmp_read_s16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L125)
- [`document\binary\cmp_read_s32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L126)
- [`document\binary\cmp_read_s64`](../../docs/core_catalog/catalog/archives_cmp.lmx#L127)
- [`document\binary\cmp_read_s8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L128)
- [`document\binary\cmp_read_sfix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L129)
- [`document\binary\cmp_read_short`](../../docs/core_catalog/catalog/archives_cmp.lmx#L130)
- [`document\binary\cmp_read_str`](../../docs/core_catalog/catalog/archives_cmp.lmx#L132)
- [`document\binary\cmp_read_str_size`](../../docs/core_catalog/catalog/archives_cmp.lmx#L133)
- [`document\binary\cmp_read_u16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L134)
- [`document\binary\cmp_read_u32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L135)
- [`document\binary\cmp_read_u64`](../../docs/core_catalog/catalog/archives_cmp.lmx#L136)
- [`document\binary\cmp_read_u8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L137)
- [`document\binary\cmp_read_uchar`](../../docs/core_catalog/catalog/archives_cmp.lmx#L138)
- [`document\binary\cmp_read_ufix`](../../docs/core_catalog/catalog/archives_cmp.lmx#L139)
- [`document\binary\cmp_read_uint`](../../docs/core_catalog/catalog/archives_cmp.lmx#L140)
- [`document\binary\cmp_read_uinteger`](../../docs/core_catalog/catalog/archives_cmp.lmx#L141)
- [`document\binary\cmp_read_ulong`](../../docs/core_catalog/catalog/archives_cmp.lmx#L142)
- [`document\binary\cmp_read_ushort`](../../docs/core_catalog/catalog/archives_cmp.lmx#L143)
- [`document\binary\mpack_discard`](../../docs/core_catalog/catalog/archives_mpack.lmx#L108) — Прочитать и отбросить следующий объект.
- [`document\binary\mpack_done_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L109) — Завершить чтение массива.
- [`document\binary\mpack_done_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L110) — Завершить чтение двоичного блока.
- [`document\binary\mpack_done_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L111) — Завершить чтение двоичного блока расширенного типа.
- [`document\binary\mpack_done_map`](../../docs/core_catalog/catalog/archives_mpack.lmx#L112) — Завершить чтение словаря.
- [`document\binary\mpack_done_str`](../../docs/core_catalog/catalog/archives_mpack.lmx#L113) — Завершить чтение строки.
- [`document\binary\mpack_done_type`](../../docs/core_catalog/catalog/archives_mpack.lmx#L114) — Завершить чтение заданного типа.
- [`document\binary\mpack_expect_array`](../../docs/core_catalog/catalog/archives_mpack.lmx#L116) — Прочитать начало массива и вернуть число элементов.
- [`document\binary\mpack_expect_array_alloc_impl`](../../docs/core_catalog/catalog/archives_mpack.lmx#L118)
- [`document\binary\mpack_expect_array_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L119) — Прочитать начало массива точно заданного размера.
- [`document\binary\mpack_expect_array_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L120) — Прочитать начало массива не более чем из max_count элементов и вернуть их число.
- [`document\binary\mpack_expect_array_max_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L121) — Прочитать nil или начало массива не более чем из max_count элементов; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_or_nil`](../../docs/core_catalog/catalog/archives_mpack.lmx#L122) — Прочитать nil или начало массива; вернуть признак массива и число элементов в count.
- [`document\binary\mpack_expect_array_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L124) — Прочитать начало массива с числом элементов в заданном диапазоне и вернуть их число.
- [`document\binary\mpack_expect_bin`](../../docs/core_catalog/catalog/archives_mpack.lmx#L125) — Прочитать начало двоичного блока и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L126) — Прочитать двоичный блок с ограничением максимального размера, выделив память для данных.
- [`document\binary\mpack_expect_bin_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L127) — Прочитать двоичный блок в указанный буфер и вернуть размер в байтах.
- [`document\binary\mpack_expect_bin_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L128) — Прочитать начало двоичного блока и проверить, что размер не превышает заданного числа байтов.
- [`document\binary\mpack_expect_bin_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L129) — Прочитать начало двоичного блока и проверить точное совпадение размера с заданным числом байтов.
- [`document\binary\mpack_expect_bin_size_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L130) — Прочитать двоичный блок точно заданного размера в указанный буфер.
- [`document\binary\mpack_expect_bool`](../../docs/core_catalog/catalog/archives_mpack.lmx#L131)
- [`document\binary\mpack_expect_cstr`](../../docs/core_catalog/catalog/archives_mpack.lmx#L132) — Прочитать строку в указанный буфер, проверить отсутствие NUL внутри и добавить завершающий NUL.
- [`document\binary\mpack_expect_cstr_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L133) — Выделить память и прочитать строку без NUL внутри, добавив завершающий NUL; ограничение размера учитывает этот байт.
- [`document\binary\mpack_expect_cstr_match`](../../docs/core_catalog/catalog/archives_mpack.lmx#L134) — Прочитать строку и проверить точное совпадение с заданной строкой с завершающим NUL.
- [`document\binary\mpack_expect_double`](../../docs/core_catalog/catalog/archives_mpack.lmx#L135) — Прочитать число и вернуть double.
- [`document\binary\mpack_expect_double_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L136) — Прочитать число с проверкой заданного диапазона и вернуть double.
- [`document\binary\mpack_expect_double_strict`](../../docs/core_catalog/catalog/archives_mpack.lmx#L137)
- [`document\binary\mpack_expect_enum`](../../docs/core_catalog/catalog/archives_mpack.lmx#L138) — Прочитать строку из заданного списка и вернуть её индекс.
- [`document\binary\mpack_expect_enum_optional`](../../docs/core_catalog/catalog/archives_mpack.lmx#L139) — Прочитать строку из заданного списка и вернуть её индекс; при отсутствии совпадения вернуть `count`.
- [`document\binary\mpack_expect_ext`](../../docs/core_catalog/catalog/archives_mpack.lmx#L140) — Прочитать начало объекта расширенного типа, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_alloc`](../../docs/core_catalog/catalog/archives_mpack.lmx#L141) — Прочитать данные расширенного типа с ограничением размера, выделить память и записать тип в type.
- [`document\binary\mpack_expect_ext_buf`](../../docs/core_catalog/catalog/archives_mpack.lmx#L142) — Прочитать данные расширенного типа в буфер, вернуть размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L143) — Прочитать начало объекта расширенного типа, проверить ограничение размера в байтах и записать тип в type.
- [`document\binary\mpack_expect_ext_size`](../../docs/core_catalog/catalog/archives_mpack.lmx#L144) — Прочитать начало объекта расширенного типа, проверить точный размер в байтах и записать тип в type.
- [`document\binary\mpack_expect_false`](../../docs/core_catalog/catalog/archives_mpack.lmx#L145) — Прочитать логическое значение; если оно не false, установить mpack_error_type.
- [`document\binary\mpack_expect_float`](../../docs/core_catalog/catalog/archives_mpack.lmx#L146) — Прочитать число и вернуть float.
- [`document\binary\mpack_expect_float_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L147) — Прочитать число с проверкой заданного диапазона и вернуть float.
- [`document\binary\mpack_expect_float_strict`](../../docs/core_catalog/catalog/archives_mpack.lmx#L148)
- [`document\binary\mpack_expect_i16`](../../docs/core_catalog/catalog/archives_mpack.lmx#L149) — Прочитать 16-битное знаковое целое.
- [`document\binary\mpack_expect_i16_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L150) — Прочитать 16-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i16_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L151) — Прочитать 16-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i32`](../../docs/core_catalog/catalog/archives_mpack.lmx#L152) — Прочитать 32-битное знаковое целое.
- [`document\binary\mpack_expect_i32_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L153) — Прочитать 32-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i32_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L154) — Прочитать 32-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i64`](../../docs/core_catalog/catalog/archives_mpack.lmx#L155) — Прочитать 64-битное знаковое целое.
- [`document\binary\mpack_expect_i64_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L156) — Прочитать 64-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i64_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L157) — Прочитать 64-битное знаковое целое с проверкой заданного диапазона.
- [`document\binary\mpack_expect_i8`](../../docs/core_catalog/catalog/archives_mpack.lmx#L158) — Прочитать 8-битное знаковое целое.
- [`document\binary\mpack_expect_i8_max`](../../docs/core_catalog/catalog/archives_mpack.lmx#L159) — Прочитать 8-битное знаковое целое в диапазоне от 0 до max_value.
- [`document\binary\mpack_expect_i8_range`](../../docs/core_catalog/catalog/archives_mpack.lmx#L160) — Прочитать 8-битное знаковое целое с проверкой заданного диапазона.

<a id="example-capi_d5ae757195ca7bc1"></a>
### Пример: `document\binary\QCBORDecode_GetNthTag`

Декодирование CBOR D9 03 E8 01 и получение тега 1000 целочисленного элемента 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_qcbor\capi_d5ae757195ca7bc1(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_pCtx` | Живой `QCBORDecodeContext`, инициализированный для обычного декодирования байтов `0xd9,0x03,0xe8,0x01`, после одного успешного `QCBORDecode_GetNext`. |
| `arg_pItem` | Успешно декодированный `QCBORItem` с целым значением 1 и ещё не обработанным тегом. |
| `arg_uIndex` | `0` — Индекс самого внутреннего сохранённого тега. |

Условия примера:

- Поддержка тегов должна быть включена; проверка собирается без `QCBOR_DISABLE_TAGS`.
- Сохраняйте пару из контекста декодирования и декодированного элемента: большие значения тегов могут разрешаться через состояние, принадлежащее контексту.
- Пример владеет контекстом, элементом и закодированными байтами. После проверки завершите декодирование и освободите настроенный allocator строк.

В проверке примера ожидается: `1000`.

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
