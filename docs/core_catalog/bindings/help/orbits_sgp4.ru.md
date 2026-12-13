# orbits:sgp4 — справка по методам

Закреплённая версия исходников: `pinned upstream snapshot 2025-10-03`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `gstime`

Найдём гринвичский звёздный угол для юлианской даты 2451545,0 по шкале UT1. Этот угол связывает вращение Земли с направлением на звёзды.

```lm2
SiderealAngle:
    return: double
    run:
        double: julianDate := 2451545.0
        return: orbit\sgp4\gstime(julianDate)
```

Получим около 4,895 радиана. Формулы, работающие в градусах, требуют отдельного перевода.

[`gstime`](#method-capi_321d925afa0ec545)

## Практические примеры

- [Положение спутника в эпоху TLE](#scenario-more_science_satellite_epoch_state)

## Примеры вызовов

[`parseEpoch`](#worked-capi_0a7762e8915ff483) · [`sgp4init`](#worked-capi_e57a6d2055f8f964)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e5b083b5177ef7f8"></a>
## `dpper`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `e3` | `double` | Лунные периодические коэффициенты поправки эксцентриситета. † |
| `ee2` | `double` | Лунные периодические коэффициенты поправки эксцентриситета. † |
| `peo` | `double` | Значение в эпоху, вычитаемое из суммарного солнечно-лунного периодического члена эксцентриситета. † |
| `pgho` | `double` | Значение в эпоху, вычитаемое из суммарного солнечно-лунного периодического члена аргумента перигея. † |
| `pho` | `double` | Значение в эпоху, вычитаемое из суммарного солнечно-лунного периодического члена восходящего узла. † |
| `pinco` | `double` | Значение в эпоху, вычитаемое из суммарного солнечно-лунного периодического члена наклонения. † |
| `plo` | `double` | Значение в эпоху, вычитаемое из суммарного солнечно-лунного периодического члена средней аномалии. † |
| `se2` | `double` | Солнечные периодические коэффициенты поправки эксцентриситета. † |
| `se3` | `double` | Солнечные периодические коэффициенты поправки эксцентриситета. † |
| `sgh2` | `double` | Солнечные периодические коэффициенты поправки аргумента перигея. † |
| `sgh3` | `double` | Солнечные периодические коэффициенты поправки аргумента перигея. † |
| `sgh4` | `double` | Солнечные периодические коэффициенты поправки аргумента перигея. † |
| `sh2` | `double` | Солнечные периодические коэффициенты поправки восходящего узла. † |
| `sh3` | `double` | Солнечные периодические коэффициенты поправки восходящего узла. † |
| `si2` | `double` | Солнечные периодические коэффициенты поправки наклонения. † |
| `si3` | `double` | Солнечные периодические коэффициенты поправки наклонения. † |
| `sl2` | `double` | Солнечные периодические коэффициенты поправки средней аномалии. † |
| `sl3` | `double` | Солнечные периодические коэффициенты поправки средней аномалии. † |
| `sl4` | `double` | Солнечные периодические коэффициенты поправки средней аномалии. † |
| `t` | `double` | Минуты от эпохи для вычисления солнечных и лунных долгопериодических поправок. † |
| `xgh2` | `double` | Лунные периодические коэффициенты поправки аргумента перигея. † |
| `xgh3` | `double` | Лунные периодические коэффициенты поправки аргумента перигея. † |
| `xgh4` | `double` | Лунные периодические коэффициенты поправки аргумента перигея. † |
| `xh2` | `double` | Лунные периодические коэффициенты поправки восходящего узла. † |
| `xh3` | `double` | Лунные периодические коэффициенты поправки восходящего узла. † |
| `xi2` | `double` | Лунные периодические коэффициенты поправки наклонения. † |
| `xi3` | `double` | Лунные периодические коэффициенты поправки наклонения. † |
| `xl2` | `double` | Лунные периодические коэффициенты поправки средней аномалии. † |
| `xl3` | `double` | Лунные периодические коэффициенты поправки средней аномалии. † |
| `xl4` | `double` | Лунные периодические коэффициенты поправки средней аномалии. † |
| `zmol` | `double` | Лунный фазовый угол в эпоху для модели периодических поправок. † |
| `zmos` | `double` | Солнечный фазовый угол в эпоху для модели периодических поправок. † |
| `init` | `char` | Выбирает инициализацию в эпоху (y) либо применение зависящих от времени периодических поправок (n). † |
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |
| `opsmode` | `char` | Режим работы: a выбирает историческую обработку углов AFSPC, i — улучшенный режим. † |

```c
void dpper ( double e3 , double ee2 , double peo , double pgho , double pho , double pinco , double plo , double se2 , double se3 , double sgh2 , double sgh3 , double sgh4 , double sh2 , double sh3 , double si2 , double si3 , double sl2 , double sl3 , double sl4 , double t , double xgh2 , double xgh3 , double xgh4 , double xh2 , double xh3 , double xi2 , double xi3 , double xl2 , double xl3 , double xl4 , double zmol , double zmos , char init , ElsetRec * rec , char opsmode )
```

**Нативный результат:** `void`.

**Форма вызова [`dpper`](../orbit.lm2#L125):**

```lm2
orbit\sgp4\dpper(input_e3 input_ee2 input_peo input_pgho input_pho input_pinco input_plo input_se2 input_se3 input_sgh2 input_sgh3 input_sgh4 input_sh2 input_sh3 input_si2 input_si3 input_sl2 input_sl3 input_sl4 input_t input_xgh2 input_xgh3 input_xgh4 input_xh2 input_xh3 input_xi2 input_xi3 input_xl2 input_xl3 input_xl4 input_zmol input_zmos input_init input_rec input_opsmode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура dpper

эта процедура обеспечивает долгопериодические периодические вклады в дальний космос в средние элементы.  по замыслу эти периодики равны нулю в эпоху.
раньше это была dscom, которая включала инициализацию, но на самом деле это повторяющаяся function.

автор : Дэвид Валладо 719-573-2600   28 jun 2005

входы:
e3 - ee2 - peo - pgho - pho - pinco - plo - se2, se3, sgh2, sgh3, sgh4, sh2, sh3, si2, si3, sl2, sl3, sl4 - t - xh2, xh3, xi2, xi3, xl2, xl3, xl4 - zmol - zmos - ep - эксцентриситет 0.0 - 1.0
inclo - наклонение - необходимо для модификации лиддана nodep - прямое восхождение восходящего узла argpp - argument перигея mp - средняя аномалия

выходы:
ep - эксцентриситет 0.0 - 1.0
inclp - наклонение nodep - прямое восхождение восходящего узла argpp - argument перигея mp - средняя аномалия

местные жители:
alfdp - betdp - cosip , sinip , cosop , sinop , dalf - dbet - dls - f2, f3 - pe - pgh - ph - pinc - pl - sel , ses , sghl , sghs , shl , shs , sil , sinzf , sis , sll , sls xls - xnoh - zf - зм -

муфта:
нет.

ссылки:
Хутс, Рерих, отчет о космической трассе Норад #3 1980
hoots, отчет о космической трассе Норад #6 1986
Hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-130)

Источник: [SGP4.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-63) · [SGP4.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-251) · [Адаптер LMX: orbit.lm2:51](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-51)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:251 (sgp4: dpper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-251) · [Адаптер LMX: orbit.lm2:51](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-51)


<a id="method-capi_9b9904d9db6a9cfc"></a>
## `dscom`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epoch` | `double` | Эпоха в днях от 0 января 1950 года (31 декабря 1949 года), согласно соглашению SGP4. † |
| `ep` | `double` | Eccentricity орбиты. |
| `argpp` | `double` | Аргумент перигея. |
| `tc` | `double` | Смещение времени в минутах для вычисления фазовых и звёздно-временных членов глубокого космоса. † |
| `inclp` | `double` | Inclination орбиты. |
| `nodep` | `double` | Right ascension восходящего узла. |
| `np` | `double` | Mean motion. |
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |

```c
void dscom ( double epoch , double ep , double argpp , double tc , double inclp , double nodep , double np , ElsetRec * rec )
```

**Нативный результат:** `void`.

**Форма вызова [`dscom`](../orbit.lm2#L151):**

```lm2
orbit\sgp4\dscom(input_epoch input_ep input_argpp input_tc input_inclp input_nodep input_np input_rec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура dscom

эта процедура обеспечивает общие элементы дальнего космоса, используемые как secular, так и periodic подпрограммами.  ввод предоставляется, как показано. раньше эта процедура называлась dpper, но ее function не были хорошо организованы.

автор : Дэвид Валладо 719-573-2600   28 jun 2005

Входы         :
epoch       -
ep          - эксцентриситет
argpp       - argument перигея
tc          -
inclp       - наклонение
nodep       - прямое восхождение восходящего узла
np          - среднее движение

Выходы        :
sinim  , cosim  , sinomm , cosomm , snodm  , cnodm
day         -
e3          -
ee2         -
em          - эксцентриситет
emsq        - квадрат эксцентриситета
gam         -
peo         -
pgho        -
pho         -
pinco       -
plo         -
rtemsq      -
se2, se3         -
sgh2, sgh3, sgh4        -
sh2, sh3, si2, si3, sl2, sl3, sl4         -
s1, s2, s3, s4, s5, s6, s7          -
ss1, ss2, ss3, ss4, ss5, ss6, ss7, sz1, sz2, sz3         -
sz11, sz12, sz13, sz21, sz22, sz23, sz31, sz32, sz33        -
xgh2, xgh3, xgh4, xh2, xh3, xi2, xi3, xl2, xl3, xl4         -
nm          - среднее движение
z1, z2, z3, z11, z12, z13, z21, z22, z23, z31, z32, z33         -
zmol        -
zmos        -

Локальные переменные:
a1, a2, a3, a4, a5, a6, a7, a8, a9, a10         -
betasq      -
cc          -
ctem, stem        -
x1, x2, x3, x4, x5, x6, x7, x8          -
xnodce      -
xnoi        -
zcosg  , zsing  , zcosgl , zsingl , zcosh  , zsinh  , zcoshl , zsinhl ,
zcosi  , zsini  , zcosil , zsinil ,
zx          -
zy          -

Связанные вызовы:
Нет.

ссылки:
Хутс, Рерих, отчет о космической трассе Норада #3 1980
hoots, отчет о космической трассе Норада #6 1986
hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-331)

Источник: [SGP4.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-263) · [SGP4.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-260) · [Адаптер LMX: orbit.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-130) · [SGP4.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-276) · [SGP4.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-275) · [SGP4.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-278) · [SGP4.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-279) · [SGP4.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-280)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:260 (sgp4: dscom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-260) · [Адаптер LMX: orbit.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-130)


<a id="method-capi_fb4d76cc4ddbd5fc"></a>
## `dsinit`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tc` | `double` | Смещение времени в минутах для вычисления фазовых и звёздно-временных членов глубокого космоса. † |
| `xpidot` | `double` | Сумма вековых скоростей аргумента перигея и восходящего узла: argpdot + nodedot. † |
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |

```c
void dsinit ( double tc , double xpidot , ElsetRec * rec )
```

**Нативный результат:** `void`.

**Форма вызова [`dsinit`](../orbit.lm2#L166):**

```lm2
orbit\sgp4\dsinit(input_tc input_xpidot input_rec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура dsinit

эта процедура обеспечивает вклад глубокого космоса в среднюю точку движения из-за геопотенциального резонанса с полудневными и однодневными орбитами.

автор : Дэвид Валладо 719-573-2600   28 jun 2005

входы:
xke - обратная величина тумина cosim, sinim- emsq - квадрат эксцентриситета argpo - argument перигея s1, s2, s3, s4, s5 - ss1, ss2, ss3, ss4, ss5 - sz1, sz3, sz11, sz13, sz21, sz23, sz31, sz33 - t - время tc - gsto - сидерическое время по Гринвичу rad mo - средняя аномалия mdot - средняя аномалия dot (скорость) no - среднее движение nodeo - прямое восхождение восходящего узла nodedot - прямое восхождение восходящего узла dot (скорость) xpidot - z1, z3, z11, z13, z21, z23, z31, z33 - eccm - эксцентриситет argpm - argument перигея inclm - наклонение mm - средняя аномалия xn - среднее движение nodem - прямое восхождение восходящего узла

выходы:
em - эксцентриситет argpm - argument перигея inclm - наклонение mm - средняя аномалия nm - среднее движение nodem - прямое восхождение восходящего узла irez - flag резонанса 0-нет, 1-один день, 2-полдня за раз - d2201, d2211, d3210, d3222, d4410, d4422, d5220, d5232, d5421, d5433 - dedt - дидт - dmdt - dndt - dnodt - domdt - del1, del2, del3 - ses , sghl , sghs , sgs , shl , shs , sis , sls theta - xfact - xlamo - xli - xni

местные жители:
ainv2 - aonv - cosisq - eoc - f220, f221, f311, f321, f322, f330, f441, f442, f522, f523, f542, f543 - g200, g201, g211, g300, g310, g322, g410, g422, g520, g521, g532, g533 - sini2 - temp - temp1 - тета - xno2 -
муфта:
getgradconst — больше не используется

ссылки:
Хутс, Рерих, отчет о космической трассе Норада #3 1980
hoots, отчет о космической трассе Норада #6 1986
hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-594)

Источник: [SGP4.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-513) · [SGP4.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-263) · [Адаптер LMX: orbit.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-156)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:263 (sgp4: dsinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-263) · [Адаптер LMX: orbit.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-156)


<a id="method-capi_3ed810363f5a1837"></a>
## `dspace`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tc` | `double` | Смещение времени в минутах для вычисления фазовых и звёздно-временных членов глубокого космоса. † |
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |

```c
void dspace ( double tc , ElsetRec * rec )
```

**Нативный результат:** `void`.

**Форма вызова [`dspace`](../orbit.lm2#L191):**

```lm2
orbit\sgp4\dspace(input_tc input_rec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура

эта процедура обеспечивает вклад глубокого космоса в средние элементы для возмущения третьего тела.  эти эффекты были усреднены за один оборот Солнца и Луны.  Для эффектов земного резонанса эффекты были усреднены без учета оборотов спутника.
(среднее движение)

автор : Дэвид Валладо 719-573-2600   28 jun 2005

входы:
d2201, d2211, d3210, d3222, d4410, d4422, d5220, d5232, d5421, d5433 - dedt - del1, del2, del3 - Didt - dmdt - dnodt - domdt - irez - flag для резонанса 0-none, 1-один день, 2-полдня argpo - argument перигея argpdot - argument перигея точка (скорость) t - время tc - gsto - gst xfact - xlamo - no - среднее движение atime - em - эксцентриситет ft - argpm - argument перигея inclm - наклонение xli - мм - среднее аномалия xni - узел среднего движения - прямое восхождение восходящего узла

выходы:
atime - em - эксцентриситет argpm - argument перигея inclm - наклонение xli - mm - средняя аномалия xni - nodem - прямое восхождение восходящего узла dndt - nm - среднее движение

местные жители:
delt - ft - theta - x2li - x2omi - xl - xldot - xnddt - xndt - xomi -

муфта:
нет -

ссылки:
Хутс, Рерих, отчет о космической трассе Норада #3 1980
hoots, отчет о космической трассе Норада #6 1986
hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-874)

Источник: [SGP4.c:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-801) · [SGP4.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-265) · [Адаптер LMX: orbit.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-183)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:265 (sgp4: dspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-265) · [Адаптер LMX: orbit.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-183)


<a id="method-capi_140d403250088d3c"></a>
## `getRV`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tle` | `@TLE` | Данные двухстрочного набора орбитальных элементов вместе с инициализированной записью SGP4 и статусом расчёта. † |
| `minutesAfterEpoch` | `double` | Время расчёта в минутах относительно эпохи TLE. † |
| `r` | `@[]double` | Выходной трёхкомпонентный вектор положения спутника в километрах из расчёта SGP4. † |
| `v` | `@[]double` | Выходной трёхкомпонентный вектор скорости спутника в километрах в секунду. † |

```c
void getRV ( TLE * tle , double minutesAfterEpoch , double r [ 3 ] , double v [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`getRV`](../orbit.lm2#L273):**

```lm2
orbit\sgp4\getRV(input_tle input_minutesAfterEpoch input_r input_v)
```

**Реализация C:** [TLE.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-173)

Источник: [TLE.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-34) · [Адаптер LMX: orbit.lm2:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-263)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: TLE.h:34 (sgp4: getRV)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-34) · [Адаптер LMX: orbit.lm2:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-263)

<a id="scenario-more_science_satellite_epoch_state"></a>
**Положение спутника в эпоху TLE**

Разберём две строки орбитальных элементов спутника 00005 из проверочного примера SGP4. Вызов с нулём минут возвращает состояние в эпоху этих элементов, в системе координат TEME.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/orbit.lm2"
include: "../bindings/math.lm2"

SatelliteEpochState:
    return: int
    run:
        [70]char: line1
        [70]char: line2
        Standard\strcpy(@line1[0] "1 00005U 58002B   00179.78495062  .00000023  00000-0  28098-4 0  4753")
        Standard\strcpy(@line2[0] "2 00005  34.2682 348.7242 1859667 331.7664  19.3264 10.82419157413667")
        orbit\sgp4\TLE: tle
        Standard\memset(@tle 0 sizeof(tle))
        [3]double: position
        [3]double: velocity
        [3]double: expected_position := [7022.46529266, -1400.08296755, 0.03995155]
        [3]double: expected_velocity := [1.893841015, 6.405893759, 4.534807250]
        orbit\parseLines(@tle @line1[0] @line2[0])
        orbit\getRV(@tle 0 @position[0] @velocity[0])
        Standard\assert(tle\sgp4Error = 0)
        int: i := 0
        while: i < 3
            Standard\assert(math\fabs(position[i] - expected_position[i]) < 1e-5)
            Standard\assert(math\fabs(velocity[i] - expected_velocity[i]) < 1e-8)
            i := i + 1
        Standard\puts("SGP4 epoch state matches position (km) and velocity (km/s) reference")
        return: 0
```

Положение согласуется с эталоном [7022.46529266,−1400.08296755,0.03995155] км в пределах 10⁻⁵ км; скорость проверяется отдельно в км/с с допуском 10⁻⁸.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_satellite_epoch_state.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_satellite_epoch_state.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_11f80119cd8d76ac"></a>
## `getRVForDate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tle` | `@TLE` | Данные двухстрочного набора орбитальных элементов вместе с инициализированной записью SGP4 и статусом расчёта. † |
| `millisSince1970` | `long` | Запрашиваемая дата расчёта в миллисекундах от эпохи Unix. † |
| `r` | `@[]double` | Выходной трёхкомпонентный вектор положения спутника в километрах из расчёта SGP4. † |
| `v` | `@[]double` | Выходной трёхкомпонентный вектор скорости спутника в километрах в секунду. † |

```c
void getRVForDate ( TLE * tle , long millisSince1970 , double r [ 3 ] , double v [ 3 ] )
```

**Нативный результат:** `void`.

**Форма вызова [`getRVForDate`](../orbit.lm2#L288):**

```lm2
orbit\sgp4\getRVForDate(input_tle input_millisSince1970 input_r input_v)
```

**Реализация C:** [TLE.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-166)

Источник: [TLE.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-32) · [Адаптер LMX: orbit.lm2:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-278)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: TLE.h:32 (sgp4: getRVForDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-32) · [Адаптер LMX: orbit.lm2:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-278)


<a id="method-capi_335838512bf0a658"></a>
## `getgravconst`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `whichconst` | `int` | Набор констант: wgs72old, wgs72 или wgs84. |
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |

```c
void getgravconst ( int whichconst , ElsetRec * rec )
```

**Нативный результат:** `void`.

**Форма вызова [`getgravconst`](../orbit.lm2#L228):**

```lm2
orbit\sgp4\getgravconst(input_whichconst input_rec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function getgradconst

эта function получает константы для распространителя. Обратите внимание, что mu обозначен для облегчения сравнения с более новыми моделями. обычно используется wgs72.

автор : Дэвид Валладо 719-573-2600   21 jul 2006

входы:
Whichconst - какой набор констант использовать wgs72old, wgs72, wgs84

выходы:
tumin - минуты в одной единице времени mu - гравитационный parameter Земли radiusearthkm - радиус Земли в км xke - обратная величина тумина j2, j3, j4 - ненормированные значения зональных гармоник j3oj2 - j3, разделенные на j2

местные жители:

муфта:
нет

ссылки:
Отчет о космической трассе Норада #3 Валладо, Кроуфорд, Хуйсак, Келсо 2006
---------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1859)

Источник: [SGP4.c:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1829) · [SGP4.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-273) · [Адаптер LMX: orbit.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-220) · [SGP4.c:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1839)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:273 (sgp4: getgravconst)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-273) · [Адаптер LMX: orbit.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-220)


<a id="method-capi_321d925afa0ec545"></a>
## `gstime`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jdut1` | `double` | Julian Date в шкале UT1, в днях от epoch в 4713 году до н. э. |

**Тип результата LMX:** `double`.

```c
double gstime ( double jdut1 )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
orbit\sgp4\gstime(2451545.0)
```

Ожидаемый результат — `4.894961212823059`.

**Форма вызова [`gstime`](../orbit.lm2#L33):**

```lm2
orbit\sgp4\gstime(input_jdut1)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function gstime

эта function находит гринвичское звездное время.

автор : Дэвид Валладо 719-573-2600    1 мар 2001

входные данные описание диапазон / единицы измерения jdut1 - юлианская дата в ut1 днях от 4713 до н.э.

выходы:
gstime - гринвичское звездное время 0 в 2pi рад

местные жители:
temp - временная переменная для двойников rad tut1 - юлианские столетия из эпохи ян 1, 2000 12 h (ut1)

муфта:
нет

ссылки:
валладо 2013, 187, eq 3-45
---------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1928)

Источник: [SGP4.c:1902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1902) · [SGP4.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-275) · [Адаптер LMX: orbit.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-27) · [SGP4.c:1911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1911)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:275 (sgp4: gstime)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-275) · [Адаптер LMX: orbit.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-27)


<a id="method-capi_c8c3fa1d86f6a2b3"></a>
## `initl`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `epoch` | `double` | Epoch time, в днях от 0 января 1950 года, 00:00. |
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |

```c
void initl ( double epoch , ElsetRec * rec )
```

**Нативный результат:** `void`.

**Форма вызова [`initl`](../orbit.lm2#L179):**

```lm2
orbit\sgp4\initl(input_epoch input_rec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура инициализации

эта процедура инициализирует распространитель spg4. здесь объединена вся инициализация вместо множества циклов внутри других подпрограмм.

автор : Дэвид Валладо 719-573-2600   28 jun 2005

входы:
satn - номер спутника - не требуется, помещается в satrec xke - обратная величина тумина j2 - j2 зональная гармоника ecco - эксцентриситет 0.0 - 1.0
epoch - эпоха времени в днях с января 0, 1950. 0 hr inclo - наклонение спутника no - среднее движение спутника

выходы:
ainv - 1.0 / a ao - большая полуось con41 - con42 - 1.0 - 5.0 cos(i) cosio - косинус наклона cosio2 - квадрат cosio eccsq - method квадрата эксцентриситета - flag для глубокого космоса 'd', 'n'
omeosq - 1.0 - ecco * ecco posq - квадрат полупараметра rp - радиус перигея rteosq - квадратный корень из (1.0 - ecco*ecco) sinio - синус наклонения gsto - gst во время наблюдения rad no - среднее движение спутника

местные жители:
ак - д1 - дель - адель - по -

муфта:
getgradconst - больше не используется gstime - найти звездное время по Гринвичу от юлианской даты

ссылки:
Хутс, Рерих, отчет о космической трассе Норада #3 1980
hoots, отчет о космической трассе Норада #6 1986
hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1066)

Источник: [SGP4.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1013) · [SGP4.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-267) · [Адаптер LMX: orbit.lm2:171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-171) · [SGP4.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1027)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:267 (sgp4: initl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-267) · [Адаптер LMX: orbit.lm2:171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-171)


<a id="method-capi_66143cc0ee8ca1e7"></a>
## `jday`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `year` | `int` | Год: от 1900 до 2100. |
| `mon` | `int` | Месяц: от 1 до 12. |
| `day` | `int` | День месяца: от 1 до 28, 29, 30 или 31. |
| `hr` | `int` | Час universal time: от 0 до 23. |
| `minute` | `int` | Минутная составляющая календарного времени, переводимого в юлианскую дату. † |
| `sec` | `double` | Секунды universal time: от 0.0 до 59.999. |
| `jd` | `@double` | Целая часть Julian Date, в днях от начала Julian calendar epoch в 4713 году до н. э. |
| `jdfrac` | `@double` | Дробная часть суток Julian Date, отсчитываемой от epoch в 4713 году до н. э. |

```c
void jday ( int year , int mon , int day , int hr , int minute , double sec , double * jd , double * jdfrac )
```

**Нативный результат:** `void`.

**Форма вызова [`jday`](../orbit.lm2#L215):**

```lm2
orbit\sgp4\jday(input_year input_mon input_day input_hr input_minute input_sec input_jd input_jdfrac)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура jday

эта процедура находит юлианскую дату по году, месяцу, дню и времени.
Юлианская дата определяется каждым днем, прошедшим с полудня января 1, 4713 bc.

алгоритм: для эффективности вычислите ответ за один шаг

автор : Дэвид Валладо 719-573-2600    1 мар 2001

входы описание диапазон/единицы год - год 1900 .. 2100
mon - месяц 1 .. 12
day - день 1 .. 28,29,30,31
hr - часы всемирного времени 0 .. 23
min - минуты всемирного времени 0 .. 59
sec - всемирного времени секунды 0.0 .. 59.999

Выходные данные:
jd — дни юлианской даты от 4713 до н. э. jdfrac — доля юлианской даты в днях от 4713 до н. э.

местные жители:
нет.

муфта:
нет.

ссылки:
валладо 2013, 183, alg 14, бывший 3-4
---------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1977)

Источник: [SGP4.c:1944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1944) · [SGP4.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-277) · [Адаптер LMX: orbit.lm2:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-196) · [SGP4.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1958) · [SGP4.c:1959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1959) · [SGP4.c:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1964) · [SGP4.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1965) · [SGP4.c:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1957) · [SGP4.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1961) · [SGP4.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1956)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:277 (sgp4: jday)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-277) · [Адаптер LMX: orbit.lm2:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-196)


<a id="method-capi_0a7762e8915ff483"></a>
## `parseEpoch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rec` | `@ElsetRec` | Запись спутника с эпохой, элементами орбиты, гравитационными константами и сохранёнными коэффициентами распространения SGP4. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `long`.

```c
long parseEpoch ( ElsetRec * rec , char * str )
```

**Нативный результат:** `long`.

**Форма вызова [`parseEpoch`](../orbit.lm2#L258):**

```lm2
orbit\sgp4\parseEpoch(input_rec input_str)
```

<a id="worked-capi_0a7762e8915ff483"></a>
**Пример на LMX · `parseEpoch`**

Сверим ответ `parseEpoch` с контрольным значением `expected` того же типа.

```lm2
long: observed := orbit\sgp4\parseEpoch(rec str)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [TLE.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-90)

Источник: [TLE.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-30) · [Адаптер LMX: orbit.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-250)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: TLE.h:30 (sgp4: parseEpoch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-30) · [Адаптер LMX: orbit.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-250)


<a id="method-capi_d70ec05929b7d3cb"></a>
## `parseLines`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tle` | `@TLE` | Данные двухстрочного набора орбитальных элементов вместе с инициализированной записью SGP4 и статусом расчёта. † |
| `line1` | `@char` | Первая текстовая строка TLE с идентификатором спутника, эпохой и параметрами сопротивления. † |
| `line2` | `@char` | Вторая текстовая строка TLE с наклонением, узлом, эксцентриситетом, перигеем, средней аномалией и средним движением. † |

```c
void parseLines ( TLE * tle , char * line1 , char * line2 )
```

**Нативный результат:** `void`.

**Форма вызова [`parseLines`](../orbit.lm2#L302):**

```lm2
orbit\sgp4\parseLines(input_tle input_line1 input_line2)
```

**Реализация C:** [TLE.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=ru#line-16)

Источник: [TLE.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-28) · [Адаптер LMX: orbit.lm2:293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-293)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: TLE.h:28 (sgp4: parseLines)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=ru#line-28) · [Адаптер LMX: orbit.lm2:293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-293)


<a id="method-capi_8d2e944f9c998fbb"></a>
## `sgp4`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `satrec` | `@ElsetRec` | Структура, инициализированная вызовом sgp4init(). |
| `tsince` | `double` | Время с epoch, в минутах. |
| `r` | `@double` | Position vector, в km. |
| `v` | `@double` | Velocity, в km/sec. |

**Тип результата LMX:** `native_bool`.

```c
bool sgp4 ( ElsetRec * satrec , double tsince , double * r , double * v )
```

**Нативный результат:** `bool`.

**Форма вызова [`sgp4`](../orbit.lm2#L245):**

```lm2
orbit\sgp4\sgp4(input_satrec input_tsince input_r input_v)
```

<details>
<summary>Подробности из документации библиотеки</summary>

процедура sgp4

эта процедура представляет собой модель прогнозирования sgp4 от космического командования. это обновленная и объединенная версия sgp4 и sdp4, которые изначально были опубликованы отдельно в отчете о космосе #3. эта версия соответствует методологии из статьи aiaa (2006), описывающей историю и развитие кода.

автор : Дэвид Валладо 719-573-2600   28 jun 2005

входы:
satrec — structure, инициализированная из вызова sgp4init().
tsince - время с эпохи (минуты)

выходы:
r - вектор положения, км v - скорость, км/сек. Код возврата - ненулевое значение в случае ошибки.
1 - средние элементы, ecc >= 1.0 или ecc < -0.001 или a < 0.95 er 2 - среднее движение менее 0.0
3 - pert элементов, ecc < 0.0 или ecc > 1.0
4 - полуширокая прямая кишка < 0.0
5 - epoch элементы суборбитальные 6 - спутник распался

местные жители:
am - axnl, aynl - betal - cosim, sinim, cosomm, sinomm, cnod, snod, cos2u, sin2u, coseo1, sineo1, cosi, sini, cosip, sinip, cosisq, cossu, sinsu, cosu, sinu delm - delomg - dndt - eccm - emsq - ecose - el2 - eo1 - eccp - esine - argpm - argpp - omgadf -c pl - r - rtemsq - rdotl - rl - rvdot - rvdotl - su - t2, t3, t4, tc tem5, temp, temp1, temp2, tempa, tempe, templ u, ux, uy , uz , vx , vy , vz inclm - наклонение mm - средняя аномалия nm - среднее движение nodem - прямая восходящая восходящая вершина xinc - xincp - xl - xlm - mp - xmdf - xmx - xmy - nodedf -
xnode-nodep-np-

муфта:
getgradconst — больше не используется. Переменные содержатся в пространстве satrec dpper dpspace.

ссылки:
Хутс, Рерих, отчет о космической трассе Норада #3 1980
hoots, отчет о космической трассе Норада #6 1986
hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:1543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1543)

Источник: [SGP4.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1456) · [SGP4.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-271) · [Адаптер LMX: orbit.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-233) · [SGP4.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1473) · [SGP4.c:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1469) · [SGP4.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1470) · [SGP4.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1474)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:271 (sgp4: sgp4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-271) · [Адаптер LMX: orbit.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-233)


<a id="method-capi_e57a6d2055f8f964"></a>
## `sgp4init`

-----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opsmode` | `char` | Режим работы: a — AFSPC, i — improved. |
| `satrec` | `@ElsetRec` | Общие значения для последующих вызовов. |

**Тип результата LMX:** `native_bool`.

```c
bool sgp4init ( char opsmode , ElsetRec * satrec )
```

**Нативный результат:** `bool`.

**Форма вызова [`sgp4init`](../orbit.lm2#L46):**

```lm2
orbit\sgp4\sgp4init(input_opsmode input_satrec)
```

<a id="worked-capi_e57a6d2055f8f964"></a>
**Пример на LMX · `sgp4init`**

Сохраним ответ `sgp4init` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := orbit\sgp4\sgp4init(opsmode satrec)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

<details>
<summary>Подробности из документации библиотеки</summary>

процедура sgp4init

эта процедура инициализирует переменные для sgp4.

автор : Дэвид Валладо 719-573-2600   28 jun 2005

Входы         :
opsmode     - режим работы afspc или improved 'a', 'i'
whichconst  - используемый набор констант  72, 84
satn        - номер спутника
bstar       - коэффициент сопротивления type sgp4              kg/m2er
ecco        - эксцентриситет
epoch       - время epoch в днях от jan 0, 1950. 0 hr
argpo       - argument перигея (выход при ds)
inclo       - наклонение
mo          - средняя аномалия (выход при ds)
no          - среднее движение
nodeo       - прямое восхождение восходящего узла

выходы:
satrec — общие значения для последующих вызовов. Код возврата — ненулевое значение в случае ошибки.
1 - средние элементы, ecc >= 1.0 или ecc < -0.001 или a < 0.95 er 2 - среднее движение менее 0.0
3 - pert элементов, ecc < 0.0 или ecc > 1.0
4 - semi-latus rectum < 0.0
5 - epoch элементы суборбитальные 6 - спутник распался

Локальные переменные:
cnodm  , snodm  , cosim  , sinim  , cosomm , sinomm
cc1sq  , cc2    , cc3
coef   , coef1
cosio4      -
day         -
dndt        -
em          - эксцентриситет
emsq        - квадрат эксцентриситета
eeta        -
etasq       -
gam         -
argpm       - argument перигея
nodem       -
inclm       - наклонение
mm          - средняя аномалия
nm          - среднее движение
perige      - перигей
pinvsq      -
psisq       -
qzms24      -
rtemsq      -
s1, s2, s3, s4, s5, s6, s7          -
sfour       -
ss1, ss2, ss3, ss4, ss5, ss6, ss7         -
sz1, sz2, sz3
sz11, sz12, sz13, sz21, sz22, sz23, sz31, sz32, sz33        -
tc          -
temp        -
temp1, temp2, temp3       -
tsi         -
xpidot      -
xhdot1      -
z1, z2, z3          -
z11, z12, z13, z21, z22, z23, z31, z32, z33         -

Связанные вызовы:
getgravconst-
initl       -
dscom       -
dpper       -
dsinit      -
sgp4        -

ссылки:
Хутс, Рерих, отчет о космической трассе Норада #3 1980
hoots, отчет о космической трассе Норада #6 1986
hoots, Шумахер и Гловер 2004 Валладо, Кроуфорд, Хуйсак, Келсо 2006
----------------------------------------------------------------------------

</details>

**Реализация C:** [SGP4.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1211)

Источник: [SGP4.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1129) · [SGP4.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-269) · [Адаптер LMX: orbit.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-38) · [SGP4.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1138) · [SGP4.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=ru#line-1151)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Simplified perturbations models (англ.)](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Википедия: Астродинамика](https://ru.wikipedia.org/wiki/%D0%90%D1%81%D1%82%D1%80%D0%BE%D0%B4%D0%B8%D0%BD%D0%B0%D0%BC%D0%B8%D0%BA%D0%B0) · [Исходник C: SGP4.h:269 (sgp4: sgp4init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=ru#line-269) · [Адаптер LMX: orbit.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=ru#line-38)
