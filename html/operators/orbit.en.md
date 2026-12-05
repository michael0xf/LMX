# Orbits

Orbits — the SGP4 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `orbit`.

A pair of TLE lines specifies orbital elements and an epoch. After parsing and initialization, SGP4 calculates position and velocity at the requested time; calendar and sidereal-time functions prepare time arguments.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SGP4 | [Help](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/orbit.lm2#L7) | Satellite orbit propagation utilities include Greenwich sidereal time from a UT1 Julian date. |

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

- [`orbit\dpper`](../../docs/core_catalog/bindings/orbit.lm2#L372)
- [`orbit\dscom`](../../docs/core_catalog/bindings/orbit.lm2#L373)
- [`orbit\dsinit`](../../docs/core_catalog/bindings/orbit.lm2#L374)
- [`orbit\dspace`](../../docs/core_catalog/bindings/orbit.lm2#L375)
- [`orbit\getgravconst`](../../docs/core_catalog/bindings/orbit.lm2#L378)
- [`orbit\gstime`](../../docs/core_catalog/bindings/orbit.lm2#L379)
- [`orbit\initl`](../../docs/core_catalog/bindings/orbit.lm2#L380)
- [`orbit\jday`](../../docs/core_catalog/bindings/orbit.lm2#L381)
- [`orbit\sgp4_call`](../../docs/core_catalog/bindings/orbit.lm2#L384)
- [`orbit\sgp4init`](../../docs/core_catalog/bindings/orbit.lm2#L385)

<a id="example-capi_321d925afa0ec545"></a>
### Example: `orbit\gstime`

Evaluate the Greenwich sidereal angle at Julian date 2451545.0, in radians.

```lmx
Examples:
    usage:
        double: jdut1 2451545.0
        return: double
        run:
            return: orbit\gstime(jdut1 := jdut1)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_orbits_sgp4\Examples\usage\run(2451545.0)
```

Results in order: `4.894961212823059`. Tolerance: `0.000000000001`.


Conditions of this example:

- The input is a UT1 Julian date, not a Unix timestamp or UTC date string.

The example check expects: `4.894961212823059`.

[LMX example](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx#L42) · [LMX test](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx#L56)


<a id="purpose-elements"></a>
## Orbital elements and time

| Arguments | Meaning and use |
| --- | --- |
| `tle`, `line1`, `line2` | Orbit structure and the two TLE lines used to populate it. |
| `minutesAfterEpoch`, `millisSince1970` | Evaluation time: minutes since the TLE epoch or milliseconds since the Unix epoch. |
| `r`, `v` | Three-component output arrays: km and km/s. |
| `rec`, `str` | Orbit state and TLE epoch text for `parseEpoch`. |

- [`orbit\getRV`](../../docs/core_catalog/bindings/orbit.lm2#L376)
- [`orbit\getRVForDate`](../../docs/core_catalog/bindings/orbit.lm2#L377)
- [`orbit\parseEpoch`](../../docs/core_catalog/bindings/orbit.lm2#L382)
- [`orbit\parseLines`](../../docs/core_catalog/bindings/orbit.lm2#L383)

[All operator groups](../operators.en.md)
