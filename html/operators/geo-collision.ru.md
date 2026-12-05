# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L1353) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L261)
- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L598)
- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L62)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | Двумерные фигуры cute_c2, их типы и преобразования в общее пространство. |
| `obj1`, `obj2`, `ccd` | Трёхмерные объекты libccd и настройки с callback support-функций. |
| `out`, `m`, `outA`, `outB` | Результат столкновения, manifold или ближайшие точки на фигурах. |
| `use_radius`, `iterations`, `cache` | Учитывать радиусы оболочки, место для числа итераций и повторно используемый cache GJK. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L213)
- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L331)
- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L347)
- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L301)
- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L101)
- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1563)
- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1583) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1601) — Вычислить вектор разделения двух объектов.
- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1568)

<a id="example-capi_6bc0a889cada71cd"></a>
### Пример: `geo\collision\ccdGJKIntersect`

Проверка двух осевых параллелепипедов с полуразмером 1 и центрами (0,0,0), (3,0,0): пересечения нет.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\collision\libccd\prepared\ccdGJKIntersect(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L70)


<a id="purpose-shapes"></a>
## Фигуры и границы

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B` | Пара двумерных фигур: circle, capsule, AABB или polygon согласно имени метода. |
| `ax`, `bx`, `bx_ptr` | Преобразования фигур в общее пространство. |
| `m`, `out` | Места для manifold либо результата пересечения. |
| `verts`, `count`, `p` | Массив двумерных вершин, их число и строящийся polygon. |

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L374)
- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L114)
- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L379)
- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L119)
- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L226)
- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L175)
- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L384)
- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L124)
- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L231)
- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L180)
- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L389)
- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L129)
- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L394)
- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L134)
- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L399)
- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L139)
- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L236)
- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L185)
- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L248)
- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L662)
- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L627)
- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L641)
- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L151)
- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L156)
- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L161)
- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L198)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Пример: `geo\collision\c2CircletoCircle`

Проверка пересечения двух единичных кругов с расстоянием между центрами 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\collision\cute_c2\prepared\c2CircletoCircle(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `A` | Значение `c2Circle` с `p = (0, 0)` и `r = 1`. |
| `B` | Значение `c2Circle` с `p = (1, 0)` и `r = 1`. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L64)


<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Запрос расстояния находит ближайшие точки; raycast ищет пересечение луча с фигурой. Направление, длина луча и преобразования фигур передаются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Точка и концы отрезка/вершины треугольника для вычисления расстояния. |
| `witness` | Место для ближайшей точки на фигуре. |
| `q`, `angle`, `axis` | Кватернион, угол в радианах и ось поворота для установки/чтения ориентации. |

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L470)
- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1413)
- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1511)
- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1484) — Вычислить скалярное произведение двух векторов.
- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1468)
- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1455)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L409)
- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L460)
- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L652)
- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L414)
- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L572)
- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L465)
- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L593)
- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L46)
- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L419)
- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L424)
- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L429)
- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L87)
- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L475)
- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L480)
- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L485)
- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L490)
- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L495)
- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L500)
- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L505)
- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L510)
- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L515)
- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L520)
- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L51)
- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L525)
- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L530)
- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L535)
- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L540)
- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L545)
- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L550)
- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L555)
- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L434)
- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L439)
- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L314)
- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L582)
- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L75)
- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L10)
- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L357)
- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L608)
- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L613)
- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L444)
- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L34)
- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L449)
- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L560)
- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L280)
- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L21)
- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L362)
- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1425)
- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1551)
- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1435)
- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1588) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1534)
- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1611)
- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1539)
- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1616)
- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1621)
- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1649)
- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1638)
- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1626)
- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1685) — Повернуть вектор v кватернионом q.
- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1371)
- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1386)
- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1440)
- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1696) — Прибавить координаты вектора w к вектору v: v = v + w.
- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1701)
- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1479)
- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1489)
- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1659)
- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1499) — Нормировать вектор до единичной длины.
- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1360)
- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1400)
- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1706) — Вычесть координаты вектора w из вектора v: v = v − w.
- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1523)
- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1664)
- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1669)
- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1674)

[Все группы операторов](../operators.ru.md)
