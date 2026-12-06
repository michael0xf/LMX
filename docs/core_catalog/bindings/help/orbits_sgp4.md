# orbits:sgp4 — method reference

Pinned source version: `pinned upstream snapshot 2025-10-03`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e5b083b5177ef7f8"></a>
## `dpper`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `e3` | `double` | Parameter of the source C declaration. |
| `ee2` | `double` | Parameter of the source C declaration. |
| `peo` | `double` | Parameter of the source C declaration. |
| `pgho` | `double` | Parameter of the source C declaration. |
| `pho` | `double` | Parameter of the source C declaration. |
| `pinco` | `double` | Parameter of the source C declaration. |
| `plo` | `double` | Parameter of the source C declaration. |
| `se2` | `double` | Parameter of the source C declaration. |
| `se3` | `double` | Parameter of the source C declaration. |
| `sgh2` | `double` | Parameter of the source C declaration. |
| `sgh3` | `double` | Parameter of the source C declaration. |
| `sgh4` | `double` | Parameter of the source C declaration. |
| `sh2` | `double` | Parameter of the source C declaration. |
| `sh3` | `double` | Parameter of the source C declaration. |
| `si2` | `double` | Parameter of the source C declaration. |
| `si3` | `double` | Parameter of the source C declaration. |
| `sl2` | `double` | Parameter of the source C declaration. |
| `sl3` | `double` | Parameter of the source C declaration. |
| `sl4` | `double` | Parameter of the source C declaration. |
| `t` | `double` | Parameter of the source C declaration. |
| `xgh2` | `double` | Parameter of the source C declaration. |
| `xgh3` | `double` | Parameter of the source C declaration. |
| `xgh4` | `double` | Parameter of the source C declaration. |
| `xh2` | `double` | Parameter of the source C declaration. |
| `xh3` | `double` | Parameter of the source C declaration. |
| `xi2` | `double` | Parameter of the source C declaration. |
| `xi3` | `double` | Parameter of the source C declaration. |
| `xl2` | `double` | Parameter of the source C declaration. |
| `xl3` | `double` | Parameter of the source C declaration. |
| `xl4` | `double` | Parameter of the source C declaration. |
| `zmol` | `double` | Parameter of the source C declaration. |
| `zmos` | `double` | Parameter of the source C declaration. |
| `init` | `char` | Parameter of the source C declaration. |
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |
| `opsmode` | `char` | Parameter of the source C declaration. |

```c
void dpper ( double e3 , double ee2 , double peo , double pgho , double pho , double pinco , double plo , double se2 , double se3 , double sgh2 , double sgh3 , double sgh4 , double sh2 , double sh3 , double si2 , double si3 , double sl2 , double sl3 , double sl4 , double t , double xgh2 , double xgh3 , double xgh4 , double xh2 , double xh3 , double xi2 , double xi3 , double xl2 , double xl3 , double xl4 , double zmol , double zmos , char init , ElsetRec * rec , char opsmode )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\dpper(e3 := input_e3; ee2 := input_ee2; peo := input_peo; pgho := input_pgho; pho := input_pho; pinco := input_pinco; plo := input_plo; se2 := input_se2; se3 := input_se3; sgh2 := input_sgh2; sgh3 := input_sgh3; sgh4 := input_sgh4; sh2 := input_sh2; sh3 := input_sh3; si2 := input_si2; si3 := input_si3; sl2 := input_sl2; sl3 := input_sl3; sl4 := input_sl4; t := input_t; xgh2 := input_xgh2; xgh3 := input_xgh3; xgh4 := input_xgh4; xh2 := input_xh2; xh3 := input_xh3; xi2 := input_xi2; xi3 := input_xi3; xl2 := input_xl2; xl3 := input_xl3; xl4 := input_xl4; zmol := input_zmol; zmos := input_zmos; init := input_init; rec := input_rec; opsmode := input_opsmode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:63](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L63) · [SGP4.h:251](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L251)


<a id="method-capi_9b9904d9db6a9cfc"></a>
## `dscom`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `epoch` | `double` | Parameter of the source C declaration. |
| `ep` | `double` | Parameter of the source C declaration. |
| `argpp` | `double` | Parameter of the source C declaration. |
| `tc` | `double` | Parameter of the source C declaration. |
| `inclp` | `double` | Parameter of the source C declaration. |
| `nodep` | `double` | Parameter of the source C declaration. |
| `np` | `double` | Parameter of the source C declaration. |
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |

```c
void dscom ( double epoch , double ep , double argpp , double tc , double inclp , double nodep , double np , ElsetRec * rec )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\dscom(epoch := input_epoch; ep := input_ep; argpp := input_argpp; tc := input_tc; inclp := input_inclp; nodep := input_nodep; np := input_np; rec := input_rec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L263) · [SGP4.h:260](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L260)


<a id="method-capi_fb4d76cc4ddbd5fc"></a>
## `dsinit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tc` | `double` | Parameter of the source C declaration. |
| `xpidot` | `double` | Parameter of the source C declaration. |
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |

```c
void dsinit ( double tc , double xpidot , ElsetRec * rec )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\dsinit(tc := input_tc; xpidot := input_xpidot; rec := input_rec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:513](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L513) · [SGP4.h:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L263)


<a id="method-capi_3ed810363f5a1837"></a>
## `dspace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tc` | `double` | Parameter of the source C declaration. |
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |

```c
void dspace ( double tc , ElsetRec * rec )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\dspace(tc := input_tc; rec := input_rec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:801](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L801) · [SGP4.h:265](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L265)


<a id="method-capi_140d403250088d3c"></a>
## `getRV`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tle` | `TLE *` | Parameter of the source C declaration. |
| `minutesAfterEpoch` | `double` | Parameter of the source C declaration. |
| `r` | `double [ 3 ]` | Parameter of the source C declaration. |
| `v` | `double [ 3 ]` | Parameter of the source C declaration. |

```c
void getRV ( TLE * tle , double minutesAfterEpoch , double r [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\getRV(tle := input_tle; minutesAfterEpoch := input_minutesAfterEpoch; r := input_r; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [TLE.h:34](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L34)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_11f80119cd8d76ac"></a>
## `getRVForDate`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tle` | `TLE *` | Parameter of the source C declaration. |
| `millisSince1970` | `long` | Parameter of the source C declaration. |
| `r` | `double [ 3 ]` | Parameter of the source C declaration. |
| `v` | `double [ 3 ]` | Parameter of the source C declaration. |

```c
void getRVForDate ( TLE * tle , long millisSince1970 , double r [ 3 ] , double v [ 3 ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\getRVForDate(tle := input_tle; millisSince1970 := input_millisSince1970; r := input_r; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [TLE.h:32](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_335838512bf0a658"></a>
## `getgravconst`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `whichconst` | `int` | Parameter of the source C declaration. |
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |

```c
void getgravconst ( int whichconst , ElsetRec * rec )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\getgravconst(whichconst := input_whichconst; rec := input_rec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:1829](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1829) · [SGP4.h:273](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L273)


<a id="method-capi_321d925afa0ec545"></a>
## `gstime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `jdut1` | `double` | Parameter of the source C declaration. |

```c
double gstime ( double jdut1 )
```

-----------------------------------------------------------------------------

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

**Native result:** `double`.

**LMX example:**

```lm2
orbit\sgp4\gstime(2451545.0)
```

Source-grounded example from the component help. Expected result: 4.894961212823059. Execution: NOT_RUN.

**Call shape:**

```lm2
orbit\sgp4\gstime(jdut1 := input_jdut1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:1902](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1902) · [SGP4.h:275](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L275)


<a id="method-capi_c8c3fa1d86f6a2b3"></a>
## `initl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `epoch` | `double` | Parameter of the source C declaration. |
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |

```c
void initl ( double epoch , ElsetRec * rec )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\initl(epoch := input_epoch; rec := input_rec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:1013](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1013) · [SGP4.h:267](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L267)


<a id="method-capi_66143cc0ee8ca1e7"></a>
## `jday`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `year` | `int` | Parameter of the source C declaration. |
| `mon` | `int` | Parameter of the source C declaration. |
| `day` | `int` | Parameter of the source C declaration. |
| `hr` | `int` | Parameter of the source C declaration. |
| `minute` | `int` | Parameter of the source C declaration. |
| `sec` | `double` | Parameter of the source C declaration. |
| `jd` | `double *` | Parameter of the source C declaration. |
| `jdfrac` | `double *` | Parameter of the source C declaration. |

```c
void jday ( int year , int mon , int day , int hr , int minute , double sec , double * jd , double * jdfrac )
```

-----------------------------------------------------------------------------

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

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\jday(year := input_year; mon := input_mon; day := input_day; hr := input_hr; minute := input_minute; sec := input_sec; jd := input_jd; jdfrac := input_jdfrac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:1944](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1944) · [SGP4.h:277](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L277)


<a id="method-capi_0a7762e8915ff483"></a>
## `parseEpoch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rec` | `ElsetRec *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |

```c
long parseEpoch ( ElsetRec * rec , char * str )
```

**Native result:** `long`.

**Call shape:**

```lm2
orbit\sgp4\parseEpoch(rec := input_rec; str := input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [TLE.h:30](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d70ec05929b7d3cb"></a>
## `parseLines`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tle` | `TLE *` | Parameter of the source C declaration. |
| `line1` | `char *` | Parameter of the source C declaration. |
| `line2` | `char *` | Parameter of the source C declaration. |

```c
void parseLines ( TLE * tle , char * line1 , char * line2 )
```

**Native result:** `void`.

**Call shape:**

```lm2
orbit\sgp4\parseLines(tle := input_tle; line1 := input_line1; line2 := input_line2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [TLE.h:28](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8d2e944f9c998fbb"></a>
## `sgp4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `satrec` | `ElsetRec *` | Parameter of the source C declaration. |
| `tsince` | `double` | Parameter of the source C declaration. |
| `r` | `double *` | Parameter of the source C declaration. |
| `v` | `double *` | Parameter of the source C declaration. |

```c
bool sgp4 ( ElsetRec * satrec , double tsince , double * r , double * v )
```

-----------------------------------------------------------------------------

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

**Native result:** `bool`.

**Call shape:**

```lm2
orbit\sgp4\sgp4(satrec := input_satrec; tsince := input_tsince; r := input_r; v := input_v)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:1456](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1456) · [SGP4.h:271](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L271)


<a id="method-capi_e57a6d2055f8f964"></a>
## `sgp4init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `opsmode` | `char` | Parameter of the source C declaration. |
| `satrec` | `ElsetRec *` | Parameter of the source C declaration. |

```c
bool sgp4init ( char opsmode , ElsetRec * satrec )
```

-----------------------------------------------------------------------------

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

**Native result:** `bool`.

**Call shape:**

```lm2
orbit\sgp4\sgp4init(opsmode := input_opsmode; satrec := input_satrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [SGP4.c:1129](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1129) · [SGP4.h:269](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L269)
