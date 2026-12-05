# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `shape`, `type`, `skin_factor` | Двумерная фигура, её тип и величина расширения границы. |
| `p`, `h`, `radians` | Положение, преобразование или угол в радианах для построения координатного преобразования. |

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1213)
- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1609)
- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1797)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | Двумерные фигуры cute_c2, их типы и преобразования в общее пространство. |
| `obj1`, `obj2`, `ccd` | Трёхмерные объекты libccd и настройки с callback support-функций. |
| `out`, `m`, `outA`, `outB` | Результат столкновения, manifold или ближайшие точки на фигурах. |
| `use_radius`, `iterations`, `cache` | Учитывать радиусы оболочки, место для числа итераций и повторно используемый cache GJK. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L927)
- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1067)
- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1085)
- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1154)
- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1227)
- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L378)
- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L392) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L409) — Вычислить вектор разделения двух объектов.
- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L436)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B` | Пара двумерных фигур: circle, capsule, AABB или polygon согласно имени метода. |
| `ax`, `bx`, `bx_ptr` | Преобразования фигур в общее пространство. |
| `m`, `out` | Места для manifold либо результата пересечения. |
| `verts`, `count`, `p` | Массив двумерных вершин, их число и строящийся polygon. |

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L738)
- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L751)
- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L765)
- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L778)
- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L792)
- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L806)
- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L871)
- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L884)
- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L898)
- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L912)
- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L943)
- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L956)
- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L970)
- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L983)
- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L997)
- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1010)
- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1024)
- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1038)
- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1200)
- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1268)
- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1578)
- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1593)
- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1622)
- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1636)
- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1650)
- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1664)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Точка и концы отрезка/вершины треугольника для вычисления расстояния. |
| `witness` | Место для ближайшей точки на фигуре. |
| `q`, `angle`, `axis` | Кватернион, угол в радианах и ось поворота для установки/чтения ориентации. |

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1141)
- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L610)
- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L662)
- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L689) — Вычислить скалярное произведение двух векторов.
- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L739)
- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L754)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L821)
- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L833)
- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L846)
- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L859)
- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1053)
- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1102)
- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1115)
- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1128)
- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1176)
- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1188)
- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1242)
- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1254)
- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1280)
- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1293)
- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1306)
- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1319)
- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1332)
- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1345)
- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1358)
- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1371)
- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1384)
- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1397)
- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1410)
- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1423)
- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1436)
- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1449)
- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1462)
- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1475)
- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1488)
- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1501)
- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1514)
- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1526)
- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1538)
- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1552)
- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1564)
- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1679)
- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1691)
- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1702)
- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1714)
- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1726)
- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1738)
- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1752)
- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1764)
- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1777)
- [`geo\collision\c2V`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1810)
- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1823)
- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L351)
- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L364)
- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L424)
- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L450) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L467)
- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L480)
- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L492)
- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L505)
- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L517)
- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L529)
- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L542)
- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L556)
- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L568) — Повернуть вектор v кватернионом q.
- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L581)
- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L594)
- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L624)
- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L636) — Прибавить координаты вектора w к вектору v: v = v + w.
- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L649)
- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L676)
- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L702)
- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L715)
- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L727) — Нормировать вектор до единичной длины.
- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L770)
- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L783)
- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L798) — Вычесть координаты вектора w из вектора v: v = v − w.
- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L811)
- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L825)
- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L837)
- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L849)

[Все группы операторов](../operators.ru.md)
