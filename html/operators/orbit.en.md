# Orbits

[All operator groups](../operators.en.md)

Group: `orbit`.

<a id="library-orbits-sgp4"></a>
## sgp4

Satellite orbit propagation utilities include Greenwich sidereal time from a UT1 Julian date.

[Library help](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/orbits_sgp4.lm3) · [Operation catalog](../../docs/core_catalog/catalog/orbits_sgp4.lmx)

### Example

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

Expected value used by the example check: `4.894961212823059`.

[Example, result check and source references](../../docs/core_catalog/bindings/orbits_sgp4.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `sgp4/src/c/SGP4.h`

| Operation | Reference and C signature |
| --- | --- |
| [`orbit\dpper`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L251) | `void dpper ( double e3 , double ee2 , double peo , double pgho , double pho , double pinco , double plo , double se2 , double se3 , double sgh2 , double sgh3 , double sgh4 , double sh2 , double sh3 , double si2 , double si3 , double sl2 , double sl3 , double sl4 , double t , double xgh2 , double xgh3 , double xgh4 , double xh2 , double xh3 , double xi2 , double xi3 , double xl2 , double xl3 , double xl4 , double zmol , double zmos , char init , ElsetRec * rec , char opsmode )` |
| [`orbit\dscom`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L260) | `void dscom ( double epoch , double ep , double argpp , double tc , double inclp , double nodep , double np , ElsetRec * rec )` |
| [`orbit\dsinit`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L263) | `void dsinit ( double tc , double xpidot , ElsetRec * rec )` |
| [`orbit\dspace`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L265) | `void dspace ( double tc , ElsetRec * rec )` |
| [`orbit\getgravconst`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L273) | `void getgravconst ( int whichconst , ElsetRec * rec )` |
| [`orbit\gstime`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L275) | `double gstime ( double jdut1 )` |
| [`orbit\initl`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L267) | `void initl ( double epoch , ElsetRec * rec )` |
| [`orbit\jday`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L277) | `void jday ( int year , int mon , int day , int hr , int minute , double sec , double * jd , double * jdfrac )` |
| [`orbit\sgp4`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L271) | `bool sgp4 ( ElsetRec * satrec , double tsince , double * r , double * v )` |
| [`orbit\sgp4init`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/SGP4.h#L269) | `bool sgp4init ( char opsmode , ElsetRec * satrec )` |

#### `sgp4/src/c/TLE.h`

| Operation | Reference and C signature |
| --- | --- |
| [`orbit\getRV`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/TLE.h#L34) | `void getRV ( TLE * tle , double minutesAfterEpoch , double r [ 3 ] , double v [ 3 ] )` |
| [`orbit\getRVForDate`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/TLE.h#L32) | `void getRVForDate ( TLE * tle , long millisSince1970 , double r [ 3 ] , double v [ 3 ] )` |
| [`orbit\parseEpoch`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/TLE.h#L30) | `long parseEpoch ( ElsetRec * rec , char * str )` |
| [`orbit\parseLines`](../../third_party/lmx_c99_compact/vendor/sgp4/src/c/TLE.h#L28) | `void parseLines ( TLE * tle , char * line1 , char * line2 )` |

[All operator groups](../operators.en.md)
