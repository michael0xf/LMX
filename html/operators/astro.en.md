# Astronomical calculations

Astronomical calculations — the ERFA library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `astro`.

Start by choosing a time scale and coordinate system. Compute observer or transformation parameters, then use them to obtain the object's position. Angle, vector and matrix operations provide the individual building blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ERFA | [Help](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx) | [Adapters](../../docs/core_catalog/bindings/astro.lm2#L5) | Astronomical reference algorithms, including normalization of angles into standard ranges. |

## Contents

- [Time scales and calendars](#purpose-time)
- [Angles and atmospheric refraction](#purpose-angles)
- [Celestial coordinates and transformations](#purpose-coordinates)
- [Earth rotation, precession and nutation](#purpose-earth)
- [Ephemerides and body motion](#purpose-ephemerides)
- [Vectors, matrices and kinematics](#purpose-vectors)

<a id="purpose-time"></a>
## Time scales and calendars

Conversions explicitly identify the source and destination scales: UTC, TAI, TT, UT1 or TDB. In interfaces using a two-part Julian date, both parts together represent one date.

| Arguments | Meaning and use |
| --- | --- |
| `iy`, `im`, `id`, `ihmsf`, `ndp` | Year, month, day; `ihmsf` holds hours, minutes, seconds and fraction. `ndp` sets decimal places for formatting. |
| `dj1`, `dj2`, `djm0`, `djm` | Two parts of a Julian Date, or Modified Julian Date origin and offset; the parts are summed. |
| `tai1`, `tai2`, `tt1`, `tt2`, `utc1`, `utc2`, `ut11`, `ut12`, `tdb1`, `tdb2` | Two-part dates in the scale indicated by the prefix; UTC uses a quasi-Julian Date accounting for leap seconds. |
| `dut1`, `dta`, `dtr`, `dt`, `sec` | Time-scale offsets and calendar seconds are expressed in seconds. |

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L2057)
- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L2100)
- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L2434)
- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L2070)
- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L2085)
- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L2847)
- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L2453)
- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L2865)
- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L1989)
- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L2867)
- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L2001)
- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L1516)
- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L2030)
- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L1718)
- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L934)
- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L1731)
- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L1744)
- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L1757)
- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L1770)
- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L948)
- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L43)
- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L29)
- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L1783)
- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L1796)
- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L976)
- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L962)
- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L1004)
- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L990)
- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L1018)
- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L1809)
- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L1032)

<a id="purpose-angles"></a>
## Angles and atmospheric refraction

Normalization places an angle in a specified range; conversion to hours, degrees, minutes and seconds changes its representation. The `eraAnp` example below returns an angle in `[0, 2π)`.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Angles in radians: latitude, hour angle, declination, azimuth/elevation or two direction coordinates. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Degrees/arcminutes/arcseconds, sign and angle decomposition; `ndp` specifies fractional second digits. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | For refraction: pressure in hPa, temperature in °C, humidity 0–1 and wavelength in µm; `refa`/`refb` receive coefficients. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L2044)
- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L864)
- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L15)
- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L2785)
- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L2787)
- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L2905)
- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L906)
- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L2879)
- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L2480)
- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L2796)
- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L749)
- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L2490)
- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L2798)

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Example: `astro\eraAnp`

Normalize -0.1 radians into the interval from zero inclusive to 2*pi exclusive.

```lmx
Examples:
    usage:
        double: a -0.1
        return: double
        run:
            return: astro\eraAnp(a := a)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_science_extra_erfa\Examples\usage\run(-0.1)
```

Results in order: `6.183185307179587`. Tolerance: `0.00000000000001`.


The example check expects: `6.183185307179587`.

[LMX example](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx#L55)


<a id="purpose-coordinates"></a>
## Celestial coordinates and transformations

These operations convert celestial coordinates and calculate observed coordinates. Prepared astrometry parameters let successive objects use the same observing conditions.

| Arguments | Meaning and use |
| --- | --- |
| `astrom` | Prepared astrometry parameters. `Ap*` populates them and fast `*q` forms reuse them for many stars. |
| `rc`, `dc`, `ri`, `di`, `elong`, `phi`, `xp`, `yp` | Angular coordinates, observer longitude/latitude and polar motion in radians. |
| `pr`, `pd`, `px`, `rv`, `hm` | Proper motion in rad/year, parallax in arcsec, radial velocity in km/s and observer height in meters. |
| `date1`, `date2`, `utc1`, `utc2` | Two-part date; `Atci13` takes TDB in `date1/date2`, while `utc1/utc2` is UTC. |
| `rc2i`, `rc2t`, `rbpn` | 3 × 3 rotation matrices between coordinate systems. |
| `phpa`, `tc`, `rh`, `wl` | Pressure in hPa, temperature in °C, relative humidity 0–1 and wavelength in µm for atmospheric correction. |

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1377)
- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L1408)
- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1395)
- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L1625)
- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1279)
- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L158)
- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1218)
- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1346)
- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L233)
- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L66)
- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L213)
- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L462)
- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L340)
- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L1597)
- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L192)
- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L613)
- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L1611)
- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L1437)
- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L282)
- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L1485)
- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L2388)
- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L2404)
- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1105)
- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1110)
- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1115)
- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1306)
- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L552)
- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L819)
- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L2311)
- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L511)
- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L516)
- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L521)
- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L2195)
- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L2182)
- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L116)
- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L134)
- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L2143)
- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L362)
- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L920)
- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L383)
- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L404)
- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L849)
- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L2660)
- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L764)
- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L1692)
- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L2130)
- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1362)
- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L2016)
- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L537)
- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L425)
- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L656)
- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L1705)
- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1202)
- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L806)
- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L495)
- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1319)

<a id="purpose-earth"></a>
## Earth rotation, precession and nutation

Precession, nutation, Earth rotation and polar-motion matrices describe distinct parts of a transformation. Each operation takes the model-specific date and parameters it needs.

| Arguments | Meaning and use |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Two-part TT date for precession/nutation; the parts are summed. |
| `uta`, `utb` | Two-part UT1 date for Earth rotation. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Nutation angles, mean obliquity and celestial-pole/CIO parameters in radians. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | 3 × 3 matrices for frame bias, precession, nutation and their composition: builders populate them and angle queries use existing matrices. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1233)
- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1238)
- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L2335)
- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L2836)
- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L2805)
- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L2807)
- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L2809)
- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L2811)
- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L2813)
- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L2155)
- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L2869)
- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L2929)
- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L2931)
- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L2871)
- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L2933)
- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L2918)
- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L580)
- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L2935)
- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L2920)
- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L1638)
- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L1643)
- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L1648)
- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L1653)
- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1154)
- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L2817)
- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L2819)
- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L2298)
- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L633)
- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L1457)
- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L1462)
- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L638)
- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L1467)
- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1088)
- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1093)
- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1190)
- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1178)
- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L832)
- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L597)
- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L2856)
- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L2821)
- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L2823)
- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L2858)
- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L2825)
- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L2827)
- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L1679)
- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L1573)
- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L1578)
- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L1583)

<a id="purpose-ephemerides"></a>
## Ephemerides and body motion

Ephemerides relate a date to a body's position and velocity. The selected model defines its coordinate system and time scale.

| Arguments | Meaning and use |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Two-part date/epoch pairs; catalog motion uses TDB dates. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Initial RA/Dec in radians, proper motions in rad/year, parallax in arcsec and radial velocity in km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Output catalog parameters in the same units. |
| `pv`, `pvh`, `pvb` | 2 × 3 array: position and velocity. ERFA ephemerides use au and au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1293)
- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1915)
- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L2115)
- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L2224)
- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1059)
- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L1046)
- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L301)
- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L92)
- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L2255)
- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L97)
- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L479)

<a id="purpose-vectors"></a>
## Vectors, matrices and kinematics

Positions use three-component vectors; position–velocity pairs have separate operations. Vector rotation and matrix multiplication retain the operand order.

| Arguments | Meaning and use |
| --- | --- |
| `p`, `a`, `b`, `v` | `p`/`v` are three-component vectors. `a`/`b` have shape 3, 2 × 3 or 3 × 3 in vector, PV and matrix operations; in gnomonic forms they are angular coordinates. |
| `r` | 3 × 3 rotation matrix, or scalar radius in spherical conversions. |
| `pv` | 2 × 3 vector pair: position and velocity. |
| `theta`, `phi`, `psi` | Spherical coordinates and rotation angles in radians. |
| `t`, `date1`, `date2`, `epj` | In fundamental arguments, `t` is Julian centuries since J2000.0; dates have two parts and `epj` is a Julian epoch. |
| `xi`, `eta` | Tangent-plane coordinates for gnomonic projection. |

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L2210)
- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L1976)
- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L1420)
- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L253)
- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L444)
- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L2362)
- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L2765)
- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L2591)
- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L2623)
- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L2671)
- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L704)
- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1127)
- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L719)
- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L2815)
- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L2885)
- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L2887)
- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L2889)
- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L2891)
- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L2893)
- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L2895)
- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L2897)
- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L2899)
- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L2901)
- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L2903)
- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L2907)
- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L2909)
- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L2911)
- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L566)
- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L734)
- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L2775)
- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L2644)
- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L878)
- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1821)
- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L892)
- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1832)
- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1843)
- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1854)
- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1865)
- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1139)
- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1144)
- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1149)
- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L793)
- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L1544)
- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L2602)
- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L2285)
- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L1559)
- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L2485)
- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L1501)
- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L2575)
- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1071)
- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1076)
- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1166)
- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L2514)
- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L2531)
- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L2169)
- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L1666)
- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L2634)
- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L2271)
- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L2502)
- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L2323)
- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L2519)
- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L2536)
- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L319)
- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1940)
- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1928)
- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L2560)
- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L2565)
- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L2741)
- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L2752)
- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1876)
- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L2683)
- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L2707)
- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L2548)
- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1898)
- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1887)
- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L2416)
- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L2463)
- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1952)
- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1964)
- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L673)
- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1252)
- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L779)
- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1332)
- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L689)
- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L2238)
- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L2730)
- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L2695)
- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L2719)
- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L2468)
- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L2941)
- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L2943)
- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L2945)
- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L2580)
- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L2612)
- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L2649)

[All operator groups](../operators.en.md)
