# Кодирование и запись — 1

Кодирование и запись — библиотеки Apache APR, Apache APR-util, CMP, QCBOR и TinyCBOR.

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)

Группа: `document\binary`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| CMP | [Справка](../../docs/core_catalog/bindings/archives_cmp.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_cmp.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_cmp.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| QCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_qcbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_qcbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx) |
| TinyCBOR | [Справка](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_tinycbor.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx) |

<a id="purpose-write"></a>
## Кодирование и запись

- [`document\binary\QCBORDecode_Finish`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L112) — Проверить успешное завершение декодирования.
- [`document\binary\QCBORDecode_PartialFinish`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L223) — Получить число уже прочитанных байтов.
- [`document\binary\QCBOREncode_AddB64Text`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L252)
- [`document\binary\QCBOREncode_AddB64TextToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L253)
- [`document\binary\QCBOREncode_AddB64TextToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L254)
- [`document\binary\QCBOREncode_AddB64URLText`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L255)
- [`document\binary\QCBOREncode_AddB64URLTextToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L256)
- [`document\binary\QCBOREncode_AddB64URLTextToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L257)
- [`document\binary\QCBOREncode_AddBigFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L258)
- [`document\binary\QCBOREncode_AddBigFloatBigNum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L259)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L260)
- [`document\binary\QCBOREncode_AddBigFloatBigNumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L261)
- [`document\binary\QCBOREncode_AddBigFloatToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L262)
- [`document\binary\QCBOREncode_AddBigFloatToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L263)
- [`document\binary\QCBOREncode_AddBinaryUUID`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L264)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L265)
- [`document\binary\QCBOREncode_AddBinaryUUIDToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L266)
- [`document\binary\QCBOREncode_AddBool`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L267) — Добавить логическое значение.
- [`document\binary\QCBOREncode_AddBoolToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L268)
- [`document\binary\QCBOREncode_AddBoolToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L269)
- [`document\binary\QCBOREncode_AddBoolToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L270)
- [`document\binary\QCBOREncode_AddBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L271) — Добавить строку байтов в кодируемые данные.
- [`document\binary\QCBOREncode_AddBytesLenOnly`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L272)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L273)
- [`document\binary\QCBOREncode_AddBytesLenOnlyToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L274)
- [`document\binary\QCBOREncode_AddBytesToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L275)
- [`document\binary\QCBOREncode_AddBytesToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L276)
- [`document\binary\QCBOREncode_AddBytesToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L277)
- [`document\binary\QCBOREncode_AddDateEpoch`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L278)
- [`document\binary\QCBOREncode_AddDateEpochToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L279)
- [`document\binary\QCBOREncode_AddDateEpochToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L280)
- [`document\binary\QCBOREncode_AddDateString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L281)
- [`document\binary\QCBOREncode_AddDateStringToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L282)
- [`document\binary\QCBOREncode_AddDateStringToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L283)
- [`document\binary\QCBOREncode_AddDecimalFraction`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L284)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L285)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L286)
- [`document\binary\QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L287)
- [`document\binary\QCBOREncode_AddDecimalFractionToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L288)
- [`document\binary\QCBOREncode_AddDecimalFractionToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L289)
- [`document\binary\QCBOREncode_AddDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L290) — Добавить число двойной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddDoubleNoPreferred`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L291) — Добавить число двойной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L292)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L293)
- [`document\binary\QCBOREncode_AddDoubleNoPreferredToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L294)
- [`document\binary\QCBOREncode_AddDoubleToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L295)
- [`document\binary\QCBOREncode_AddDoubleToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L296)
- [`document\binary\QCBOREncode_AddDoubleToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L297)
- [`document\binary\QCBOREncode_AddEncoded`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L298) — Добавить байты, уже закодированные в CBOR.
- [`document\binary\QCBOREncode_AddEncodedToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L299)
- [`document\binary\QCBOREncode_AddEncodedToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L300)
- [`document\binary\QCBOREncode_AddEncodedToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L301)
- [`document\binary\QCBOREncode_AddFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L302) — Добавить число одинарной точности с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddFloatNoPreferred`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L303) — Добавить число одинарной точности без выбора предпочтительного кодирования.
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L304)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L305)
- [`document\binary\QCBOREncode_AddFloatNoPreferredToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L306)
- [`document\binary\QCBOREncode_AddFloatToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L307)
- [`document\binary\QCBOREncode_AddFloatToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L308)
- [`document\binary\QCBOREncode_AddFloatToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L309)
- [`document\binary\QCBOREncode_AddInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L310) — Добавить 64-битное целое число со знаком в кодируемые данные.
- [`document\binary\QCBOREncode_AddInt64ToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L311)
- [`document\binary\QCBOREncode_AddInt64ToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L312)
- [`document\binary\QCBOREncode_AddInt64ToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L313)
- [`document\binary\QCBOREncode_AddMIMEData`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L314)
- [`document\binary\QCBOREncode_AddMIMEDataToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L315)
- [`document\binary\QCBOREncode_AddMIMEDataToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L316)
- [`document\binary\QCBOREncode_AddNULL`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L317) — Добавить `NULL` в кодируемые данные.
- [`document\binary\QCBOREncode_AddNULLToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L318)
- [`document\binary\QCBOREncode_AddNULLToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L319)
- [`document\binary\QCBOREncode_AddNULLToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L320)
- [`document\binary\QCBOREncode_AddNegativeBignum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L321)
- [`document\binary\QCBOREncode_AddNegativeBignumToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L322)
- [`document\binary\QCBOREncode_AddNegativeBignumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L323)
- [`document\binary\QCBOREncode_AddPositiveBignum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L324)
- [`document\binary\QCBOREncode_AddPositiveBignumToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L325)
- [`document\binary\QCBOREncode_AddPositiveBignumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L326)
- [`document\binary\QCBOREncode_AddRegex`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L327)
- [`document\binary\QCBOREncode_AddRegexToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L328)
- [`document\binary\QCBOREncode_AddRegexToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L329)
- [`document\binary\QCBOREncode_AddSZString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L330) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddSZStringToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L331)
- [`document\binary\QCBOREncode_AddSZStringToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L332)
- [`document\binary\QCBOREncode_AddSZStringToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L333)
- [`document\binary\QCBOREncode_AddSimple`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L334) — Добавить простое значение.
- [`document\binary\QCBOREncode_AddSimpleToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L335)
- [`document\binary\QCBOREncode_AddSimpleToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L336)
- [`document\binary\QCBOREncode_AddSimpleToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L337)
- [`document\binary\QCBOREncode_AddTB64Text`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L338) — Добавить текст Base64 в кодируемые данные.
- [`document\binary\QCBOREncode_AddTB64TextToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L339)
- [`document\binary\QCBOREncode_AddTB64TextToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L340)
- [`document\binary\QCBOREncode_AddTB64URLText`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L341) — Добавить данные base64url в кодируемые данные.
- [`document\binary\QCBOREncode_AddTB64URLTextToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L342)
- [`document\binary\QCBOREncode_AddTB64URLTextToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L343)
- [`document\binary\QCBOREncode_AddTBigFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L344) — Добавить большое число с плавающей точкой в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBigFloatBigNum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L345) — Добавить большое число с плавающей точкой и мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L346)
- [`document\binary\QCBOREncode_AddTBigFloatBigNumToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L347)
- [`document\binary\QCBOREncode_AddTBigFloatToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L348)
- [`document\binary\QCBOREncode_AddTBigFloatToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L349)
- [`document\binary\QCBOREncode_AddTBinaryUUID`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L350) — Добавить двоичный UUID в кодируемые данные.
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L351)
- [`document\binary\QCBOREncode_AddTBinaryUUIDToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L352)
- [`document\binary\QCBOREncode_AddTDateEpoch`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L353) — Добавить дату, отсчитываемую от эпохи.
- [`document\binary\QCBOREncode_AddTDateEpochToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L354)
- [`document\binary\QCBOREncode_AddTDateEpochToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L355)
- [`document\binary\QCBOREncode_AddTDateString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L356) — Добавить строку даты в формате RFC 3339.
- [`document\binary\QCBOREncode_AddTDateStringToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L357)
- [`document\binary\QCBOREncode_AddTDateStringToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L358)
- [`document\binary\QCBOREncode_AddTDaysEpoch`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L359) — Добавить дату как число дней от эпохи.
- [`document\binary\QCBOREncode_AddTDaysEpochToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L360)
- [`document\binary\QCBOREncode_AddTDaysEpochToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L361)
- [`document\binary\QCBOREncode_AddTDaysString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L362) — Добавить строку даты без времени.
- [`document\binary\QCBOREncode_AddTDaysStringToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L363)
- [`document\binary\QCBOREncode_AddTDaysStringToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L364)
- [`document\binary\QCBOREncode_AddTDecimalFraction`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L365) — Добавить десятичную дробь в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L366) — Добавить десятичную дробь с мантиссой произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L367)
- [`document\binary\QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L368)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L369)
- [`document\binary\QCBOREncode_AddTDecimalFractionToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L370)
- [`document\binary\QCBOREncode_AddTMIMEData`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L371) — Добавить данные в кодировке MIME в кодируемый вывод.
- [`document\binary\QCBOREncode_AddTMIMEDataToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L372)
- [`document\binary\QCBOREncode_AddTMIMEDataToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L373)
- [`document\binary\QCBOREncode_AddTNegativeBignum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L374) — Добавить отрицательное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L375)
- [`document\binary\QCBOREncode_AddTNegativeBignumToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L376)
- [`document\binary\QCBOREncode_AddTPositiveBignum`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L377) — Добавить положительное число произвольной точности в кодируемые данные.
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L378)
- [`document\binary\QCBOREncode_AddTPositiveBignumToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L379)
- [`document\binary\QCBOREncode_AddTRegex`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L380) — Добавить регулярное выражение, совместимое с Perl.
- [`document\binary\QCBOREncode_AddTRegexToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L381)
- [`document\binary\QCBOREncode_AddTRegexToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L382)
- [`document\binary\QCBOREncode_AddTURI`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L383) — Добавить текстовый URI в кодируемые данные.
- [`document\binary\QCBOREncode_AddTURIToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L384)
- [`document\binary\QCBOREncode_AddTURIToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L385)
- [`document\binary\QCBOREncode_AddTag`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L386) — Добавить номер тега.
- [`document\binary\QCBOREncode_AddText`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L387) — Добавить строку UTF-8 в кодируемые данные.
- [`document\binary\QCBOREncode_AddTextToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L388)
- [`document\binary\QCBOREncode_AddTextToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L389)
- [`document\binary\QCBOREncode_AddTextToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L390)
- [`document\binary\QCBOREncode_AddUInt64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L391) — Добавить 64-битное беззнаковое целое число в кодируемые данные.
- [`document\binary\QCBOREncode_AddUInt64ToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L392)
- [`document\binary\QCBOREncode_AddUInt64ToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L393)
- [`document\binary\QCBOREncode_AddUInt64ToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L394)
- [`document\binary\QCBOREncode_AddURI`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L395)
- [`document\binary\QCBOREncode_AddURIToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L396)
- [`document\binary\QCBOREncode_AddURIToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L397)
- [`document\binary\QCBOREncode_AddUndef`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L398) — Добавить `undef` в кодируемые данные.
- [`document\binary\QCBOREncode_AddUndefToMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L399)
- [`document\binary\QCBOREncode_AddUndefToMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L400)
- [`document\binary\QCBOREncode_AddUndefToMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L401)
- [`document\binary\QCBOREncode_BstrWrap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L402) — Начать кодирование CBOR, которое будет помещено в байтовую строку.
- [`document\binary\QCBOREncode_BstrWrapInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L403)
- [`document\binary\QCBOREncode_BstrWrapInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L404)
- [`document\binary\QCBOREncode_BstrWrapInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L405)
- [`document\binary\QCBOREncode_CancelBstrWrap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L406) — Отменить обёртывание в строку байтов.
- [`document\binary\QCBOREncode_CloseArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L407) — Закрыть открытый массив.
- [`document\binary\QCBOREncode_CloseArrayIndefiniteLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L408) — Закрыть открытый массив неопределённой длины.
- [`document\binary\QCBOREncode_CloseBstrWrap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L409)
- [`document\binary\QCBOREncode_CloseBstrWrap2`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L410) — Закрыть обёртывающую строку байтов `bstr`.
- [`document\binary\QCBOREncode_CloseBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L411) — Завершить строку байтов, записанную непосредственно в кодируемые данные.
- [`document\binary\QCBOREncode_CloseMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L412) — Закрыть открытый словарь.
- [`document\binary\QCBOREncode_CloseMapIndefiniteLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L413) — Закрыть открытый словарь неопределённой длины.
- [`document\binary\QCBOREncode_EncodeHead`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L414) — Закодировать заголовок элемента данных CBOR.
- [`document\binary\QCBOREncode_Finish`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L415) — Получить результат кодирования.
- [`document\binary\QCBOREncode_FinishGetSize`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L416) — Получить размер закодированного CBOR и состояние ошибки.
- [`document\binary\QCBOREncode_GetErrorState`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L417) — Получить состояние ошибки кодирования.
- [`document\binary\QCBOREncode_Init`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L418)
- [`document\binary\QCBOREncode_IsBufferNULL`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L419) — Проверить, равен ли NULL указатель на выходной буфер.
- [`document\binary\QCBOREncode_OpenArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L420) — Начать добавление элементов в массив.
- [`document\binary\QCBOREncode_OpenArrayInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L421)
- [`document\binary\QCBOREncode_OpenArrayInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L422)
- [`document\binary\QCBOREncode_OpenArrayInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L423)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L424) — Начать добавление элементов в массив неопределённой длины.
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L425)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L426)
- [`document\binary\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L427)
- [`document\binary\QCBOREncode_OpenBytes`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L428) — Подготовить запись байтовой строки непосредственно в кодируемый вывод.
- [`document\binary\QCBOREncode_OpenBytesInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L429)
- [`document\binary\QCBOREncode_OpenBytesInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L430)
- [`document\binary\QCBOREncode_OpenMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L431) — Начать добавление элементов в отображение.
- [`document\binary\QCBOREncode_OpenMapInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L432)
- [`document\binary\QCBOREncode_OpenMapInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L433)
- [`document\binary\QCBOREncode_OpenMapInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L434)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L435) — Начать добавление элементов в отображение неопределённой длины.
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMap`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L436)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapN`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L437)
- [`document\binary\QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L438)
- [`document\binary\QCBOREncode_Private_AddBuffer`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L439)
- [`document\binary\QCBOREncode_Private_AddExpMantissa`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L440)
- [`document\binary\QCBOREncode_Private_AddPreferredDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L441)
- [`document\binary\QCBOREncode_Private_AddPreferredFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L442)
- [`document\binary\QCBOREncode_Private_AddType7`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L443)
- [`document\binary\QCBOREncode_Private_AppendCBORHead`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L444)
- [`document\binary\QCBOREncode_Private_CloseMapOrArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L445)
- [`document\binary\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L446)
- [`document\binary\QCBOREncode_Private_OpenMapOrArray`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L447)
- [`document\binary\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L448)
- [`document\binary\QCBOREncode_RetrieveOutputStorage`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L449) — Получить буфер, переданный в QCBOREncode_Init().
- [`document\binary\QCBOREncode_SubString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L450) — Получить фрагмент закодированного CBOR для криптографического хеширования.
- [`document\binary\QCBOREncode_Tell`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L451) — Получить текущую границу закодированных данных.
- [`document\binary\UsefulOutBuf_AppendByte`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L514) — Добавить байт в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendData`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L515) — Добавить байты в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L516) — Добавить `double` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L517) — Добавить `float` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L518) — Добавить строку с завершающим нулём в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L519) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L520) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUint64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L521) — Добавить целое число в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AppendUsefulBuf`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L522) — Добавить `UsefulBuf` в `UsefulOutBuf`.
- [`document\binary\UsefulOutBuf_AtStart`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L523) — Проверить, добавлены ли данные в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertByte`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L529) — Вставить байт в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertData`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L530) — Вставить буфер данных в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertDouble`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L531) — Вставить значение double в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertFloat`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L532) — Вставить значение float в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertString`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L533) — Вставить строку с завершающим NUL в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint16`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L534) — Вставить 16-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint32`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L535) — Вставить 32-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUint64`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L536) — Вставить 64-битное целое число в UsefulOutBuf.
- [`document\binary\UsefulOutBuf_InsertUsefulBuf`](../../docs/core_catalog/catalog/storage_extra_qcbor.lmx#L537) — Вставить байты в UsefulOutBuf.
- [`document\binary\apr_base64_encode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L148) — Закодировать текстовую строку в base64.
- [`document\binary\apr_base64_encode_binary`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L149) — Закодировать двоичные данные в Base64.
- [`document\binary\apr_base64_encode_len`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L150) — Получить длину закодированной строки по длине исходной.
- [`document\binary\apr_decode_base16`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L308) — Декодировать base16 в текст.
- [`document\binary\apr_decode_base16_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L309) — Декодировать base16 в двоичные данные.
- [`document\binary\apr_decode_base32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L310) — Декодировать base32 или base32hex с заполнением или без него в текст.
- [`document\binary\apr_decode_base32_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L311) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные.
- [`document\binary\apr_decode_base64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L312) — Декодировать base64 или base64url с заполнением или без него в текст.
- [`document\binary\apr_decode_base64_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L313) — Декодировать base64 или base64url с заполнением или без него в двоичные данные.
- [`document\binary\apr_encode_base16`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L325) — Закодировать текст в base16.
- [`document\binary\apr_encode_base16_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L326) — Закодировать двоичные данные в base16.
- [`document\binary\apr_encode_base32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L327) — Закодировать текст в base32.
- [`document\binary\apr_encode_base32_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L328) — Закодировать двоичные данные в base32.
- [`document\binary\apr_encode_base64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L329) — Закодировать текст в base64.
- [`document\binary\apr_encode_base64_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L330) — Закодировать двоичные данные в base64.
- [`document\binary\apr_pdecode_base16`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L528) — Декодировать base16 и вернуть результат из пула.
- [`document\binary\apr_pdecode_base16_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L529) — Декодировать base16 в двоичные данные и вернуть результат из пула.
- [`document\binary\apr_pdecode_base32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L530) — Декодировать base32 или base32hex с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\apr_pdecode_base32_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L531) — Декодировать base32 или base32hex с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\apr_pdecode_base64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L532) — Декодировать base64 или base64url с заполнением или без него в текст и вернуть результат из пула.
- [`document\binary\apr_pdecode_base64_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L533) — Декодировать base64 или base64url с заполнением или без него в двоичные данные и вернуть результат из пула.
- [`document\binary\apr_pencode_base16`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L534) — Закодировать текст в base16 и вернуть результат из пула.
- [`document\binary\apr_pencode_base16_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L535) — Закодировать двоичные данные в base16 и вернуть результат из пула.
- [`document\binary\apr_pencode_base32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L536) — Закодировать текст в base32 и вернуть результат из пула.
- [`document\binary\apr_pencode_base32_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L537) — Закодировать двоичные данные в base32 и вернуть результат из пула.
- [`document\binary\apr_pencode_base64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L538) — Закодировать текст в base64 и вернуть результат из пула.
- [`document\binary\apr_pencode_base64_binary`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L539) — Закодировать двоичные данные в base64 и вернуть результат из пула.
- [`document\binary\cbor_encode_boolean`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L60)
- [`document\binary\cbor_encode_byte_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L61)
- [`document\binary\cbor_encode_double`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L62)
- [`document\binary\cbor_encode_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L63)
- [`document\binary\cbor_encode_float_as_half_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L64)
- [`document\binary\cbor_encode_floating_point`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L65)
- [`document\binary\cbor_encode_half_float`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L66)
- [`document\binary\cbor_encode_int`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L67)
- [`document\binary\cbor_encode_negative_int`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L68)
- [`document\binary\cbor_encode_null`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L69)
- [`document\binary\cbor_encode_raw`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L70)
- [`document\binary\cbor_encode_simple_value`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L71)
- [`document\binary\cbor_encode_tag`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L72)
- [`document\binary\cbor_encode_text_string`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L73)
- [`document\binary\cbor_encode_text_stringz`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L74)
- [`document\binary\cbor_encode_uint`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L75)
- [`document\binary\cbor_encode_undefined`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L76)
- [`document\binary\cbor_encoder_close_container`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L77)
- [`document\binary\cbor_encoder_close_container_checked`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L78)
- [`document\binary\cbor_encoder_create_array`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L79)
- [`document\binary\cbor_encoder_create_map`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L80)
- [`document\binary\cbor_encoder_get_buffer_size`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L81)
- [`document\binary\cbor_encoder_get_extra_bytes_needed`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L82)
- [`document\binary\cbor_encoder_init`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L83)
- [`document\binary\cbor_encoder_init_writer`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L84)
- [`document\binary\cbor_value_finish_string_iteration`](../../docs/core_catalog/catalog/storage_extra_tinycbor.lmx#L98)
- [`document\binary\cmp_write_array`](../../docs/core_catalog/catalog/archives_cmp.lmx#L152)
- [`document\binary\cmp_write_array16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L153)
- [`document\binary\cmp_write_array32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L154)
- [`document\binary\cmp_write_bin`](../../docs/core_catalog/catalog/archives_cmp.lmx#L155)
- [`document\binary\cmp_write_bin16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L156)
- [`document\binary\cmp_write_bin16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L157)
- [`document\binary\cmp_write_bin32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L158)
- [`document\binary\cmp_write_bin32_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L159)
- [`document\binary\cmp_write_bin8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L160)
- [`document\binary\cmp_write_bin8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L161)
- [`document\binary\cmp_write_bin_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L162)
- [`document\binary\cmp_write_bool`](../../docs/core_catalog/catalog/archives_cmp.lmx#L163)
- [`document\binary\cmp_write_decimal`](../../docs/core_catalog/catalog/archives_cmp.lmx#L164)
- [`document\binary\cmp_write_double`](../../docs/core_catalog/catalog/archives_cmp.lmx#L165)
- [`document\binary\cmp_write_ext`](../../docs/core_catalog/catalog/archives_cmp.lmx#L166)
- [`document\binary\cmp_write_ext16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L167)
- [`document\binary\cmp_write_ext16_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L168)
- [`document\binary\cmp_write_ext32`](../../docs/core_catalog/catalog/archives_cmp.lmx#L169)
- [`document\binary\cmp_write_ext32_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L170)
- [`document\binary\cmp_write_ext8`](../../docs/core_catalog/catalog/archives_cmp.lmx#L171)
- [`document\binary\cmp_write_ext8_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L172)
- [`document\binary\cmp_write_ext_marker`](../../docs/core_catalog/catalog/archives_cmp.lmx#L173)
- [`document\binary\cmp_write_false`](../../docs/core_catalog/catalog/archives_cmp.lmx#L174)
- [`document\binary\cmp_write_fixarray`](../../docs/core_catalog/catalog/archives_cmp.lmx#L175)
- [`document\binary\cmp_write_fixext1`](../../docs/core_catalog/catalog/archives_cmp.lmx#L176)
- [`document\binary\cmp_write_fixext16`](../../docs/core_catalog/catalog/archives_cmp.lmx#L177)

<a id="example-capi_4995926417c4fdcd"></a>
### Пример: `document\binary\apr_base64_encode_len`

Вычисление выходной ёмкости для кодирования трёх байтов в Base64.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr_util\capi_4995926417c4fdcd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_len` | `3` — Длина входа в байтах без завершающего NUL исходной строки. |

Условия примера:

- Результат включает завершающий NUL: три байта дают четыре символа Base64 и один завершающий символ.

В проверке примера ожидается: `5`.

[Пример и проверка результата](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx)

<a id="example-capi_b4614a8ac8da2f6c"></a>
### Пример: `document\binary\cbor_encoder_get_buffer_size`

Кодирование беззнакового целого 24 и измерение полученных двух байтов CBOR.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_tinycbor\capi_b4614a8ac8da2f6c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_encoder` | `CborEncoder`, инициализированный с восьмибайтовым назначением и `flags = 0`, после успешного `cbor_encode_uint` для 24. |
| `arg_buffer` | Тот же указатель исходного буфера, который передавался в `cbor_encoder_init`. |

Условия примера:

- Перед запросом размера буфера проверьте, что `cbor_encode_uint` вернул `CborNoError`; переполнения назначения быть не должно.
- Буфер остаётся во владении вызывающего. Кодировщик и исходный указатель буфера должны относиться к одной живой области памяти.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_tinycbor.help.lmx)

[Все группы операторов](../operators.ru.md) · [Бинарные форматы данных](document-binary.ru.md)
