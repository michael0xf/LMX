# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L7) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L1518) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L2319)
- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L2349)
- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L2363)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | Двумерные фигуры cute_c2, их типы и преобразования в общее пространство. |
| `obj1`, `obj2`, `ccd` | Трёхмерные объекты libccd и настройки с callback support-функций. |
| `out`, `m`, `outA`, `outB` | Результат столкновения, manifold или ближайшие точки на фигурах. |
| `use_radius`, `iterations`, `cache` | Учитывать радиусы оболочки, место для числа итераций и повторно используемый cache GJK. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L2299)
- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L2309)
- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L2310)
- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L2315)
- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L2320)
- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L2368)
- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L2369) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L2370) — Вычислить вектор разделения двух объектов.
- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L2372)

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

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L2285)
- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L2286)
- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2287)
- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2288)
- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2289)
- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2290)
- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2295)
- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2296)
- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2297)
- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2298)
- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L2300)
- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L2301)
- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2302)
- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2303)
- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L2304)
- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2305)
- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2306)
- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2307)
- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L2318)
- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L2323)
- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2347)
- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2348)
- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L2350)
- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2351)
- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L2352)
- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2353)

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

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L2314)
- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L2385)
- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L2389)
- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L2391) — Вычислить скалярное произведение двух векторов.
- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L2395)
- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L2396)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L2291)
- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L2292)
- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L2293)
- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L2294)
- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L2308)
- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L2311)
- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L2312)
- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L2313)
- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L2316)
- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L2317)
- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L2321)
- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L2322)
- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L2324)
- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L2325)
- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L2326)
- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L2327)
- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L2328)
- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L2329)
- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L2330)
- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L2331)
- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L2332)
- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L2333)
- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L2334)
- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L2335)
- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L2336)
- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L2337)
- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L2338)
- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L2339)
- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L2340)
- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L2341)
- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L2342)
- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L2343)
- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L2344)
- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L2345)
- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L2346)
- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L2354)
- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L2355)
- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L2356)
- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L2357)
- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L2358)
- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L2359)
- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L2360)
- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L2361)
- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L2362)
- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L2364)
- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L2365)
- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L2366)
- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L2367)
- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L2371)
- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L2373) — Вычислить проникновение obj2 в obj1.
- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L2374)
- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L2375)
- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L2376)
- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L2377)
- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L2378)
- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L2379)
- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L2380)
- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L2381)
- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L2382) — Повернуть вектор v кватернионом q.
- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L2383)
- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L2384)
- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L2386)
- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L2387) — Прибавить координаты вектора w к вектору v: v = v + w.
- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L2388)
- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L2390)
- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L2392)
- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L2393)
- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L2394) — Нормировать вектор до единичной длины.
- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L2397)
- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L2398)
- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L2399) — Вычесть координаты вектора w из вектора v: v = v − w.
- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L2400)
- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L2401)
- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L2402)
- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L2403)

[Все группы операторов](../operators.ru.md)
