# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Кватернион задаёт поворот и позволяет составлять повороты умножением. Порядок множителей определяет порядок преобразований. У cglm компоненты `versor` расположены как `(x, y, z, w)`; операции интерполяции используют собственные условия нормализации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L31603) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L7752) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L30890) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-quaternions"></a>
## Кватернионы

Представление поворотов, композиция и интерполяция кватернионов.


<a id="family-project"></a>
### Переход между координатами

| Аргументы | Назначение и использование |
| --- | --- |
| `angles` | Три угла Euler в радианах. Порядок осей указан в имени операции (`xyz`, `zyx` и другие). |
| `q` | Кватернион `[x, y, z, w]`: источник при построении матрицы и результат в `quat_from_mat4x4`. |
| `m`, `M` | Матрица поворота; `m` — вход cglm-преобразования, в linmath `M` бывает назначением `mat4x4_from_quat` или источником `quat_from_mat4x4`. |
| `dest`, `R` | Место для результата; у `glms_*` соответствующая структура возвращается значением. |

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L24504)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z (поворот, тангаж, рыскание)

  **Форма вызова [`glm_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L24504):**

  ```lm2
  math\linear\cglm\euler_xyz_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:479](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L479) · [euler.h:488](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5cc68970f63f084b).

- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24511)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z левой рукой (по тангажу, рысканью)

  **Форма вызова [`glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24511):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_lh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:29](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L29) · [euler_to_quat_lh.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_520ad81c885f1789).

- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24518)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z правой рукой (по тангажу, рысканию)

  **Форма вызова [`glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24518):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_rh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:28](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L28) · [euler_to_quat_rh.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_adcca001cadef739).

- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L24525)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y (шаг поворота относительно рыскания)

  **Форма вызова [`glm_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L24525):**

  ```lm2
  math\linear\cglm\euler_xzy_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:496](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L496) · [euler.h:505](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f1ab7b668b0d176).

- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24532)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y левой рукой (шаг поворота по рысканью)

  **Форма вызова [`glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24532):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_lh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L52) · [euler_to_quat_lh.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9b8668959b9b276).

- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24539)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке x z y правой рукой (шаг поворота по рысканью)

  **Форма вызова [`glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24539):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_rh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:52](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L52) · [euler_to_quat_rh.h:61](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d36b4965920d0bf7).

- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L24546)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z (тангаж, крен, отклонение от курса)

  **Форма вызова [`glm_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L24546):**

  ```lm2
  math\linear\cglm\euler_yxz_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:513](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L513) · [euler.h:522](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4672d5e95e34096a).

- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24553)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z левой рукой (тангаж, крен, отклонение от курса)

  **Форма вызова [`glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24553):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_lh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L75) · [euler_to_quat_lh.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06be3bccca7a5d6b).

- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24560)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z правой рукой (тангаж, крен, рыскание)

  **Форма вызова [`glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24560):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_rh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:76](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L76) · [euler_to_quat_rh.h:85](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af7b9c1e496d6036).

- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L24567)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x (по тангажу и рысканию)

  **Форма вызова [`glm_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L24567):**

  ```lm2
  math\linear\cglm\euler_yzx_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:530](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L530) · [euler.h:539](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e67f12b7ff3cfdd2).

- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24574)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x левой рукой (по тангажу и рысканью)

  **Форма вызова [`glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24574):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_lh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L98) · [euler_to_quat_lh.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38fefed19067fe81).

- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24581)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x правой рукой (по тангажу и рысканью)

  **Форма вызова [`glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24581):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_rh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L99) · [euler_to_quat_rh.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_739f0fb394a05eeb).

- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L24588)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y (шаг крена по рысканью)

  **Форма вызова [`glm_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L24588):**

  ```lm2
  math\linear\cglm\euler_zxy_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:547](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L547) · [euler.h:556](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18534006e19f34d4).

- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24595)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y левой рукой (шаг крена по рысканию)

  **Форма вызова [`glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24595):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_lh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L121) · [euler_to_quat_lh.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b437f6a00f46ba9).

- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24602)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y правой рукой (шаг крена по рысканию)

  **Форма вызова [`glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24602):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_rh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:123](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L123) · [euler_to_quat_rh.h:132](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8047b544ff5cc286).

- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L24609)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x (поворот по тангажу по рысканию)

  **Форма вызова [`glm_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L24609):**

  ```lm2
  math\linear\cglm\euler_zyx_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:564](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L564) · [euler.h:573](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/euler.h#L573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6787b8827efbbb79).

- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24616)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x левой рукой (по тангажу по рысканию)

  **Форма вызова [`glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L24616):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_lh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:144](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L144) · [euler_to_quat_lh.h:153](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_lh.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a1ee5aab9f8ca0b).

- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24623)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке z y x правой рукой (рыскание по тангажу)

  **Форма вызова [`glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L24623):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_rh(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L146) · [euler_to_quat_rh.h:155](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/handed/euler_to_quat_rh.h#L155)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58cfa58aca0f2e71).

- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L19661)

  преобразовать mat3 в кватернион

  **Форма вызова [`glm_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L19661):**

  ```lm2
  math\linear\cglm\mat3_quat(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:259](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L259) · [mat3.h:267](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat3.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2891b2d1dcb18843).

- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L21258)

  преобразовать часть вращения mat4 в кватернион

  **Форма вызова [`glm_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L21258):**

  ```lm2
  math\linear\cglm\mat4_quat(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:442](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L442) · [mat4.h:450](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/mat4.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72d92d38732c369a).

- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L26191)

  преобразовать кватернион в mat3

  **Форма вызова [`glm_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L26191):**

  ```lm2
  math\linear\cglm\quat_mat3(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:570](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L570) · [quat.h:578](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_601240f3797aa9c5).

- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L26198)

  преобразовать кватернион в mat3 (транспонированный)

  **Форма вызова [`glm_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L26198):**

  ```lm2
  math\linear\cglm\quat_mat3t(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:609](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L609) · [quat.h:617](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccaa736cfbe1b031).

- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L26222)

  преобразовать кватернион в mat4

  **Форма вызова [`glm_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L26222):**

  ```lm2
  math\linear\cglm\quat_mat4(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:476](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L476) · [quat.h:484](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L484)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_436a9d086d2afb2f).

- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L26229)

  преобразовать кватернион в mat4 (транспонированный)

  **Форма вызова [`glm_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L26229):**

  ```lm2
  math\linear\cglm\quat_mat4t(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:523](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L523) · [quat.h:531](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c0c42f62f4ec091).

- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L24629)

  **Форма вызова [`glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L24629):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L54) · [euler.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4b3c12c8c4aeb7).

- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L24635)

  **Форма вызова [`glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L24635):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L58) · [euler.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_77646948f55772d6).

- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L24641)

  **Форма вызова [`glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L24641):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L62) · [euler.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b84d30bb795f9207).

- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L24647)

  **Форма вызова [`glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L24647):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L66) · [euler.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c58e0b8b60414ba).

- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L24653)

  **Форма вызова [`glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L24653):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L70) · [euler.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e623a712fe63a2f).

- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L24659)

  **Форма вызова [`glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L24659):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx_quat(input_angles input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/euler.h#L74) · [euler.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/euler.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f14decc153f00689).

- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L19654)

  **Форма вызова [`glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L19654):**

  ```lm2
  math\linear\cglm\glmc_mat3_quat(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:57](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat3.h#L57) · [mat3.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat3.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f108a5817d1cad5).

- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L21251)

  **Форма вызова [`glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L21251):**

  ```lm2
  math\linear\cglm\glmc_mat4_quat(input_m input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/mat4.h#L78) · [mat4.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/mat4.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4039ebd3b06ff369).

- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L26178)

  **Форма вызова [`glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L26178):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:114](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L114) · [quat.c:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b6c164fef0dcd09).

- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L26184)

  **Форма вызова [`glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L26184):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3t(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L118) · [quat.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b709f5e3f097bf6).

- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L26209)

  **Форма вызова [`glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L26209):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L106) · [quat.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a49a4cee849aafd).

- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L26215)

  **Форма вызова [`glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L26215):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4t(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:110](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L110) · [quat.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa48fe179174b278).

- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L13628)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z (поворот, тангаж, рыскание)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L13628):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L158) · [euler.h:167](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca6d7ea73e0264c2).

- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13634)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z левой рукой (по тангажу, рысканью)

  **Форма вызова [`glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13634):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_lh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L24) · [euler_to_quat_lh.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60883d9cc5479a0a).

- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13640)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z правой рукой (по тангажу, рысканию)

  **Форма вызова [`glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13640):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_rh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:24](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L24) · [euler_to_quat_rh.h:33](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ecb44a618ae34dc1).

- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L13647)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y (шаг поворота относительно рыскания)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L13647):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:173](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L173) · [euler.h:182](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8dc8dbc9f408a02).

- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13653)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y левой рукой (шаг поворота по рысканью)

  **Форма вызова [`glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13653):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_lh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L39) · [euler_to_quat_lh.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7c398a63d10d1cc8).

- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13659)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке x z y правой рукой (шаг поворота по рысканью)

  **Форма вызова [`glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13659):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_rh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:39](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L39) · [euler_to_quat_rh.h:48](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad7544c43f12e498).

- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L13666)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z (тангаж, крен, отклонение от курса)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L13666):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:188](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L188) · [euler.h:197](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40e9b3b86c9700c0).

- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13672)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z левой рукой (тангаж, крен, отклонение от курса)

  **Форма вызова [`glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13672):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_lh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L54) · [euler_to_quat_lh.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93b005c80bbb85ca).

- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13678)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z правой рукой (тангаж, крен, рыскание)

  **Форма вызова [`glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13678):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_rh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L54) · [euler_to_quat_rh.h:63](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3f7b5a3c6248f9a).

- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L13685)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x (по тангажу и рысканию)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L13685):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:203](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L203) · [euler.h:212](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_424bc2d493483310).

- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13691)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x левой рукой (по тангажу и рысканью)

  **Форма вызова [`glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13691):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_lh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L69) · [euler_to_quat_lh.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_afe7186f3bb8571c).

- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13697)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x правой рукой (по тангажу и рысканью)

  **Форма вызова [`glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13697):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_rh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:69](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L69) · [euler_to_quat_rh.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36514bef5cd85b85).

- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L13704)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y (шаг крена по рысканью)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L13704):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:218](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L218) · [euler.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7d1402db1cdf4cc).

- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13710)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y левой рукой (шаг крена по рысканию)

  **Форма вызова [`glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13710):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_lh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L84) · [euler_to_quat_lh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2dee99c035fbc914).

- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13716)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y правой рукой (шаг крена по рысканию)

  **Форма вызова [`glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13716):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_rh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:84](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L84) · [euler_to_quat_rh.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1014db6f8e011952).

- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L13723)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x (поворот по тангажу по рысканию)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L13723):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler.h:233](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L233) · [euler.h:242](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/euler.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e764c9a2d837840b).

- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13729)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x левой рукой (по тангажу по рысканию)

  **Форма вызова [`glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L13729):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_lh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_lh.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L99) · [euler_to_quat_lh.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_lh.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78cc827869811a50).

- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13735)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке z y x правой рукой (рыскание по тангажу)

  **Форма вызова [`glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L13735):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_rh(input_angles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [euler_to_quat_rh.h:99](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L99) · [euler_to_quat_rh.h:108](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/handed/euler_to_quat_rh.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b048dd313b436db9).

- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L10601)

  **Форма вызова [`glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L10601):**

  ```lm2
  math\linear\cglm\glms_mat3_quat(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat3.h:191](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat3.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cec871dbe91a489).

- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L11173)

  **Форма вызова [`glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L11173):**

  ```lm2
  math\linear\cglm\glms_mat4_quat(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mat4.h:300](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07246ab4ba66c73c).

- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L15597)

  **Форма вызова [`glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L15597):**

  ```lm2
  math\linear\cglm\glms_quat_mat3(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:372](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63c2794ec8edc8cd).

- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L15602)

  **Форма вызова [`glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L15602):**

  ```lm2
  math\linear\cglm\glms_quat_mat3t(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:386](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_260c2f6f033f02c3).

- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L15611)

  **Форма вызова [`glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L15611):**

  ```lm2
  math\linear\cglm\glms_quat_mat4(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:344](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_967c49506bfe9f00).

- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L15616)

  **Форма вызова [`glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L15616):**

  ```lm2
  math\linear\cglm\glms_quat_mat4t(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:358](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f44acaa118584523).

- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L31862)

  **Форма вызова [`mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L31862):**

  ```lm2
  math\linear\linmath\mat4x4_from_quat(input_M input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:502](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7548bf46b7a529f0).

- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L31759)

  **Форма вызова [`mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L31759):**

  ```lm2
  math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:532](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_eb29e7bbed411826).

- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L31223)

  Единичный кватернион к матрице вращения

  **Форма вызова [`qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L31223):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L123) · [fixquat.h:52](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e895db2fac699dbc).

- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L31979)

  **Форма вызова [`quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L31979):**

  ```lm2
  math\linear\linmath\quat_from_mat4x4(input_q input_M)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:546](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_3ac1e07691cec9fe).

<a id="family-arithmetic"></a>
### Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `q`, `r` | Кватернионы cglm/linmath имеют порядок `[x, y, z, w]`; `qf16` хранит Q16.16 в полях `a, b, c, d`, где `a` — действительная часть. В linmath `quat_conj`/`quat_mul` аргумент `r` — результат, а в `quat_mul_vec3` — выходной vec3. |
| `dest` | Результат операции; у `glms_*` он возвращается значением. Нормализация без отдельного назначения меняет `q`. |
| `angle`, `axis`, `x`, `y`, `z` | Ось задаётся вектором либо тремя компонентами; угол поворота — в радианах. |
| `s`, `power`, `weight` | Множитель, показатель степени либо вес усреднения; в `qf16_*` эти значения также имеют формат Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L26446)

  создает кватернион NEW с отдельными компонентами оси

  **Форма вызова [`glm_quat`](../../docs/core_catalog/bindings/math.lm2#L26446):**

  ```lm2
  math\linear\cglm\quat(input_q input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:168](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L168) · [quat.h:179](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1c4aa760e8e4f41).

- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L15371)

  добавить (покомпонентно) два кватерниона и сохранить результат в dest

  **Форма вызова [`glm_quat_add`](../../docs/core_catalog/bindings/math.lm2#L15371):**

  ```lm2
  math\linear\cglm\quat_add(input_p input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:340](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L340) · [quat.h:349](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca160fc41977cfbe).

- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L15440)

  сопряженный кватернион

  **Форма вызова [`glm_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L15440):**

  ```lm2
  math\linear\cglm\quat_conjugate(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:313](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L313) · [quat.h:321](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a5014f58a3d44c6).

- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L15405)

  скалярное произведение двух кватернионов

  **Форма вызова [`glm_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L15405):**

  ```lm2
  math\linear\cglm\quat_dot(input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:301](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L301) · [quat.h:309](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0fb1c52a043878ce).

- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L26266)

  возвращает мнимую часть кватерниона

  **Форма вызова [`glm_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L26266):**

  ```lm2
  math\linear\cglm\quat_imag(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:377](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L377) · [quat.h:385](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e85f0f0528cfc895).

- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L15497)

  возвращает длину мнимой части кватерниона

  **Форма вызова [`glm_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L15497):**

  ```lm2
  math\linear\cglm\quat_imaglen(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:402](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L402) · [quat.h:409](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d746cf5d218f0b88).

- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L26273)

  возвращает нормализованную мнимую часть кватерниона

  **Форма вызова [`glm_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L26273):**

  ```lm2
  math\linear\cglm\quat_imagn(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:391](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L391) · [quat.h:398](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d98c24d7919ef645).

- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L15454)

  обратный ненулевому кватерниону

  **Форма вызова [`glm_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L15454):**

  ```lm2
  math\linear\cglm\quat_inv(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:326](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L326) · [quat.h:334](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36b1028e2bc2d4d3).

- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L15379)

  умножает два кватерниона и сохраняет результат в dest, это также называется произведением Гамильтона

  **Форма вызова [`glm_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L15379):**

  ```lm2
  math\linear\cglm\quat_mul(input_p input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:441](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L441) · [quat.h:455](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f32378c5153e06ba).

- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L15503)

  возвращает норму (величину) кватерниона

  **Форма вызова [`glm_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L15503):**

  ```lm2
  math\linear\cglm\quat_norm(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:227](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L227) · [quat.h:234](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f429ccdb72066dd).

- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L15534)

  Макросы: GLM_QUAT_IDENTITY_INIT GLM_QUAT_IDENTITY

  **Форма вызова [`glm_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L15534):**

  ```lm2
  math\linear\cglm\quat_normalize(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:8](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L8) · [quat.h:79](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bcd857a0f165e19).

- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L15461)

  нормализовать кватернион и сохранить результат в dest

  **Форма вызова [`glm_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L15461):**

  ```lm2
  math\linear\cglm\quat_normalize_to(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:238](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L238) · [quat.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e398760657ccb109).

- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L15509)

  возвращает действительную часть кватерниона

  **Форма вызова [`glm_quat_real`](../../docs/core_catalog/bindings/math.lm2#L15509):**

  ```lm2
  math\linear\cglm\quat_real(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:366](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L366) · [quat.h:373](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79dc5992ac0e3ac6).

- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L15387)

  вычесть (покомпонентно) два кватерниона и сохранить результат в dest

  **Форма вызова [`glm_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L15387):**

  ```lm2
  math\linear\cglm\quat_sub(input_p input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:353](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L353) · [quat.h:362](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0ab32a4e8c54fe8).

- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L26419)

  создает кватернион NEW с вектором оси

  **Форма вызова [`glm_quatv`](../../docs/core_catalog/bindings/math.lm2#L26419):**

  ```lm2
  math\linear\cglm\quatv(input_q input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:143](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L143) · [quat.h:152](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ca60dc0dc2b0f5f).

- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L26167)

  **Форма вызова [`glm_versor_print`](../../docs/core_catalog/bindings/math.lm2#L26167):**

  ```lm2
  math\linear\cglm\versor_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:367](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/io.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ffdc56f44d3a94cf).

- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L26436)

  **Форма вызова [`glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L26436):**

  ```lm2
  math\linear\cglm\glmc_quat(input_q input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:30](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L30) · [quat.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9e74b49789275f).

- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L15349)

  **Форма вызова [`glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L15349):**

  ```lm2
  math\linear\cglm\glmc_quat_add(input_p input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:70](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L70) · [quat.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7eee6d3d1dda7bd).

- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L15415)

  **Форма вызова [`glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L15415):**

  ```lm2
  math\linear\cglm\glmc_quat_conjugate(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:62](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L62) · [quat.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_507ae540379321c8).

- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L15398)

  **Форма вызова [`glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L15398):**

  ```lm2
  math\linear\cglm\glmc_quat_dot(input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L58) · [quat.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fe5de6ea41a5b08).

- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L26246)

  **Форма вызова [`glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L26246):**

  ```lm2
  math\linear\cglm\glmc_quat_imag(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L82) · [quat.c:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e94cb97383bed6ae).

- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L15475)

  **Форма вызова [`glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L15475):**

  ```lm2
  math\linear\cglm\glmc_quat_imaglen(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:90](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L90) · [quat.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a00d89b2b68648c).

- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L26252)

  **Форма вызова [`glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L26252):**

  ```lm2
  math\linear\cglm\glmc_quat_imagn(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:86](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L86) · [quat.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_984bbebe6f0d0d58).

- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L15427)

  **Форма вызова [`glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L15427):**

  ```lm2
  math\linear\cglm\glmc_quat_inv(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:66](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L66) · [quat.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8035cb5e165a2256).

- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L15356)

  **Форма вызова [`glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L15356):**

  ```lm2
  math\linear\cglm\glmc_quat_mul(input_p input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:102](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L102) · [quat.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_664ade40271e54e0).

- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L15480)

  **Форма вызова [`glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L15480):**

  ```lm2
  math\linear\cglm\glmc_quat_norm(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:46](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L46) · [quat.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21000115198cfa6c).

- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L15522)

  **Форма вызова [`glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L15522):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:54](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L54) · [quat.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_883204ad1ece2bf2).

- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L15433)

  **Форма вызова [`glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L15433):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize_to(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:50](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L50) · [quat.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52342a2088f32a64).

- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L15485)

  **Форма вызова [`glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L15485):**

  ```lm2
  math\linear\cglm\glmc_quat_real(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L78) · [quat.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e14bd5a5df286067).

- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L15363)

  **Форма вызова [`glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L15363):**

  ```lm2
  math\linear\cglm\glmc_quat_sub(input_p input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:74](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L74) · [quat.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ede08e9a1d08d797).

- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L26411)

  **Форма вызова [`glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L26411):**

  ```lm2
  math\linear\cglm\glmc_quatv(input_q input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:34](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L34) · [quat.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2364eb0bea04e09d).

- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L26161)

  **Форма вызова [`glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L26161):**

  ```lm2
  math\linear\cglm\glmc_versor_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:40](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/io.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_edfc0418b0fe7670).

- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L15776)

  создает кватернион NEW с отдельными компонентами оси

  **Результат:** кватернион

  **Форма вызова [`glms_quat`](../../docs/core_catalog/bindings/math.lm2#L15776):**

  ```lm2
  math\linear\cglm\glms_quat(input_angle input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:139](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L139) · [quat.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8bbde799de9ef3d).

- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L7811)

  придает значение идентичности

  **Результат:** тождественный кватернион

  **Форма вызова [`glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L7811):**

  ```lm2
  math\linear\cglm\glms_quat_(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:75](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L75) · [quat.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1bb7fe7d6f690ad).

- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L15546)

  **Форма вызова [`glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L15546):**

  ```lm2
  math\linear\cglm\glms_quat_add(input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:246](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef6d5a191f0760d7).

- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L15578)

  **Форма вызова [`glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L15578):**

  ```lm2
  math\linear\cglm\glms_quat_conjugate(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:217](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_886848ba0dcd36bc).

- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L15569)

  **Форма вызова [`glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L15569):**

  ```lm2
  math\linear\cglm\glms_quat_dot(input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2194da480cfece9).

- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L15644)

  **Форма вызова [`glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L15644):**

  ```lm2
  math\linear\cglm\glms_quat_imaglen(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:287](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_321055e187cd32af).

- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L15630)

  **Форма вызова [`glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L15630):**

  ```lm2
  math\linear\cglm\glms_quat_imagn(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:274](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8ed1c3180df3a7e).

- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L15583)

  **Форма вызова [`glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L15583):**

  ```lm2
  math\linear\cglm\glms_quat_inv(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:231](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1da69383a1faec1b).

- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L15552)

  **Форма вызова [`glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L15552):**

  ```lm2
  math\linear\cglm\glms_quat_mul(input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:330](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1dfb4bea85271b7).

- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L15649)

  **Форма вызова [`glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L15649):**

  ```lm2
  math\linear\cglm\glms_quat_norm(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:178](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a9d8bddc013282b).

- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L15588)

  **Форма вызова [`glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L15588):**

  ```lm2
  math\linear\cglm\glms_quat_normalize(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:190](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62d00984a0a2f64f).

- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L15558)

  **Форма вызова [`glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L15558):**

  ```lm2
  math\linear\cglm\glms_quat_sub(input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:261](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15cf092a9349e356).

- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L26920)

  создает кватернион NEW с вектором оси

  **Результат:** кватернион

  **Форма вызова [`glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L26920):**

  ```lm2
  math\linear\cglm\glms_quatv(input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:124](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L124) · [quat.h:133](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b47cf99c93a03516).

- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L26483)

  **Форма вызова [`glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L26483):**

  ```lm2
  math\linear\cglm\glms_versor_print(input_vec input_ostream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [io.h:91](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/io.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c8091135693e8b4).

- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L31307)

  Добавьте два кватерниона, dest = q + r

  **Форма вызова [`qf16_add`](../../docs/core_catalog/bindings/math.lm2#L31307):**

  ```lm2
  math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.h:23](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L23) · [fixquat.h:24](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_7e5420bcffd72436).

- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L31332)

  Средневзвешенное значение двух кватернионов. Думайте об этом как q = w * q1 + (1 - w) * q2, но внутренний алгоритм учитывает отношения.

  **Форма вызова [`qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L31332):**

  ```lm2
  math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:87](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L87) · [fixquat.h:44](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2449dd299436a853).

- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L31251)

  Сопряженное кватерниона

  **Форма вызова [`qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L31251):**

  ```lm2
  math\linear\libfixmatrix\qf16_conj(input_dest input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L4) · [fixquat.h:17](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_424ff4a7a943b459).

- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L31285)

  Разделить кватернион на скаляр

  **Форма вызова [`qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L31285):**

  ```lm2
  math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:42](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L42) · [fixquat.h:29](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0d7ed99fafeb573e).

- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L30911)

  Скалярное произведение двух кватернионов

  **Форма вызова [`qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L30911):**

  ```lm2
  math\linear\libfixmatrix\qf16_dot(input_q input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.h:32](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L32) · [fixquat.h:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b8b10c164bbc214e).

- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L31358)

  **Форма вызова [`qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L31358):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.h:58](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_caf67d397fb6d1ba).

- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L31315)

  Умножьте два кватерниона, dest = q * r.

  **Форма вызова [`qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L31315):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:13](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L13) · [fixquat.h:20](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8ec9bb6f01782916).

- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L31293)

  Умножить кватернион на скаляр

  **Форма вызова [`qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L31293):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:33](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L33) · [fixquat.h:26](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_7c4add17fbb1e0a8).

- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L30899)

  Кватернионная норма

  **Форма вызова [`qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L30899):**

  ```lm2
  math\linear\libfixmatrix\qf16_norm(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L56) · [fixquat.h:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_5ca2106055515a97).

- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L31258)

  Нормализовать кватернион

  **Форма вызова [`qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L31258):**

  ```lm2
  math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L62) · [fixquat.h:38](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_ab3d6b934ae953d0).

- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L31272)

  Степень кватерниона (возведение в степень)

  **Форма вызова [`qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L31272):**

  ```lm2
  math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.c:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.c#L68) · [fixquat.h:41](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_f7e0c40787bdfe37).

- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L31448)

  **Форма вызова [`qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L31448):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.h:66](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0080df7c5e529414).

- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L31990)

  **Форма вызова [`quat_conj`](../../docs/core_catalog/bindings/math.lm2#L31990):**

  ```lm2
  math\linear\linmath\quat_conj(input_r input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:467](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_0c6ed2899402f2dd).

- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L32003)

  **Форма вызова [`quat_mul`](../../docs/core_catalog/bindings/math.lm2#L32003):**

  ```lm2
  math\linear\linmath\quat_mul(input_r input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:454](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_820f9701500fc647).

- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L32097)

  **Форма вызова [`quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L32097):**

  ```lm2
  math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:482](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2dbf83450b655fa5).

<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `q`, `ori` | Кватернион поворота `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Трёхкомпонентные векторы: вращаемый вектор, исходное/целевое направление, направление вверх, положение камеры, центр или ось поворота. |
| `m`, `model` | Матрица преобразования 4 × 4. Формы вращения без отдельного назначения меняют переданную матрицу. |
| `angle` | Угол поворота в радианах. |
| `dest`, `r` | Результирующий вектор, кватернион или матрица соответствующего типа. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L15491)

  возвращает угол кватерниона

  **Форма вызова [`glm_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L15491):**

  ```lm2
  math\linear\cglm\quat_angle(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:413](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L413) · [quat.h:420](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10e69ae1930261cc).

- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L26259)

  ось кватерниона

  **Форма вызова [`glm_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L26259):**

  ```lm2
  math\linear\cglm\quat_axis(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:429](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L429) · [quat.h:437](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b1101405642b4ec).

- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L24328)

  создает кватернион вращения взгляда

  **Форма вызова [`glm_quat_for`](../../docs/core_catalog/bindings/math.lm2#L24328):**

  ```lm2
  math\linear\cglm\quat_for(input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:810](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L810) · [quat.h:819](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L819)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_585c336c1b7c3470).

- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L24250)

  создает кватернион вращения взгляда, используя позиции источника и назначения. Суффикс p обозначает позицию

  **Форма вызова [`glm_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L24250):**

  ```lm2
  math\linear\cglm\quat_forp(input_from input_to input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:833](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L833) · [quat.h:844](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_657527918721db07).

- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L24308)

  вычислить вращающий вектор кватерниона A в вектор B

  **Форма вызова [`glm_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L24308):**

  ```lm2
  math\linear\cglm\quat_from_vecs(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:196](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L196) · [quat.h:205](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ec9f48341c9cbba).

- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L24680)

  создает матрицу вида, используя кватернион в качестве ориентации камеры

  **Форма вызова [`glm_quat_look`](../../docs/core_catalog/bindings/math.lm2#L24680):**

  ```lm2
  math\linear\cglm\quat_look(input_eye input_ori input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:792](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L792) · [quat.h:801](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L801)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c53974077fff667).

- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L21279)

  повернуть существующую матрицу преобразования, используя кватернион

  **Форма вызова [`glm_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L21279):**

  ```lm2
  math\linear\cglm\quat_rotate(input_m input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:878](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L878) · [quat.h:887](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd7705aee67b41d4).

- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21300)

  повернуть существующую матрицу преобразования, используя кватернион в точке поворота

  **Форма вызова [`glm_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21300):**

  ```lm2
  math\linear\cglm\quat_rotate_at(input_m input_q input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:893](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L893) · [quat.h:902](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_466734ad535f41f4).

- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21308)

  повернуть матрицу преобразования NEW, используя кватернион в точке поворота

  **Форма вызова [`glm_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21308):**

  ```lm2
  math\linear\cglm\quat_rotate_atm(input_m input_q input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:912](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L912) · [quat.h:926](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9662f95e768749).

- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L26299)

  повернуть вектор, используя кватернион

  **Форма вызова [`glm_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L26299):**

  ```lm2
  math\linear\cglm\quat_rotatev(input_q input_v input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:850](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L850) · [quat.h:859](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31cdce01698188c0).

- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L15470)

  **Форма вызова [`glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L15470):**

  ```lm2
  math\linear\cglm\glmc_quat_angle(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L94) · [quat.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c23ae2ce134b9cf0).

- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L26240)

  **Форма вызова [`glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L26240):**

  ```lm2
  math\linear\cglm\glmc_quat_axis(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L98) · [quat.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_578cb843d346c7e1).

- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L24320)

  **Форма вызова [`glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L24320):**

  ```lm2
  math\linear\cglm\glmc_quat_for(input_dir input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L146) · [quat.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_94f9f399fa7c423a).

- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L24241)

  **Форма вызова [`glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L24241):**

  ```lm2
  math\linear\cglm\glmc_quat_forp(input_from input_to input_up input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:150](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L150) · [quat.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1559d8899d2cbcc7).

- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L24300)

  **Форма вызова [`glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L24300):**

  ```lm2
  math\linear\cglm\glmc_quat_from_vecs(input_a input_b input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:42](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L42) · [quat.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_780828be1cb63c52).

- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L24672)

  **Форма вызова [`glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L24672):**

  ```lm2
  math\linear\cglm\glmc_quat_look(input_eye input_ori input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:142](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L142) · [quat.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aa65687e03d5422).

- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L21271)

  **Форма вызова [`glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L21271):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate(input_m input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:158](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L158) · [quat.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8baba662a421076b).

- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21320)

  **Форма вызова [`glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L21320):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_at(input_model input_q input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:162](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L162) · [quat.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0907491eb2746e92).

- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21292)

  **Форма вызова [`glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L21292):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_atm(input_m input_q input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:166](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L166) · [quat.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10d7f82c6a8b353a).

- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L26286)

  **Форма вызова [`glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L26286):**

  ```lm2
  math\linear\cglm\glmc_quat_rotatev(input_from input_to input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:154](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L154) · [quat.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dc8211c35554a622).

- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L15639)

  **Форма вызова [`glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L15639):**

  ```lm2
  math\linear\cglm\glms_quat_angle(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:298](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45f563228e041e6d).

- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L15625)

  **Форма вызова [`glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L15625):**

  ```lm2
  math\linear\cglm\glms_quat_axis(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:310](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a3c25b1519c09f9).

- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L13746)

  **Форма вызова [`glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L13746):**

  ```lm2
  math\linear\cglm\glms_quat_for(input_dir input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:502](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e368fc9a602f940).

- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L13930)

  **Форма вызова [`glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L13930):**

  ```lm2
  math\linear\cglm\glms_quat_forp(input_from input_to input_up)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:519](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_024d500f3fdf7e04).

- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L13534)

  **Форма вызова [`glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L13534):**

  ```lm2
  math\linear\cglm\glms_quat_from_vecs(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:165](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_256cb9dc76601d00).

- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L25242)

  **Форма вызова [`glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L25242):**

  ```lm2
  math\linear\cglm\glms_quat_look(input_eye input_ori)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:487](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fded54886c77ad0d).

- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L22360)

  **Форма вызова [`glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L22360):**

  ```lm2
  math\linear\cglm\glms_quat_rotate(input_m input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:549](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f5b9d876a89cf2d).

- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L22374)

  **Форма вызова [`glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L22374):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_at(input_m input_q input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:563](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L563)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c769f98810201a91).

- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L26495)

  **Форма вызова [`glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L26495):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_atm(input_q input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:581](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d42269d3fd81992).

- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L26506)

  **Форма вызова [`glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L26506):**

  ```lm2
  math\linear\cglm\glms_quat_rotatev(input_q input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:534](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_908c6d132529def6).

- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L31346)

  Единичный кватернион от оси и угла. Ось должна иметь единичную длину и угол в радианах.

  **Форма вызова [`qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L31346):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.h:48](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L48) · [fixquat.h:50](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_46412928403c9f3d).

- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L31437)

  Поворот вектора с помощью кватерниона

  **Форма вызова [`qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L31437):**

  ```lm2
  math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [fixquat.h:55](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L55) · [fixquat.h:56](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixquat.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_adf80ad7aeb7cb19).

- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L32016)

  **Форма вызова [`quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L32016):**

  ```lm2
  math\linear\linmath\quat_rotate(input_r input_angle input_axis)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:474](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6ddda6f6d81b91bc).

<a id="family-construction"></a>
### Создание и представление

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `w` | Компоненты кватерниона: векторная часть `x, y, z`, действительная часть `w`. |
| `q`, `src`, `dest` | Исходный кватернион и назначение при копировании; `identity` записывает единичный кватернион. |
| `count` | Число кватернионов в массиве для `identity_array`. |

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L15447)

  скопировать кватернион в другой

  **Форма вызова [`glm_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L15447):**

  ```lm2
  math\linear\cglm\quat_copy(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:184](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L184) · [quat.h:192](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5871231e110cde7a).

- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L15528)

  придает значение идентичности

  **Форма вызова [`glm_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L15528):**

  ```lm2
  math\linear\cglm\quat_identity(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:94](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L94) · [quat.h:101](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17358ef8cfa21d14).

- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19084)

  создать кватернион идентификации каждого элемента данного array кватернионов

  **Форма вызова [`glm_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19084):**

  ```lm2
  math\linear\cglm\quat_identity_array(input_q input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L106) · [quat.h:116](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7fab8163e303aa5).

- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L26472)

  инициализирует кватернион с необработанными значениями

  **Форма вызова [`glm_quat_init`](../../docs/core_catalog/bindings/math.lm2#L26472):**

  ```lm2
  math\linear\cglm\quat_init(input_q input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:125](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L125) · [quat.h:136](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c30aded8ecd0e27a).

- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L18279)

  Создать кватернион из pointer

  **Форма вызова [`glm_quat_make`](../../docs/core_catalog/bindings/math.lm2#L18279):**

  ```lm2
  math\linear\cglm\quat_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:936](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L936) · [quat.h:944](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55a1cd74b3cf1c10).

- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L15421)

  **Форма вызова [`glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L15421):**

  ```lm2
  math\linear\cglm\glmc_quat_copy(input_q input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L38) · [quat.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6f07ab51703caed).

- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L15517)

  **Форма вызова [`glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L15517):**

  ```lm2
  math\linear\cglm\glmc_quat_identity(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:18](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L18) · [quat.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40dfe408a41be291).

- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19077)

  **Форма вызова [`glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19077):**

  ```lm2
  math\linear\cglm\glmc_quat_identity_array(input_q input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:22](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L22) · [quat.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4719f70e81633690).

- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L26462)

  **Форма вызова [`glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L26462):**

  ```lm2
  math\linear\cglm\glmc_quat_init(input_q input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:26](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L26) · [quat.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2dc97e5497c0afca).

- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L18272)

  **Форма вызова [`glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L18272):**

  ```lm2
  math\linear\cglm\glmc_quat_make(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:170](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L170) · [quat.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dc85711a5405cb1).

- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L27804)

  **Форма вызова [`glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L27804):**

  ```lm2
  math\linear\cglm\glms_quat_identity()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [quat.h:82](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_197ffcbf357d855a).

- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19095)

  **Форма вызова [`glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L19095):**

  ```lm2
  math\linear\cglm\glms_quat_identity_array(input_q input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:98](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_401b4032e2dfb0ed).

- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L16735)

  **Форма вызова [`glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L16735):**

  ```lm2
  math\linear\cglm\glms_quat_init(input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:118](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccee383e4a9bed80).

- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L9658)

  **Форма вызова [`glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L9658):**

  ```lm2
  math\linear\cglm\glms_quat_make(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:595](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4e118fccd6a7ca6).

- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L31682)

  **Форма вызова [`quat_identity`](../../docs/core_catalog/bindings/math.lm2#L31682):**

  ```lm2
  math\linear\linmath\quat_identity(input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [linmath.h:449](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8bcc1fee37f014fc).

<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `q`, `r` | Два кватерниона, между которыми выполняется интерполяция. |
| `t` | Параметр интерполяции: 0 соответствует первому, 1 — второму кватерниону. |
| `dest` | Результат интерполяции; `glms_*` возвращает его значением. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L26331)

  интерполирует между двумя кватернионами, используя линейную интерполяцию (LERP)

  **Форма вызова [`glm_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L26331):**

  ```lm2
  math\linear\cglm\quat_lerp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:648](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L648) · [quat.h:659](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L659)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fde879c02479b968).

- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L26340)

  интерполирует между двумя кватернионами, используя линейную интерполяцию (LERP)

  **Форма вызова [`glm_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L26340):**

  ```lm2
  math\linear\cglm\quat_lerpc(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:663](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L663) · [quat.h:674](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4a32d13c23b79a8).

- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L26350)

  интерполирует между двумя кватернионами, выбирая кратчайший путь вращения, используя нормализованную линейную интерполяцию (NLERP)

  **Форма вызова [`glm_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L26350):**

  ```lm2
  math\linear\cglm\quat_nlerp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:678](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L678) · [quat.h:690](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc1041796f792580).

- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L26359)

  интерполирует между двумя кватернионами, используя сферическую линейную интерполяцию (SLERP)

  **Форма вызова [`glm_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L26359):**

  ```lm2
  math\linear\cglm\quat_slerp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:701](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L701) · [quat.h:712](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c311331999ed46f4).

- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L26368)

  интерполирует между двумя кватернионами, используя сферическую линейную интерполяцию (SLERP) и всегда выбирает длинный путь

  **Форма вызова [`glm_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L26368):**

  ```lm2
  math\linear\cglm\quat_slerp_longest(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:746](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L746) · [quat.h:757](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/quat.h#L757)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cd2cdfb547532ca).

- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L26314)

  **Форма вызова [`glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L26314):**

  ```lm2
  math\linear\cglm\glmc_quat_lerp(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:122](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L122) · [quat.c:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa0ec3ebea31c458).

- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L26322)

  **Форма вызова [`glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L26322):**

  ```lm2
  math\linear\cglm\glmc_quat_lerpc(input_from input_to input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:126](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L126) · [quat.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d350a94e75f00742).

- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L26382)

  **Форма вызова [`glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L26382):**

  ```lm2
  math\linear\cglm\glmc_quat_nlerp(input_q input_r input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:130](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L130) · [quat.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9463e80fb690d993).

- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L26390)

  **Форма вызова [`glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L26390):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp(input_q input_r input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:134](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L134) · [quat.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2e414bb6d13c8ca).

- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L26398)

  **Форма вызова [`glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L26398):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp_longest(input_q input_r input_t input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:138](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/call/quat.h#L138) · [quat.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cglm/src/quat.c#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4be63a38e6e90f44).

- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L26520)

  **Форма вызова [`glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L26520):**

  ```lm2
  math\linear\cglm\glms_quat_lerp(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:403](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_71b3229d8e8a0452).

- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L26527)

  **Форма вызова [`glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L26527):**

  ```lm2
  math\linear\cglm\glms_quat_lerpc(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:420](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2261fd39ba081ea4).

- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L26534)

  **Форма вызова [`glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L26534):**

  ```lm2
  math\linear\cglm\glms_quat_nlerp(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:438](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8d76681b9dcc9ec).

- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L26541)

  **Форма вызова [`glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L26541):**

  ```lm2
  math\linear\cglm\glms_quat_slerp(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:455](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc561607a833b8f6).

- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L26548)

  **Форма вызова [`glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L26548):**

  ```lm2
  math\linear\cglm\glms_quat_slerp_longest(input_from input_to input_t)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [quat.h:472](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/quat.h#L472)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7732a902f407a53b).

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
