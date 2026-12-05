# Orbits

Orbits — the SGP4 library.

[All operator groups](../operators.en.md)

Group: `orbit`.

A pair of TLE lines specifies orbital elements and an epoch. After parsing and initialization, SGP4 calculates position and velocity at the requested time; calendar and sidereal-time functions prepare time arguments.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SGP4 | [Help](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/orbits_sgp4.lm3) | Satellite orbit propagation utilities include Greenwich sidereal time from a UT1 Julian date. |

## Contents

- [Orbital position calculation](#purpose-propagation)
- [Orbital elements and time](#purpose-elements)

<a id="purpose-propagation"></a>
## Orbital position calculation

- `orbit\dpper`
- `orbit\dscom`
- `orbit\dsinit`
- `orbit\dspace`
- `orbit\getgravconst`
- `orbit\gstime`
- `orbit\initl`
- `orbit\jday`
- `orbit\sgp4`
- `orbit\sgp4init`

<a id="example-capi_321d925afa0ec545"></a>
### Example: `orbit\gstime`

Evaluate the Greenwich sidereal angle at Julian date 2451545.0, in radians.

```lmx
Examples:
    usage:
        double: jdut1 2451545.0
        return: double
        run:
            return: C99Direct_capi_321d925afa0ec545\invoke(jdut1 := jdut1)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_orbits_sgp4\Examples\usage\run(2451545.0)
```

Results in order: `4.894961212823059`. Tolerance: `0.000000000001`.


Conditions of this example:

- The input is a UT1 Julian date, not a Unix timestamp or UTC date string.

The example check expects: `4.894961212823059`.

[LMX example](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx#L40) · [LMX test](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx#L54)


<a id="purpose-elements"></a>
## Orbital elements and time

- `orbit\getRV`
- `orbit\getRVForDate`
- `orbit\parseEpoch`
- `orbit\parseLines`

[All operator groups](../operators.en.md)
