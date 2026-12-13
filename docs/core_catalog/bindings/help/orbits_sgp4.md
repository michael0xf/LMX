# orbits:sgp4 — method reference

Pinned source version: `pinned upstream snapshot 2025-10-03`. License: Unlicense.

<a id="example"></a>
## LMX example · `gstime`

Find the Greenwich sidereal angle at Julian date 2451545.0 on the UT1 time scale. This angle relates Earth’s rotation to the stars.

```lm2
SiderealAngle:
    return: double
    run:
        double: julianDate := 2451545.0
        return: orbit\sgp4\gstime(julianDate)
```

The result is about 4.895 radians. Convert it before using a formula in degrees.

[`gstime`](#method-capi_321d925afa0ec545)

## Practical examples

- [A satellite state at its TLE epoch](#scenario-more_science_satellite_epoch_state)

## Function examples

[`parseEpoch`](#worked-capi_0a7762e8915ff483) · [`sgp4init`](#worked-capi_e57a6d2055f8f964)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e5b083b5177ef7f8"></a>
## `dpper`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e3` | `double` | Lunar periodic coefficients for the eccentricity correction. † |
| `ee2` | `double` | Lunar periodic coefficients for the eccentricity correction. † |
| `peo` | `double` | Epoch offset subtracted from the combined solar/lunar eccentricity periodic term. † |
| `pgho` | `double` | Epoch offset subtracted from the combined solar/lunar argument-of-perigee periodic term. † |
| `pho` | `double` | Epoch offset subtracted from the combined solar/lunar ascending-node periodic term. † |
| `pinco` | `double` | Epoch offset subtracted from the combined solar/lunar inclination periodic term. † |
| `plo` | `double` | Epoch offset subtracted from the combined solar/lunar mean-anomaly periodic term. † |
| `se2` | `double` | Solar periodic coefficients for the eccentricity correction. † |
| `se3` | `double` | Solar periodic coefficients for the eccentricity correction. † |
| `sgh2` | `double` | Solar periodic coefficients entering the argument-of-perigee correction. † |
| `sgh3` | `double` | Solar periodic coefficients entering the argument-of-perigee correction. † |
| `sgh4` | `double` | Solar periodic coefficients entering the argument-of-perigee correction. † |
| `sh2` | `double` | Solar periodic coefficients entering the ascending-node correction. † |
| `sh3` | `double` | Solar periodic coefficients entering the ascending-node correction. † |
| `si2` | `double` | Solar periodic coefficients for the inclination correction. † |
| `si3` | `double` | Solar periodic coefficients for the inclination correction. † |
| `sl2` | `double` | Solar periodic coefficients for the mean-anomaly correction. † |
| `sl3` | `double` | Solar periodic coefficients for the mean-anomaly correction. † |
| `sl4` | `double` | Solar periodic coefficients for the mean-anomaly correction. † |
| `t` | `double` | Minutes since epoch used to evaluate the solar and lunar long-period corrections. † |
| `xgh2` | `double` | Lunar periodic coefficients entering the argument-of-perigee correction. † |
| `xgh3` | `double` | Lunar periodic coefficients entering the argument-of-perigee correction. † |
| `xgh4` | `double` | Lunar periodic coefficients entering the argument-of-perigee correction. † |
| `xh2` | `double` | Lunar periodic coefficients entering the ascending-node correction. † |
| `xh3` | `double` | Lunar periodic coefficients entering the ascending-node correction. † |
| `xi2` | `double` | Lunar periodic coefficients for the inclination correction. † |
| `xi3` | `double` | Lunar periodic coefficients for the inclination correction. † |
| `xl2` | `double` | Lunar periodic coefficients for the mean-anomaly correction. † |
| `xl3` | `double` | Lunar periodic coefficients for the mean-anomaly correction. † |
| `xl4` | `double` | Lunar periodic coefficients for the mean-anomaly correction. † |
| `zmol` | `double` | Lunar phase angle at epoch used by the periodic correction model. † |
| `zmos` | `double` | Solar phase angle at epoch used by the periodic correction model. † |
| `init` | `char` | Selects initialization at epoch (y) or application of time-dependent periodic corrections (n). † |
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |
| `opsmode` | `char` | Operation mode: a selects the historical AFSPC angle handling; i selects the improved mode. † |

```c
void dpper ( double e3 , double ee2 , double peo , double pgho , double pho , double pinco , double plo , double se2 , double se3 , double sgh2 , double sgh3 , double sgh4 , double sh2 , double sh3 , double si2 , double si3 , double sl2 , double sl3 , double sl4 , double t , double xgh2 , double xgh3 , double xgh4 , double xh2 , double xh3 , double xi2 , double xi3 , double xl2 , double xl3 , double xl4 , double zmol , double zmos , char init , ElsetRec * rec , char opsmode )
```

**Native result:** `void`.

**Call shape [`dpper`](../orbit.lm2#L125):**

```lm2
orbit\sgp4\dpper(input_e3 input_ee2 input_peo input_pgho input_pho input_pinco input_plo input_se2 input_se3 input_sgh2 input_sgh3 input_sgh4 input_sh2 input_sh3 input_si2 input_si3 input_sl2 input_sl3 input_sl4 input_t input_xgh2 input_xgh3 input_xgh4 input_xh2 input_xh3 input_xi2 input_xi3 input_xl2 input_xl3 input_xl4 input_zmol input_zmos input_init input_rec input_opsmode)
```

<details>
<summary>Details from the library documentation</summary>

procedure dpper

this procedure provides deep space long period periodic contributions
to the mean elements.  by design, these periodics are zero at epoch.
this used to be dscom which included initialization, but it's really a
recurring function.

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
e3          -
ee2         -
peo         -
pgho        -
pho         -
pinco       -
plo         -
se2 , se3 , sgh2, sgh3, sgh4, sh2, sh3, si2, si3, sl2, sl3, sl4 -
t           -
xh2, xh3, xi2, xi3, xl2, xl3, xl4 -
zmol        -
zmos        -
ep          - eccentricity                           0.0 - 1.0
inclo       - inclination - needed for lyddane modification
nodep       - right ascension of ascending node
argpp       - argument of perigee
mp          - mean anomaly

outputs       :
ep          - eccentricity                           0.0 - 1.0
inclp       - inclination
nodep        - right ascension of ascending node
argpp       - argument of perigee
mp          - mean anomaly

locals        :
alfdp       -
betdp       -
cosip  , sinip  , cosop  , sinop  ,
dalf        -
dbet        -
dls         -
f2, f3      -
pe          -
pgh         -
ph          -
pinc        -
pl          -
sel   , ses   , sghl  , sghs  , shl   , shs   , sil   , sinzf , sis   ,
sll   , sls
xls         -
xnoh        -
zf          -
zm          -

coupling      :
none.

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-130)

Source: [SGP4.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-63) · [SGP4.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-251) · [LMX adapter: orbit.lm2:51](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-51)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:251 (sgp4: dpper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-251) · [LMX adapter: orbit.lm2:51](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-51)


<a id="method-capi_9b9904d9db6a9cfc"></a>
## `dscom`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epoch` | `double` | Epoch expressed in days from 0 January 1950 (31 December 1949), using the SGP4 epoch convention. † |
| `ep` | `double` | eccentricity |
| `argpp` | `double` | argument of perigee |
| `tc` | `double` | Time offset in minutes used to compute the deep-space phase and sidereal-time terms. † |
| `inclp` | `double` | inclination |
| `nodep` | `double` | right ascension of ascending node |
| `np` | `double` | mean motion |
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |

```c
void dscom ( double epoch , double ep , double argpp , double tc , double inclp , double nodep , double np , ElsetRec * rec )
```

**Native result:** `void`.

**Call shape [`dscom`](../orbit.lm2#L151):**

```lm2
orbit\sgp4\dscom(input_epoch input_ep input_argpp input_tc input_inclp input_nodep input_np input_rec)
```

<details>
<summary>Details from the library documentation</summary>

procedure dscom

this procedure provides deep space common items used by both the secular
and periodics subroutines.  input is provided as shown. this routine
used to be called dpper, but the functions inside weren't well organized.

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
epoch       -
ep          - eccentricity
argpp       - argument of perigee
tc          -
inclp       - inclination
nodep       - right ascension of ascending node
np          - mean motion

outputs       :
sinim  , cosim  , sinomm , cosomm , snodm  , cnodm
day         -
e3          -
ee2         -
em          - eccentricity
emsq        - eccentricity squared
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
nm          - mean motion
z1, z2, z3, z11, z12, z13, z21, z22, z23, z31, z32, z33         -
zmol        -
zmos        -

locals        :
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

coupling      :
none.

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-331)

Source: [SGP4.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-263) · [SGP4.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-260) · [LMX adapter: orbit.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-130) · [SGP4.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-276) · [SGP4.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-275) · [SGP4.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-278) · [SGP4.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-279) · [SGP4.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-280)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:260 (sgp4: dscom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-260) · [LMX adapter: orbit.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-130)


<a id="method-capi_fb4d76cc4ddbd5fc"></a>
## `dsinit`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tc` | `double` | Time offset in minutes used to compute the deep-space phase and sidereal-time terms. † |
| `xpidot` | `double` | Sum of the secular argument-of-perigee and ascending-node rates, argpdot + nodedot. † |
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |

```c
void dsinit ( double tc , double xpidot , ElsetRec * rec )
```

**Native result:** `void`.

**Call shape [`dsinit`](../orbit.lm2#L166):**

```lm2
orbit\sgp4\dsinit(input_tc input_xpidot input_rec)
```

<details>
<summary>Details from the library documentation</summary>

procedure dsinit

this procedure provides deep space contributions to mean motion dot due
to geopotential resonance with half day and one day orbits.

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
xke         - reciprocal of tumin
cosim, sinim-
emsq        - eccentricity squared
argpo       - argument of perigee
s1, s2, s3, s4, s5      -
ss1, ss2, ss3, ss4, ss5 -
sz1, sz3, sz11, sz13, sz21, sz23, sz31, sz33 -
t           - time
tc          -
gsto        - greenwich sidereal time                   rad
mo          - mean anomaly
mdot        - mean anomaly dot (rate)
no          - mean motion
nodeo       - right ascension of ascending node
nodedot     - right ascension of ascending node dot (rate)
xpidot      -
z1, z3, z11, z13, z21, z23, z31, z33 -
eccm        - eccentricity
argpm       - argument of perigee
inclm       - inclination
mm          - mean anomaly
xn          - mean motion
nodem       - right ascension of ascending node

outputs       :
em          - eccentricity
argpm       - argument of perigee
inclm       - inclination
mm          - mean anomaly
nm          - mean motion
nodem       - right ascension of ascending node
irez        - flag for resonance           0-none, 1-one day, 2-half day
atime       -
d2201, d2211, d3210, d3222, d4410, d4422, d5220, d5232, d5421, d5433    -
dedt        -
didt        -
dmdt        -
dndt        -
dnodt       -
domdt       -
del1, del2, del3        -
ses  , sghl , sghs , sgs  , shl  , shs  , sis  , sls
theta       -
xfact       -
xlamo       -
xli         -
xni

locals        :
ainv2       -
aonv        -
cosisq      -
eoc         -
f220, f221, f311, f321, f322, f330, f441, f442, f522, f523, f542, f543  -
g200, g201, g211, g300, g310, g322, g410, g422, g520, g521, g532, g533  -
sini2       -
temp        -
temp1       -
theta       -
xno2        -

coupling      :
getgravconst- no longer used

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-594)

Source: [SGP4.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-513) · [SGP4.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-263) · [LMX adapter: orbit.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-156)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:263 (sgp4: dsinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-263) · [LMX adapter: orbit.lm2:156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-156)


<a id="method-capi_3ed810363f5a1837"></a>
## `dspace`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tc` | `double` | Time offset in minutes used to compute the deep-space phase and sidereal-time terms. † |
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |

```c
void dspace ( double tc , ElsetRec * rec )
```

**Native result:** `void`.

**Call shape [`dspace`](../orbit.lm2#L191):**

```lm2
orbit\sgp4\dspace(input_tc input_rec)
```

<details>
<summary>Details from the library documentation</summary>

procedure dspace

this procedure provides deep space contributions to mean elements for
perturbing third body.  these effects have been averaged over one
revolution of the sun and moon.  for earth resonance effects, the
effects have been averaged over no revolutions of the satellite.
(mean motion)

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
d2201, d2211, d3210, d3222, d4410, d4422, d5220, d5232, d5421, d5433 -
dedt        -
del1, del2, del3  -
didt        -
dmdt        -
dnodt       -
domdt       -
irez        - flag for resonance           0-none, 1-one day, 2-half day
argpo       - argument of perigee
argpdot     - argument of perigee dot (rate)
t           - time
tc          -
gsto        - gst
xfact       -
xlamo       -
no          - mean motion
atime       -
em          - eccentricity
ft          -
argpm       - argument of perigee
inclm       - inclination
xli         -
mm          - mean anomaly
xni         - mean motion
nodem       - right ascension of ascending node

outputs       :
atime       -
em          - eccentricity
argpm       - argument of perigee
inclm       - inclination
xli         -
mm          - mean anomaly
xni         -
nodem       - right ascension of ascending node
dndt        -
nm          - mean motion

locals        :
delt        -
ft          -
theta       -
x2li        -
x2omi       -
xl          -
xldot       -
xnddt       -
xndt        -
xomi        -

coupling      :
none        -

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-874)

Source: [SGP4.c:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-801) · [SGP4.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-265) · [LMX adapter: orbit.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-183)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:265 (sgp4: dspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-265) · [LMX adapter: orbit.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-183)


<a id="method-capi_140d403250088d3c"></a>
## `getRV`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tle` | `@TLE` | Two-line element data together with the initialized SGP4 record and propagation status. † |
| `minutesAfterEpoch` | `double` | Propagation time in minutes relative to the TLE epoch. † |
| `r` | `@[]double` | Output three-component satellite position in kilometres from the SGP4 propagator. † |
| `v` | `@[]double` | Output three-component satellite velocity in kilometres per second. † |

```c
void getRV ( TLE * tle , double minutesAfterEpoch , double r [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Call shape [`getRV`](../orbit.lm2#L273):**

```lm2
orbit\sgp4\getRV(input_tle input_minutesAfterEpoch input_r input_v)
```

**C implementation:** [TLE.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-173)

Source: [TLE.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-34) · [LMX adapter: orbit.lm2:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-263)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: TLE.h:34 (sgp4: getRV)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-34) · [LMX adapter: orbit.lm2:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-263)

<a id="scenario-more_science_satellite_epoch_state"></a>
**A satellite state at its TLE epoch**

Parse two orbital-element lines for satellite 00005 from the SGP4 verification example. Calling with zero minutes returns the state at the elements’ epoch in the TEME coordinate frame.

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

Position agrees with [7022.46529266,−1400.08296755,0.03995155] km within 10⁻⁵ km; velocity is checked separately in km/s within 10⁻⁸.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_satellite_epoch_state.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_satellite_epoch_state.lm3&lang=en&ref=main#line-1)


<a id="method-capi_11f80119cd8d76ac"></a>
## `getRVForDate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tle` | `@TLE` | Two-line element data together with the initialized SGP4 record and propagation status. † |
| `millisSince1970` | `long` | Requested propagation date expressed as milliseconds since the Unix epoch. † |
| `r` | `@[]double` | Output three-component satellite position in kilometres from the SGP4 propagator. † |
| `v` | `@[]double` | Output three-component satellite velocity in kilometres per second. † |

```c
void getRVForDate ( TLE * tle , long millisSince1970 , double r [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Call shape [`getRVForDate`](../orbit.lm2#L288):**

```lm2
orbit\sgp4\getRVForDate(input_tle input_millisSince1970 input_r input_v)
```

**C implementation:** [TLE.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-166)

Source: [TLE.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-32) · [LMX adapter: orbit.lm2:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-278)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: TLE.h:32 (sgp4: getRVForDate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-32) · [LMX adapter: orbit.lm2:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-278)


<a id="method-capi_335838512bf0a658"></a>
## `getgravconst`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `whichconst` | `int` | which set of constants to use wgs72old, wgs72, wgs84 |
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |

```c
void getgravconst ( int whichconst , ElsetRec * rec )
```

**Native result:** `void`.

**Call shape [`getgravconst`](../orbit.lm2#L228):**

```lm2
orbit\sgp4\getgravconst(input_whichconst input_rec)
```

<details>
<summary>Details from the library documentation</summary>

function getgravconst

this function gets constants for the propagator. note that mu is identified to
facilitiate comparisons with newer models. the common useage is wgs72.

author        : david vallado                  719-573-2600   21 jul 2006

inputs        :
whichconst  - which set of constants to use  wgs72old, wgs72, wgs84

outputs       :
tumin       - minutes in one time unit
mu          - earth gravitational parameter
radiusearthkm - radius of the earth in km
xke         - reciprocal of tumin
j2, j3, j4  - un-normalized zonal harmonic values
j3oj2       - j3 divided by j2

locals        :

coupling      :
none

references    :
norad spacetrack report #3
vallado, crawford, hujsak, kelso  2006
---------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1859)

Source: [SGP4.c:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1829) · [SGP4.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-273) · [LMX adapter: orbit.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-220) · [SGP4.c:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1839)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:273 (sgp4: getgravconst)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-273) · [LMX adapter: orbit.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-220)


<a id="method-capi_321d925afa0ec545"></a>
## `gstime`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jdut1` | `double` | julian date in ut1 days from 4713 bc |

**LMX result type:** `double`.

```c
double gstime ( double jdut1 )
```

**Native result:** `double`.

**LMX example:**

```lm2
orbit\sgp4\gstime(2451545.0)
```

Expected result — `4.894961212823059`.

**Call shape [`gstime`](../orbit.lm2#L33):**

```lm2
orbit\sgp4\gstime(input_jdut1)
```

<details>
<summary>Details from the library documentation</summary>

function gstime

this function finds the greenwich sidereal time.

author        : david vallado                  719-573-2600    1 mar 2001

inputs          description                    range / units
jdut1       - julian date in ut1             days from 4713 bc

outputs       :
gstime      - greenwich sidereal time        0 to 2pi rad

locals        :
temp        - temporary variable for doubles   rad
tut1        - julian centuries from the
jan 1, 2000 12 h epoch (ut1)

coupling      :
none

references    :
vallado       2013, 187, eq 3-45
---------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1928)

Source: [SGP4.c:1902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1902) · [SGP4.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-275) · [LMX adapter: orbit.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-27) · [SGP4.c:1911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1911)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:275 (sgp4: gstime)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-275) · [LMX adapter: orbit.lm2:27](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-27)


<a id="method-capi_c8c3fa1d86f6a2b3"></a>
## `initl`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `epoch` | `double` | epoch time in days from jan 0, 1950. 0 hr |
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |

```c
void initl ( double epoch , ElsetRec * rec )
```

**Native result:** `void`.

**Call shape [`initl`](../orbit.lm2#L179):**

```lm2
orbit\sgp4\initl(input_epoch input_rec)
```

<details>
<summary>Details from the library documentation</summary>

procedure initl

this procedure initializes the spg4 propagator. all the initialization is
consolidated here instead of having multiple loops inside other routines.

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
satn        - satellite number - not needed, placed in satrec
xke         - reciprocal of tumin
j2          - j2 zonal harmonic
ecco        - eccentricity                           0.0 - 1.0
epoch       - epoch time in days from jan 0, 1950. 0 hr
inclo       - inclination of satellite
no          - mean motion of satellite

outputs       :
ainv        - 1.0 / a
ao          - semi major axis
con41       -
con42       - 1.0 - 5.0 cos(i)
cosio       - cosine of inclination
cosio2      - cosio squared
eccsq       - eccentricity squared
method      - flag for deep space                    'd', 'n'
omeosq      - 1.0 - ecco * ecco
posq        - semi-parameter squared
rp          - radius of perigee
rteosq      - square root of (1.0 - ecco*ecco)
sinio       - sine of inclination
gsto        - gst at time of observation               rad
no          - mean motion of satellite

locals        :
ak          -
d1          -
del         -
adel        -
po          -

coupling      :
getgravconst- no longer used
gstime      - find greenwich sidereal time from the julian date

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1066)

Source: [SGP4.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1013) · [SGP4.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-267) · [LMX adapter: orbit.lm2:171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-171) · [SGP4.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1027)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:267 (sgp4: initl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-267) · [LMX adapter: orbit.lm2:171](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-171)


<a id="method-capi_66143cc0ee8ca1e7"></a>
## `jday`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `year` | `int` | year 1900 .. 2100 |
| `mon` | `int` | month 1 .. 12 |
| `day` | `int` | day 1 .. 28,29,30,31 |
| `hr` | `int` | universal time hour 0 .. 23 |
| `minute` | `int` | Minute component of the calendar time converted to a Julian date. † |
| `sec` | `double` | universal time sec 0.0 .. 59.999 |
| `jd` | `@double` | julian date days from 4713 bc |
| `jdfrac` | `@double` | julian date fraction into day days from 4713 bc |

```c
void jday ( int year , int mon , int day , int hr , int minute , double sec , double * jd , double * jdfrac )
```

**Native result:** `void`.

**Call shape [`jday`](../orbit.lm2#L215):**

```lm2
orbit\sgp4\jday(input_year input_mon input_day input_hr input_minute input_sec input_jd input_jdfrac)
```

<details>
<summary>Details from the library documentation</summary>

procedure jday

this procedure finds the julian date given the year, month, day, and time.
the julian date is defined by each elapsed day since noon, jan 1, 4713 bc.

algorithm     : calculate the answer in one step for efficiency

author        : david vallado                  719-573-2600    1 mar 2001

inputs          description                    range / units
year        - year                           1900 .. 2100
mon         - month                          1 .. 12
day         - day                            1 .. 28,29,30,31
hr          - universal time hour            0 .. 23
min         - universal time min             0 .. 59
sec         - universal time sec             0.0 .. 59.999

outputs       :
jd          - julian date                    days from 4713 bc
jdfrac      - julian date fraction into day  days from 4713 bc

locals        :
none.

coupling      :
none.

references    :
vallado       2013, 183, alg 14, ex 3-4
---------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1977)

Source: [SGP4.c:1944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1944) · [SGP4.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-277) · [LMX adapter: orbit.lm2:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-196) · [SGP4.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1958) · [SGP4.c:1959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1959) · [SGP4.c:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1964) · [SGP4.c:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1965) · [SGP4.c:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1957) · [SGP4.c:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1961) · [SGP4.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1956)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:277 (sgp4: jday)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-277) · [LMX adapter: orbit.lm2:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-196)


<a id="method-capi_0a7762e8915ff483"></a>
## `parseEpoch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rec` | `@ElsetRec` | Satellite element record containing epoch/orbital elements, gravity constants and cached SGP4 propagation coefficients. † |
| `str` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `long`.

```c
long parseEpoch ( ElsetRec * rec , char * str )
```

**Native result:** `long`.

**Call shape [`parseEpoch`](../orbit.lm2#L258):**

```lm2
orbit\sgp4\parseEpoch(input_rec input_str)
```

<a id="worked-capi_0a7762e8915ff483"></a>
**LMX example · `parseEpoch`**

Compare the result of `parseEpoch` with a reference value `expected` of the same type.

```lm2
long: observed := orbit\sgp4\parseEpoch(rec str)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [TLE.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-90)

Source: [TLE.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-30) · [LMX adapter: orbit.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-250)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: TLE.h:30 (sgp4: parseEpoch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-30) · [LMX adapter: orbit.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-250)


<a id="method-capi_d70ec05929b7d3cb"></a>
## `parseLines`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tle` | `@TLE` | Two-line element data together with the initialized SGP4 record and propagation status. † |
| `line1` | `@char` | First TLE text line, containing the satellite identifier, epoch and drag-related elements. † |
| `line2` | `@char` | Second TLE text line, containing the inclination, node, eccentricity, perigee, mean anomaly and mean motion. † |

```c
void parseLines ( TLE * tle , char * line1 , char * line2 )
```

**Native result:** `void`.

**Call shape [`parseLines`](../orbit.lm2#L302):**

```lm2
orbit\sgp4\parseLines(input_tle input_line1 input_line2)
```

**C implementation:** [TLE.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-16)

Source: [TLE.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-28) · [LMX adapter: orbit.lm2:293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-293)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: TLE.h:28 (sgp4: parseLines)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.h&lang=en#line-28) · [LMX adapter: orbit.lm2:293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-293)


<a id="method-capi_8d2e944f9c998fbb"></a>
## `sgp4`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `satrec` | `@ElsetRec` | initialised structure from sgp4init() call. |
| `tsince` | `double` | time since epoch (minutes) |
| `r` | `@double` | position vector km |
| `v` | `@double` | velocity km/sec |

**LMX result type:** `native_bool`.

```c
bool sgp4 ( ElsetRec * satrec , double tsince , double * r , double * v )
```

**Native result:** `bool`.

**Call shape [`sgp4`](../orbit.lm2#L245):**

```lm2
orbit\sgp4\sgp4(input_satrec input_tsince input_r input_v)
```

<details>
<summary>Details from the library documentation</summary>

procedure sgp4

this procedure is the sgp4 prediction model from space command. this is an
updated and combined version of sgp4 and sdp4, which were originally
published separately in spacetrack report #3. this version follows the
methodology from the aiaa paper (2006) describing the history and
development of the code.

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
satrec     - initialised structure from sgp4init() call.
tsince     - time since epoch (minutes)

outputs       :
r           - position vector                     km
v           - velocity                            km/sec
return code - non-zero on error.
1 - mean elements, ecc >= 1.0 or ecc < -0.001 or a < 0.95 er
2 - mean motion less than 0.0
3 - pert elements, ecc < 0.0  or  ecc > 1.0
4 - semi-latus rectum < 0.0
5 - epoch elements are sub-orbital
6 - satellite has decayed

locals        :
am          -
axnl, aynl        -
betal       -
cosim   , sinim   , cosomm  , sinomm  , cnod    , snod    , cos2u   ,
sin2u   , coseo1  , sineo1  , cosi    , sini    , cosip   , sinip   ,
cosisq  , cossu   , sinsu   , cosu    , sinu
delm        -
delomg      -
dndt        -
eccm        -
emsq        -
ecose       -
el2         -
eo1         -
eccp        -
esine       -
argpm       -
argpp       -
omgadf      -c
pl          -
r           -
rtemsq      -
rdotl       -
rl          -
rvdot       -
rvdotl      -
su          -
t2  , t3   , t4    , tc
tem5, temp , temp1 , temp2  , tempa  , tempe  , templ
u   , ux   , uy    , uz     , vx     , vy     , vz
inclm       - inclination
mm          - mean anomaly
nm          - mean motion
nodem       - right asc of ascending node
xinc        -
xincp       -
xl          -
xlm         -
mp          -
xmdf        -
xmx         -
xmy         -
nodedf      -
xnode       -
nodep       -
np          -

coupling      :
getgravconst- no longer used. Variables are conatined within satrec
dpper
dpspace

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:1543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1543)

Source: [SGP4.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1456) · [SGP4.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-271) · [LMX adapter: orbit.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-233) · [SGP4.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1473) · [SGP4.c:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1469) · [SGP4.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1470) · [SGP4.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1474)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:271 (sgp4: sgp4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-271) · [LMX adapter: orbit.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-233)


<a id="method-capi_e57a6d2055f8f964"></a>
## `sgp4init`

-----------------------------------------------------------------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opsmode` | `char` | mode of operation afspc or improved 'a', 'i' |
| `satrec` | `@ElsetRec` | common values for subsequent calls |

**LMX result type:** `native_bool`.

```c
bool sgp4init ( char opsmode , ElsetRec * satrec )
```

**Native result:** `bool`.

**Call shape [`sgp4init`](../orbit.lm2#L46):**

```lm2
orbit\sgp4\sgp4init(input_opsmode input_satrec)
```

<a id="worked-capi_e57a6d2055f8f964"></a>
**LMX example · `sgp4init`**

Record the answer from `sgp4init` and count true results.

```lm2
int: matches := 0
native_bool: flag := orbit\sgp4\sgp4init(opsmode satrec)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

procedure sgp4init

this procedure initializes variables for sgp4.

author        : david vallado                  719-573-2600   28 jun 2005

inputs        :
opsmode     - mode of operation afspc or improved 'a', 'i'
whichconst  - which set of constants to use  72, 84
satn        - satellite number
bstar       - sgp4 type drag coefficient              kg/m2er
ecco        - eccentricity
epoch       - epoch time in days from jan 0, 1950. 0 hr
argpo       - argument of perigee (output if ds)
inclo       - inclination
mo          - mean anomaly (output if ds)
no          - mean motion
nodeo       - right ascension of ascending node

outputs       :
satrec      - common values for subsequent calls
return code - non-zero on error.
1 - mean elements, ecc >= 1.0 or ecc < -0.001 or a < 0.95 er
2 - mean motion less than 0.0
3 - pert elements, ecc < 0.0  or  ecc > 1.0
4 - semi-latus rectum < 0.0
5 - epoch elements are sub-orbital
6 - satellite has decayed

locals        :
cnodm  , snodm  , cosim  , sinim  , cosomm , sinomm
cc1sq  , cc2    , cc3
coef   , coef1
cosio4      -
day         -
dndt        -
em          - eccentricity
emsq        - eccentricity squared
eeta        -
etasq       -
gam         -
argpm       - argument of perigee
nodem       -
inclm       - inclination
mm          - mean anomaly
nm          - mean motion
perige      - perigee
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

coupling      :
getgravconst-
initl       -
dscom       -
dpper       -
dsinit      -
sgp4        -

references    :
hoots, roehrich, norad spacetrack report #3 1980
hoots, norad spacetrack report #6 1986
hoots, schumacher and glover 2004
vallado, crawford, hujsak, kelso  2006
----------------------------------------------------------------------------

</details>

**C implementation:** [SGP4.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1211)

Source: [SGP4.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1129) · [SGP4.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-269) · [LMX adapter: orbit.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-38) · [SGP4.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1138) · [SGP4.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1151)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [C source: SGP4.h:269 (sgp4: sgp4init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.h&lang=en#line-269) · [LMX adapter: orbit.lm2:38](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Forbit.lm2&lang=en#line-38)
