# Orbits

Orbits — the SGP4 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `orbit`.

A pair of TLE lines specifies orbital elements and an epoch. After parsing and initialization, SGP4 calculates position and velocity at the requested time; calendar and sidereal-time functions prepare time arguments.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SGP4 | [Help](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2) | [Adapters](../../docs/core_catalog/bindings/orbit.lm2#L4) | Satellite orbit propagation utilities include Greenwich sidereal time from a UT1 Julian date. |

## Contents

- [Orbital position calculation](#purpose-propagation)
- [Orbital elements and time](#purpose-elements)

<a id="purpose-propagation"></a>
## Orbital position calculation

| Arguments | Meaning and use |
| --- | --- |
| `rec`, `satrec` | Prepared SGP4 state containing orbital elements and selected gravity constants; evaluation updates its work fields. |
| `tsince`, `tc` | Time since the orbit epoch in minutes in propagation routines. |
| `r`, `v` | Three-component output arrays: position in km and velocity in km/s. |
| `epoch`, `opsmode` | Epoch and selected SGP4 operating mode at initialization. |

- [`orbit\dpper`](../../docs/core_catalog/bindings/orbit.lm2#L124)

  -----------------------------------------------------------------------------

  **Call shape [`dpper`](../../docs/core_catalog/bindings/orbit.lm2#L124):**

  ```lm2
  orbit\sgp4\dpper(input_e3 input_ee2 input_peo input_pgho input_pho input_pinco input_plo input_se2 input_se3 input_sgh2 input_sgh3 input_sgh4 input_sh2 input_sh3 input_si2 input_si3 input_sl2 input_sl3 input_sl4 input_t input_xgh2 input_xgh3 input_xgh4 input_xh2 input_xh3 input_xi2 input_xi3 input_xl2 input_xl3 input_xl4 input_zmol input_zmos input_init input_rec input_opsmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-130)

  Source: [SGP4.c:63](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L63) · [SGP4.h:251](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_e5b083b5177ef7f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: dpper](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L251)

- [`orbit\dscom`](../../docs/core_catalog/bindings/orbit.lm2#L148)

  -----------------------------------------------------------------------------

  **Call shape [`dscom`](../../docs/core_catalog/bindings/orbit.lm2#L148):**

  ```lm2
  orbit\sgp4\dscom(input_epoch input_ep input_argpp input_tc input_inclp input_nodep input_np input_rec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-331)

  Source: [SGP4.c:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L263) · [SGP4.h:260](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_9b9904d9db6a9cfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: dscom](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L260)

- [`orbit\dsinit`](../../docs/core_catalog/bindings/orbit.lm2#L162)

  -----------------------------------------------------------------------------

  **Call shape [`dsinit`](../../docs/core_catalog/bindings/orbit.lm2#L162):**

  ```lm2
  orbit\sgp4\dsinit(input_tc input_xpidot input_rec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-594)

  Source: [SGP4.c:513](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L513) · [SGP4.h:263](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_fb4d76cc4ddbd5fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: dsinit](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L263)

- [`orbit\dspace`](../../docs/core_catalog/bindings/orbit.lm2#L185)

  -----------------------------------------------------------------------------

  **Call shape [`dspace`](../../docs/core_catalog/bindings/orbit.lm2#L185):**

  ```lm2
  orbit\sgp4\dspace(input_tc input_rec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-874)

  Source: [SGP4.c:801](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L801) · [SGP4.h:265](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_3ed810363f5a1837).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: dspace](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L265)

- [`orbit\getgravconst`](../../docs/core_catalog/bindings/orbit.lm2#L221)

  -----------------------------------------------------------------------------

  **Call shape [`getgravconst`](../../docs/core_catalog/bindings/orbit.lm2#L221):**

  ```lm2
  orbit\sgp4\getgravconst(input_whichconst input_rec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1859)

  Source: [SGP4.c:1829](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1829) · [SGP4.h:273](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L273)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_335838512bf0a658).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: getgravconst](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L273)

- [`orbit\gstime`](../../docs/core_catalog/bindings/orbit.lm2#L33)

  -----------------------------------------------------------------------------

  **LMX example:**

  ```lm2
  orbit\sgp4\gstime(2451545.0)
  ```

  Source-grounded example from the component help. Expected result: 4.894961212823059. Execution: NOT_RUN.

  **Call shape [`gstime`](../../docs/core_catalog/bindings/orbit.lm2#L33):**

  ```lm2
  orbit\sgp4\gstime(input_jdut1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1928)

  Source: [SGP4.c:1902](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1902) · [SGP4.h:275](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_321d925afa0ec545).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: gstime](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L275)

- [`orbit\initl`](../../docs/core_catalog/bindings/orbit.lm2#L174)

  -----------------------------------------------------------------------------

  **Call shape [`initl`](../../docs/core_catalog/bindings/orbit.lm2#L174):**

  ```lm2
  orbit\sgp4\initl(input_epoch input_rec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1066)

  Source: [SGP4.c:1013](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1013) · [SGP4.h:267](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_c8c3fa1d86f6a2b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: initl](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L267)

- [`orbit\jday`](../../docs/core_catalog/bindings/orbit.lm2#L209)

  -----------------------------------------------------------------------------

  **Call shape [`jday`](../../docs/core_catalog/bindings/orbit.lm2#L209):**

  ```lm2
  orbit\sgp4\jday(input_year input_mon input_day input_hr input_minute input_sec input_jd input_jdfrac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1977)

  Source: [SGP4.c:1944](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1944) · [SGP4.h:277](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_66143cc0ee8ca1e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: jday](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L277)

- [`orbit\sgp4_call`](../../docs/core_catalog/bindings/orbit.lm2#L238)

  -----------------------------------------------------------------------------

  **Call shape [`sgp4`](../../docs/core_catalog/bindings/orbit.lm2#L238):**

  ```lm2
  orbit\sgp4\sgp4(input_satrec input_tsince input_r input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1543)

  Source: [SGP4.c:1456](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1456) · [SGP4.h:271](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_8d2e944f9c998fbb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: sgp4](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L271)

- [`orbit\sgp4init`](../../docs/core_catalog/bindings/orbit.lm2#L46)

  -----------------------------------------------------------------------------

  **Call shape [`sgp4init`](../../docs/core_catalog/bindings/orbit.lm2#L46):**

  ```lm2
  orbit\sgp4\sgp4init(input_opsmode input_satrec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SGP4.c:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FSGP4.c&lang=en#line-1211)

  Source: [SGP4.c:1129](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.c#L1129) · [SGP4.h:269](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_e57a6d2055f8f964).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: sgp4init](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/SGP4.h#L269)

<a id="example-capi_321d925afa0ec545"></a>
### Example: `orbit\gstime`

Evaluate the Greenwich sidereal angle at Julian date 2451545.0, in radians.

```lm2
Examples:
    usage:
        double: jdut1 2451545.0
        return: double
        run:
            return: orbit\gstime(jdut1)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_orbits_sgp4\Examples\usage\run()
```

Conditions of this example:

- The input is a UT1 Julian date, not a Unix timestamp or UTC date string.

The check expects the native result: `4.894961212823059 ± 0.000000000001`.

[LMX example](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2#L43) · [LMX test](../../docs/core_catalog/bindings/orbits_sgp4.help.lm2#L55)

Test execution status: `NOT_RUN`.

<a id="purpose-elements"></a>
## Orbital elements and time

| Arguments | Meaning and use |
| --- | --- |
| `tle`, `line1`, `line2` | Orbit structure and the two TLE lines used to populate it. |
| `minutesAfterEpoch`, `millisSince1970` | Evaluation time: minutes since the TLE epoch or milliseconds since the Unix epoch. |
| `r`, `v` | Three-component output arrays: km and km/s. |
| `rec`, `str` | Orbit state and TLE epoch text for `parseEpoch`. |

- [`orbit\getRV`](../../docs/core_catalog/bindings/orbit.lm2#L265)

  **Call shape [`getRV`](../../docs/core_catalog/bindings/orbit.lm2#L265):**

  ```lm2
  orbit\sgp4\getRV(input_tle input_minutesAfterEpoch input_r input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [TLE.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-173)

  Source: [TLE.h:34](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_140d403250088d3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: getRV](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L34)

- [`orbit\getRVForDate`](../../docs/core_catalog/bindings/orbit.lm2#L280)

  **Call shape [`getRVForDate`](../../docs/core_catalog/bindings/orbit.lm2#L280):**

  ```lm2
  orbit\sgp4\getRVForDate(input_tle input_millisSince1970 input_r input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [TLE.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-166)

  Source: [TLE.h:32](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_11f80119cd8d76ac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: getRVForDate](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L32)

- [`orbit\parseEpoch`](../../docs/core_catalog/bindings/orbit.lm2#L250)

  **Call shape [`parseEpoch`](../../docs/core_catalog/bindings/orbit.lm2#L250):**

  ```lm2
  orbit\sgp4\parseEpoch(input_rec input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [TLE.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-90)

  Source: [TLE.h:30](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_0a7762e8915ff483).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: parseEpoch](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L30)

- [`orbit\parseLines`](../../docs/core_catalog/bindings/orbit.lm2#L293)

  **Call shape [`parseLines`](../../docs/core_catalog/bindings/orbit.lm2#L293):**

  ```lm2
  orbit\sgp4\parseLines(input_tle input_line1 input_line2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [TLE.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsgp4%2Fsrc%2Fc%2FTLE.c&lang=en#line-16)

  Source: [TLE.h:28](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/orbits_sgp4.md#method-capi_d70ec05929b7d3cb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Simplified perturbations models](https://en.wikipedia.org/wiki/Simplified_perturbations_models) · [Wikipedia: Orbital mechanics](https://en.wikipedia.org/wiki/Orbital_mechanics) · [Repository: sgp4: parseLines](https://github.com/aholinch/sgp4/blob/552cb1489a52c3023ae70cb6c7e239e84c5950fe/src/c/TLE.h#L28)

[All operator groups](../operators.en.md)
