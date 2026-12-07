# Пересечения и столкновения

Пересечения и столкновения — библиотеки cute_c2 и libccd.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\collision`.

Для проверки столкновения задайте геометрию и преобразование каждого объекта. Двумерные примитивы можно проверять непосредственно; GJK и MPR используют методы приложения, возвращающие опорную точку выпуклого тела в заданном направлении.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_c2 | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L12) | Двумерные проверки столкновений, контактные данные и расстояния между простыми выпуклыми фигурами. |
| libccd | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L1098) | Обнаружение столкновений выпуклых фигур через опорные функции приложения и алгоритмы GJK или MPR. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L888)

  Надувание формы.

  **Форма вызова [`c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L888):**

  ```lm2
  geo\collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L401) · [cute_c2.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_eadfeede3e68a243).

- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L566)

  **Форма вызова [`c2Project`](../../docs/core_catalog/bindings/geo.lm2#L566):**

  ```lm2
  geo\collision\cute_c2\c2Project(input_h input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L516)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6ae29fa33ad71b6d).

- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L685)

  **Форма вызова [`c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L685):**

  ```lm2
  geo\collision\cute_c2\c2Transform(input_p input_radians)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a57e3a1f847aca53).

<a id="purpose-intersection"></a>
## Пересечения и столкновения

Проверка пересечения возвращает факт контакта. Запрос контактного многообразия или глубины проникновения дополнительно вычисляет данные для разрешения столкновения.

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | Двумерные фигуры cute_c2, их типы и преобразования в общее пространство. |
| `obj1`, `obj2`, `ccd` | Трёхмерные объекты libccd и настройки с callback support-функций. |
| `out`, `m`, `outA`, `outB` | Результат столкновения, manifold или ближайшие точки на фигурах. |
| `use_radius`, `iterations`, `cache` | Учитывать радиусы оболочки, место для числа итераций и повторно используемый cache GJK. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L554)

  **Форма вызова [`c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L554):**

  ```lm2
  geo\collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_055bc5d59d206cf4).

- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L837)

  **Форма вызова [`c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L837):**

  ```lm2
  geo\collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4d9fc477aaf8834d).

- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L861)

  Общие процедуры обнаружения коллизий, полезные для игр, которые хотят использовать некоторый полиморфизм для написания более общего кода. Внутренне вызывает различные вышеуказанные function. Для AABB/кругов/капсул ax и bx игнорируются. Для полигонов ax и bx могут определять трансформации модели в мир (только для полигонов) или быть NULL для тождественных преобразований.

  **Форма вызова [`c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L861):**

  ```lm2
  geo\collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L423) · [cute_c2.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2a2e753ef9aa55f9).

- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L789)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L789):**

  ```lm2
  geo\collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L342) · [cute_c2.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ceb1872dc84d7b0).

- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L656)

  **Форма вызова [`c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L656):**

  ```lm2
  geo\collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b021649bf645ab0c).

- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1265)

  Возвращает true, если интересуют два заданных object.

  **Форма вызова [`ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1265):**

  ```lm2
  geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccd.h:93](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L93) · [ccd.h:96](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_6bc0a889cada71cd).

- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1315)

  Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1315):**

  ```lm2
  geo\collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccd.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L110) · [ccd.h:124](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_644b2984617de276).

- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1292)

  Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

  **Форма вызова [`ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1292):**

  ```lm2
  geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccd.h:99](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L99) · [ccd.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_0eed090aaae55860).

- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1273)

  Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

  **Форма вызова [`ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1273):**

  ```lm2
  geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccd.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L128) · [ccd.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb31df8d0febb52).

<a id="example-capi_6bc0a889cada71cd"></a>
### Шаблон вызова: `geo\collision\ccdGJKIntersect`

Проверка двух осевых параллелепипедов с полуразмером 1 и центрами (0,0,0), (3,0,0): пересечения нет.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_text_hash_extra_libccd_readonly_void_42ce094fb7: obj1
        c.lmx_text_hash_extra_libccd_readonly_void_42ce094fb7: obj2
        c.lmx_text_hash_extra_libccd_readonly_ccd_t_fddb32579d: ccd
        return: int
        run:
            return: geo\collision\ccdGJKIntersect(obj1 obj2 ccd)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `obj1` | A live native box fixture with center [0,0,0] and half extent 1. |
| `obj2` | A live native box fixture with center [3,0,0] and half extent 1. |
| `ccd` | A ccd_t initialized with CCD_INIT, support1/support2 mappings for these boxes, center callbacks, and max_iterations=128. |

Условия этого примера:

- Use the pinned double-precision ccd_real_t profile from the retained geometry fixture.
- Support callbacks choose the signed extreme corner immediately; they neither retain the temporary direction pointer nor depend on Message replies.
- The collision query borrows both shapes and the ccd configuration. The fixture owns callback code and all native objects.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L56) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-shapes"></a>
## Фигуры и границы

| Аргументы | Назначение и использование |
| --- | --- |
| `A`, `B` | Пара двумерных фигур: circle, capsule, AABB или polygon согласно имени метода. |
| `ax`, `bx`, `bx_ptr` | Преобразования фигур в общее пространство. |
| `m`, `out` | Места для manifold либо результата пересечения. |
| `verts`, `count`, `p` | Массив двумерных вершин, их число и строящийся polygon. |

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L22)

  **Форма вызова [`c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L22):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABB(input_A input_B)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1f7619bffab42ace).

- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L283)

  **Форма вызова [`c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L283):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f7c8f917aa244f58).

- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L295)

  **Форма вызова [`c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L295):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsule(input_A input_B)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_caac0f126563c0df).

- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L308)

  **Форма вызова [`c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L308):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2164ef3867deaa90).

- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L322)

  **Форма вызова [`c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L322):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e19f2804269d45a0).

- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L338)

  Формирует c2Poly и использует c2PolytoPolyManifold.

  **Форма вызова [`c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L338):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1931) · [cute_c2.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_05fcbf54452de098).

- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L34)

  **Форма вызова [`c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L34):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_52b77997513b0e97).

- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L351)

  **Форма вызова [`c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L351):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_576e713c2fcbef54).

- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L365)

  **Форма вызова [`c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L365):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b96a912e50f5a2c).

- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L380)

  **Форма вызова [`c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L380):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_e243a2dbb850e17d).

- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L392)

  **Форма вызова [`c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L392):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABB(input_A input_B)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1894ad112fcaaf21).

- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L405)

  **Форма вызова [`c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L405):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be428887cfa981cd).

- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L418)

  См.: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html.

  **Форма вызова [`c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L418):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsule(input_A input_B)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1401) · [cute_c2.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c819d89ca70b8a41).

- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L431)

  **Форма вызова [`c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L431):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_9906dc148100cb9c).

- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L47)

  boolean обнаружение столкновений, эти версии работают быстрее, чем версии коллектора, но дают только результат YES/нет результата.

  **Форма вызова [`c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L47):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircle(input_A input_B)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L284) · [cute_c2.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c7c06695b6a0cf60).

- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L447)

  создание многообразия. Эти function (обычно) медленнее, чем boolean версии, но вычисляют одну или две точки, представляющие плоскость контакта. Эта информация обычно необходима для разрешения и предотвращения столкновений фигур. Если конфликта не произошло, элемент счетчика структуры коллектора устанавливается на 0.

  **Форма вызова [`c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L447):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L306) · [cute_c2.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_61ba49f01970b4b9).

- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L476)

  **Форма вызова [`c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L476):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7919335e68a0564b).

- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L462)

  **Форма вызова [`c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L462):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4448a7849196aca6).

- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L902)

  Вычисляет двумерную выпуклую оболочку. Ничего не будет делать, если подано менее двух вертов. Если указано более C2_MAX_POLYGON_VERTS, дополнительные параметры игнорируются.

  **Форма вызова [`c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L902):**

  ```lm2
  geo\collision\cute_c2\c2Hull(input_verts input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L415) · [cute_c2.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3e522ed6e3d77237).

- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L954)

  запускает c2Hull и c2Norms, предполагает, что для p->verts и p->count установлены действительные значения

  **Форма вызова [`c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L954):**

  ```lm2
  geo\collision\cute_c2\c2MakePoly(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L420) · [cute_c2.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0905d734027bce8c).

- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L758)

  **Форма вызова [`c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L758):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a3a0c33938ca43e7).

- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L742)

  Полный обзор алгоритма см. в лекции Дирка Грегориуса 2013 GDC  по теореме о разделяющей оси. Краткое описание: Испытание A на гранях B, испытание B на гранях A. Определить опорную и инцидентную формы (обозначенные r и i соответственно). Определить опорную грань как ось минимального проникновения. Найти падающую грань, которая наиболее антинормальна. Обрезать инцидентную грань по боковым плоскостям эталонной грани. Сохранять все точки позади эталонной грани.

  **Форма вызова [`c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L742):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:2187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L2187) · [cute_c2.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a31968e15b3df06d).

- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L490)

  **Форма вызова [`c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L490):**

  ```lm2
  geo\collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_47d8caef8e09a0e3).

- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L504)

  **Форма вызова [`c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L504):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_22e87aaee1258a76).

- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L520)

  Вывод операций с лучами помещается в структуру c2Raycast, которая представляет местоположение попадания луча. параметр out не содержит значимой информации, если эти функции возвращают 0

  **Форма вызова [`c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L520):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L297) · [cute_c2.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_6e06e5206151a291).

- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L536)

  **Форма вызова [`c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L536):**

  ```lm2
  geo\collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_734348796b887bfd).

<a id="example-capi_c7c06695b6a0cf60"></a>
### Шаблон вызова: `geo\collision\c2CircletoCircle`

Проверка пересечения двух единичных кругов с расстоянием между центрами 1.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.c2Circle: A
        c.c2Circle: B
        return: int
        run:
            return: geo\collision\c2CircletoCircle(A B)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `A` | A c2Circle value with p = (0, 0) and r = 1. |
| `B` | A c2Circle value with p = (1, 0) and r = 1. |

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L49) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L63)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Запрос расстояния находит ближайшие точки; raycast ищет пересечение луча с фигурой. Направление, длина луча и преобразования фигур передаются явно.

| Аргументы | Назначение и использование |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Точка и концы отрезка/вершины треугольника для вычисления расстояния. |
| `witness` | Место для ближайшей точки на фигуре. |
| `q`, `angle`, `axis` | Кватернион, угол в радианах и ось поворота для установки/чтения ориентации. |

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L227)

  **Форма вызова [`c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L227):**

  ```lm2
  geo\collision\cute_c2\c2Dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_88ea02d6ebf2df28).

- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1372)

  **Форма вызова [`ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1372):**

  ```lm2
  geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:44](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_93240ac296a61c3b).

- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1506)

  Перекрестное произведение: d = a x b.

  **Форма вызова [`ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1506):**

  ```lm2
  geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:177](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L177) · [vec3.h:180](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c4ca968e6236c1df).

- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1161)

  Скалярное произведение двух векторов.

  **Форма вызова [`ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1161):**

  ```lm2
  geo\collision\libccd\ccdVec3Dot(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:172](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L172) · [vec3.h:175](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9ba547e077fffd17).

- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1216)

  Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1216):**

  ```lm2
  geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:183](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L183) · [vec3.h:188](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_3a8687f038a297c4).

- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1236)

  Возвращает расстояние^2 точки P от треугольника, образованного тройкой a, b, c. Если указан вектор-свидетель, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

  **Форма вызова [`ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1236):**

  ```lm2
  geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:193](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L193) · [vec3.h:198](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ebb5b32ca7e38679).

<a id="purpose-support"></a>
## Контексты и настройки вычислений

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Векторы, преобразования или кватернионы вспомогательной арифметики. В `ccdVec3*` изменяемый первый аргумент получает результат. |
| `dest`, `src`, `out` | Явные назначение/источник копирования и место результата. |
| `x`, `y`, `z`, `radians` | Координаты компонентов и угол поворота в радианах. |
| `s`, `k`, `val`, `lo`, `hi` | Скалярный множитель, значение заполнения либо границы ограничения. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L118)

  **Форма вызова [`c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L118):**

  ```lm2
  geo\collision\cute_c2\c2Absv(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b9a7de0b6dac141a).

- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L186)

  **Форма вызова [`c2Add`](../../docs/core_catalog/bindings/geo.lm2#L186):**

  ```lm2
  geo\collision\cute_c2\c2Add(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L462)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca799efe0a30c69f).

- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L913)

  **Форма вызова [`c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L913):**

  ```lm2
  geo\collision\cute_c2\c2BBVerts(input_out input_bb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1b7869f7eba89ded).

- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L123)

  **Форма вызова [`c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L123):**

  ```lm2
  geo\collision\cute_c2\c2CCW90(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be2125befcecddff).

- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L156)

  **Форма вызова [`c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L156):**

  ```lm2
  geo\collision\cute_c2\c2Clampv(input_a input_lo input_hi)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_bbeb0aef16e7b22b).

- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L221)

  **Форма вызова [`c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L221):**

  ```lm2
  geo\collision\cute_c2\c2Det2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_7ac7997858a16472).

- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L577)

  **Форма вызова [`c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L577):**

  ```lm2
  geo\collision\cute_c2\c2Dist(input_h input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_12ddcb4e56d43fc9).

- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L668)

  **Форма вызова [`c2Div`](../../docs/core_catalog/bindings/geo.lm2#L668):**

  ```lm2
  geo\collision\cute_c2\c2Div(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c81faf46273d02a5).

- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L165)

  **Форма вызова [`c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L165):**

  ```lm2
  geo\collision\cute_c2\c2Hmax(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b2f7e81014b74b83).

- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L170)

  **Форма вызова [`c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L170):**

  ```lm2
  geo\collision\cute_c2\c2Hmin(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c6cde31c783ab631).

- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L175)

  **Форма вызова [`c2Len`](../../docs/core_catalog/bindings/geo.lm2#L175):**

  ```lm2
  geo\collision\cute_c2\c2Len(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5ba1c9535dcd7c18).

- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L640)

  **Форма вызова [`c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L640):**

  ```lm2
  geo\collision\cute_c2\c2Lerp(input_a input_b input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_49359d19b3e9c8d1).

- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L192)

  **Форма вызова [`c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L192):**

  ```lm2
  geo\collision\cute_c2\c2Maxv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_870fb96f32e3cd08).

- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L198)

  **Форма вызова [`c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L198):**

  ```lm2
  geo\collision\cute_c2\c2Minv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cdc81af6b117d57a).

- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L70)

  **Форма вызова [`c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L70):**

  ```lm2
  geo\collision\cute_c2\c2Mulmm(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_b0e6e39224bd9ad0).

- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L76)

  **Форма вызова [`c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L76):**

  ```lm2
  geo\collision\cute_c2\c2MulmmT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_17a42b77ed2e75aa).

- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L589)

  **Форма вызова [`c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L589):**

  ```lm2
  geo\collision\cute_c2\c2Mulmv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_306c0ae98c8c896a).

- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L595)

  **Форма вызова [`c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L595):**

  ```lm2
  geo\collision\cute_c2\c2MulmvT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cc3917f65799ab84).

- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L88)

  **Форма вызова [`c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L88):**

  ```lm2
  geo\collision\cute_c2\c2Mulrr(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3bea752901c588eb).

- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L94)

  **Форма вызова [`c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L94):**

  ```lm2
  geo\collision\cute_c2\c2MulrrT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_641d7d6099c28a85).

- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L607)

  **Форма вызова [`c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L607):**

  ```lm2
  geo\collision\cute_c2\c2Mulrv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_316a29dcf84e3ee7).

- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L613)

  **Форма вызова [`c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L613):**

  ```lm2
  geo\collision\cute_c2\c2MulrvT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3eaeb4232e4f10c3).

- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L674)

  **Форма вызова [`c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L674):**

  ```lm2
  geo\collision\cute_c2\c2Mulvs(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_131a5aea0bf81ac8).

- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L204)

  **Форма вызова [`c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L204):**

  ```lm2
  geo\collision\cute_c2\c2Mulvv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_0ea98f9859ae4f14).

- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L697)

  **Форма вызова [`c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L697):**

  ```lm2
  geo\collision\cute_c2\c2Mulxh(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f865084132de49d5).

- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L703)

  **Форма вызова [`c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L703):**

  ```lm2
  geo\collision\cute_c2\c2MulxhT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_26270bc9116224df).

- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L715)

  **Форма вызова [`c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L715):**

  ```lm2
  geo\collision\cute_c2\c2Mulxv(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L507)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_be6ea5534d175035).

- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L721)

  **Форма вызова [`c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L721):**

  ```lm2
  geo\collision\cute_c2\c2MulxvT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_cd7217af35070468).

- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L239)

  **Форма вызова [`c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L239):**

  ```lm2
  geo\collision\cute_c2\c2Mulxx(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L509)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_f3fdfcd919f841f5).

- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L245)

  **Форма вызова [`c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L245):**

  ```lm2
  geo\collision\cute_c2\c2MulxxT(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_5b04858576c94dd6).

- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L128)

  **Форма вызова [`c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L128):**

  ```lm2
  geo\collision\cute_c2\c2Neg(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d3e4b43f5bf1ba24).

- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L133)

  **Форма вызова [`c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L133):**

  ```lm2
  geo\collision\cute_c2\c2Norm(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L478)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1179e64d6de84967).

- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L926)

  **Форма вызова [`c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L926):**

  ```lm2
  geo\collision\cute_c2\c2Norms(input_verts input_norms input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_3cca7066ae2f56b0).

- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L58)

  полупространственные операции

  **Форма вызова [`c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L58):**

  ```lm2
  geo\collision\cute_c2\c2Origin(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L513) · [cute_c2.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L514)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_1d00b18f9f17d0a9).

- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L627)

  **Форма вызова [`c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L627):**

  ```lm2
  geo\collision\cute_c2\c2Parallel(input_a input_b input_kTol)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_a050842712e1f701).

- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L256)

  ротация

  **Форма вызова [`c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L256):**

  ```lm2
  geo\collision\cute_c2\c2Rot(input_radians)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L490) · [cute_c2.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c8d948d0d4b2b826).

- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L935)

  **Форма вызова [`c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L935):**

  ```lm2
  geo\collision\cute_c2\c2RotIdentity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cute_c2.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_63e02f002374c80d).

- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L103)

  **Форма вызова [`c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L103):**

  ```lm2
  geo\collision\cute_c2\c2RotX(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_d7e47d1318d6199b).

- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L108)

  **Форма вызова [`c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L108):**

  ```lm2
  geo\collision\cute_c2\c2RotY(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L494)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ffd0c710f631085c).

- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L138)

  **Форма вызова [`c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L138):**

  ```lm2
  geo\collision\cute_c2\c2SafeNorm(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_521b2a5c55901219).

- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L874)

  **Форма вызова [`c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L874):**

  ```lm2
  geo\collision\cute_c2\c2SinCos(input_radians input_s input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_208a01a5937e2dae).

- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L143)

  **Форма вызова [`c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L143):**

  ```lm2
  geo\collision\cute_c2\c2Skew(input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_ca6aa26a754ed7ef).

- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L210)

  **Форма вызова [`c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L210):**

  ```lm2
  geo\collision\cute_c2\c2Sub(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_2b4562bc06015fea).

- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L816)

  Это расширенная function, предназначенная для людей, которые знают, что делают.

  **Форма вызова [`c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L816):**

  ```lm2
  geo\collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L370) · [cute_c2.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_4702357cd5335eb2).

- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L270)

  Остальные function в части, содержащей только заголовок, предназначены для внутреннего использования и используют личные соглашения об именах автора. Рекомендуется использовать собственную математическую библиотеку вместо встроенной в cute_c2, но для тех, кому интересно или интересно попробовать ее, вот подробности:

  **Форма вызова [`c2V`](../../docs/core_catalog/bindings/geo.lm2#L270):**

  ```lm2
  geo\collision\cute_c2\c2V(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_c2.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L450) · [cute_c2.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_c53f564f8928f7a7).

- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L944)

  трансформировать операции

  **Форма вызова [`c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L944):**

  ```lm2
  geo\collision\cute_c2\c2xIdentity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [cute_c2.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L505) · [cute_c2.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L506)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.ru.md#method-capi_114e3c20083ecd0c).

- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1109)

  Возвращает true, если a и b равны. *

  **Форма вызова [`ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1109):**

  ```lm2
  geo\collision\libccd\ccdEq(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:109](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L109) · [vec3.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_18caf5ebfbf9e9b5).

- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1250)

  Первое направление по умолчанию.

  **Форма вызова [`ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1250):**

  ```lm2
  geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccd.h:72](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L72) · [ccd.h:75](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_918d28002d0c9ea3).

- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1119)

  Возвращает true, если val равно нулю. *

  **Форма вызова [`ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1119):**

  ```lm2
  geo\collision\libccd\ccdIsZero(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L107) · [vec3.h:108](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ffea12cdf4f1104c).

- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1328)

  Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

  **Форма вызова [`ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1328):**

  ```lm2
  geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ccd.h:134](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L134) · [ccd.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4c3090e68d08eb34).

- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1410)

  **Форма вызова [`ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1410):**

  ```lm2
  geo\collision\libccd\ccdQuatCopy(input_dest input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:40](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c9f763769c345de).

- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1531)

  Инвертирует кватернион. В случае успеха возвращает 0.

  **Форма вызова [`ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1531):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:60](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L60) · [quat.h:64](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_7b9683dbd9ca0f47).

- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1399)

  **Форма вызова [`ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1399):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:65](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_054c48d1ee8a64c6).

- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1135)

  **Форма вызова [`ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1135):**

  ```lm2
  geo\collision\libccd\ccdQuatLen(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:37](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c79d0e55fd6915da).

- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1141)

  * INLINES ***

  **Форма вызова [`ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1141):**

  ```lm2
  geo\collision\libccd\ccdQuatLen2(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:74](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L74) · [quat.h:36](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_e203008ee5d99d0c).

- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1422)

  q = q * q2

  **Форма вызова [`ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1422):**

  ```lm2
  geo\collision\libccd\ccdQuatMul(input_q input_q2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:49](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L49) · [quat.h:52](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f253d37051c5c50e).

- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1387)

  д = а * б

  **Форма вызова [`ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1387):**

  ```lm2
  geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:54](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L54) · [quat.h:57](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_42616380d128f77b).

- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1536)

  **Форма вызова [`ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1536):**

  ```lm2
  geo\collision\libccd\ccdQuatNormalize(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:42](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_042eaebb961b52b5).

- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1464)

  Поворот вектора v на кватернион q.

  **Форма вызова [`ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1464):**

  ```lm2
  geo\collision\libccd\ccdQuatRotVec(input_v input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:68](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L68) · [quat.h:71](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_8bc38776e0e76ce2).

- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1340)

  **Форма вызова [`ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1340):**

  ```lm2
  geo\collision\libccd\ccdQuatScale(input_q input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:47](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_ff68009124284565).

- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1358)

  **Форма вызова [`ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1358):**

  ```lm2
  geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:39](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_41007660bc3a0e29).

- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1125)

  Возвращает знак значения.

  **Форма вызова [`ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1125):**

  ```lm2
  geo\collision\libccd\ccdSign(input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:105](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L105) · [vec3.h:106](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_2c82d3cdedfa1202).

- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1477)

  Добавляет координаты вектора w к вектору v. v = v + w

  **Форма вызова [`ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1477):**

  ```lm2
  geo\collision\libccd\ccdVec3Add(input_v input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:151](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L151) · [vec3.h:154](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_65a3968744a01d79).

- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1484)

  v = ш

  **Форма вызова [`ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1484):**

  ```lm2
  geo\collision\libccd\ccdVec3Copy(input_v input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:141](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L141) · [vec3.h:144](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_61e04c44a0b49cee).

- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1154)

  Возвращает расстояние между a и b.

  **Форма вызова [`ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1154):**

  ```lm2
  geo\collision\libccd\ccdVec3Dist2(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:133](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L133) · [vec3.h:136](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_327f50326bad13d0).

- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1173)

  Возвращает true, если a и b равны.

  **Форма вызова [`ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1173):**

  ```lm2
  geo\collision\libccd\ccdVec3Eq(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:123](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L123) · [vec3.h:126](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_9fc95c637d97b8f2).

- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1183)

  Возвращает квадрат длины вектора.

  **Форма вызова [`ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1183):**

  ```lm2
  geo\collision\libccd\ccdVec3Len2(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L128) · [vec3.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_5109b193bd6148bd).

- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1547)

  Нормализует заданный вектор к единичной длине.

  **Форма вызова [`ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1547):**

  ```lm2
  geo\collision\libccd\ccdVec3Normalize(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:166](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L166) · [vec3.h:169](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_37658ec0b8f4e19a).

- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1435)

  д = д*к;

  **Форма вызова [`ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1435):**

  ```lm2
  geo\collision\libccd\ccdVec3Scale(input_d input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:161](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L161) · [vec3.h:164](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_01c6a315019a2b31).

- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1451)

  **Форма вызова [`ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1451):**

  ```lm2
  geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:139](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_114136701cd97310).

- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1491)

  Вычитает координаты вектора w из вектора v. v = v - w

  **Форма вызова [`ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1491):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub(input_v input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L146) · [vec3.h:149](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_4bbf79f8cdcee0c5).

- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1520)

  д = v - ш

  **Форма вызова [`ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1520):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:156](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L156) · [vec3.h:159](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_f885b45c72994398).

- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1188)

  **Форма вызова [`ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1188):**

  ```lm2
  geo\collision\libccd\ccdVec3X(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:119](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_d58b5c578838b73b).

- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1193)

  **Форма вызова [`ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1193):**

  ```lm2
  geo\collision\libccd\ccdVec3Y(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:120](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_a95d6466c4e2de16).

- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1198)

  **Форма вызова [`ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1198):**

  ```lm2
  geo\collision\libccd\ccdVec3Z(input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [vec3.h:121](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.ru.md#method-capi_c6ff774bbae17ca2).

[Все группы операторов](../operators.ru.md)
