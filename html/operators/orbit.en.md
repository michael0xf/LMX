# Orbits

Orbits — the SGP4 library.

[All operator groups](../operators.en.md)

Group: `orbit`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SGP4 | [Help](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/orbits_sgp4.lm3) | [Catalog](../../docs/core_catalog/catalog/orbits_sgp4.lmx) |

## Contents

- [Orbital position calculation](#purpose-propagation)
- [Orbital elements and time](#purpose-elements)

<a id="purpose-propagation"></a>
## Orbital position calculation

- [`orbit\dpper`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L43)
- [`orbit\dscom`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L44)
- [`orbit\dsinit`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L45)
- [`orbit\dspace`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L46)
- [`orbit\getgravconst`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L49)
- [`orbit\gstime`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L50)
- [`orbit\initl`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L51)
- [`orbit\jday`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L52)
- [`orbit\sgp4`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L55)
- [`orbit\sgp4init`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L56)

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

Conditions of this example:

- The input is a UT1 Julian date, not a Unix timestamp or UTC date string.

The example check expects: `4.894961212823059`.

[Example and result check](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx)

<a id="purpose-elements"></a>
## Orbital elements and time

- [`orbit\getRV`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L47)
- [`orbit\getRVForDate`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L48)
- [`orbit\parseEpoch`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L53)
- [`orbit\parseLines`](../../docs/core_catalog/catalog/orbits_sgp4.lmx#L54)

[All operator groups](../operators.en.md)
