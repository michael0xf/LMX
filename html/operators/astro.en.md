# Astronomical calculations

Astronomical calculations — the ERFA library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `astro`.

Start by choosing a time scale and coordinate system. Compute observer or transformation parameters, then use them to obtain the object's position. Angle, vector and matrix operations provide the individual building blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ERFA | [Help](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2) · [Example](../../docs/core_catalog/bindings/help/science_extra_erfa.md#example) | [Adapters](../../docs/core_catalog/bindings/astro.lm2#L4) | Astronomical reference algorithms, including normalization of angles into standard ranges. |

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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3072)

  **Call shape [`eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3072):**

  ```lm2
  astro\erfa\eraA2tf(input_ndp input_angle input_sign input_ihmsf)
  ```

  **C implementation:** [a2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-4)

  Source: [erfa.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-444) · [LMX adapter: astro.lm2:3062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3062) · [a2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2tf.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3ea308b92df3baa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3133)

  Astronomy/Calendars

  **Call shape [`eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3133):**

  ```lm2
  astro\erfa\eraCal2jd(input_iy input_im input_id input_djm0 input_djm)
  ```

  **C implementation:** [cal2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcal2jd.c&lang=en#line-4)

  Source: [erfa.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-50) · [LMX adapter: astro.lm2:3122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3122) · [erfa.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-51) · [LMX adapter: astro.lm2:3122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3122)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d862494f7b336d95).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

  <a id="scenario-more_science_calendar_julian_day"></a>
  **A calendar date and Julian day**

  Convert midnight on 1 January 2000 to a two-part Julian date. Keeping two parts preserves precision when working with small time intervals.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/astro.lm2"

  CalendarJulianDay:
      return: int
      run:
          double: base day fraction
          int: year month date
          Standard\assert(astro\eraCal2jd(2000 1 1 @base @day) = 0)
          Standard\assert(base + day = 2451544.5)
          Standard\assert(astro\eraJd2cal(base day @year @month @date @fraction) = 0)
          Standard\assert(year = 2000 && month = 1 && date = 1 && fraction = 0)
          Standard\puts("2000-01-01 00:00 = JD 2451544.5; calendar round trip passed")
          return: 0
  ```

  The parts sum to 2451544.5; conversion back yields 2000-01-01 with a zero fraction of a day.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_calendar_julian_day.lm3&lang=en&ref=main#line-1)

- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L644)

  Astronomy/Timescales

  **Call shape [`eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L644):**

  ```lm2
  astro\erfa\eraD2dtf(input_scale input_ndp input_d1 input_d2 input_iy input_im input_id input_ihmsf)
  ```

  **C implementation:** [d2dtf.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2dtf.c&lang=en#line-5)

  Source: [erfa.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-390) · [LMX adapter: astro.lm2:627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-627) · [erfa.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-391) · [LMX adapter: astro.lm2:627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-627)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_84563a7958ef2fa5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3086)

  **Call shape [`eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3086):**

  ```lm2
  astro\erfa\eraD2tf(input_ndp input_days input_sign input_ihmsf)
  ```

  **C implementation:** [d2tf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-4)

  Source: [erfa.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-448) · [LMX adapter: astro.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3076) · [d2tf.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fd2tf.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cc8390b8546f6d6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3117)

  **Call shape [`eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3117):**

  ```lm2
  astro\erfa\eraDat(input_iy input_im input_id input_fd input_deltat)
  ```

  **C implementation:** [dat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-4)

  Source: [erfa.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-393) · [LMX adapter: astro.lm2:3106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3106) · [dat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdat.c&lang=en#line-51)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1672d6a71f0d69de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L141)

  **Call shape [`eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L141):**

  ```lm2
  astro\erfa\eraDtdb(input_date1 input_date2 input_ut input_elong input_u input_v)
  ```

  **C implementation:** [dtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-4)

  Source: [erfa.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-394) · [LMX adapter: astro.lm2:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-131) · [dtdb.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtdb.c&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_491474806ca8e7d9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L665)

  **Call shape [`eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L665):**

  ```lm2
  astro\erfa\eraDtf2d(input_scale input_iy input_im input_id input_ihr input_imn input_sec input_d1 input_d2)
  ```

  **C implementation:** [dtf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-5)

  Source: [erfa.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-396) · [LMX adapter: astro.lm2:649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-649) · [dtf2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fdtf2d.c&lang=en#line-23)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_14e353024bc3ffa7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L171)

  **Call shape [`eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L171):**

  ```lm2
  astro\erfa\eraEpb(input_dj1 input_dj2)
  ```

  <a id="worked-capi_cff463e139ba6d73"></a>
  **LMX example · `eraEpb`**

  Supply the Julian date of J2000.0 in two parts.

  ```lm2
  double:
      day := 2451545.0
      fraction := 0.0
      measured := astro\erfa\eraEpb(day fraction)
  ```

  To choose another instant in the same day, change only the fractional part.

  **C implementation:** [epb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=en#line-4)

  Source: [erfa.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-52) · [LMX adapter: astro.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-165) · [epb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cff463e139ba6d73).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L2973)

  **Call shape [`eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L2973):**

  ```lm2
  astro\erfa\eraEpb2jd(input_epb input_djm0 input_djm)
  ```

  **C implementation:** [epb2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-4)

  Source: [erfa.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-53) · [LMX adapter: astro.lm2:2966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2966) · [epb2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepb2jd.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1e81448e2b4dbbc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L177)

  **Call shape [`eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L177):**

  ```lm2
  astro\erfa\eraEpj(input_dj1 input_dj2)
  ```

  <a id="worked-capi_2d019c8fcddcccef"></a>
  **LMX example · `eraEpj`**

  Convert Julian date 2451545.0 to a Julian epoch.

  ```lm2
  JulianEpoch:
      return: double
      run:
          double: day := 2451545.0, fraction := 0.0
          return: astro\erfa\eraEpj(day fraction)
  ```

  The value 2000.0 identifies epoch J2000.0.

  **C implementation:** [epj.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=en#line-4)

  Source: [erfa.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-54) · [LMX adapter: astro.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-165) · [epj.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2d019c8fcddcccef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L2984)

  **Call shape [`eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L2984):**

  ```lm2
  astro\erfa\eraEpj2jd(input_epj input_djm0 input_djm)
  ```

  **C implementation:** [epj2jd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-4)

  Source: [erfa.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-55) · [LMX adapter: astro.lm2:2977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2977) · [epj2jd.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepj2jd.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6020d808bfe2a7d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L2961)

  **Call shape [`eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L2961):**

  ```lm2
  astro\erfa\eraJd2cal(input_dj1 input_dj2 input_iy input_im input_id input_fd)
  ```

  **C implementation:** [jd2cal.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-5)

  Source: [erfa.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-56) · [LMX adapter: astro.lm2:2949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2949) · [jd2cal.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjd2cal.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_306e36455a585a81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3042)

  **Call shape [`eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3042):**

  ```lm2
  astro\erfa\eraJdcalf(input_ndp input_dj1 input_dj2 input_iymdf)
  ```

  **C implementation:** [jdcalf.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-4)

  Source: [erfa.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-58) · [LMX adapter: astro.lm2:3032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3032) · [jdcalf.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fjdcalf.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9ddad21dc7040360).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L2615)

  **Call shape [`eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L2615):**

  ```lm2
  astro\erfa\eraTaitt(input_tai1 input_tai2 input_tt1 input_tt2)
  ```

  **C implementation:** [taitt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=en#line-4)

  Source: [erfa.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-398) · [LMX adapter: astro.lm2:2606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2606) · [taitt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaitt.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_720b0ecd03d398dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2385)

  **Call shape [`eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2385):**

  ```lm2
  astro\erfa\eraTaiut1(input_tai1 input_tai2 input_dta input_ut11 input_ut12)
  ```

  **C implementation:** [taiut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-4)

  Source: [erfa.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-399) · [LMX adapter: astro.lm2:2375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2375) · [taiut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiut1.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_69e08451d8750d34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L2628)

  **Call shape [`eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L2628):**

  ```lm2
  astro\erfa\eraTaiutc(input_tai1 input_tai2 input_utc1 input_utc2)
  ```

  **C implementation:** [taiutc.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=en#line-3)

  Source: [erfa.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-401) · [LMX adapter: astro.lm2:2619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2619) · [taiutc.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftaiutc.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_da4fad6d481de084).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L2641)

  **Call shape [`eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L2641):**

  ```lm2
  astro\erfa\eraTcbtdb(input_tcb1 input_tcb2 input_tdb1 input_tdb2)
  ```

  **C implementation:** [tcbtdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=en#line-4)

  Source: [erfa.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-402) · [LMX adapter: astro.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2632) · [tcbtdb.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcbtdb.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2bf88bd9a8ffa433).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L2654)

  **Call shape [`eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L2654):**

  ```lm2
  astro\erfa\eraTcgtt(input_tcg1 input_tcg2 input_tt1 input_tt2)
  ```

  **C implementation:** [tcgtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=en#line-4)

  Source: [erfa.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-403) · [LMX adapter: astro.lm2:2645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2645) · [tcgtt.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftcgtt.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_100cca20ceb1c1db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L2667)

  **Call shape [`eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L2667):**

  ```lm2
  astro\erfa\eraTdbtcb(input_tdb1 input_tdb2 input_tcb1 input_tcb2)
  ```

  **C implementation:** [tdbtcb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=en#line-4)

  Source: [erfa.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-404) · [LMX adapter: astro.lm2:2658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2658) · [tdbtcb.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtcb.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_77b21084c415350d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2399)

  **Call shape [`eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2399):**

  ```lm2
  astro\erfa\eraTdbtt(input_tdb1 input_tdb2 input_dtr input_tt1 input_tt2)
  ```

  **C implementation:** [tdbtt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-4)

  Source: [erfa.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-405) · [LMX adapter: astro.lm2:2389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2389) · [tdbtt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftdbtt.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9114d3b4d1f7bdd8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L550)

  **Call shape [`eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L550):**

  ```lm2
  astro\erfa\eraTf2a(input_s input_ihour input_imin input_sec input_rad)
  ```

  **C implementation:** [tf2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-5)

  Source: [erfa.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-449) · [LMX adapter: astro.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-538) · [tf2a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2a.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1466c81d2dad6cc5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L534)

  **Call shape [`eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L534):**

  ```lm2
  astro\erfa\eraTf2d(input_s input_ihour input_imin input_sec input_days)
  ```

  **C implementation:** [tf2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-5)

  Source: [erfa.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-450) · [LMX adapter: astro.lm2:522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-522) · [tf2d.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftf2d.c&lang=en#line-20)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6a25e7f41335fe72).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L2680)

  **Call shape [`eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L2680):**

  ```lm2
  astro\erfa\eraTttai(input_tt1 input_tt2 input_tai1 input_tai2)
  ```

  **C implementation:** [tttai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=en#line-4)

  Source: [erfa.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-407) · [LMX adapter: astro.lm2:2671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2671) · [tttai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttai.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4b2d637c0c9698ed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L2693)

  **Call shape [`eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L2693):**

  ```lm2
  astro\erfa\eraTttcg(input_tt1 input_tt2 input_tcg1 input_tcg2)
  ```

  **C implementation:** [tttcg.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=en#line-4)

  Source: [erfa.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-408) · [LMX adapter: astro.lm2:2684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2684) · [tttcg.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttcg.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e1226554e9e2cfe1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2427)

  **Call shape [`eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2427):**

  ```lm2
  astro\erfa\eraTttdb(input_tt1 input_tt2 input_dtr input_tdb1 input_tdb2)
  ```

  **C implementation:** [tttdb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-4)

  Source: [erfa.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-409) · [LMX adapter: astro.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2417) · [tttdb.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftttdb.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1cb9cb9f27cba9bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2413)

  **Call shape [`eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2413):**

  ```lm2
  astro\erfa\eraTtut1(input_tt1 input_tt2 input_dt input_ut11 input_ut12)
  ```

  **C implementation:** [ttut1.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-4)

  Source: [erfa.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-411) · [LMX adapter: astro.lm2:2403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2403) · [ttut1.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fttut1.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0544b8941b15bf93).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2455)

  **Call shape [`eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2455):**

  ```lm2
  astro\erfa\eraUt1tai(input_ut11 input_ut12 input_dta input_tai1 input_tai2)
  ```

  **C implementation:** [ut1tai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-4)

  Source: [erfa.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-413) · [LMX adapter: astro.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2445) · [ut1tai.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tai.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f9f4c81d988afe20).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2441)

  **Call shape [`eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2441):**

  ```lm2
  astro\erfa\eraUt1tt(input_ut11 input_ut12 input_dt input_tt1 input_tt2)
  ```

  **C implementation:** [ut1tt.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-4)

  Source: [erfa.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-415) · [LMX adapter: astro.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2431) · [ut1tt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1tt.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d352980bb2e0c9e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2469)

  **Call shape [`eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2469):**

  ```lm2
  astro\erfa\eraUt1utc(input_ut11 input_ut12 input_dut1 input_utc1 input_utc2)
  ```

  **C implementation:** [ut1utc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-4)

  Source: [erfa.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-417) · [LMX adapter: astro.lm2:2459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2459) · [ut1utc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fut1utc.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f3b8a0f419dad119).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L2706)

  **Call shape [`eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L2706):**

  ```lm2
  astro\erfa\eraUtctai(input_utc1 input_utc2 input_tai1 input_tai2)
  ```

  **C implementation:** [utctai.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=en#line-4)

  Source: [erfa.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-419) · [LMX adapter: astro.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2697) · [utctai.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futctai.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_43b09af049d9ef69).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2483)

  **Call shape [`eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2483):**

  ```lm2
  astro\erfa\eraUtcut1(input_utc1 input_utc2 input_dut1 input_ut11 input_ut12)
  ```

  **C implementation:** [utcut1.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-3)

  Source: [erfa.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-420) · [LMX adapter: astro.lm2:2473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2473) · [utcut1.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Futcut1.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d4f8240129e0d054).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

<a id="purpose-angles"></a>
## Angles and atmospheric refraction

Normalization places an angle in a specified range; conversion to hours, degrees, minutes and seconds changes its representation. The `eraAnp` example below returns an angle in `[0, 2π)`.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Angles in radians: latitude, hour angle, declination, azimuth/elevation or two direction coordinates. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Degrees/arcminutes/arcseconds, sign and angle decomposition; `ndp` specifies fractional second digits. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | For refraction: pressure in hPa, temperature in °C, humidity 0–1 and wavelength in µm; `refa`/`refb` receive coefficients. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3058)

  VectorMatrix/AngleOps

  **Call shape [`eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3058):**

  ```lm2
  astro\erfa\eraA2af(input_ndp input_angle input_sign input_idmsf)
  ```

  **C implementation:** [a2af.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fa2af.c&lang=en#line-4)

  Source: [erfa.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-442) · [LMX adapter: astro.lm2:3047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3047) · [erfa.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-443) · [LMX adapter: astro.lm2:3047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3047)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bde448c0023b3706).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2319)

  Astronomy/HorizonEquatorial

  **Call shape [`eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2319):**

  ```lm2
  astro\erfa\eraAe2hd(input_az input_el input_phi input_ha input_dec)
  ```

  **C implementation:** [ae2hd.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fae2hd.c&lang=en#line-3)

  Source: [erfa.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-423) · [LMX adapter: astro.lm2:2309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2309) · [erfa.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-424) · [LMX adapter: astro.lm2:2309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2309)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f1f961242d064650).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L518)

  **Call shape [`eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L518):**

  ```lm2
  astro\erfa\eraAf2a(input_s input_ideg input_iamin input_asec input_rad)
  ```

  **C implementation:** [af2a.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-5)

  Source: [erfa.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-445) · [LMX adapter: astro.lm2:506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-506) · [af2a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faf2a.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4129ce2fef72493d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L13)

  **LMX example:**

  ```lm2
  astro\erfa\eraAnp(-0.1)
  ```

  Expected result — `6.183185307179587`.

  **Call shape [`eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L13):**

  ```lm2
  astro\erfa\eraAnp(input_a)
  ```

  **C implementation:** [anp.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=en#line-4)

  Source: [erfa.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-446) · [LMX adapter: astro.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-8) · [anp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanp.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d75e5c4f7bf302fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L18)

  **Call shape [`eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L18):**

  ```lm2
  astro\erfa\eraAnpm(input_a)
  ```

  <a id="worked-capi_f8c98d4361137977"></a>
  **LMX example · `eraAnpm`**

  Measure how far the result of `eraAnpm` lies from `reference`.

  ```lm2
  double: observed := astro\erfa\eraAnpm(a), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [anpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=en#line-4)

  Source: [erfa.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-447) · [LMX adapter: astro.lm2:8](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-8) · [anpm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fanpm.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f8c98d4361137977).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L260)

  **Call shape [`eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L260):**

  ```lm2
  astro\erfa\eraFapa03(input_t)
  ```

  **C implementation:** [fapa03.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=en#line-3)

  Source: [erfa.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-189) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fapa03.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffapa03.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_655d1eda1c937779).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2358)

  **Call shape [`eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2358):**

  ```lm2
  astro\erfa\eraHd2ae(input_ha input_dec input_phi input_az input_el)
  ```

  **C implementation:** [hd2ae.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-4)

  Source: [erfa.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-426) · [LMX adapter: astro.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2349) · [hd2ae.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2ae.c&lang=en#line-20)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c1d9a23f88e92484).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L200)

  **Call shape [`eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L200):**

  ```lm2
  astro\erfa\eraHd2pa(input_ha input_dec input_phi)
  ```

  **C implementation:** [hd2pa.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-3)

  Source: [erfa.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-428) · [LMX adapter: astro.lm2:193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-193) · [hd2pa.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhd2pa.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ce86a33a043a00e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L461)

  VectorMatrix/SeparationAndAngle

  **Call shape [`eraPap`](../../docs/core_catalog/bindings/astro.lm2#L461):**

  ```lm2
  astro\erfa\eraPap(input_a input_b)
  ```

  **C implementation:** [pap.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpap.c&lang=en#line-3)

  Source: [erfa.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-484) · [LMX adapter: astro.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-454) · [erfa.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-485) · [LMX adapter: astro.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-454)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a0caf67b36370b1e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L30)

  **Call shape [`eraPas`](../../docs/core_catalog/bindings/astro.lm2#L30):**

  ```lm2
  astro\erfa\eraPas(input_al input_ap input_bl input_bp)
  ```

  **C implementation:** [pas.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-3)

  Source: [erfa.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-486) · [LMX adapter: astro.lm2:22](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-22) · [pas.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpas.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_55eb6951dec08043).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2206)

  **Call shape [`eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2206):**

  ```lm2
  astro\erfa\eraRefco(input_phpa input_tc input_rh input_wl input_refa input_refb)
  ```

  **C implementation:** [refco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-4)

  Source: [erfa.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-169) · [LMX adapter: astro.lm2:2196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2196) · [refco.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frefco.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b00c1b2a57321d9b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L474)

  **Call shape [`eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L474):**

  ```lm2
  astro\erfa\eraSepp(input_a input_b)
  ```

  **C implementation:** [sepp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=en#line-3)

  Source: [erfa.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-487) · [LMX adapter: astro.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-454) · [sepp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsepp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_790e032e5187fc2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L38)

  **Call shape [`eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L38):**

  ```lm2
  astro\erfa\eraSeps(input_al input_ap input_bl input_bp)
  ```

  **C implementation:** [seps.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-3)

  Source: [erfa.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-488) · [LMX adapter: astro.lm2:22](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-22) · [seps.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fseps.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_72017a131272651b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

<a id="example-capi_d75e5c4f7bf302fb"></a>
### LMX example · `eraAnp`

Express an angle of −0.1 radians within one turn starting at zero.

```lm2
PositiveAngle:
    return: double
    run:
        radians :double -0.1
        return: astro\erfa\eraAnp(radians)
```

Adding a full turn gives about 6.183 radians without changing the direction.

[`eraAnp`](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d75e5c4f7bf302fb) · [Reference inputs](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L54)

**Practical examples**

- [A calendar date and Julian day](../../docs/core_catalog/bindings/help/science_extra_erfa.md#scenario-more_science_calendar_julian_day)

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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1240)

  **Call shape [`eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1240):**

  ```lm2
  astro\erfa\eraApcg(input_date1 input_date2 input_ebpv input_ehp input_astrom)
  ```

  **C implementation:** [apcg.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-3)

  Source: [erfa.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-63) · [LMX adapter: astro.lm2:1229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1229) · [apcg.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg.c&lang=en#line-26)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9641288de014e81e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2853)

  **Call shape [`eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2853):**

  ```lm2
  astro\erfa\eraApcg13(input_date1 input_date2 input_astrom)
  ```

  **C implementation:** [apcg13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-3)

  Source: [erfa.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-66) · [LMX adapter: astro.lm2:2846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2846) · [apcg13.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcg13.c&lang=en#line-23)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c18a7e65781cbb04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1224)

  **Call shape [`eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1224):**

  ```lm2
  astro\erfa\eraApci(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_astrom)
  ```

  **C implementation:** [apci.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-3)

  Source: [erfa.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-67) · [LMX adapter: astro.lm2:1209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1209) · [apci.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b1ce12b61a28f528).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L2897)

  **Call shape [`eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L2897):**

  ```lm2
  astro\erfa\eraApci13(input_date1 input_date2 input_astrom input_eo)
  ```

  **C implementation:** [apci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-3)

  Source: [erfa.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-71) · [LMX adapter: astro.lm2:2888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2888) · [apci13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapci13.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f752eef5efb3ff57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1204)

  **Call shape [`eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1204):**

  ```lm2
  astro\erfa\eraApco(input_date1 input_date2 input_ebpv input_ehp input_x input_y input_s input_theta input_elong input_phi input_hm input_xp input_yp input_sp input_refa input_refb input_astrom)
  ```

  **C implementation:** [apco.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-4)

  Source: [erfa.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-73) · [LMX adapter: astro.lm2:1180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1180) · [apco.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2cabe8723cb5562f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1832)

  **Call shape [`eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1832):**

  ```lm2
  astro\erfa\eraApco13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom input_eo)
  ```

  **C implementation:** [apco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-4)

  Source: [erfa.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-80) · [LMX adapter: astro.lm2:1812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1812) · [apco13.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapco13.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6392f7b04d673f98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1148)

  **Call shape [`eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1148):**

  ```lm2
  astro\erfa\eraApcs(input_date1 input_date2 input_pv input_ebpv input_ehp input_astrom)
  ```

  **C implementation:** [apcs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-4)

  Source: [erfa.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-84) · [LMX adapter: astro.lm2:1136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1136) · [apcs.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs.c&lang=en#line-29)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_11f913ec19c559ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1254)

  **Call shape [`eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1254):**

  ```lm2
  astro\erfa\eraApcs13(input_date1 input_date2 input_pv input_astrom)
  ```

  **C implementation:** [apcs13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-3)

  Source: [erfa.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-87) · [LMX adapter: astro.lm2:1245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1245) · [apcs13.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapcs13.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b997d9b7d2b39929).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L1908)

  **Call shape [`eraApio`](../../docs/core_catalog/bindings/astro.lm2#L1908):**

  ```lm2
  astro\erfa\eraApio(input_sp input_theta input_elong input_phi input_hm input_xp input_yp input_refa input_refb input_astrom)
  ```

  **C implementation:** [apio.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-4)

  Source: [erfa.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-91) · [LMX adapter: astro.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1894) · [apio.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio.c&lang=en#line-29)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1b652591afe78167).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L1889)

  **Call shape [`eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L1889):**

  ```lm2
  astro\erfa\eraApio13(input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_astrom)
  ```

  **C implementation:** [apio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-4)

  Source: [erfa.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-95) · [LMX adapter: astro.lm2:1871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1871) · [apio13.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fapio13.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7d16dc7a278e65c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L1928)

  **Call shape [`eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L1928):**

  ```lm2
  astro\erfa\eraAtci13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ri input_di input_eo)
  ```

  **C implementation:** [atci13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-3)

  Source: [erfa.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-106) · [LMX adapter: astro.lm2:1913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1913) · [atci13.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatci13.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9b9506036c1f2dc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2097)

  **Call shape [`eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2097):**

  ```lm2
  astro\erfa\eraAtciq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ri input_di)
  ```

  **C implementation:** [atciq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-3)

  Source: [erfa.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-110) · [LMX adapter: astro.lm2:2083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2083) · [atciq.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciq.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6de117ee0c709430).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2060)

  **Call shape [`eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2060):**

  ```lm2
  astro\erfa\eraAtciqn(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_n input_b input_ri input_di)
  ```

  **C implementation:** [atciqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-3)

  Source: [erfa.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-113) · [LMX adapter: astro.lm2:2042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2042) · [atciqn.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqn.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e79a904e5f5a16e2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L2912)

  **Call shape [`eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L2912):**

  ```lm2
  astro\erfa\eraAtciqz(input_rc input_dc input_astrom input_ri input_di)
  ```

  **C implementation:** [atciqz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-3)

  Source: [erfa.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-116) · [LMX adapter: astro.lm2:2902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2902) · [atciqz.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatciqz.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e2f7313009c21a01).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L1866)

  **Call shape [`eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L1866):**

  ```lm2
  astro\erfa\eraAtco13(input_rc input_dc input_pr input_pd input_px input_rv input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob input_eo)
  ```

  **C implementation:** [atco13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-4)

  Source: [erfa.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-118) · [LMX adapter: astro.lm2:1837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1837) · [atco13.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatco13.c&lang=en#line-41)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ff2ea1a979a80e1f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2265)

  **Call shape [`eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2265):**

  ```lm2
  astro\erfa\eraAtic13(input_ri input_di input_date1 input_date2 input_rc input_dc input_eo)
  ```

  **C implementation:** [atic13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-3)

  Source: [erfa.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-125) · [LMX adapter: astro.lm2:2254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2254) · [atic13.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatic13.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3697f0fcb511338c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L2926)

  **Call shape [`eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L2926):**

  ```lm2
  astro\erfa\eraAticq(input_ri input_di input_astrom input_rc input_dc)
  ```

  **C implementation:** [aticq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-3)

  Source: [erfa.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-128) · [LMX adapter: astro.lm2:2916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2916) · [aticq.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticq.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7e1fa7c37acdbbbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L2883)

  **Call shape [`eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L2883):**

  ```lm2
  astro\erfa\eraAticqn(input_ri input_di input_astrom input_n input_b input_rc input_dc)
  ```

  **C implementation:** [aticqn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-3)

  Source: [erfa.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-130) · [LMX adapter: astro.lm2:2869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2869) · [aticqn.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faticqn.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_677019739754799e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L1807)

  **Call shape [`eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L1807):**

  ```lm2
  astro\erfa\eraAtio13(input_ri input_di input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_aob input_zob input_hob input_dob input_rob)
  ```

  **C implementation:** [atio13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-4)

  Source: [erfa.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-132) · [LMX adapter: astro.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1783) · [atio13.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatio13.c&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eca2081316433be3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L2944)

  **Call shape [`eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L2944):**

  ```lm2
  astro\erfa\eraAtioq(input_ri input_di input_astrom input_aob input_zob input_hob input_dob input_rob)
  ```

  **C implementation:** [atioq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-3)

  Source: [erfa.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-138) · [LMX adapter: astro.lm2:2931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2931) · [atioq.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatioq.c&lang=en#line-40)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c3f2da91d5d49571).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L605)

  **Call shape [`eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L605):**

  ```lm2
  astro\erfa\eraAtoi13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_ri input_di)
  ```

  **C implementation:** [atoi13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-4)

  Source: [erfa.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-146) · [LMX adapter: astro.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-582) · [atoi13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoi13.c&lang=en#line-35)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4bc39aa12870d107).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L622)

  **Call shape [`eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L622):**

  ```lm2
  astro\erfa\eraAtoiq(input_type input_ob1 input_ob2 input_astrom input_ri input_di)
  ```

  **C implementation:** [atoiq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-3)

  Source: [erfa.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-151) · [LMX adapter: astro.lm2:610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-610) · [atoiq.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoiq.c&lang=en#line-23)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d852a2cf08b186c0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1302)

  **Call shape [`eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1302):**

  ```lm2
  astro\erfa\eraC2i00a(input_date1 input_date2 input_rc2i)
  ```

  **C implementation:** [c2i00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=en#line-3)

  Source: [erfa.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-201) · [LMX adapter: astro.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1295) · [c2i00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00a.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0d6bcb59a4b60397).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1309)

  **Call shape [`eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1309):**

  ```lm2
  astro\erfa\eraC2i00b(input_date1 input_date2 input_rc2i)
  ```

  **C implementation:** [c2i00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=en#line-3)

  Source: [erfa.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-202) · [LMX adapter: astro.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1295) · [c2i00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i00b.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b926a4079219f0dd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1316)

  **Call shape [`eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1316):**

  ```lm2
  astro\erfa\eraC2i06a(input_date1 input_date2 input_rc2i)
  ```

  **C implementation:** [c2i06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=en#line-3)

  Source: [erfa.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-203) · [LMX adapter: astro.lm2:1295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1295) · [c2i06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2i06a.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a604c98d74210608).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1405)

  **Call shape [`eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1405):**

  ```lm2
  astro\erfa\eraC2ibpn(input_date1 input_date2 input_rbpn input_rc2i)
  ```

  **C implementation:** [c2ibpn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-3)

  Source: [erfa.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-204) · [LMX adapter: astro.lm2:1397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1397) · [c2ibpn.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ibpn.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eefcf8047ca96e1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1549)

  **Call shape [`eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1549):**

  ```lm2
  astro\erfa\eraC2ixy(input_date1 input_date2 input_x input_y input_rc2i)
  ```

  **C implementation:** [c2ixy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-3)

  Source: [erfa.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-206) · [LMX adapter: astro.lm2:1540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1540) · [c2ixy.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixy.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bd77b5e2a75decb6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1510)

  **Call shape [`eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1510):**

  ```lm2
  astro\erfa\eraC2ixys(input_x input_y input_s input_rc2i)
  ```

  **C implementation:** [c2ixys.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-3)

  Source: [erfa.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-208) · [LMX adapter: astro.lm2:1502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1502) · [c2ixys.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2ixys.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3985e7f0805b1e70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L957)

  VectorMatrix/SphericalCartesian

  **Call shape [`eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L957):**

  ```lm2
  astro\erfa\eraC2s(input_p input_theta input_phi)
  ```

  **C implementation:** [c2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2s.c&lang=en#line-3)

  Source: [erfa.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-490) · [LMX adapter: astro.lm2:949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-949) · [erfa.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-491) · [LMX adapter: astro.lm2:949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-949)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e197142b743eb051).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1640)

  **Call shape [`eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1640):**

  ```lm2
  astro\erfa\eraC2t00a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **C implementation:** [c2t00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-3)

  Source: [erfa.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-209) · [LMX adapter: astro.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1629) · [c2t00a.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00a.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d026b92b33e5e607).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1651)

  **Call shape [`eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1651):**

  ```lm2
  astro\erfa\eraC2t00b(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **C implementation:** [c2t00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-3)

  Source: [erfa.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-211) · [LMX adapter: astro.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1629) · [c2t00b.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t00b.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_80cce4532c2f5aa0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1662)

  **Call shape [`eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1662):**

  ```lm2
  astro\erfa\eraC2t06a(input_tta input_ttb input_uta input_utb input_xp input_yp input_rc2t)
  ```

  **C implementation:** [c2t06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-3)

  Source: [erfa.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-213) · [LMX adapter: astro.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1629) · [c2t06a.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2t06a.c&lang=en#line-20)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_322d0f7f73d34ac8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L839)

  **Call shape [`eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L839):**

  ```lm2
  astro\erfa\eraC2tcio(input_rc2i input_era input_rpom input_rc2t)
  ```

  **C implementation:** [c2tcio.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-3)

  Source: [erfa.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-215) · [LMX adapter: astro.lm2:830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-830) · [c2tcio.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tcio.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_20856b3514f7a915).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L826)

  **Call shape [`eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L826):**

  ```lm2
  astro\erfa\eraC2teqx(input_rbpn input_gst input_rpom input_rc2t)
  ```

  **C implementation:** [c2teqx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-3)

  Source: [erfa.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-217) · [LMX adapter: astro.lm2:817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-817) · [c2teqx.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2teqx.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ffbb72c297b40898).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1715)

  **Call shape [`eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1715):**

  ```lm2
  astro\erfa\eraC2tpe(input_tta input_ttb input_uta input_utb input_dpsi input_deps input_xp input_yp input_rc2t)
  ```

  **C implementation:** [c2tpe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-3)

  Source: [erfa.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-219) · [LMX adapter: astro.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1702) · [c2tpe.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2tpe.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a8e722688b787874).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1732)

  **Call shape [`eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1732):**

  ```lm2
  astro\erfa\eraC2txy(input_tta input_ttb input_uta input_utb input_x input_y input_xp input_yp input_rc2t)
  ```

  **C implementation:** [c2txy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-3)

  Source: [erfa.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-222) · [LMX adapter: astro.lm2:1719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1719) · [c2txy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fc2txy.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_aaa8b17238543440).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3147)

  Astronomy/GeodeticGeocentric

  **Call shape [`eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3147):**

  ```lm2
  astro\erfa\eraEform(input_n input_a input_f)
  ```

  **C implementation:** [eform.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feform.c&lang=en#line-4)

  Source: [erfa.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-379) · [LMX adapter: astro.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3138) · [erfa.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-380) · [LMX adapter: astro.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3138)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0c754ba51202fdf5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L1973)

  Astronomy/StarCatalogs

  **Call shape [`eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L1973):**

  ```lm2
  astro\erfa\eraFk425(input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950 input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000)
  ```

  **C implementation:** [fk425.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk425.c&lang=en#line-4)

  Source: [erfa.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-328) · [LMX adapter: astro.lm2:1952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1952) · [erfa.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-329) · [LMX adapter: astro.lm2:1952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1952)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_80a86ba93eaa0b89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2371)

  **Call shape [`eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2371):**

  ```lm2
  astro\erfa\eraFk45z(input_r1950 input_d1950 input_bepoch input_r2000 input_d2000)
  ```

  **C implementation:** [fk45z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-4)

  Source: [erfa.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-335) · [LMX adapter: astro.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2362) · [fk45z.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk45z.c&lang=en#line-23)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b68a9880a1b134c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L1997)

  **Call shape [`eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L1997):**

  ```lm2
  astro\erfa\eraFk524(input_r2000 input_d2000 input_dr2000 input_dd2000 input_p2000 input_v2000 input_r1950 input_d1950 input_dr1950 input_dd1950 input_p1950 input_v1950)
  ```

  **C implementation:** [fk524.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-4)

  Source: [erfa.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-337) · [LMX adapter: astro.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1977) · [fk524.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk524.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cdacf2dd329e4716).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2017)

  **Call shape [`eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2017):**

  ```lm2
  astro\erfa\eraFk52h(input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5 input_rh input_dh input_drh input_ddh input_pxh input_rvh)
  ```

  **C implementation:** [fk52h.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-3)

  Source: [erfa.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-343) · [LMX adapter: astro.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2001) · [fk52h.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk52h.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_aedb50d0e2d979ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2501)

  **Call shape [`eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2501):**

  ```lm2
  astro\erfa\eraFk54z(input_r2000 input_d2000 input_bepoch input_r1950 input_d1950 input_dr1950 input_dd1950)
  ```

  **C implementation:** [fk54z.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-3)

  Source: [erfa.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-347) · [LMX adapter: astro.lm2:2488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2488) · [fk54z.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk54z.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_61666c86b501ed2e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L777)

  **Call shape [`eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L777):**

  ```lm2
  astro\erfa\eraFk5hip(input_r5h input_s5h)
  ```

  <a id="worked-capi_8e7131031ffefe61"></a>
  **LMX example · `eraFk5hip`**

  Count calls to `eraFk5hip` while processing the next item.

  ```lm2
  if: hasItem
      astro\erfa\eraFk5hip(r5h s5h)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [fk5hip.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=en#line-4)

  Source: [erfa.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-350) · [LMX adapter: astro.lm2:771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-771) · [fk5hip.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hip.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8e7131031ffefe61).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2220)

  **Call shape [`eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2220):**

  ```lm2
  astro\erfa\eraFk5hz(input_r5 input_d5 input_date1 input_date2 input_rh input_dh)
  ```

  **C implementation:** [fk5hz.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-4)

  Source: [erfa.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-351) · [LMX adapter: astro.lm2:2210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2210) · [fk5hz.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffk5hz.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9e7dcf4d5f6e6ec4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L2590)

  Astronomy/GalacticCoordinates

  **Call shape [`eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L2590):**

  ```lm2
  astro\erfa\eraG2icrs(input_dl input_db input_dr input_dd)
  ```

  **C implementation:** [g2icrs.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fg2icrs.c&lang=en#line-4)

  Source: [erfa.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-375) · [LMX adapter: astro.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2581) · [erfa.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-376) · [LMX adapter: astro.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2581)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8a89ac616fdf1860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3011)

  **Call shape [`eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3011):**

  ```lm2
  astro\erfa\eraGc2gd(input_n input_xyz input_elong input_phi input_height)
  ```

  **C implementation:** [gc2gd.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-4)

  Source: [erfa.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-381) · [LMX adapter: astro.lm2:3000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3000) · [gc2gd.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gd.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9319bd88f71867a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1485)

  **Call shape [`eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1485):**

  ```lm2
  astro\erfa\eraGc2gde(input_a input_f input_xyz input_elong input_phi input_height)
  ```

  **C implementation:** [gc2gde.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-4)

  Source: [erfa.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-383) · [LMX adapter: astro.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1473) · [gc2gde.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgc2gde.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_38e80c6131081f35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3027)

  **Call shape [`eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3027):**

  ```lm2
  astro\erfa\eraGd2gc(input_n input_elong input_phi input_height input_xyz)
  ```

  **C implementation:** [gd2gc.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-4)

  Source: [erfa.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-385) · [LMX adapter: astro.lm2:3016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3016) · [gd2gc.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gc.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_001e11d2b327849b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1592)

  **Call shape [`eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1592):**

  ```lm2
  astro\erfa\eraGd2gce(input_a input_f input_elong input_phi input_height input_xyz)
  ```

  **C implementation:** [gd2gce.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-4)

  Source: [erfa.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-387) · [LMX adapter: astro.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1581) · [gd2gce.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgd2gce.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8a269af365036b05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2037)

  **Call shape [`eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2037):**

  ```lm2
  astro\erfa\eraH2fk5(input_rh input_dh input_drh input_ddh input_pxh input_rvh input_r5 input_d5 input_dr5 input_dd5 input_px5 input_rv5)
  ```

  **C implementation:** [h2fk5.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-3)

  Source: [erfa.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-353) · [LMX adapter: astro.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2021) · [h2fk5.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fh2fk5.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c42ee8ccb204c2c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2282)

  **Call shape [`eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2282):**

  ```lm2
  astro\erfa\eraHfk5z(input_rh input_dh input_date1 input_date2 input_r5 input_d5 input_dr5 input_dd5)
  ```

  **C implementation:** [hfk5z.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-4)

  Source: [erfa.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-357) · [LMX adapter: astro.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2270) · [hfk5z.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fhfk5z.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d9cf81620e119b33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L2602)

  **Call shape [`eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L2602):**

  ```lm2
  astro\erfa\eraIcrs2g(input_dr input_dd input_dl input_db)
  ```

  **C implementation:** [icrs2g.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-3)

  Source: [erfa.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-377) · [LMX adapter: astro.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2594) · [icrs2g.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ficrs2g.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d0f1c8dab6ba3b1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1440)

  **Call shape [`eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1440):**

  ```lm2
  astro\erfa\eraS2c(input_theta input_phi input_c)
  ```

  **C implementation:** [s2c.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-3)

  Source: [erfa.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-496) · [LMX adapter: astro.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1433) · [s2c.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2c.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_00e949a4d10d7562).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1535)

  **Call shape [`eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1535):**

  ```lm2
  astro\erfa\eraS2p(input_theta input_phi input_r input_p)
  ```

  **C implementation:** [s2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-3)

  Source: [erfa.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-497) · [LMX adapter: astro.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1527) · [s2p.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2p.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3c83e5d66dd6caa0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1624)

  **Call shape [`eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1624):**

  ```lm2
  astro\erfa\eraS2pv(input_theta input_phi input_r input_td input_pd input_rd input_pv)
  ```

  **C implementation:** [s2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-3)

  Source: [erfa.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-498) · [LMX adapter: astro.lm2:1613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1613) · [s2pv.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2pv.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b60d234589f2793a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1175)

  **Call shape [`eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1175):**

  ```lm2
  astro\erfa\eraS2xpv(input_s1 input_s2 input_pv input_spv)
  ```

  **C implementation:** [s2xpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-3)

  Source: [erfa.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-517) · [LMX adapter: astro.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1167) · [s2xpv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs2xpv.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_42e45fe6f38ba8f1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

<a id="purpose-earth"></a>
## Earth rotation, precession and nutation

Precession, nutation, Earth rotation and polar-motion matrices describe distinct parts of a transformation. Each operation takes the model-specific date and parameters it needs.

| Arguments | Meaning and use |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Two-part TT date for precession/nutation; the parts are summed. |
| `uta`, `utb` | Two-part UT1 date for Earth rotation. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Nutation angles, mean obliquity and celestial-pole/CIO parameters in radians. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | 3 × 3 matrices for frame bias, precession, nutation and their composition: builders populate them and angle queries use existing matrices. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1419)

  **Call shape [`eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1419):**

  ```lm2
  astro\erfa\eraBp00(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **C implementation:** [bp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-4)

  Source: [erfa.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-196) · [LMX adapter: astro.lm2:1410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1410) · [bp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp00.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0f1392ca24809929).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1428)

  **Call shape [`eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1428):**

  ```lm2
  astro\erfa\eraBp06(input_date1 input_date2 input_rb input_rp input_rbp)
  ```

  **C implementation:** [bp06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-4)

  Source: [erfa.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-198) · [LMX adapter: astro.lm2:1410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1410) · [bp06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbp06.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cae8a0298ff8d917).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L851)

  **Call shape [`eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L851):**

  ```lm2
  astro\erfa\eraBpn2xy(input_rbpn input_x input_y)
  ```

  **C implementation:** [bpn2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=en#line-3)

  Source: [erfa.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-200) · [LMX adapter: astro.lm2:844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-844) · [bpn2xy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbpn2xy.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e6cd1feb1ba521aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L127)

  Astronomy/RotationAndTime

  **Call shape [`eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L127):**

  ```lm2
  astro\erfa\eraEe00(input_date1 input_date2 input_epsa input_dpsi)
  ```

  **C implementation:** [ee00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00.c&lang=en#line-3)

  Source: [erfa.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-303) · [LMX adapter: astro.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-118) · [erfa.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-304) · [LMX adapter: astro.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_22796729158b9a98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L48)

  **Call shape [`eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L48):**

  ```lm2
  astro\erfa\eraEe00a(input_date1 input_date2)
  ```

  **C implementation:** [ee00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=en#line-3)

  Source: [erfa.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-305) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [ee00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00a.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7b97cc4d4fbe88d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L54)

  **Call shape [`eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L54):**

  ```lm2
  astro\erfa\eraEe00b(input_date1 input_date2)
  ```

  **C implementation:** [ee00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=en#line-3)

  Source: [erfa.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-306) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [ee00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee00b.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_15fdbada9272dd7e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L60)

  **Call shape [`eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L60):**

  ```lm2
  astro\erfa\eraEe06a(input_date1 input_date2)
  ```

  **C implementation:** [ee06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=en#line-3)

  Source: [erfa.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-307) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [ee06a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fee06a.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_886720143bbb84d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L66)

  **Call shape [`eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L66):**

  ```lm2
  astro\erfa\eraEect00(input_date1 input_date2)
  ```

  **C implementation:** [eect00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=en#line-4)

  Source: [erfa.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-308) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [eect00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feect00.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_168114aa60da3dfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L72)

  **Call shape [`eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L72):**

  ```lm2
  astro\erfa\eraEo06a(input_date1 input_date2)
  ```

  **C implementation:** [eo06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=en#line-3)

  Source: [erfa.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-225) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [eo06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feo06a.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e5bb57e8fb25c33c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L745)

  **Call shape [`eraEors`](../../docs/core_catalog/bindings/astro.lm2#L745):**

  ```lm2
  astro\erfa\eraEors(input_rnpb input_s)
  ```

  **C implementation:** [eors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=en#line-3)

  Source: [erfa.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-226) · [LMX adapter: astro.lm2:738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-738) · [eors.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feors.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c424759edced09b1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L183)

  **Call shape [`eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L183):**

  ```lm2
  astro\erfa\eraEra00(input_dj1 input_dj2)
  ```

  **C implementation:** [era00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=en#line-4)

  Source: [erfa.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-310) · [LMX adapter: astro.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-165) · [era00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fera00.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0dc6ed437c19e835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L303)

  **Call shape [`eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L303):**

  ```lm2
  astro\erfa\eraGmst00(input_uta input_utb input_tta input_ttb)
  ```

  **C implementation:** [gmst00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=en#line-4)

  Source: [erfa.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-311) · [LMX adapter: astro.lm2:295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-295) · [gmst00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst00.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_935565e21b67b9de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L311)

  **Call shape [`eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L311):**

  ```lm2
  astro\erfa\eraGmst06(input_uta input_utb input_tta input_ttb)
  ```

  **C implementation:** [gmst06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=en#line-4)

  Source: [erfa.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-312) · [LMX adapter: astro.lm2:295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-295) · [gmst06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst06.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_53e5e20ffcb5d3f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L189)

  **Call shape [`eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L189):**

  ```lm2
  astro\erfa\eraGmst82(input_dj1 input_dj2)
  ```

  **C implementation:** [gmst82.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=en#line-4)

  Source: [erfa.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-313) · [LMX adapter: astro.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-165) · [gmst82.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgmst82.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eda3c471c61a9754).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L319)

  **Call shape [`eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L319):**

  ```lm2
  astro\erfa\eraGst00a(input_uta input_utb input_tta input_ttb)
  ```

  **C implementation:** [gst00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=en#line-3)

  Source: [erfa.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-314) · [LMX adapter: astro.lm2:295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-295) · [gst00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_20d4792532a4304b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L285)

  **Call shape [`eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L285):**

  ```lm2
  astro\erfa\eraGst00b(input_uta input_utb)
  ```

  **C implementation:** [gst00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=en#line-3)

  Source: [erfa.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-315) · [LMX adapter: astro.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-279) · [gst00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst00b.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_36a43bea025a80f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1576)

  **Call shape [`eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1576):**

  ```lm2
  astro\erfa\eraGst06(input_uta input_utb input_tta input_ttb input_rnpb)
  ```

  **C implementation:** [gst06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-3)

  Source: [erfa.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-316) · [LMX adapter: astro.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1566) · [gst06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a8489185266070a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L327)

  **Call shape [`eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L327):**

  ```lm2
  astro\erfa\eraGst06a(input_uta input_utb input_tta input_ttb)
  ```

  **C implementation:** [gst06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=en#line-3)

  Source: [erfa.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-318) · [LMX adapter: astro.lm2:295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-295) · [gst06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst06a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7ff690c64216005a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L291)

  **Call shape [`eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L291):**

  ```lm2
  astro\erfa\eraGst94(input_uta input_utb)
  ```

  **C implementation:** [gst94.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=en#line-3)

  Source: [erfa.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-319) · [LMX adapter: astro.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-279) · [gst94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fgst94.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a1706a175bf5c7d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L2529)

  **Call shape [`eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L2529):**

  ```lm2
  astro\erfa\eraNut00a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **C implementation:** [nut00a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=en#line-4)

  Source: [erfa.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-239) · [LMX adapter: astro.lm2:2521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2521) · [nut00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_65927e5a5251823d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L2537)

  **Call shape [`eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L2537):**

  ```lm2
  astro\erfa\eraNut00b(input_date1 input_date2 input_dpsi input_deps)
  ```

  **C implementation:** [nut00b.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=en#line-4)

  Source: [erfa.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-240) · [LMX adapter: astro.lm2:2521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2521) · [nut00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut00b.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_44ac6eb22c3f483c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L2545)

  **Call shape [`eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L2545):**

  ```lm2
  astro\erfa\eraNut06a(input_date1 input_date2 input_dpsi input_deps)
  ```

  **C implementation:** [nut06a.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=en#line-4)

  Source: [erfa.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-241) · [LMX adapter: astro.lm2:2521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2521) · [nut06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut06a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_993933c37341d545).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L2553)

  **Call shape [`eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L2553):**

  ```lm2
  astro\erfa\eraNut80(input_date1 input_date2 input_dpsi input_deps)
  ```

  **C implementation:** [nut80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-4)

  Source: [erfa.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-242) · [LMX adapter: astro.lm2:2521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2521) · [nut80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnut80.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2c18d5b542494ebb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1359)

  **Call shape [`eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1359):**

  ```lm2
  astro\erfa\eraNutm80(input_date1 input_date2 input_rmatn)
  ```

  **C implementation:** [nutm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=en#line-3)

  Source: [erfa.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-243) · [LMX adapter: astro.lm2:1331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1331) · [nutm80.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnutm80.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bcd9d64dcb182e0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L84)

  **Call shape [`eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L84):**

  ```lm2
  astro\erfa\eraObl06(input_date1 input_date2)
  ```

  **C implementation:** [obl06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=en#line-4)

  Source: [erfa.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-244) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [obl06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl06.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cf96cef6d16df9e8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L90)

  **Call shape [`eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L90):**

  ```lm2
  astro\erfa\eraObl80(input_date1 input_date2)
  ```

  **C implementation:** [obl80.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=en#line-4)

  Source: [erfa.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-245) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [obl80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fobl80.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d5faa0c84fc2ba63).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L944)

  **Call shape [`eraPn`](../../docs/core_catalog/bindings/astro.lm2#L944):**

  ```lm2
  astro\erfa\eraPn(input_p input_r input_u)
  ```

  **C implementation:** [pn.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-3)

  Source: [erfa.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-506) · [LMX adapter: astro.lm2:936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-936) · [pn.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_58a213635e1f3c33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2117)

  **Call shape [`eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2117):**

  ```lm2
  astro\erfa\eraPn00(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **C implementation:** [pn00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-3)

  Source: [erfa.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-259) · [LMX adapter: astro.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2102) · [pn00.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_31173781bb289bc3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L2771)

  **Call shape [`eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L2771):**

  ```lm2
  astro\erfa\eraPn00a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **C implementation:** [pn00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-3)

  Source: [erfa.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-263) · [LMX adapter: astro.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2756) · [pn00a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00a.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_dd5b54774aeb471d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L2785)

  **Call shape [`eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L2785):**

  ```lm2
  astro\erfa\eraPn00b(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **C implementation:** [pn00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-3)

  Source: [erfa.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-267) · [LMX adapter: astro.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2756) · [pn00b.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn00b.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bbfb71eb1e1cf729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2131)

  **Call shape [`eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2131):**

  ```lm2
  astro\erfa\eraPn06(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **C implementation:** [pn06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-4)

  Source: [erfa.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-271) · [LMX adapter: astro.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2102) · [pn06.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2b0c4287886e31d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L2799)

  **Call shape [`eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L2799):**

  ```lm2
  astro\erfa\eraPn06a(input_date1 input_date2 input_dpsi input_deps input_epsa input_rb input_rp input_rbp input_rn input_rbpn)
  ```

  **C implementation:** [pn06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-3)

  Source: [erfa.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-275) · [LMX adapter: astro.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2756) · [pn06a.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpn06a.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f31af7d836933260).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1284)

  **Call shape [`eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1284):**

  ```lm2
  astro\erfa\eraPnm00a(input_date1 input_date2 input_rbpn)
  ```

  **C implementation:** [pnm00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=en#line-3)

  Source: [erfa.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-279) · [LMX adapter: astro.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1277) · [pnm00a.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00a.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3a564a5b0ac52a3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1291)

  **Call shape [`eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1291):**

  ```lm2
  astro\erfa\eraPnm00b(input_date1 input_date2 input_rbpn)
  ```

  **C implementation:** [pnm00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=en#line-3)

  Source: [erfa.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-280) · [LMX adapter: astro.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1277) · [pnm00b.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm00b.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c3b1c88c57b0326e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1392)

  **Call shape [`eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1392):**

  ```lm2
  astro\erfa\eraPnm06a(input_date1 input_date2 input_rnpb)
  ```

  **C implementation:** [pnm06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=en#line-3)

  Source: [erfa.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-281) · [LMX adapter: astro.lm2:1385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1385) · [pnm06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm06a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_467676fb91f33166).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1381)

  **Call shape [`eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1381):**

  ```lm2
  astro\erfa\eraPnm80(input_date1 input_date2 input_rmatpn)
  ```

  **C implementation:** [pnm80.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=en#line-3)

  Source: [erfa.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-282) · [LMX adapter: astro.lm2:1374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1374) · [pnm80.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpnm80.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bb18df9a705af6c8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1522)

  **Call shape [`eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1522):**

  ```lm2
  astro\erfa\eraPom00(input_xp input_yp input_sp input_rpom)
  ```

  **C implementation:** [pom00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-3)

  Source: [erfa.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-283) · [LMX adapter: astro.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1514) · [pom00.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpom00.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_630ad5a4c70b413d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2250)

  **Call shape [`eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2250):**

  ```lm2
  astro\erfa\eraPrec76(input_date01 input_date02 input_date11 input_date12 input_zeta input_z input_theta)
  ```

  **C implementation:** [prec76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-4)

  Source: [erfa.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-286) · [LMX adapter: astro.lm2:2239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2239) · [prec76.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fprec76.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_53ae70c91e9d5979).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L153)

  **Call shape [`eraS00`](../../docs/core_catalog/bindings/astro.lm2#L153):**

  ```lm2
  astro\erfa\eraS00(input_date1 input_date2 input_x input_y)
  ```

  **C implementation:** [s00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=en#line-4)

  Source: [erfa.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-289) · [LMX adapter: astro.lm2:145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-145) · [s00.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_621d64311cdf694a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L96)

  **Call shape [`eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L96):**

  ```lm2
  astro\erfa\eraS00a(input_date1 input_date2)
  ```

  <a id="worked-capi_0afe551e5626306b"></a>
  **LMX example · `eraS00a`**

  Supply the Julian date of J2000.0 in two parts.

  ```lm2
  double:
      day := 2451545.0
      fraction := 0.0
      measured := astro\erfa\eraS00a(day fraction)
  ```

  To choose another instant in the same day, change only the fractional part.

  **C implementation:** [s00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=en#line-3)

  Source: [erfa.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-290) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [s00a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0afe551e5626306b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L102)

  **Call shape [`eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L102):**

  ```lm2
  astro\erfa\eraS00b(input_date1 input_date2)
  ```

  **C implementation:** [s00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=en#line-3)

  Source: [erfa.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-291) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [s00b.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs00b.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3ff6f16c46bab0df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L161)

  **Call shape [`eraS06`](../../docs/core_catalog/bindings/astro.lm2#L161):**

  ```lm2
  astro\erfa\eraS06(input_date1 input_date2 input_x input_y)
  ```

  **C implementation:** [s06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=en#line-4)

  Source: [erfa.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-292) · [LMX adapter: astro.lm2:145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-145) · [s06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7dfbcb94d5e76607).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L108)

  **Call shape [`eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L108):**

  ```lm2
  astro\erfa\eraS06a(input_date1 input_date2)
  ```

  **C implementation:** [s06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=en#line-3)

  Source: [erfa.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-293) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [s06a.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fs06a.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0ca2aeb745da2c50).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L114)

  **Call shape [`eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L114):**

  ```lm2
  astro\erfa\eraSp00(input_date1 input_date2)
  ```

  **C implementation:** [sp00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=en#line-4)

  Source: [erfa.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-294) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [sp00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsp00.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ad401db7ee77dc28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L2577)

  **Call shape [`eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L2577):**

  ```lm2
  astro\erfa\eraXy06(input_date1 input_date2 input_x input_y)
  ```

  **C implementation:** [xy06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=en#line-4)

  Source: [erfa.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-295) · [LMX adapter: astro.lm2:2569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2569) · [xy06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxy06.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d9a2cc0853c4b5fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L2733)

  **Call shape [`eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L2733):**

  ```lm2
  astro\erfa\eraXys00a(input_date1 input_date2 input_x input_y input_s)
  ```

  **C implementation:** [xys00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-3)

  Source: [erfa.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-296) · [LMX adapter: astro.lm2:2724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2724) · [xys00a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00a.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_13024ac1d68b8a86).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L2742)

  **Call shape [`eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L2742):**

  ```lm2
  astro\erfa\eraXys00b(input_date1 input_date2 input_x input_y input_s)
  ```

  **C implementation:** [xys00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-3)

  Source: [erfa.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-298) · [LMX adapter: astro.lm2:2724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2724) · [xys00b.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys00b.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ab74c5ba44fee39c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L2751)

  **Call shape [`eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L2751):**

  ```lm2
  astro\erfa\eraXys06a(input_date1 input_date2 input_x input_y input_s)
  ```

  **C implementation:** [xys06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-3)

  Source: [erfa.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-300) · [LMX adapter: astro.lm2:2724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2724) · [xys06a.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fxys06a.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_436c8f93896a53b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

<a id="purpose-ephemerides"></a>
## Ephemerides and body motion

Ephemerides relate a date to a body's position and velocity. The selected model defines its coordinate system and time scale.

| Arguments | Meaning and use |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Two-part date/epoch pairs; catalog motion uses TDB dates. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Initial RA/Dec in radians, proper motions in rad/year, parallax in arcsec and radial velocity in km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Output catalog parameters in the same units. |
| `pv`, `pvh`, `pvb` | 2 × 3 array: position and velocity. ERFA ephemerides use au and au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1163)

  Astronomy/Ephemerides

  **Call shape [`eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1163):**

  ```lm2
  astro\erfa\eraEpv00(input_date1 input_date2 input_pvh input_pvb)
  ```

  <a id="worked-capi_a181ee2fab5178d3"></a>
  **LMX example · `eraEpv00`**

  Compare the result of `eraEpv00` with a reference value `expected` of the same type.

  ```lm2
  int: observed := astro\erfa\eraEpv00(date1 date2 pvh pvb), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [epv00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fepv00.c&lang=en#line-4)

  Source: [erfa.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-172) · [LMX adapter: astro.lm2:1153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1153) · [erfa.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-173) · [LMX adapter: astro.lm2:1153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1153)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a181ee2fab5178d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1119)

  **Call shape [`eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1119):**

  ```lm2
  astro\erfa\eraLd(input_bm input_p input_q input_e input_em input_dlim input_p1)
  ```

  **C implementation:** [ld.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-4)

  Source: [erfa.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-154) · [LMX adapter: astro.lm2:1106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1106) · [ld.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fld.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e5e07e6896ff9648).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3101)

  **Call shape [`eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3101):**

  ```lm2
  astro\erfa\eraLdn(input_n input_b input_ob input_sc input_sn)
  ```

  **C implementation:** [ldn.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-4)

  Source: [erfa.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-156) · [LMX adapter: astro.lm2:3091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3091) · [ldn.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldn.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_60fe4944af12c910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L903)

  **Call shape [`eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L903):**

  ```lm2
  astro\erfa\eraLdsun(input_p input_e input_em input_p1)
  ```

  **C implementation:** [ldsun.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-3)

  Source: [erfa.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-158) · [LMX adapter: astro.lm2:894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-894) · [ldsun.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fldsun.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_10be2e4f54b9597d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1131)

  **Call shape [`eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1131):**

  ```lm2
  astro\erfa\eraMoon98(input_date1 input_date2 input_pv)
  ```

  **C implementation:** [moon98.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-5)

  Source: [erfa.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-175) · [LMX adapter: astro.lm2:1124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1124) · [moon98.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fmoon98.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_efc8851b3578c9d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2516)

  **Call shape [`eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2516):**

  ```lm2
  astro\erfa\eraPlan94(input_date1 input_date2 input_np input_pv)
  ```

  **C implementation:** [plan94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-4)

  Source: [erfa.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-176) · [LMX adapter: astro.lm2:2506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2506) · [plan94.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fplan94.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2e4a79ca59c0ab83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1697)

  **Call shape [`eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1697):**

  ```lm2
  astro\erfa\eraPmpx(input_rc input_dc input_pr input_pd input_px input_rv input_pmt input_pob input_pco)
  ```

  **C implementation:** [pmpx.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-4)

  Source: [erfa.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-159) · [LMX adapter: astro.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1684) · [pmpx.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmpx.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9146216701150a2b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L1758)

  **Call shape [`eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L1758):**

  ```lm2
  astro\erfa\eraPmsafe(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **C implementation:** [pmsafe.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-3)

  Source: [erfa.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-162) · [LMX adapter: astro.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1737) · [pmsafe.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmsafe.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a03069dffbf7f552).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L718)

  Astronomy/SpaceMotion

  **Call shape [`eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L718):**

  ```lm2
  astro\erfa\eraPvstar(input_pv input_ra input_dec input_pmr input_pmd input_px input_rv)
  ```

  **C implementation:** [pvstar.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvstar.c&lang=en#line-4)

  Source: [erfa.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-321) · [LMX adapter: astro.lm2:705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-705) · [erfa.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-322) · [LMX adapter: astro.lm2:705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-705)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_247e308844c15175).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L1778)

  **Call shape [`eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L1778):**

  ```lm2
  astro\erfa\eraStarpm(input_ra1 input_dec1 input_pmr1 input_pmd1 input_px1 input_rv1 input_ep1a input_ep1b input_ep2a input_ep2b input_ra2 input_dec2 input_pmr2 input_pmd2 input_px2 input_rv2)
  ```

  **C implementation:** [starpm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-4)

  Source: [erfa.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-359) · [LMX adapter: astro.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1737) · [starpm.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpm.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_03ba7de34033ed33).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1609)

  **Call shape [`eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1609):**

  ```lm2
  astro\erfa\eraStarpv(input_ra input_dec input_pmr input_pmd input_px input_rv input_pv)
  ```

  **C implementation:** [starpv.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-4)

  Source: [erfa.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-324) · [LMX adapter: astro.lm2:1597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1597) · [starpv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fstarpv.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e1de34387e2598da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L889)

  Astronomy/Astrometry

  **Call shape [`eraAb`](../../docs/core_catalog/bindings/astro.lm2#L889):**

  ```lm2
  astro\erfa\eraAb(input_pnat input_v input_s input_bm1 input_ppr)
  ```

  **C implementation:** [ab.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fab.c&lang=en#line-4)

  Source: [erfa.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-60) · [LMX adapter: astro.lm2:878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-878) · [erfa.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-61) · [LMX adapter: astro.lm2:878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-878)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ff365e3a0423b5da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L2995)

  **Call shape [`eraAper`](../../docs/core_catalog/bindings/astro.lm2#L2995):**

  ```lm2
  astro\erfa\eraAper(input_theta input_astrom)
  ```

  **C implementation:** [aper.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=en#line-3)

  Source: [erfa.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-89) · [LMX adapter: astro.lm2:2989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2989) · [aper.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b994973c0d659b75).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L2864)

  **Call shape [`eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L2864):**

  ```lm2
  astro\erfa\eraAper13(input_ut11 input_ut12 input_astrom)
  ```

  **C implementation:** [aper13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-3)

  Source: [erfa.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-90) · [LMX adapter: astro.lm2:2857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2857) · [aper13.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Faper13.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_da0fc0d436c2e8a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L1947)

  **Call shape [`eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L1947):**

  ```lm2
  astro\erfa\eraAtcc13(input_rc input_dc input_pr input_pd input_px input_rv input_date1 input_date2 input_ra input_da)
  ```

  **C implementation:** [atcc13.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-3)

  Source: [erfa.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-99) · [LMX adapter: astro.lm2:1933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1933) · [atcc13.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatcc13.c&lang=en#line-26)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_35e679a3d0933544).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2079)

  **Call shape [`eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2079):**

  ```lm2
  astro\erfa\eraAtccq(input_rc input_dc input_pr input_pd input_px input_rv input_astrom input_ra input_da)
  ```

  **C implementation:** [atccq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-3)

  Source: [erfa.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-103) · [LMX adapter: astro.lm2:2065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2065) · [atccq.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatccq.c&lang=en#line-29)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5f36dfcc0cef4539).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L578)

  **Call shape [`eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L578):**

  ```lm2
  astro\erfa\eraAtoc13(input_type input_ob1 input_ob2 input_utc1 input_utc2 input_dut1 input_elong input_phi input_hm input_xp input_yp input_phpa input_tc input_rh input_wl input_rc input_dc)
  ```

  **C implementation:** [atoc13.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-4)

  Source: [erfa.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-141) · [LMX adapter: astro.lm2:555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-555) · [atoc13.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fatoc13.c&lang=en#line-35)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_38f8cab91a6cb835).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3207)

  Astronomy/PrecNutPolar

  **Call shape [`eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3207):**

  ```lm2
  astro\erfa\eraBi00(input_dpsibi input_depsbi input_dra)
  ```

  **C implementation:** [bi00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fbi00.c&lang=en#line-4)

  Source: [erfa.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-194) · [LMX adapter: astro.lm2:3200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3200) · [erfa.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-195) · [LMX adapter: astro.lm2:3200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3200)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1382de5cd58da2b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L501)

  VectorMatrix/CopyExtendExtract

  **Call shape [`eraCp`](../../docs/core_catalog/bindings/astro.lm2#L501):**

  ```lm2
  astro\erfa\eraCp(input_p input_c)
  ```

  **C implementation:** [cp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcp.c&lang=en#line-3)

  Source: [erfa.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-457) · [LMX adapter: astro.lm2:495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-495) · [erfa.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-458) · [LMX adapter: astro.lm2:495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-495)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f257df4a71838d8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L367)

  **Call shape [`eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L367):**

  ```lm2
  astro\erfa\eraCpv(input_pv input_c)
  ```

  **C implementation:** [cpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=en#line-3)

  Source: [erfa.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-459) · [LMX adapter: astro.lm2:362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-362) · [cpv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcpv.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1a7bf4f302bc16f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L419)

  **Call shape [`eraCr`](../../docs/core_catalog/bindings/astro.lm2#L419):**

  ```lm2
  astro\erfa\eraCr(input_r input_c)
  ```

  **C implementation:** [cr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=en#line-3)

  Source: [erfa.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-460) · [LMX adapter: astro.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-414) · [cr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fcr.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0c4ddeb7a8f5c811).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2164)

  Astronomy/EclipticCoordinates

  **Call shape [`eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2164):**

  ```lm2
  astro\erfa\eraEceq06(input_date1 input_date2 input_dl input_db input_dr input_dd)
  ```

  **C implementation:** [eceq06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feceq06.c&lang=en#line-3)

  Source: [erfa.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-365) · [LMX adapter: astro.lm2:2153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2153) · [erfa.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-366) · [LMX adapter: astro.lm2:2153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2153)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5795082fb0d9b156).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1327)

  **Call shape [`eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1327):**

  ```lm2
  astro\erfa\eraEcm06(input_date1 input_date2 input_rm)
  ```

  **C implementation:** [ecm06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=en#line-3)

  Source: [erfa.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-368) · [LMX adapter: astro.lm2:1320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1320) · [ecm06.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fecm06.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a140c0a9261f6966).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2178)

  **Call shape [`eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2178):**

  ```lm2
  astro\erfa\eraEqec06(input_date1 input_date2 input_dr input_dd input_dl input_db)
  ```

  **C implementation:** [eqec06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-3)

  Source: [erfa.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-369) · [LMX adapter: astro.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2168) · [eqec06.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqec06.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_22ac651c50c352a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L78)

  **Call shape [`eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L78):**

  ```lm2
  astro\erfa\eraEqeq94(input_date1 input_date2)
  ```

  **C implementation:** [eqeq94.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=en#line-4)

  Source: [erfa.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-309) · [LMX adapter: astro.lm2:42](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-42) · [eqeq94.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Feqeq94.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9de21b86113e84d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L210)

  Astronomy/FundamentalArgs

  **Call shape [`eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L210):**

  ```lm2
  astro\erfa\eraFad03(input_t)
  ```

  <a id="worked-capi_22047e155dbb40be"></a>
  **LMX example · `eraFad03`**

  Measure how far the result of `eraFad03` lies from `reference`.

  ```lm2
  double: observed := astro\erfa\eraFad03(t), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [fad03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffad03.c&lang=en#line-4)

  Source: [erfa.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-178) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [erfa.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-179) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_22047e155dbb40be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L215)

  **Call shape [`eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L215):**

  ```lm2
  astro\erfa\eraFae03(input_t)
  ```

  **C implementation:** [fae03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=en#line-4)

  Source: [erfa.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-180) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fae03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffae03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5bf2fc2cec699fa1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L220)

  **Call shape [`eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L220):**

  ```lm2
  astro\erfa\eraFaf03(input_t)
  ```

  **C implementation:** [faf03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=en#line-4)

  Source: [erfa.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-181) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [faf03.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaf03.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5f8c48e8a8d6b6e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L225)

  **Call shape [`eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L225):**

  ```lm2
  astro\erfa\eraFaju03(input_t)
  ```

  **C implementation:** [faju03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=en#line-4)

  Source: [erfa.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-182) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [faju03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaju03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eb8db714fce43f5c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L230)

  **Call shape [`eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L230):**

  ```lm2
  astro\erfa\eraFal03(input_t)
  ```

  **C implementation:** [fal03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=en#line-4)

  Source: [erfa.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-183) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fal03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffal03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d3fbc4ea010dd6ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L235)

  **Call shape [`eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L235):**

  ```lm2
  astro\erfa\eraFalp03(input_t)
  ```

  **C implementation:** [falp03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=en#line-4)

  Source: [erfa.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-184) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [falp03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffalp03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_464f30d393b4fe0d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L240)

  **Call shape [`eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L240):**

  ```lm2
  astro\erfa\eraFama03(input_t)
  ```

  **C implementation:** [fama03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=en#line-4)

  Source: [erfa.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-185) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fama03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffama03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3356a2b1cb73824a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L245)

  **Call shape [`eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L245):**

  ```lm2
  astro\erfa\eraFame03(input_t)
  ```

  **C implementation:** [fame03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=en#line-4)

  Source: [erfa.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-186) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fame03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffame03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d240f645b1163ca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L250)

  **Call shape [`eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L250):**

  ```lm2
  astro\erfa\eraFane03(input_t)
  ```

  **C implementation:** [fane03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=en#line-4)

  Source: [erfa.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-187) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fane03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffane03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ff8d4cffa8328b35).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L255)

  **Call shape [`eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L255):**

  ```lm2
  astro\erfa\eraFaom03(input_t)
  ```

  **C implementation:** [faom03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=en#line-4)

  Source: [erfa.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-188) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [faom03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaom03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b61a57aed52c8178).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L265)

  **Call shape [`eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L265):**

  ```lm2
  astro\erfa\eraFasa03(input_t)
  ```

  **C implementation:** [fasa03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=en#line-4)

  Source: [erfa.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-190) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fasa03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffasa03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fb7d125a0bace9bc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L270)

  **Call shape [`eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L270):**

  ```lm2
  astro\erfa\eraFaur03(input_t)
  ```

  **C implementation:** [faur03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=en#line-4)

  Source: [erfa.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-191) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [faur03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffaur03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a40e58ed44e8337f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L275)

  **Call shape [`eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L275):**

  ```lm2
  astro\erfa\eraFave03(input_t)
  ```

  **C implementation:** [fave03.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=en#line-4)

  Source: [erfa.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-192) · [LMX adapter: astro.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-204) · [fave03.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffave03.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a61f8622bd5a590f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1562)

  **Call shape [`eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1562):**

  ```lm2
  astro\erfa\eraFw2m(input_gamb input_phib input_psi input_eps input_r)
  ```

  **C implementation:** [fw2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-3)

  Source: [erfa.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-227) · [LMX adapter: astro.lm2:1553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1553) · [fw2m.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2m.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4309205f39b217ca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2192)

  **Call shape [`eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2192):**

  ```lm2
  astro\erfa\eraFw2xy(input_gamb input_phib input_psi input_eps input_x input_y)
  ```

  **C implementation:** [fw2xy.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-3)

  Source: [erfa.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-229) · [LMX adapter: astro.lm2:2182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2182) · [fw2xy.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ffw2xy.c&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_61da7f64009d3585).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3217)

  **Call shape [`eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3217):**

  ```lm2
  astro\erfa\eraGetLeapSeconds(input_leapseconds)
  ```

  **C implementation:** [erfadatextra.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-25)

  Source: [erfaextra.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-74) · [LMX adapter: astro.lm2:3212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3212) · [erfadatextra.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a8c0d5ac95784893).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L405)

  VectorMatrix/Initialization

  **Call shape [`eraIr`](../../docs/core_catalog/bindings/astro.lm2#L405):**

  ```lm2
  astro\erfa\eraIr(input_r)
  ```

  **C implementation:** [ir.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fir.c&lang=en#line-3)

  Source: [erfa.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-464) · [LMX adapter: astro.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-400) · [erfa.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-465) · [LMX adapter: astro.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-400)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7448f064615586d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2332)

  **Call shape [`eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2332):**

  ```lm2
  astro\erfa\eraLteceq(input_epj input_dl input_db input_dr input_dd)
  ```

  **C implementation:** [lteceq.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-3)

  Source: [erfa.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-371) · [LMX adapter: astro.lm2:2323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2323) · [lteceq.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteceq.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_07ff2b10d45d65c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1017)

  **Call shape [`eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1017):**

  ```lm2
  astro\erfa\eraLtecm(input_epj input_rm)
  ```

  **C implementation:** [ltecm.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=en#line-4)

  Source: [erfa.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-372) · [LMX adapter: astro.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1011) · [ltecm.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltecm.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b0646f3beb0ed6da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2345)

  **Call shape [`eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2345):**

  ```lm2
  astro\erfa\eraLteqec(input_epj input_dr input_dd input_dl input_db)
  ```

  **C implementation:** [lteqec.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-3)

  Source: [erfa.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-373) · [LMX adapter: astro.lm2:2336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2336) · [lteqec.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Flteqec.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bc07d0569f2bfc6b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1027)

  **Call shape [`eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1027):**

  ```lm2
  astro\erfa\eraLtp(input_epj input_rp)
  ```

  **C implementation:** [ltp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=en#line-3)

  Source: [erfa.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-231) · [LMX adapter: astro.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1021) · [ltp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b7f2f61b98cebd22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1037)

  **Call shape [`eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1037):**

  ```lm2
  astro\erfa\eraLtpb(input_epj input_rpb)
  ```

  **C implementation:** [ltpb.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=en#line-4)

  Source: [erfa.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-232) · [LMX adapter: astro.lm2:1031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1031) · [ltpb.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpb.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8e021044852681f3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1079)

  **Call shape [`eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1079):**

  ```lm2
  astro\erfa\eraLtpecl(input_epj input_vec)
  ```

  **C implementation:** [ltpecl.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=en#line-4)

  Source: [erfa.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-233) · [LMX adapter: astro.lm2:1073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1073) · [ltpecl.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpecl.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d686904272bfb00e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1089)

  **Call shape [`eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1089):**

  ```lm2
  astro\erfa\eraLtpequ(input_epj input_veq)
  ```

  **C implementation:** [ltpequ.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=en#line-4)

  Source: [erfa.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-234) · [LMX adapter: astro.lm2:1083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1083) · [ltpequ.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fltpequ.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c98496e6d1d2fc6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1338)

  **Call shape [`eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1338):**

  ```lm2
  astro\erfa\eraNum00a(input_date1 input_date2 input_rmatn)
  ```

  **C implementation:** [num00a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=en#line-3)

  Source: [erfa.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-235) · [LMX adapter: astro.lm2:1331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1331) · [num00a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00a.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_04dbe3231e82a72c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1345)

  **Call shape [`eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1345):**

  ```lm2
  astro\erfa\eraNum00b(input_date1 input_date2 input_rmatn)
  ```

  **C implementation:** [num00b.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=en#line-3)

  Source: [erfa.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-236) · [LMX adapter: astro.lm2:1331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1331) · [num00b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum00b.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_46e1a617821dc77c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1352)

  **Call shape [`eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1352):**

  ```lm2
  astro\erfa\eraNum06a(input_date1 input_date2 input_rmatn)
  ```

  **C implementation:** [num06a.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=en#line-3)

  Source: [erfa.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-237) · [LMX adapter: astro.lm2:1331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1331) · [num06a.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnum06a.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7fb9df4aa33a644a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1498)

  **Call shape [`eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1498):**

  ```lm2
  astro\erfa\eraNumat(input_epsa input_dpsi input_deps input_rmatn)
  ```

  **C implementation:** [numat.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-3)

  Source: [erfa.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-238) · [LMX adapter: astro.lm2:1490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1490) · [numat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fnumat.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f7e99c4c45207030).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L2841)

  **Call shape [`eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L2841):**

  ```lm2
  astro\erfa\eraP06e(input_date1 input_date2 input_eps0 input_psia input_oma input_bpa input_bqa input_pia input_bpia input_epsa input_chia input_za input_zetaa input_thetaa input_pa input_gam input_phi input_psi)
  ```

  **C implementation:** [p06e.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-4)

  Source: [erfa.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-246) · [LMX adapter: astro.lm2:2819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2819) · [p06e.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp06e.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e73dd73718b7d56b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L862)

  **Call shape [`eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L862):**

  ```lm2
  astro\erfa\eraP2pv(input_p input_pv)
  ```

  **C implementation:** [p2pv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=en#line-3)

  Source: [erfa.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-461) · [LMX adapter: astro.lm2:856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-856) · [p2pv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2pv.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_03f0bbbee1018129).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L970)

  **Call shape [`eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L970):**

  ```lm2
  astro\erfa\eraP2s(input_p input_theta input_phi input_r)
  ```

  **C implementation:** [p2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-3)

  Source: [erfa.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-492) · [LMX adapter: astro.lm2:962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-962) · [p2s.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fp2s.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fddd09db243795cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L2720)

  **Call shape [`eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L2720):**

  ```lm2
  astro\erfa\eraPb06(input_date1 input_date2 input_bzeta input_bz input_btheta)
  ```

  **C implementation:** [pb06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-3)

  Source: [erfa.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-252) · [LMX adapter: astro.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2711) · [pb06.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpb06.c&lang=en#line-20)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0617d01ad64e9ba2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L468)

  VectorMatrix/VectorOps

  **Call shape [`eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L468):**

  ```lm2
  astro\erfa\eraPdp(input_a input_b)
  ```

  **C implementation:** [pdp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpdp.c&lang=en#line-3)

  Source: [erfa.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-502) · [LMX adapter: astro.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-454) · [erfa.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-503) · [LMX adapter: astro.lm2:454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-454)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_46012da0a9b23792).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L2814)

  **Call shape [`eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L2814):**

  ```lm2
  astro\erfa\eraPfw06(input_date1 input_date2 input_gamb input_phib input_psib input_epsa)
  ```

  **C implementation:** [pfw06.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-4)

  Source: [erfa.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-254) · [LMX adapter: astro.lm2:2804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2804) · [pfw06.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpfw06.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a9fed392bd892dfa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L483)

  **Call shape [`eraPm`](../../docs/core_catalog/bindings/astro.lm2#L483):**

  ```lm2
  astro\erfa\eraPm(input_p)
  ```

  **C implementation:** [pm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=en#line-3)

  Source: [erfa.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-504) · [LMX adapter: astro.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-478) · [pm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpm.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1211587f2ddd1f98).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1266)

  **Call shape [`eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1266):**

  ```lm2
  astro\erfa\eraPmat00(input_date1 input_date2 input_rbp)
  ```

  **C implementation:** [pmat00.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=en#line-3)

  Source: [erfa.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-256) · [LMX adapter: astro.lm2:1259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1259) · [pmat00.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat00.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_725fd345760f7b12).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1273)

  **Call shape [`eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1273):**

  ```lm2
  astro\erfa\eraPmat06(input_date1 input_date2 input_rbp)
  ```

  **C implementation:** [pmat06.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=en#line-3)

  Source: [erfa.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-257) · [LMX adapter: astro.lm2:1259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1259) · [pmat06.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat06.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e13128b09ebee9e1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1370)

  **Call shape [`eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1370):**

  ```lm2
  astro\erfa\eraPmat76(input_date1 input_date2 input_rmatp)
  ```

  **C implementation:** [pmat76.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=en#line-4)

  Source: [erfa.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-258) · [LMX adapter: astro.lm2:1363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1363) · [pmat76.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmat76.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_431601e72cc80bd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L430)

  **Call shape [`eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L430):**

  ```lm2
  astro\erfa\eraPmp(input_a input_b input_amb)
  ```

  **C implementation:** [pmp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-3)

  Source: [erfa.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-505) · [LMX adapter: astro.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-424) · [pmp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpmp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_89c0a274ef433bf9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L440)

  **Call shape [`eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L440):**

  ```lm2
  astro\erfa\eraPpp(input_a input_b input_apb)
  ```

  **C implementation:** [ppp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-3)

  Source: [erfa.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-507) · [LMX adapter: astro.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-434) · [ppp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5aea49dd05f0f6a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L931)

  **Call shape [`eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L931):**

  ```lm2
  astro\erfa\eraPpsp(input_a input_s input_b input_apsb)
  ```

  **C implementation:** [ppsp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-3)

  Source: [erfa.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-508) · [LMX adapter: astro.lm2:922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-922) · [ppsp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fppsp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_14a5de8fcc65b38e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L2565)

  **Call shape [`eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L2565):**

  ```lm2
  astro\erfa\eraPr00(input_date1 input_date2 input_dpsipr input_depspr)
  ```

  **C implementation:** [pr00.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=en#line-4)

  Source: [erfa.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-284) · [LMX adapter: astro.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2557) · [pr00.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpr00.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b711333f615992c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L688)

  **Call shape [`eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L688):**

  ```lm2
  astro\erfa\eraPv2p(input_pv input_p)
  ```

  **C implementation:** [pv2p.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=en#line-3)

  Source: [erfa.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-462) · [LMX adapter: astro.lm2:682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-682) · [pv2p.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2p.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ccea65c4d349e75f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L733)

  **Call shape [`eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L733):**

  ```lm2
  astro\erfa\eraPv2s(input_pv input_theta input_phi input_r input_td input_pd input_rd)
  ```

  **C implementation:** [pv2s.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-3)

  Source: [erfa.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-493) · [LMX adapter: astro.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-722) · [pv2s.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpv2s.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_72c52fa57a85e345).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L677)

  **Call shape [`eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L677):**

  ```lm2
  astro\erfa\eraPvdpv(input_a input_b input_adb)
  ```

  **C implementation:** [pvdpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-3)

  Source: [erfa.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-509) · [LMX adapter: astro.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-670) · [pvdpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvdpv.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_924e83b3e06c27a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L700)

  **Call shape [`eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L700):**

  ```lm2
  astro\erfa\eraPvm(input_pv input_r input_s)
  ```

  **C implementation:** [pvm.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-3)

  Source: [erfa.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-510) · [LMX adapter: astro.lm2:693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-693) · [pvm.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvm.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f30f3d104f504308).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L338)

  **Call shape [`eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L338):**

  ```lm2
  astro\erfa\eraPvmpv(input_a input_b input_amb)
  ```

  **C implementation:** [pvmpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-3)

  Source: [erfa.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-511) · [LMX adapter: astro.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-332) · [pvmpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvmpv.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1650c429e91e1fce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L348)

  **Call shape [`eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L348):**

  ```lm2
  astro\erfa\eraPvppv(input_a input_b input_apb)
  ```

  **C implementation:** [pvppv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-3)

  Source: [erfa.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-512) · [LMX adapter: astro.lm2:342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-342) · [pvppv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvppv.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fc091eb467fb53e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1679)

  **Call shape [`eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1679):**

  ```lm2
  astro\erfa\eraPvtob(input_elong input_phi input_height input_xp input_yp input_sp input_theta input_pv)
  ```

  **C implementation:** [pvtob.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-4)

  Source: [erfa.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-167) · [LMX adapter: astro.lm2:1667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1667) · [pvtob.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvtob.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6f80fdd849af0442).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L982)

  **Call shape [`eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L982):**

  ```lm2
  astro\erfa\eraPvu(input_dt input_pv input_upv)
  ```

  **C implementation:** [pvu.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-3)

  Source: [erfa.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-513) · [LMX adapter: astro.lm2:975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-975) · [pvu.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvu.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6255a08c7a492a19).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1006)

  **Call shape [`eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1006):**

  ```lm2
  astro\erfa\eraPvup(input_dt input_pv input_p)
  ```

  **C implementation:** [pvup.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-3)

  Source: [erfa.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-514) · [LMX adapter: astro.lm2:998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-998) · [pvup.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvup.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_173cbac2f675ecbe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L358)

  **Call shape [`eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L358):**

  ```lm2
  astro\erfa\eraPvxpv(input_a input_b input_axb)
  ```

  **C implementation:** [pvxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-3)

  Source: [erfa.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-515) · [LMX adapter: astro.lm2:352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-352) · [pvxpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpvxpv.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_62a289c32c42fc7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L450)

  **Call shape [`eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L450):**

  ```lm2
  astro\erfa\eraPxp(input_a input_b input_axb)
  ```

  **C implementation:** [pxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-3)

  Source: [erfa.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-516) · [LMX adapter: astro.lm2:444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-444) · [pxp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fpxp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_914b5519b824f9c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L788)

  VectorMatrix/RotationVectors

  **Call shape [`eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L788):**

  ```lm2
  astro\erfa\eraRm2v(input_r input_w)
  ```

  **C implementation:** [rm2v.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frm2v.c&lang=en#line-3)

  Source: [erfa.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-480) · [LMX adapter: astro.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-781) · [erfa.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-481) · [LMX adapter: astro.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-781)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0003c13aa1446c24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L873)

  **Call shape [`eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L873):**

  ```lm2
  astro\erfa\eraRv2m(input_w input_r)
  ```

  **C implementation:** [rv2m.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=en#line-3)

  Source: [erfa.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-482) · [LMX adapter: astro.lm2:867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-867) · [rv2m.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frv2m.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1aad26e2bf9fe3b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1048)

  VectorMatrix/BuildRotations

  **Call shape [`eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1048):**

  ```lm2
  astro\erfa\eraRx(input_phi input_r)
  ```

  **C implementation:** [rx.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frx.c&lang=en#line-3)

  Source: [erfa.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-452) · [LMX adapter: astro.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1041) · [erfa.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-453) · [LMX adapter: astro.lm2:1041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1041)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ffafccf0aa489ca5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L801)

  VectorMatrix/MatrixVectorProducts

  **Call shape [`eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L801):**

  ```lm2
  astro\erfa\eraRxp(input_r input_p input_rp)
  ```

  **C implementation:** [rxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxp.c&lang=en#line-3)

  Source: [erfa.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-474) · [LMX adapter: astro.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-793) · [erfa.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-475) · [LMX adapter: astro.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-793)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_13a0b2a5781299af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L756)

  **Call shape [`eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L756):**

  ```lm2
  astro\erfa\eraRxpv(input_r input_pv input_rpv)
  ```

  **C implementation:** [rxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-3)

  Source: [erfa.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-476) · [LMX adapter: astro.lm2:750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-750) · [rxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxpv.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d4b1dfb196dac001).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L387)

  VectorMatrix/MatrixOps

  **Call shape [`eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L387):**

  ```lm2
  astro\erfa\eraRxr(input_a input_b input_atb)
  ```

  **C implementation:** [rxr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frxr.c&lang=en#line-3)

  Source: [erfa.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-470) · [LMX adapter: astro.lm2:380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-380) · [erfa.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-471) · [LMX adapter: astro.lm2:380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-380)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9d724135dc16fb82).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1068)

  **Call shape [`eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1068):**

  ```lm2
  astro\erfa\eraRy(input_theta input_r)
  ```

  **C implementation:** [ry.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=en#line-3)

  Source: [erfa.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-454) · [LMX adapter: astro.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1062) · [ry.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fry.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2878fa4197ef9687).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1058)

  **Call shape [`eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1058):**

  ```lm2
  astro\erfa\eraRz(input_psi input_r)
  ```

  **C implementation:** [rz.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=en#line-3)

  Source: [erfa.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-455) · [LMX adapter: astro.lm2:1052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1052) · [rz.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Frz.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7af55ce6e6145a79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3158)

  **Call shape [`eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3158):**

  ```lm2
  astro\erfa\eraSetLeapSeconds(input_leapseconds input_count)
  ```

  **C implementation:** [erfadatextra.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-49)

  Source: [erfaextra.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-75) · [LMX adapter: astro.lm2:3152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3152) · [erfadatextra.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfadatextra.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ad160e1e554f91c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3168)

  * Returns the orresponding SOFA version * as defined in configure.ac * in string format

  **Call shape [`eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3168):**

  ```lm2
  astro\erfa\eraSofaVersion()
  ```

  **C implementation:** [erfaversion.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-40)

  Source: [erfaextra.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-57) · [LMX adapter: astro.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3162) · [erfaextra.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-62) · [LMX adapter: astro.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3162)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_829cb52971946b97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1101)

  **Call shape [`eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1101):**

  ```lm2
  astro\erfa\eraSxp(input_s input_p input_sp)
  ```

  **C implementation:** [sxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-3)

  Source: [erfa.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-518) · [LMX adapter: astro.lm2:1094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1094) · [sxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxp.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3e7ffb75bee67400).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L993)

  **Call shape [`eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L993):**

  ```lm2
  astro\erfa\eraSxpv(input_s input_pv input_spv)
  ```

  **C implementation:** [sxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-3)

  Source: [erfa.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-519) · [LMX adapter: astro.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-986) · [sxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fsxpv.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_013c165b836e2c08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2304)

  Astronomy/Gnomonic

  **Call shape [`eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2304):**

  ```lm2
  astro\erfa\eraTpors(input_xi input_eta input_a input_b input_a01 input_b01 input_a02 input_b02)
  ```

  **C implementation:** [tpors.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpors.c&lang=en#line-3)

  Source: [erfa.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-430) · [LMX adapter: astro.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2286) · [erfa.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-431) · [LMX adapter: astro.lm2:2286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2286)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ab7954310ea5d9d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1455)

  **Call shape [`eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1455):**

  ```lm2
  astro\erfa\eraTporv(input_xi input_eta input_v input_v01 input_v02)
  ```

  **C implementation:** [tporv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-3)

  Source: [erfa.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-433) · [LMX adapter: astro.lm2:1445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1445) · [tporv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftporv.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a55945cd2b0f7321).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2234)

  **Call shape [`eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2234):**

  ```lm2
  astro\erfa\eraTpsts(input_xi input_eta input_a0 input_b0 input_a input_b)
  ```

  **C implementation:** [tpsts.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-3)

  Source: [erfa.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-435) · [LMX adapter: astro.lm2:2224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2224) · [tpsts.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpsts.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_199e0fdcff3ffb67).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1468)

  **Call shape [`eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1468):**

  ```lm2
  astro\erfa\eraTpstv(input_xi input_eta input_v0 input_v)
  ```

  **C implementation:** [tpstv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-3)

  Source: [erfa.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-437) · [LMX adapter: astro.lm2:1460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-1460) · [tpstv.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpstv.c&lang=en#line-14)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1a3f84e6700c045c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2149)

  **Call shape [`eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2149):**

  ```lm2
  astro\erfa\eraTpxes(input_a input_b input_a0 input_b0 input_xi input_eta)
  ```

  **C implementation:** [tpxes.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-3)

  Source: [erfa.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-438) · [LMX adapter: astro.lm2:2136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-2136) · [tpxes.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxes.c&lang=en#line-15)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fccf0ba41cb92f11).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L917)

  **Call shape [`eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L917):**

  ```lm2
  astro\erfa\eraTpxev(input_v input_v0 input_xi input_eta)
  ```

  **C implementation:** [tpxev.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-3)

  Source: [erfa.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-440) · [LMX adapter: astro.lm2:908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-908) · [tpxev.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftpxev.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2748d3262367a39b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L396)

  **Call shape [`eraTr`](../../docs/core_catalog/bindings/astro.lm2#L396):**

  ```lm2
  astro\erfa\eraTr(input_r input_rt)
  ```

  **C implementation:** [tr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=en#line-3)

  Source: [erfa.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-472) · [LMX adapter: astro.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-391) · [tr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftr.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fe6e091c5096977d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L812)

  **Call shape [`eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L812):**

  ```lm2
  astro\erfa\eraTrxp(input_r input_p input_trp)
  ```

  **C implementation:** [trxp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-3)

  Source: [erfa.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-477) · [LMX adapter: astro.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-805) · [trxp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxp.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e40fc85faea00690).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L766)

  **Call shape [`eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L766):**

  ```lm2
  astro\erfa\eraTrxpv(input_r input_pv input_trpv)
  ```

  **C implementation:** [trxpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-3)

  Source: [erfa.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-478) · [LMX adapter: astro.lm2:760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-760) · [trxpv.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ftrxpv.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_39e7252d42c6300e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3174)

  * Returns the package version * as defined in configure.ac * in string format

  **Call shape [`eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3174):**

  ```lm2
  astro\erfa\eraVersion()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  config.h defines the version information macros;
  it is auto-generated in the autotools build process.
  without it, the macros have to be defined explicitly
  in the call to the compiler.

  </details>

  **C implementation:** [erfaversion.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-20)

  Source: [erfaversion.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-9) · [erfaextra.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-29) · [LMX adapter: astro.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3162)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a3fc426a4cda2cba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3183)

  * Returns the package major version * as defined in configure.ac * as integer

  **Call shape [`eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3183):**

  ```lm2
  astro\erfa\eraVersionMajor()
  ```

  **C implementation:** [erfaversion.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-25)

  Source: [erfaextra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-36) · [LMX adapter: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177) · [erfaextra.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-41) · [LMX adapter: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b4865be6302a62a2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3189)

  * Returns the package micro version * as defined in configure.ac * as integer

  **Call shape [`eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3189):**

  ```lm2
  astro\erfa\eraVersionMicro()
  ```

  **C implementation:** [erfaversion.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-35)

  Source: [erfaextra.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-50) · [LMX adapter: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177) · [erfaextra.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-55) · [LMX adapter: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fdd537f651c29220).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3195)

  * Returns the package minor version * as defined in configure.ac * as integer

  **Call shape [`eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3195):**

  ```lm2
  astro\erfa\eraVersionMinor()
  ```

  **C implementation:** [erfaversion.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaversion.c&lang=en#line-30)

  Source: [erfaextra.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-43) · [LMX adapter: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177) · [erfaextra.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfaextra.h&lang=en#line-48) · [LMX adapter: astro.lm2:3177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-3177)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1912fd28910e6539).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L491)

  **Call shape [`eraZp`](../../docs/core_catalog/bindings/astro.lm2#L491):**

  ```lm2
  astro\erfa\eraZp(input_p)
  ```

  **C implementation:** [zp.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=en#line-3)

  Source: [erfa.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-466) · [LMX adapter: astro.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-487) · [zp.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzp.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4066e082bc59350a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L375)

  **Call shape [`eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L375):**

  ```lm2
  astro\erfa\eraZpv(input_pv)
  ```

  **C implementation:** [zpv.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=en#line-3)

  Source: [erfa.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-467) · [LMX adapter: astro.lm2:371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-371) · [zpv.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzpv.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5d0bd9d99c1e60d3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L410)

  **Call shape [`eraZr`](../../docs/core_catalog/bindings/astro.lm2#L410):**

  ```lm2
  astro\erfa\eraZr(input_r)
  ```

  **C implementation:** [zr.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=en#line-3)

  Source: [erfa.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Ferfa.h&lang=en#line-468) · [LMX adapter: astro.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fastro.lm2&lang=en#line-400) · [zr.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ferfa%2Fsrc%2Fzr.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b944969d956b00fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Astronomy](https://en.wikipedia.org/wiki/Astronomy) · [Repository: erfa](https://github.com/liberfa/erfa)

[All operator groups](../operators.en.md)
