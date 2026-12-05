# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Группа: `geo\collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

## Содержание

- [Координаты и картографические преобразования](#purpose-projection)
- [Пересечения и столкновения](#purpose-intersection)
- [Фигуры и границы](#purpose-shapes)
- [Расстояния, площади и ориентация](#purpose-measures)
- [Контексты и настройки вычислений](#purpose-support)

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

Вспомогательные операции переводят точки и направления между локальными системами объектов. Для проверки нескольких пар можно повторно использовать подготовленные преобразования.

- `geo\collision\c2Inflate`
- `geo\collision\c2Project`
- `geo\collision\c2Transform`

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

- `geo\collision\c2CastRay`
- `geo\collision\c2Collide`
- `geo\collision\c2Collided`
- `geo\collision\c2GJK`
- `geo\collision\c2Intersect`
- `geo\collision\ccdGJKIntersect`
- `geo\collision\ccdGJKPenetration` — Вычислить проникновение obj2 в obj1.
- `geo\collision\ccdGJKSeparate` — Вычислить вектор разделения двух объектов.
- `geo\collision\ccdMPRIntersect`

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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L69)


<a id="purpose-shapes"></a>
## Фигуры и границы

- `geo\collision\c2AABBtoAABB`
- `geo\collision\c2AABBtoAABBManifold`
- `geo\collision\c2AABBtoCapsule`
- `geo\collision\c2AABBtoCapsuleManifold`
- `geo\collision\c2AABBtoPoly`
- `geo\collision\c2AABBtoPolyManifold`
- `geo\collision\c2CapsuletoCapsule`
- `geo\collision\c2CapsuletoCapsuleManifold`
- `geo\collision\c2CapsuletoPoly`
- `geo\collision\c2CapsuletoPolyManifold`
- `geo\collision\c2CircletoAABB`
- `geo\collision\c2CircletoAABBManifold`
- `geo\collision\c2CircletoCapsule`
- `geo\collision\c2CircletoCapsuleManifold`
- `geo\collision\c2CircletoCircle`
- `geo\collision\c2CircletoCircleManifold`
- `geo\collision\c2CircletoPoly`
- `geo\collision\c2CircletoPolyManifold`
- `geo\collision\c2Hull`
- `geo\collision\c2MakePoly`
- `geo\collision\c2PolytoPoly`
- `geo\collision\c2PolytoPolyManifold`
- `geo\collision\c2RaytoAABB`
- `geo\collision\c2RaytoCapsule`
- `geo\collision\c2RaytoCircle`
- `geo\collision\c2RaytoPoly`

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

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L63)


<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Запрос расстояния находит ближайшие точки; raycast ищет пересечение луча с фигурой. Направление, длина луча и преобразования фигур передаются явно.

- `geo\collision\c2Dot`
- `geo\collision\ccdQuatSetAngleAxis`
- `geo\collision\ccdVec3Cross`
- `geo\collision\ccdVec3Dot` — Вычислить скалярное произведение двух векторов.
- `geo\collision\ccdVec3PointSegmentDist2`
- `geo\collision\ccdVec3PointTriDist2`

<a id="purpose-support"></a>
## Контексты и настройки вычислений

- `geo\collision\c2Absv`
- `geo\collision\c2Add`
- `geo\collision\c2BBVerts`
- `geo\collision\c2CCW90`
- `geo\collision\c2Clampv`
- `geo\collision\c2Det2`
- `geo\collision\c2Dist`
- `geo\collision\c2Div`
- `geo\collision\c2Hmax`
- `geo\collision\c2Hmin`
- `geo\collision\c2Len`
- `geo\collision\c2Lerp`
- `geo\collision\c2Maxv`
- `geo\collision\c2Minv`
- `geo\collision\c2Mulmm`
- `geo\collision\c2MulmmT`
- `geo\collision\c2Mulmv`
- `geo\collision\c2MulmvT`
- `geo\collision\c2Mulrr`
- `geo\collision\c2MulrrT`
- `geo\collision\c2Mulrv`
- `geo\collision\c2MulrvT`
- `geo\collision\c2Mulvs`
- `geo\collision\c2Mulvv`
- `geo\collision\c2Mulxh`
- `geo\collision\c2MulxhT`
- `geo\collision\c2Mulxv`
- `geo\collision\c2MulxvT`
- `geo\collision\c2Mulxx`
- `geo\collision\c2MulxxT`
- `geo\collision\c2Neg`
- `geo\collision\c2Norm`
- `geo\collision\c2Norms`
- `geo\collision\c2Origin`
- `geo\collision\c2Parallel`
- `geo\collision\c2Rot`
- `geo\collision\c2RotIdentity`
- `geo\collision\c2RotX`
- `geo\collision\c2RotY`
- `geo\collision\c2SafeNorm`
- `geo\collision\c2SinCos`
- `geo\collision\c2Skew`
- `geo\collision\c2Sub`
- `geo\collision\c2TOI`
- `geo\collision\c2V`
- `geo\collision\c2xIdentity`
- `geo\collision\ccdEq`
- `geo\collision\ccdFirstDirDefault`
- `geo\collision\ccdIsZero`
- `geo\collision\ccdMPRPenetration` — Вычислить проникновение obj2 в obj1.
- `geo\collision\ccdQuatCopy`
- `geo\collision\ccdQuatInvert`
- `geo\collision\ccdQuatInvert2`
- `geo\collision\ccdQuatLen`
- `geo\collision\ccdQuatLen2`
- `geo\collision\ccdQuatMul`
- `geo\collision\ccdQuatMul2`
- `geo\collision\ccdQuatNormalize`
- `geo\collision\ccdQuatRotVec` — Повернуть вектор v кватернионом q.
- `geo\collision\ccdQuatScale`
- `geo\collision\ccdQuatSet`
- `geo\collision\ccdSign`
- `geo\collision\ccdVec3Add` — Прибавить координаты вектора w к вектору v: v = v + w.
- `geo\collision\ccdVec3Copy`
- `geo\collision\ccdVec3Dist2`
- `geo\collision\ccdVec3Eq`
- `geo\collision\ccdVec3Len2`
- `geo\collision\ccdVec3Normalize` — Нормировать вектор до единичной длины.
- `geo\collision\ccdVec3Scale`
- `geo\collision\ccdVec3Set`
- `geo\collision\ccdVec3Sub` — Вычесть координаты вектора w из вектора v: v = v − w.
- `geo\collision\ccdVec3Sub2`
- `geo\collision\ccdVec3X`
- `geo\collision\ccdVec3Y`
- `geo\collision\ccdVec3Z`

[Все группы операторов](../operators.ru.md)
