# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Группа: `geo\collision`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx) |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3) | [Каталог](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx) |

## Содержание

- [Координаты и картографические преобразования](#purpose-projection)
- [Пересечения и столкновения](#purpose-intersection)
- [Фигуры и границы](#purpose-shapes)
- [Расстояния, площади и ориентация](#purpose-measures)
- [Контексты и настройки вычислений](#purpose-support)

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

- [`geo\collision\c2Inflate`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L105)
- [`geo\collision\c2Project`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L142)
- [`geo\collision\c2Transform`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L164)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

- [`geo\collision\c2CastRay`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L75)
- [`geo\collision\c2Collide`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L89)
- [`geo\collision\c2Collided`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L90)
- [`geo\collision\c2GJK`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L98)
- [`geo\collision\c2Intersect`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L107)
- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L58)
- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L59) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L60) — Вычислить вектор разделения двух объектов.
- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L62)

<a id="example-capi_6bc0a889cada71cd"></a>
### Пример: `geo\collision\ccdGJKIntersect`

Проверка двух осевых параллелепипедов с полуразмером 1 и центрами (0,0,0), (3,0,0): пересечения нет.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libccd\capi_6bc0a889cada71cd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_obj1` | Живой нативный параллелепипед примера с центром `[0,0,0]` и половинным размером 1. |
| `arg_obj2` | Живой нативный параллелепипед примера с центром `[3,0,0]` и половинным размером 1. |
| `arg_ccd` | `ccd_t`, инициализированный через `CCD_INIT`, с отображениями `support1` и `support2` для этих параллелепипедов, callback центров и `max_iterations = 128`. |

Условия примера:

- Используйте закреплённый профиль `ccd_real_t` двойной точности из геометрического примера.
- Callback опоры немедленно выбирают крайнюю вершину по знаку направления. Они не сохраняют временный указатель направления и не зависят от ответов Message.
- Запрос столкновения заимствует обе фигуры и конфигурацию `ccd`. Пример владеет кодом callback и всеми нативными объектами.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx)

<a id="purpose-shapes"></a>
## Фигуры и границы

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L57)
- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L58)
- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L59)
- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L60)
- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L62)
- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L63)
- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L71)
- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L72)
- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L73)
- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L74)
- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L78)
- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L79)
- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L80)
- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L81)
- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L82)
- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L83)
- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L84)
- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L85)
- [`geo\collision\c2Hull`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L102)
- [`geo\collision\c2MakePoly`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L112)
- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L140)
- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L141)
- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L144)
- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L145)
- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L146)
- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L147)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Пример: `geo\collision\c2CircletoCircle`

Проверка пересечения двух единичных кругов с расстоянием между центрами 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_c2\capi_c7c06695b6a0cf60(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `A` | Значение `c2Circle` с `p = (0, 0)` и `r = 1`. |
| `B` | Значение `c2Circle` с `p = (1, 0)` и `r = 1`. |

В проверке примера ожидается: `1`.

[Пример и проверка результата](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

- [`geo\collision\c2Dot`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L96)
- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L75)
- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L79)
- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L81) — Вычислить скалярное произведение двух векторов.
- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L85)
- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L86)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

- [`geo\collision\c2Absv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L65)
- [`geo\collision\c2Add`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L66)
- [`geo\collision\c2BBVerts`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L68)
- [`geo\collision\c2CCW90`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L69)
- [`geo\collision\c2Clampv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L87)
- [`geo\collision\c2Det2`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L93)
- [`geo\collision\c2Dist`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L94)
- [`geo\collision\c2Div`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L95)
- [`geo\collision\c2Hmax`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L100)
- [`geo\collision\c2Hmin`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L101)
- [`geo\collision\c2Len`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L110)
- [`geo\collision\c2Lerp`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L111)
- [`geo\collision\c2Maxv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L115)
- [`geo\collision\c2Minv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L117)
- [`geo\collision\c2Mulmm`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L118)
- [`geo\collision\c2MulmmT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L119)
- [`geo\collision\c2Mulmv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L120)
- [`geo\collision\c2MulmvT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L121)
- [`geo\collision\c2Mulrr`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L122)
- [`geo\collision\c2MulrrT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L123)
- [`geo\collision\c2Mulrv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L124)
- [`geo\collision\c2MulrvT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L125)
- [`geo\collision\c2Mulvs`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L126)
- [`geo\collision\c2Mulvv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L127)
- [`geo\collision\c2Mulxh`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L128)
- [`geo\collision\c2MulxhT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L129)
- [`geo\collision\c2Mulxv`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L130)
- [`geo\collision\c2MulxvT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L131)
- [`geo\collision\c2Mulxx`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L132)
- [`geo\collision\c2MulxxT`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L133)
- [`geo\collision\c2Neg`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L134)
- [`geo\collision\c2Norm`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L135)
- [`geo\collision\c2Norms`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L136)
- [`geo\collision\c2Origin`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L137)
- [`geo\collision\c2Parallel`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L138)
- [`geo\collision\c2Rot`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L148)
- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L149)
- [`geo\collision\c2RotX`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L150)
- [`geo\collision\c2RotY`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L151)
- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L152)
- [`geo\collision\c2SinCos`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L158)
- [`geo\collision\c2Skew`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L159)
- [`geo\collision\c2Sub`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L161)
- [`geo\collision\c2TOI`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L163)
- [`geo\collision\c2V`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L165)
- [`geo\collision\c2xIdentity`](../../docs/core_catalog/catalog/bundles_extra_cute_c2.lmx#L167)
- [`geo\collision\ccdEq`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L56)
- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L57)
- [`geo\collision\ccdIsZero`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L61)
- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L63) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L64)
- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L65)
- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L66)
- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L67)
- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L68)
- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L69)
- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L70)
- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L71)
- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L72) — Повернуть вектор v кватернионом q.
- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L73)
- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L74)
- [`geo\collision\ccdSign`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L76)
- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L77) — Прибавить координаты вектора w к вектору v: v = v + w.
- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L78)
- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L80)
- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L82)
- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L83)
- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L84) — Нормировать вектор до единичной длины.
- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L87)
- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L88)
- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L89) — Вычесть координаты вектора w из вектора v: v = v − w.
- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L90)
- [`geo\collision\ccdVec3X`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L91)
- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L92)
- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/catalog/text_hash_extra_libccd.lmx#L93)

[Все группы операторов](../operators.ru.md)
