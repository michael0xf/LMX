# Astronomical calculations

Astronomical calculations — the ERFA library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `astro`.

Start by choosing a time scale and coordinate system. Compute observer or transformation parameters, then use them to obtain the object's position. Angle, vector and matrix operations provide the individual building blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| ERFA | [Help](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2) | [Adapters](../../docs/core_catalog/bindings/astro.lm2#L4) | Astronomical reference algorithms, including normalization of angles into standard ranges. |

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

- [`astro\eraA2tf`](../../docs/core_catalog/bindings/astro.lm2#L3642)

  **Call shape:**

  ```lm2
  astro\erfa\eraA2tf(ndp := input_ndp; angle := input_angle; sign := input_sign; ihmsf := input_ihmsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3ea308b92df3baa5).

- [`astro\eraCal2jd`](../../docs/core_catalog/bindings/astro.lm2#L3693)

  Astronomy/Calendars

  **Call shape:**

  ```lm2
  astro\erfa\eraCal2jd(iy := input_iy; im := input_im; id := input_id; djm0 := input_djm0; djm := input_djm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L50) · [erfa.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d862494f7b336d95).

- [`astro\eraD2dtf`](../../docs/core_catalog/bindings/astro.lm2#L1003)

  Astronomy/Timescales

  **Call shape:**

  ```lm2
  astro\erfa\eraD2dtf(scale := input_scale; ndp := input_ndp; d1 := input_d1; d2 := input_d2; iy := input_iy; im := input_im; id := input_id; ihmsf := input_ihmsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L390) · [erfa.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_84563a7958ef2fa5).

- [`astro\eraD2tf`](../../docs/core_catalog/bindings/astro.lm2#L3656)

  **Call shape:**

  ```lm2
  astro\erfa\eraD2tf(ndp := input_ndp; days := input_days; sign := input_sign; ihmsf := input_ihmsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cc8390b8546f6d6f).

- [`astro\eraDat`](../../docs/core_catalog/bindings/astro.lm2#L3674)

  **Call shape:**

  ```lm2
  astro\erfa\eraDat(iy := input_iy; im := input_im; id := input_id; fd := input_fd; deltat := input_deltat)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1672d6a71f0d69de).

- [`astro\eraDtdb`](../../docs/core_catalog/bindings/astro.lm2#L345)

  **Call shape:**

  ```lm2
  astro\erfa\eraDtdb(date1 := input_date1; date2 := input_date2; ut := input_ut; elong := input_elong; u := input_u; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_491474806ca8e7d9).

- [`astro\eraDtf2d`](../../docs/core_catalog/bindings/astro.lm2#L1029)

  **Call shape:**

  ```lm2
  astro\erfa\eraDtf2d(scale := input_scale; iy := input_iy; im := input_im; id := input_id; ihr := input_ihr; imn := input_imn; sec := input_sec; d1 := input_d1; d2 := input_d2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_14e353024bc3ffa7).

- [`astro\eraEpb`](../../docs/core_catalog/bindings/astro.lm2#L379)

  **Call shape:**

  ```lm2
  astro\erfa\eraEpb(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cff463e139ba6d73).

- [`astro\eraEpb2jd`](../../docs/core_catalog/bindings/astro.lm2#L3531)

  **Call shape:**

  ```lm2
  astro\erfa\eraEpb2jd(epb := input_epb; djm0 := input_djm0; djm := input_djm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1e81448e2b4dbbc3).

- [`astro\eraEpj`](../../docs/core_catalog/bindings/astro.lm2#L385)

  **Call shape:**

  ```lm2
  astro\erfa\eraEpj(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2d019c8fcddcccef).

- [`astro\eraEpj2jd`](../../docs/core_catalog/bindings/astro.lm2#L3543)

  **Call shape:**

  ```lm2
  astro\erfa\eraEpj2jd(epj := input_epj; djm0 := input_djm0; djm := input_djm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6020d808bfe2a7d3).

- [`astro\eraJd2cal`](../../docs/core_catalog/bindings/astro.lm2#L3507)

  **Call shape:**

  ```lm2
  astro\erfa\eraJd2cal(dj1 := input_dj1; dj2 := input_dj2; iy := input_iy; im := input_im; id := input_id; fd := input_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_306e36455a585a81).

- [`astro\eraJdcalf`](../../docs/core_catalog/bindings/astro.lm2#L3594)

  **Call shape:**

  ```lm2
  astro\erfa\eraJdcalf(ndp := input_ndp; dj1 := input_dj1; dj2 := input_dj2; iymdf := input_iymdf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9ddad21dc7040360).

- [`astro\eraTaitt`](../../docs/core_catalog/bindings/astro.lm2#L3214)

  **Call shape:**

  ```lm2
  astro\erfa\eraTaitt(tai1 := input_tai1; tai2 := input_tai2; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_720b0ecd03d398dd).

- [`astro\eraTaiut1`](../../docs/core_catalog/bindings/astro.lm2#L2830)

  **Call shape:**

  ```lm2
  astro\erfa\eraTaiut1(tai1 := input_tai1; tai2 := input_tai2; dta := input_dta; ut11 := input_ut11; ut12 := input_ut12)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_69e08451d8750d34).

- [`astro\eraTaiutc`](../../docs/core_catalog/bindings/astro.lm2#L3229)

  **Call shape:**

  ```lm2
  astro\erfa\eraTaiutc(tai1 := input_tai1; tai2 := input_tai2; utc1 := input_utc1; utc2 := input_utc2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_da4fad6d481de084).

- [`astro\eraTcbtdb`](../../docs/core_catalog/bindings/astro.lm2#L3244)

  **Call shape:**

  ```lm2
  astro\erfa\eraTcbtdb(tcb1 := input_tcb1; tcb2 := input_tcb2; tdb1 := input_tdb1; tdb2 := input_tdb2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2bf88bd9a8ffa433).

- [`astro\eraTcgtt`](../../docs/core_catalog/bindings/astro.lm2#L3259)

  **Call shape:**

  ```lm2
  astro\erfa\eraTcgtt(tcg1 := input_tcg1; tcg2 := input_tcg2; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_100cca20ceb1c1db).

- [`astro\eraTdbtcb`](../../docs/core_catalog/bindings/astro.lm2#L3274)

  **Call shape:**

  ```lm2
  astro\erfa\eraTdbtcb(tdb1 := input_tdb1; tdb2 := input_tdb2; tcb1 := input_tcb1; tcb2 := input_tcb2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_77b21084c415350d).

- [`astro\eraTdbtt`](../../docs/core_catalog/bindings/astro.lm2#L2847)

  **Call shape:**

  ```lm2
  astro\erfa\eraTdbtt(tdb1 := input_tdb1; tdb2 := input_tdb2; dtr := input_dtr; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L405)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9114d3b4d1f7bdd8).

- [`astro\eraTf2a`](../../docs/core_catalog/bindings/astro.lm2#L1081)

  **Call shape:**

  ```lm2
  astro\erfa\eraTf2a(s := input_s; ihour := input_ihour; imin := input_imin; sec := input_sec; rad := input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1466c81d2dad6cc5).

- [`astro\eraTf2d`](../../docs/core_catalog/bindings/astro.lm2#L1064)

  **Call shape:**

  ```lm2
  astro\erfa\eraTf2d(s := input_s; ihour := input_ihour; imin := input_imin; sec := input_sec; days := input_days)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6a25e7f41335fe72).

- [`astro\eraTttai`](../../docs/core_catalog/bindings/astro.lm2#L3289)

  **Call shape:**

  ```lm2
  astro\erfa\eraTttai(tt1 := input_tt1; tt2 := input_tt2; tai1 := input_tai1; tai2 := input_tai2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4b2d637c0c9698ed).

- [`astro\eraTttcg`](../../docs/core_catalog/bindings/astro.lm2#L3304)

  **Call shape:**

  ```lm2
  astro\erfa\eraTttcg(tt1 := input_tt1; tt2 := input_tt2; tcg1 := input_tcg1; tcg2 := input_tcg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e1226554e9e2cfe1).

- [`astro\eraTttdb`](../../docs/core_catalog/bindings/astro.lm2#L2881)

  **Call shape:**

  ```lm2
  astro\erfa\eraTttdb(tt1 := input_tt1; tt2 := input_tt2; dtr := input_dtr; tdb1 := input_tdb1; tdb2 := input_tdb2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1cb9cb9f27cba9bc).

- [`astro\eraTtut1`](../../docs/core_catalog/bindings/astro.lm2#L2864)

  **Call shape:**

  ```lm2
  astro\erfa\eraTtut1(tt1 := input_tt1; tt2 := input_tt2; dt := input_dt; ut11 := input_ut11; ut12 := input_ut12)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0544b8941b15bf93).

- [`astro\eraUt1tai`](../../docs/core_catalog/bindings/astro.lm2#L2915)

  **Call shape:**

  ```lm2
  astro\erfa\eraUt1tai(ut11 := input_ut11; ut12 := input_ut12; dta := input_dta; tai1 := input_tai1; tai2 := input_tai2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f9f4c81d988afe20).

- [`astro\eraUt1tt`](../../docs/core_catalog/bindings/astro.lm2#L2898)

  **Call shape:**

  ```lm2
  astro\erfa\eraUt1tt(ut11 := input_ut11; ut12 := input_ut12; dt := input_dt; tt1 := input_tt1; tt2 := input_tt2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d352980bb2e0c9e8).

- [`astro\eraUt1utc`](../../docs/core_catalog/bindings/astro.lm2#L2932)

  **Call shape:**

  ```lm2
  astro\erfa\eraUt1utc(ut11 := input_ut11; ut12 := input_ut12; dut1 := input_dut1; utc1 := input_utc1; utc2 := input_utc2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f3b8a0f419dad119).

- [`astro\eraUtctai`](../../docs/core_catalog/bindings/astro.lm2#L3319)

  **Call shape:**

  ```lm2
  astro\erfa\eraUtctai(utc1 := input_utc1; utc2 := input_utc2; tai1 := input_tai1; tai2 := input_tai2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_43b09af049d9ef69).

- [`astro\eraUtcut1`](../../docs/core_catalog/bindings/astro.lm2#L2949)

  **Call shape:**

  ```lm2
  astro\erfa\eraUtcut1(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; ut11 := input_ut11; ut12 := input_ut12)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d4f8240129e0d054).

<a id="purpose-angles"></a>
## Angles and atmospheric refraction

Normalization places an angle in a specified range; conversion to hours, degrees, minutes and seconds changes its representation. The `eraAnp` example below returns an angle in `[0, 2π)`.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `angle`, `phi`, `ha`, `dec`, `az`, `el`, `al`, `ap`, `bl`, `bp` | Angles in radians: latitude, hour angle, declination, azimuth/elevation or two direction coordinates. |
| `ideg`, `iamin`, `asec`, `s`, `sign`, `idmsf`, `ndp` | Degrees/arcminutes/arcseconds, sign and angle decomposition; `ndp` specifies fractional second digits. |
| `phpa`, `tc`, `rh`, `wl`, `refa`, `refb` | For refraction: pressure in hPa, temperature in °C, humidity 0–1 and wavelength in µm; `refa`/`refb` receive coefficients. |

- [`astro\eraA2af`](../../docs/core_catalog/bindings/astro.lm2#L3628)

  VectorMatrix/AngleOps

  **Call shape:**

  ```lm2
  astro\erfa\eraA2af(ndp := input_ndp; angle := input_angle; sign := input_sign; idmsf := input_idmsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L442) · [erfa.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bde448c0023b3706).

- [`astro\eraAe2hd`](../../docs/core_catalog/bindings/astro.lm2#L2749)

  Astronomy/HorizonEquatorial

  **Call shape:**

  ```lm2
  astro\erfa\eraAe2hd(az := input_az; el := input_el; phi := input_phi; ha := input_ha; dec := input_dec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L423) · [erfa.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f1f961242d064650).

- [`astro\eraAf2a`](../../docs/core_catalog/bindings/astro.lm2#L1047)

  **Call shape:**

  ```lm2
  astro\erfa\eraAf2a(s := input_s; ideg := input_ideg; iamin := input_iamin; asec := input_asec; rad := input_rad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L445)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4129ce2fef72493d).

- [`astro\eraAnp`](../../docs/core_catalog/bindings/astro.lm2#L205)

  **LMX example:**

  ```lm2
  astro\erfa\eraAnp(-0.1)
  ```

  Source-grounded example from the component help. Expected result: 6.183185307179587. Execution: NOT_RUN.

  Source: [erfa.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L446)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d75e5c4f7bf302fb).

- [`astro\eraAnpm`](../../docs/core_catalog/bindings/astro.lm2#L210)

  **Call shape:**

  ```lm2
  astro\erfa\eraAnpm(a := input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f8c98d4361137977).

- [`astro\eraFapa03`](../../docs/core_catalog/bindings/astro.lm2#L470)

  **Call shape:**

  ```lm2
  astro\erfa\eraFapa03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_655d1eda1c937779).

- [`astro\eraHd2ae`](../../docs/core_catalog/bindings/astro.lm2#L2797)

  **Call shape:**

  ```lm2
  astro\erfa\eraHd2ae(ha := input_ha; dec := input_dec; phi := input_phi; az := input_az; el := input_el)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c1d9a23f88e92484).

- [`astro\eraHd2pa`](../../docs/core_catalog/bindings/astro.lm2#L410)

  **Call shape:**

  ```lm2
  astro\erfa\eraHd2pa(ha := input_ha; dec := input_dec; phi := input_phi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ce86a33a043a00e4).

- [`astro\eraPap`](../../docs/core_catalog/bindings/astro.lm2#L154)

  VectorMatrix/SeparationAndAngle

  **Call shape:**

  ```lm2
  astro\erfa\eraPap(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L484) · [erfa.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a0caf67b36370b1e).

- [`astro\eraPas`](../../docs/core_catalog/bindings/astro.lm2#L225)

  **Call shape:**

  ```lm2
  astro\erfa\eraPas(al := input_al; ap := input_ap; bl := input_bl; bp := input_bp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L486)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_55eb6951dec08043).

- [`astro\eraRefco`](../../docs/core_catalog/bindings/astro.lm2#L2607)

  **Call shape:**

  ```lm2
  astro\erfa\eraRefco(phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; refa := input_refa; refb := input_refb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b00c1b2a57321d9b).

- [`astro\eraSepp`](../../docs/core_catalog/bindings/astro.lm2#L167)

  **Call shape:**

  ```lm2
  astro\erfa\eraSepp(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_790e032e5187fc2c).

- [`astro\eraSeps`](../../docs/core_catalog/bindings/astro.lm2#L233)

  **Call shape:**

  ```lm2
  astro\erfa\eraSeps(al := input_al; ap := input_ap; bl := input_bl; bp := input_bp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L488)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_72017a131272651b).

<a id="example-capi_d75e5c4f7bf302fb"></a>
### Example: `astro\eraAnp`

Normalize -0.1 radians into the interval from zero inclusive to 2*pi exclusive.

```lm2
Examples:
    usage:
        double: a -0.1
        return: double
        run:
            return: astro\eraAnp(a := a)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_science_extra_erfa\Examples\usage\run()
```

The check expects the native result: `6.183185307179587 ± 0.00000000000001`.

[LMX example](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/science_extra_erfa.help.lm2#L53)

Test execution status: `NOT_RUN`.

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

- [`astro\eraApcg`](../../docs/core_catalog/bindings/astro.lm2#L1316)

  **Call shape:**

  ```lm2
  astro\erfa\eraApcg(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9641288de014e81e).

- [`astro\eraApcg13`](../../docs/core_catalog/bindings/astro.lm2#L2999)

  **Call shape:**

  ```lm2
  astro\erfa\eraApcg13(date1 := input_date1; date2 := input_date2; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c18a7e65781cbb04).

- [`astro\eraApci`](../../docs/core_catalog/bindings/astro.lm2#L1380)

  **Call shape:**

  ```lm2
  astro\erfa\eraApci(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; x := input_x; y := input_y; s := input_s; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b1ce12b61a28f528).

- [`astro\eraApci13`](../../docs/core_catalog/bindings/astro.lm2#L3047)

  **Call shape:**

  ```lm2
  astro\erfa\eraApci13(date1 := input_date1; date2 := input_date2; astrom := input_astrom; eo := input_eo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f752eef5efb3ff57).

- [`astro\eraApco`](../../docs/core_catalog/bindings/astro.lm2#L1357)

  **Call shape:**

  ```lm2
  astro\erfa\eraApco(date1 := input_date1; date2 := input_date2; ebpv := input_ebpv; ehp := input_ehp; x := input_x; y := input_y; s := input_s; theta := input_theta; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; sp := input_sp; refa := input_refa; refb := input_refb; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2cabe8723cb5562f).

- [`astro\eraApco13`](../../docs/core_catalog/bindings/astro.lm2#L1994)

  **Call shape:**

  ```lm2
  astro\erfa\eraApco13(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; astrom := input_astrom; eo := input_eo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6392f7b04d673f98).

- [`astro\eraApcs`](../../docs/core_catalog/bindings/astro.lm2#L1299)

  **Call shape:**

  ```lm2
  astro\erfa\eraApcs(date1 := input_date1; date2 := input_date2; pv := input_pv; ebpv := input_ebpv; ehp := input_ehp; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_11f913ec19c559ef).

- [`astro\eraApcs13`](../../docs/core_catalog/bindings/astro.lm2#L1395)

  **Call shape:**

  ```lm2
  astro\erfa\eraApcs13(date1 := input_date1; date2 := input_date2; pv := input_pv; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b997d9b7d2b39929).

- [`astro\eraApio`](../../docs/core_catalog/bindings/astro.lm2#L2217)

  **Call shape:**

  ```lm2
  astro\erfa\eraApio(sp := input_sp; theta := input_theta; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; refa := input_refa; refb := input_refb; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1b652591afe78167).

- [`astro\eraApio13`](../../docs/core_catalog/bindings/astro.lm2#L2134)

  **Call shape:**

  ```lm2
  astro\erfa\eraApio13(utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7d16dc7a278e65c0).

- [`astro\eraAtci13`](../../docs/core_catalog/bindings/astro.lm2#L2246)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtci13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; date1 := input_date1; date2 := input_date2; ri := input_ri; di := input_di; eo := input_eo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9b9506036c1f2dc4).

- [`astro\eraAtciq`](../../docs/core_catalog/bindings/astro.lm2#L2351)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtciq(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; ri := input_ri; di := input_di)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6de117ee0c709430).

- [`astro\eraAtciqn`](../../docs/core_catalog/bindings/astro.lm2#L2302)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtciqn(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; n := input_n; b := input_b; ri := input_ri; di := input_di)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e79a904e5f5a16e2).

- [`astro\eraAtciqz`](../../docs/core_catalog/bindings/astro.lm2#L3064)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtciqz(rc := input_rc; dc := input_dc; astrom := input_astrom; ri := input_ri; di := input_di)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e2f7313009c21a01).

- [`astro\eraAtco13`](../../docs/core_catalog/bindings/astro.lm2#L2190)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtco13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob; eo := input_eo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ff2ea1a979a80e1f).

- [`astro\eraAtic13`](../../docs/core_catalog/bindings/astro.lm2#L2684)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtic13(ri := input_ri; di := input_di; date1 := input_date1; date2 := input_date2; rc := input_rc; dc := input_dc; eo := input_eo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3697f0fcb511338c).

- [`astro\eraAticq`](../../docs/core_catalog/bindings/astro.lm2#L3080)

  **Call shape:**

  ```lm2
  astro\erfa\eraAticq(ri := input_ri; di := input_di; astrom := input_astrom; rc := input_rc; dc := input_dc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7e1fa7c37acdbbbe).

- [`astro\eraAticqn`](../../docs/core_catalog/bindings/astro.lm2#L3032)

  **Call shape:**

  ```lm2
  astro\erfa\eraAticqn(ri := input_ri; di := input_di; astrom := input_astrom; n := input_n; b := input_b; rc := input_rc; dc := input_dc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_677019739754799e).

- [`astro\eraAtio13`](../../docs/core_catalog/bindings/astro.lm2#L2100)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtio13(ri := input_ri; di := input_di; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eca2081316433be3).

- [`astro\eraAtioq`](../../docs/core_catalog/bindings/astro.lm2#L3103)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtioq(ri := input_ri; di := input_di; astrom := input_astrom; aob := input_aob; zob := input_zob; hob := input_hob; dob := input_dob; rob := input_rob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c3f2da91d5d49571).

- [`astro\eraAtoi13`](../../docs/core_catalog/bindings/astro.lm2#L978)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtoi13(type := input_type; ob1 := input_ob1; ob2 := input_ob2; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; ri := input_ri; di := input_di)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4bc39aa12870d107).

- [`astro\eraAtoiq`](../../docs/core_catalog/bindings/astro.lm2#L895)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtoiq(type := input_type; ob1 := input_ob1; ob2 := input_ob2; astrom := input_astrom; ri := input_ri; di := input_di)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d852a2cf08b186c0).

- [`astro\eraC2i00a`](../../docs/core_catalog/bindings/astro.lm2#L1446)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2i00a(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L201)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0d6bcb59a4b60397).

- [`astro\eraC2i00b`](../../docs/core_catalog/bindings/astro.lm2#L1453)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2i00b(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b926a4079219f0dd).

- [`astro\eraC2i06a`](../../docs/core_catalog/bindings/astro.lm2#L1460)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2i06a(date1 := input_date1; date2 := input_date2; rc2i := input_rc2i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a604c98d74210608).

- [`astro\eraC2ibpn`](../../docs/core_catalog/bindings/astro.lm2#L1556)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2ibpn(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn; rc2i := input_rc2i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eefcf8047ca96e1b).

- [`astro\eraC2ixy`](../../docs/core_catalog/bindings/astro.lm2#L1723)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2ixy(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; rc2i := input_rc2i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bd77b5e2a75decb6).

- [`astro\eraC2ixys`](../../docs/core_catalog/bindings/astro.lm2#L1677)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2ixys(x := input_x; y := input_y; s := input_s; rc2i := input_rc2i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3985e7f0805b1e70).

- [`astro\eraC2s`](../../docs/core_catalog/bindings/astro.lm2#L861)

  VectorMatrix/SphericalCartesian

  **Call shape:**

  ```lm2
  astro\erfa\eraC2s(p := input_p; theta := input_theta; phi := input_phi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L490) · [erfa.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e197142b743eb051).

- [`astro\eraC2t00a`](../../docs/core_catalog/bindings/astro.lm2#L1839)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2t00a(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d026b92b33e5e607).

- [`astro\eraC2t00b`](../../docs/core_catalog/bindings/astro.lm2#L1850)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2t00b(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_80cce4532c2f5aa0).

- [`astro\eraC2t06a`](../../docs/core_catalog/bindings/astro.lm2#L1861)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2t06a(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_322d0f7f73d34ac8).

- [`astro\eraC2tcio`](../../docs/core_catalog/bindings/astro.lm2#L735)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2tcio(rc2i := input_rc2i; era := input_era; rpom := input_rpom; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_20856b3514f7a915).

- [`astro\eraC2teqx`](../../docs/core_catalog/bindings/astro.lm2#L721)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2teqx(rbpn := input_rbpn; gst := input_gst; rpom := input_rpom; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ffbb72c297b40898).

- [`astro\eraC2tpe`](../../docs/core_catalog/bindings/astro.lm2#L1934)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2tpe(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; dpsi := input_dpsi; deps := input_deps; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a8e722688b787874).

- [`astro\eraC2txy`](../../docs/core_catalog/bindings/astro.lm2#L1958)

  **Call shape:**

  ```lm2
  astro\erfa\eraC2txy(tta := input_tta; ttb := input_ttb; uta := input_uta; utb := input_utb; x := input_x; y := input_y; xp := input_xp; yp := input_yp; rc2t := input_rc2t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_aaa8b17238543440).

- [`astro\eraEform`](../../docs/core_catalog/bindings/astro.lm2#L3708)

  Astronomy/GeodeticGeocentric

  **Call shape:**

  ```lm2
  astro\erfa\eraEform(n := input_n; a := input_a; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L379) · [erfa.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0c754ba51202fdf5).

- [`astro\eraFk425`](../../docs/core_catalog/bindings/astro.lm2#L2383)

  Astronomy/StarCatalogs

  **Call shape:**

  ```lm2
  astro\erfa\eraFk425(r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950; p1950 := input_p1950; v1950 := input_v1950; r2000 := input_r2000; d2000 := input_d2000; dr2000 := input_dr2000; dd2000 := input_dd2000; p2000 := input_p2000; v2000 := input_v2000)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L328) · [erfa.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_80a86ba93eaa0b89).

- [`astro\eraFk45z`](../../docs/core_catalog/bindings/astro.lm2#L2813)

  **Call shape:**

  ```lm2
  astro\erfa\eraFk45z(r1950 := input_r1950; d1950 := input_d1950; bepoch := input_bepoch; r2000 := input_r2000; d2000 := input_d2000)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b68a9880a1b134c6).

- [`astro\eraFk524`](../../docs/core_catalog/bindings/astro.lm2#L2413)

  **Call shape:**

  ```lm2
  astro\erfa\eraFk524(r2000 := input_r2000; d2000 := input_d2000; dr2000 := input_dr2000; dd2000 := input_dd2000; p2000 := input_p2000; v2000 := input_v2000; r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950; p1950 := input_p1950; v1950 := input_v1950)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cdacf2dd329e4716).

- [`astro\eraFk52h`](../../docs/core_catalog/bindings/astro.lm2#L2443)

  **Call shape:**

  ```lm2
  astro\erfa\eraFk52h(r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5; px5 := input_px5; rv5 := input_rv5; rh := input_rh; dh := input_dh; drh := input_drh; ddh := input_ddh; pxh := input_pxh; rvh := input_rvh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_aedb50d0e2d979ca).

- [`astro\eraFk54z`](../../docs/core_catalog/bindings/astro.lm2#L2970)

  **Call shape:**

  ```lm2
  astro\erfa\eraFk54z(r2000 := input_r2000; d2000 := input_d2000; bepoch := input_bepoch; r1950 := input_r1950; d1950 := input_d1950; dr1950 := input_dr1950; dd1950 := input_dd1950)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_61666c86b501ed2e).

- [`astro\eraFk5hip`](../../docs/core_catalog/bindings/astro.lm2#L632)

  **Call shape:**

  ```lm2
  astro\erfa\eraFk5hip(r5h := input_r5h; s5h := input_s5h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8e7131031ffefe61).

- [`astro\eraFk5hz`](../../docs/core_catalog/bindings/astro.lm2#L2625)

  **Call shape:**

  ```lm2
  astro\erfa\eraFk5hz(r5 := input_r5; d5 := input_d5; date1 := input_date1; date2 := input_date2; rh := input_rh; dh := input_dh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9e7dcf4d5f6e6ec4).

- [`astro\eraG2icrs`](../../docs/core_catalog/bindings/astro.lm2#L3185)

  Astronomy/GalacticCoordinates

  **Call shape:**

  ```lm2
  astro\erfa\eraG2icrs(dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L375) · [erfa.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L376)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8a89ac616fdf1860).

- [`astro\eraGc2gd`](../../docs/core_catalog/bindings/astro.lm2#L3561)

  **Call shape:**

  ```lm2
  astro\erfa\eraGc2gd(n := input_n; xyz := input_xyz; elong := input_elong; phi := input_phi; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9319bd88f71867a4).

- [`astro\eraGc2gde`](../../docs/core_catalog/bindings/astro.lm2#L1648)

  **Call shape:**

  ```lm2
  astro\erfa\eraGc2gde(a := input_a; f := input_f; xyz := input_xyz; elong := input_elong; phi := input_phi; height := input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_38e80c6131081f35).

- [`astro\eraGd2gc`](../../docs/core_catalog/bindings/astro.lm2#L3612)

  **Call shape:**

  ```lm2
  astro\erfa\eraGd2gc(n := input_n; elong := input_elong; phi := input_phi; height := input_height; xyz := input_xyz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_001e11d2b327849b).

- [`astro\eraGd2gce`](../../docs/core_catalog/bindings/astro.lm2#L1776)

  **Call shape:**

  ```lm2
  astro\erfa\eraGd2gce(a := input_a; f := input_f; elong := input_elong; phi := input_phi; height := input_height; xyz := input_xyz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8a269af365036b05).

- [`astro\eraH2fk5`](../../docs/core_catalog/bindings/astro.lm2#L2473)

  **Call shape:**

  ```lm2
  astro\erfa\eraH2fk5(rh := input_rh; dh := input_dh; drh := input_drh; ddh := input_ddh; pxh := input_pxh; rvh := input_rvh; r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5; px5 := input_px5; rv5 := input_rv5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c42ee8ccb204c2c7).

- [`astro\eraHfk5z`](../../docs/core_catalog/bindings/astro.lm2#L2707)

  **Call shape:**

  ```lm2
  astro\erfa\eraHfk5z(rh := input_rh; dh := input_dh; date1 := input_date1; date2 := input_date2; r5 := input_r5; d5 := input_d5; dr5 := input_dr5; dd5 := input_dd5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d9cf81620e119b33).

- [`astro\eraIcrs2g`](../../docs/core_catalog/bindings/astro.lm2#L3199)

  **Call shape:**

  ```lm2
  astro\erfa\eraIcrs2g(dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d0f1c8dab6ba3b1b).

- [`astro\eraS2c`](../../docs/core_catalog/bindings/astro.lm2#L1595)

  **Call shape:**

  ```lm2
  astro\erfa\eraS2c(theta := input_theta; phi := input_phi; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_00e949a4d10d7562).

- [`astro\eraS2p`](../../docs/core_catalog/bindings/astro.lm2#L1706)

  **Call shape:**

  ```lm2
  astro\erfa\eraS2p(theta := input_theta; phi := input_phi; r := input_r; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3c83e5d66dd6caa0).

- [`astro\eraS2pv`](../../docs/core_catalog/bindings/astro.lm2#L1818)

  **Call shape:**

  ```lm2
  astro\erfa\eraS2pv(theta := input_theta; phi := input_phi; r := input_r; td := input_td; pd := input_pd; rd := input_rd; pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b60d234589f2793a).

- [`astro\eraS2xpv`](../../docs/core_catalog/bindings/astro.lm2#L1280)

  **Call shape:**

  ```lm2
  astro\erfa\eraS2xpv(s1 := input_s1; s2 := input_s2; pv := input_pv; spv := input_spv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_42e45fe6f38ba8f1).

<a id="purpose-earth"></a>
## Earth rotation, precession and nutation

Precession, nutation, Earth rotation and polar-motion matrices describe distinct parts of a transformation. Each operation takes the model-specific date and parameters it needs.

| Arguments | Meaning and use |
| --- | --- |
| `date1`, `date2`, `tta`, `ttb` | Two-part TT date for precession/nutation; the parts are summed. |
| `uta`, `utb` | Two-part UT1 date for Earth rotation. |
| `dpsi`, `deps`, `epsa`, `x`, `y`, `s` | Nutation angles, mean obliquity and celestial-pole/CIO parameters in radians. |
| `rb`, `rp`, `rbp`, `rn`, `rbpn`, `rnpb` | 3 × 3 matrices for frame bias, precession, nutation and their composition: builders populate them and angle queries use existing matrices. |

- [`astro\eraBp00`](../../docs/core_catalog/bindings/astro.lm2#L1573)

  **Call shape:**

  ```lm2
  astro\erfa\eraBp00(date1 := input_date1; date2 := input_date2; rb := input_rb; rp := input_rp; rbp := input_rbp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0f1392ca24809929).

- [`astro\eraBp06`](../../docs/core_catalog/bindings/astro.lm2#L1582)

  **Call shape:**

  ```lm2
  astro\erfa\eraBp06(date1 := input_date1; date2 := input_date2; rb := input_rb; rp := input_rp; rbp := input_rbp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cae8a0298ff8d917).

- [`astro\eraBpn2xy`](../../docs/core_catalog/bindings/astro.lm2#L748)

  **Call shape:**

  ```lm2
  astro\erfa\eraBpn2xy(rbpn := input_rbpn; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e6cd1feb1ba521aa).

- [`astro\eraEe00`](../../docs/core_catalog/bindings/astro.lm2#L326)

  Astronomy/RotationAndTime

  **Call shape:**

  ```lm2
  astro\erfa\eraEe00(date1 := input_date1; date2 := input_date2; epsa := input_epsa; dpsi := input_dpsi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L303) · [erfa.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_22796729158b9a98).

- [`astro\eraEe00a`](../../docs/core_catalog/bindings/astro.lm2#L244)

  **Call shape:**

  ```lm2
  astro\erfa\eraEe00a(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7b97cc4d4fbe88d2).

- [`astro\eraEe00b`](../../docs/core_catalog/bindings/astro.lm2#L250)

  **Call shape:**

  ```lm2
  astro\erfa\eraEe00b(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_15fdbada9272dd7e).

- [`astro\eraEe06a`](../../docs/core_catalog/bindings/astro.lm2#L256)

  **Call shape:**

  ```lm2
  astro\erfa\eraEe06a(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_886720143bbb84d1).

- [`astro\eraEect00`](../../docs/core_catalog/bindings/astro.lm2#L262)

  **Call shape:**

  ```lm2
  astro\erfa\eraEect00(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_168114aa60da3dfd).

- [`astro\eraEo06a`](../../docs/core_catalog/bindings/astro.lm2#L268)

  **Call shape:**

  ```lm2
  astro\erfa\eraEo06a(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e5bb57e8fb25c33c).

- [`astro\eraEors`](../../docs/core_catalog/bindings/astro.lm2#L706)

  **Call shape:**

  ```lm2
  astro\erfa\eraEors(rnpb := input_rnpb; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c424759edced09b1).

- [`astro\eraEra00`](../../docs/core_catalog/bindings/astro.lm2#L391)

  **Call shape:**

  ```lm2
  astro\erfa\eraEra00(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0dc6ed437c19e835).

- [`astro\eraGmst00`](../../docs/core_catalog/bindings/astro.lm2#L517)

  **Call shape:**

  ```lm2
  astro\erfa\eraGmst00(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_935565e21b67b9de).

- [`astro\eraGmst06`](../../docs/core_catalog/bindings/astro.lm2#L525)

  **Call shape:**

  ```lm2
  astro\erfa\eraGmst06(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_53e5e20ffcb5d3f3).

- [`astro\eraGmst82`](../../docs/core_catalog/bindings/astro.lm2#L397)

  **Call shape:**

  ```lm2
  astro\erfa\eraGmst82(dj1 := input_dj1; dj2 := input_dj2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eda3c471c61a9754).

- [`astro\eraGst00a`](../../docs/core_catalog/bindings/astro.lm2#L533)

  **Call shape:**

  ```lm2
  astro\erfa\eraGst00a(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_20d4792532a4304b).

- [`astro\eraGst00b`](../../docs/core_catalog/bindings/astro.lm2#L496)

  **Call shape:**

  ```lm2
  astro\erfa\eraGst00b(uta := input_uta; utb := input_utb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_36a43bea025a80f9).

- [`astro\eraGst06`](../../docs/core_catalog/bindings/astro.lm2#L1756)

  **Call shape:**

  ```lm2
  astro\erfa\eraGst06(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb; rnpb := input_rnpb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a8489185266070a3).

- [`astro\eraGst06a`](../../docs/core_catalog/bindings/astro.lm2#L541)

  **Call shape:**

  ```lm2
  astro\erfa\eraGst06a(uta := input_uta; utb := input_utb; tta := input_tta; ttb := input_ttb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7ff690c64216005a).

- [`astro\eraGst94`](../../docs/core_catalog/bindings/astro.lm2#L502)

  **Call shape:**

  ```lm2
  astro\erfa\eraGst94(uta := input_uta; utb := input_utb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a1706a175bf5c7d5).

- [`astro\eraNut00a`](../../docs/core_catalog/bindings/astro.lm2#L3118)

  **Call shape:**

  ```lm2
  astro\erfa\eraNut00a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_65927e5a5251823d).

- [`astro\eraNut00b`](../../docs/core_catalog/bindings/astro.lm2#L3126)

  **Call shape:**

  ```lm2
  astro\erfa\eraNut00b(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_44ac6eb22c3f483c).

- [`astro\eraNut06a`](../../docs/core_catalog/bindings/astro.lm2#L3134)

  **Call shape:**

  ```lm2
  astro\erfa\eraNut06a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_993933c37341d545).

- [`astro\eraNut80`](../../docs/core_catalog/bindings/astro.lm2#L3142)

  **Call shape:**

  ```lm2
  astro\erfa\eraNut80(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2c18d5b542494ebb).

- [`astro\eraNutm80`](../../docs/core_catalog/bindings/astro.lm2#L1505)

  **Call shape:**

  ```lm2
  astro\erfa\eraNutm80(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bcd9d64dcb182e0b).

- [`astro\eraObl06`](../../docs/core_catalog/bindings/astro.lm2#L280)

  **Call shape:**

  ```lm2
  astro\erfa\eraObl06(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_cf96cef6d16df9e8).

- [`astro\eraObl80`](../../docs/core_catalog/bindings/astro.lm2#L286)

  **Call shape:**

  ```lm2
  astro\erfa\eraObl80(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d5faa0c84fc2ba63).

- [`astro\eraPn`](../../docs/core_catalog/bindings/astro.lm2#L847)

  **Call shape:**

  ```lm2
  astro\erfa\eraPn(p := input_p; r := input_r; u := input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_58a213635e1f3c33).

- [`astro\eraPn00`](../../docs/core_catalog/bindings/astro.lm2#L2500)

  **Call shape:**

  ```lm2
  astro\erfa\eraPn00(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_31173781bb289bc3).

- [`astro\eraPn00a`](../../docs/core_catalog/bindings/astro.lm2#L3397)

  **Call shape:**

  ```lm2
  astro\erfa\eraPn00a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_dd5b54774aeb471d).

- [`astro\eraPn00b`](../../docs/core_catalog/bindings/astro.lm2#L3411)

  **Call shape:**

  ```lm2
  astro\erfa\eraPn00b(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bbfb71eb1e1cf729).

- [`astro\eraPn06`](../../docs/core_catalog/bindings/astro.lm2#L2514)

  **Call shape:**

  ```lm2
  astro\erfa\eraPn06(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2b0c4287886e31d5).

- [`astro\eraPn06a`](../../docs/core_catalog/bindings/astro.lm2#L3425)

  **Call shape:**

  ```lm2
  astro\erfa\eraPn06a(date1 := input_date1; date2 := input_date2; dpsi := input_dpsi; deps := input_deps; epsa := input_epsa; rb := input_rb; rp := input_rp; rbp := input_rbp; rn := input_rn; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f31af7d836933260).

- [`astro\eraPnm00a`](../../docs/core_catalog/bindings/astro.lm2#L1427)

  **Call shape:**

  ```lm2
  astro\erfa\eraPnm00a(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3a564a5b0ac52a3a).

- [`astro\eraPnm00b`](../../docs/core_catalog/bindings/astro.lm2#L1434)

  **Call shape:**

  ```lm2
  astro\erfa\eraPnm00b(date1 := input_date1; date2 := input_date2; rbpn := input_rbpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c3b1c88c57b0326e).

- [`astro\eraPnm06a`](../../docs/core_catalog/bindings/astro.lm2#L1541)

  **Call shape:**

  ```lm2
  astro\erfa\eraPnm06a(date1 := input_date1; date2 := input_date2; rnpb := input_rnpb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_467676fb91f33166).

- [`astro\eraPnm80`](../../docs/core_catalog/bindings/astro.lm2#L1529)

  **Call shape:**

  ```lm2
  astro\erfa\eraPnm80(date1 := input_date1; date2 := input_date2; rmatpn := input_rmatpn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bb18df9a705af6c8).

- [`astro\eraPom00`](../../docs/core_catalog/bindings/astro.lm2#L1691)

  **Call shape:**

  ```lm2
  astro\erfa\eraPom00(xp := input_xp; yp := input_yp; sp := input_sp; rpom := input_rpom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_630ad5a4c70b413d).

- [`astro\eraPrec76`](../../docs/core_catalog/bindings/astro.lm2#L2664)

  **Call shape:**

  ```lm2
  astro\erfa\eraPrec76(date01 := input_date01; date02 := input_date02; date11 := input_date11; date12 := input_date12; zeta := input_zeta; z := input_z; theta := input_theta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_53ae70c91e9d5979).

- [`astro\eraS00`](../../docs/core_catalog/bindings/astro.lm2#L360)

  **Call shape:**

  ```lm2
  astro\erfa\eraS00(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_621d64311cdf694a).

- [`astro\eraS00a`](../../docs/core_catalog/bindings/astro.lm2#L292)

  **Call shape:**

  ```lm2
  astro\erfa\eraS00a(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0afe551e5626306b).

- [`astro\eraS00b`](../../docs/core_catalog/bindings/astro.lm2#L298)

  **Call shape:**

  ```lm2
  astro\erfa\eraS00b(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3ff6f16c46bab0df).

- [`astro\eraS06`](../../docs/core_catalog/bindings/astro.lm2#L368)

  **Call shape:**

  ```lm2
  astro\erfa\eraS06(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7dfbcb94d5e76607).

- [`astro\eraS06a`](../../docs/core_catalog/bindings/astro.lm2#L304)

  **Call shape:**

  ```lm2
  astro\erfa\eraS06a(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0ca2aeb745da2c50).

- [`astro\eraSp00`](../../docs/core_catalog/bindings/astro.lm2#L310)

  **Call shape:**

  ```lm2
  astro\erfa\eraSp00(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ad401db7ee77dc28).

- [`astro\eraXy06`](../../docs/core_catalog/bindings/astro.lm2#L3170)

  **Call shape:**

  ```lm2
  astro\erfa\eraXy06(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d9a2cc0853c4b5fc).

- [`astro\eraXys00a`](../../docs/core_catalog/bindings/astro.lm2#L3352)

  **Call shape:**

  ```lm2
  astro\erfa\eraXys00a(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_13024ac1d68b8a86).

- [`astro\eraXys00b`](../../docs/core_catalog/bindings/astro.lm2#L3361)

  **Call shape:**

  ```lm2
  astro\erfa\eraXys00b(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ab74c5ba44fee39c).

- [`astro\eraXys06a`](../../docs/core_catalog/bindings/astro.lm2#L3370)

  **Call shape:**

  ```lm2
  astro\erfa\eraXys06a(date1 := input_date1; date2 := input_date2; x := input_x; y := input_y; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_436c8f93896a53b3).

<a id="purpose-ephemerides"></a>
## Ephemerides and body motion

Ephemerides relate a date to a body's position and velocity. The selected model defines its coordinate system and time scale.

| Arguments | Meaning and use |
| --- | --- |
| `date1`, `date2`, `ep1a`, `ep1b`, `ep2a`, `ep2b` | Two-part date/epoch pairs; catalog motion uses TDB dates. |
| `ra1`, `dec1`, `pmr1`, `pmd1`, `px1`, `rv1` | Initial RA/Dec in radians, proper motions in rad/year, parallax in arcsec and radial velocity in km/s. |
| `ra2`, `dec2`, `pmr2`, `pmd2`, `px2`, `rv2` | Output catalog parameters in the same units. |
| `pv`, `pvh`, `pvb` | 2 × 3 array: position and velocity. ERFA ephemerides use au and au/day. |

- [`astro\eraEpv00`](../../docs/core_catalog/bindings/astro.lm2#L1266)

  Astronomy/Ephemerides

  **Call shape:**

  ```lm2
  astro\erfa\eraEpv00(date1 := input_date1; date2 := input_date2; pvh := input_pvh; pvb := input_pvb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L172) · [erfa.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a181ee2fab5178d3).

- [`astro\eraLd`](../../docs/core_catalog/bindings/astro.lm2#L1223)

  **Call shape:**

  ```lm2
  astro\erfa\eraLd(bm := input_bm; p := input_p; q := input_q; e := input_e; em := input_em; dlim := input_dlim; p1 := input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e5e07e6896ff9648).

- [`astro\eraLdn`](../../docs/core_catalog/bindings/astro.lm2#L3578)

  **Call shape:**

  ```lm2
  astro\erfa\eraLdn(n := input_n; b := input_b; ob := input_ob; sc := input_sc; sn := input_sn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_60fe4944af12c910).

- [`astro\eraLdsun`](../../docs/core_catalog/bindings/astro.lm2#L792)

  **Call shape:**

  ```lm2
  astro\erfa\eraLdsun(p := input_p; e := input_e; em := input_em; p1 := input_p1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_10be2e4f54b9597d).

- [`astro\eraMoon98`](../../docs/core_catalog/bindings/astro.lm2#L1249)

  **Call shape:**

  ```lm2
  astro\erfa\eraMoon98(date1 := input_date1; date2 := input_date2; pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_efc8851b3578c9d6).

- [`astro\eraPlan94`](../../docs/core_catalog/bindings/astro.lm2#L2986)

  **Call shape:**

  ```lm2
  astro\erfa\eraPlan94(date1 := input_date1; date2 := input_date2; np := input_np; pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2e4a79ca59c0ab83).

- [`astro\eraPmpx`](../../docs/core_catalog/bindings/astro.lm2#L1909)

  **Call shape:**

  ```lm2
  astro\erfa\eraPmpx(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; pmt := input_pmt; pob := input_pob; pco := input_pco)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9146216701150a2b).

- [`astro\eraPmsafe`](../../docs/core_catalog/bindings/astro.lm2#L2034)

  **Call shape:**

  ```lm2
  astro\erfa\eraPmsafe(ra1 := input_ra1; dec1 := input_dec1; pmr1 := input_pmr1; pmd1 := input_pmd1; px1 := input_px1; rv1 := input_rv1; ep1a := input_ep1a; ep1b := input_ep1b; ep2a := input_ep2a; ep2b := input_ep2b; ra2 := input_ra2; dec2 := input_dec2; pmr2 := input_pmr2; pmd2 := input_pmd2; px2 := input_px2; rv2 := input_rv2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a03069dffbf7f552).

- [`astro\eraPvstar`](../../docs/core_catalog/bindings/astro.lm2#L588)

  Astronomy/SpaceMotion

  **Call shape:**

  ```lm2
  astro\erfa\eraPvstar(pv := input_pv; ra := input_ra; dec := input_dec; pmr := input_pmr; pmd := input_pmd; px := input_px; rv := input_rv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L321) · [erfa.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_247e308844c15175).

- [`astro\eraStarpm`](../../docs/core_catalog/bindings/astro.lm2#L2054)

  **Call shape:**

  ```lm2
  astro\erfa\eraStarpm(ra1 := input_ra1; dec1 := input_dec1; pmr1 := input_pmr1; pmd1 := input_pmd1; px1 := input_px1; rv1 := input_rv1; ep1a := input_ep1a; ep1b := input_ep1b; ep2a := input_ep2a; ep2b := input_ep2b; ra2 := input_ra2; dec2 := input_dec2; pmr2 := input_pmr2; pmd2 := input_pmd2; px2 := input_px2; rv2 := input_rv2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_03ba7de34033ed33).

- [`astro\eraStarpv`](../../docs/core_catalog/bindings/astro.lm2#L1798)

  **Call shape:**

  ```lm2
  astro\erfa\eraStarpv(ra := input_ra; dec := input_dec; pmr := input_pmr; pmd := input_pmd; px := input_px; rv := input_rv; pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L324)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e1de34387e2598da).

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

- [`astro\eraAb`](../../docs/core_catalog/bindings/astro.lm2#L777)

  Astronomy/Astrometry

  **Call shape:**

  ```lm2
  astro\erfa\eraAb(pnat := input_pnat; v := input_v; s := input_s; bm1 := input_bm1; ppr := input_ppr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L60) · [erfa.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ff365e3a0423b5da).

- [`astro\eraAper`](../../docs/core_catalog/bindings/astro.lm2#L3518)

  **Call shape:**

  ```lm2
  astro\erfa\eraAper(theta := input_theta; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b994973c0d659b75).

- [`astro\eraAper13`](../../docs/core_catalog/bindings/astro.lm2#L3011)

  **Call shape:**

  ```lm2
  astro\erfa\eraAper13(ut11 := input_ut11; ut12 := input_ut12; astrom := input_astrom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_da0fc0d436c2e8a7).

- [`astro\eraAtcc13`](../../docs/core_catalog/bindings/astro.lm2#L2273)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtcc13(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; date1 := input_date1; date2 := input_date2; ra := input_ra; da := input_da)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_35e679a3d0933544).

- [`astro\eraAtccq`](../../docs/core_catalog/bindings/astro.lm2#L2327)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtccq(rc := input_rc; dc := input_dc; pr := input_pr; pd := input_pd; px := input_px; rv := input_rv; astrom := input_astrom; ra := input_ra; da := input_da)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5f36dfcc0cef4539).

- [`astro\eraAtoc13`](../../docs/core_catalog/bindings/astro.lm2#L937)

  **Call shape:**

  ```lm2
  astro\erfa\eraAtoc13(type := input_type; ob1 := input_ob1; ob2 := input_ob2; utc1 := input_utc1; utc2 := input_utc2; dut1 := input_dut1; elong := input_elong; phi := input_phi; hm := input_hm; xp := input_xp; yp := input_yp; phpa := input_phpa; tc := input_tc; rh := input_rh; wl := input_wl; rc := input_rc; dc := input_dc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_38f8cab91a6cb835).

- [`astro\eraBi00`](../../docs/core_catalog/bindings/astro.lm2#L3770)

  Astronomy/PrecNutPolar

  **Call shape:**

  ```lm2
  astro\erfa\eraBi00(dpsibi := input_dpsibi; depsbi := input_depsbi; dra := input_dra)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L194) · [erfa.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1382de5cd58da2b9).

- [`astro\eraCp`](../../docs/core_catalog/bindings/astro.lm2#L195)

  VectorMatrix/CopyExtendExtract

  **Call shape:**

  ```lm2
  astro\erfa\eraCp(p := input_p; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L457) · [erfa.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L458)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f257df4a71838d8e).

- [`astro\eraCpv`](../../docs/core_catalog/bindings/astro.lm2#L49)

  **Call shape:**

  ```lm2
  astro\erfa\eraCpv(pv := input_pv; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1a7bf4f302bc16f0).

- [`astro\eraCr`](../../docs/core_catalog/bindings/astro.lm2#L105)

  **Call shape:**

  ```lm2
  astro\erfa\eraCr(r := input_r; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0c4ddeb7a8f5c811).

- [`astro\eraEceq06`](../../docs/core_catalog/bindings/astro.lm2#L2553)

  Astronomy/EclipticCoordinates

  **Call shape:**

  ```lm2
  astro\erfa\eraEceq06(date1 := input_date1; date2 := input_date2; dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L365) · [erfa.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5795082fb0d9b156).

- [`astro\eraEcm06`](../../docs/core_catalog/bindings/astro.lm2#L1472)

  **Call shape:**

  ```lm2
  astro\erfa\eraEcm06(date1 := input_date1; date2 := input_date2; rm := input_rm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a140c0a9261f6966).

- [`astro\eraEqec06`](../../docs/core_catalog/bindings/astro.lm2#L2571)

  **Call shape:**

  ```lm2
  astro\erfa\eraEqec06(date1 := input_date1; date2 := input_date2; dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_22ac651c50c352a5).

- [`astro\eraEqeq94`](../../docs/core_catalog/bindings/astro.lm2#L274)

  **Call shape:**

  ```lm2
  astro\erfa\eraEqeq94(date1 := input_date1; date2 := input_date2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9de21b86113e84d5).

- [`astro\eraFad03`](../../docs/core_catalog/bindings/astro.lm2#L420)

  Astronomy/FundamentalArgs

  **Call shape:**

  ```lm2
  astro\erfa\eraFad03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L178) · [erfa.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_22047e155dbb40be).

- [`astro\eraFae03`](../../docs/core_catalog/bindings/astro.lm2#L425)

  **Call shape:**

  ```lm2
  astro\erfa\eraFae03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5bf2fc2cec699fa1).

- [`astro\eraFaf03`](../../docs/core_catalog/bindings/astro.lm2#L430)

  **Call shape:**

  ```lm2
  astro\erfa\eraFaf03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5f8c48e8a8d6b6e7).

- [`astro\eraFaju03`](../../docs/core_catalog/bindings/astro.lm2#L435)

  **Call shape:**

  ```lm2
  astro\erfa\eraFaju03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_eb8db714fce43f5c).

- [`astro\eraFal03`](../../docs/core_catalog/bindings/astro.lm2#L440)

  **Call shape:**

  ```lm2
  astro\erfa\eraFal03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d3fbc4ea010dd6ef).

- [`astro\eraFalp03`](../../docs/core_catalog/bindings/astro.lm2#L445)

  **Call shape:**

  ```lm2
  astro\erfa\eraFalp03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_464f30d393b4fe0d).

- [`astro\eraFama03`](../../docs/core_catalog/bindings/astro.lm2#L450)

  **Call shape:**

  ```lm2
  astro\erfa\eraFama03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3356a2b1cb73824a).

- [`astro\eraFame03`](../../docs/core_catalog/bindings/astro.lm2#L455)

  **Call shape:**

  ```lm2
  astro\erfa\eraFame03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d240f645b1163ca6).

- [`astro\eraFane03`](../../docs/core_catalog/bindings/astro.lm2#L460)

  **Call shape:**

  ```lm2
  astro\erfa\eraFane03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ff8d4cffa8328b35).

- [`astro\eraFaom03`](../../docs/core_catalog/bindings/astro.lm2#L465)

  **Call shape:**

  ```lm2
  astro\erfa\eraFaom03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b61a57aed52c8178).

- [`astro\eraFasa03`](../../docs/core_catalog/bindings/astro.lm2#L475)

  **Call shape:**

  ```lm2
  astro\erfa\eraFasa03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fb7d125a0bace9bc).

- [`astro\eraFaur03`](../../docs/core_catalog/bindings/astro.lm2#L480)

  **Call shape:**

  ```lm2
  astro\erfa\eraFaur03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a40e58ed44e8337f).

- [`astro\eraFave03`](../../docs/core_catalog/bindings/astro.lm2#L485)

  **Call shape:**

  ```lm2
  astro\erfa\eraFave03(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a61f8622bd5a590f).

- [`astro\eraFw2m`](../../docs/core_catalog/bindings/astro.lm2#L1739)

  **Call shape:**

  ```lm2
  astro\erfa\eraFw2m(gamb := input_gamb; phib := input_phib; psi := input_psi; eps := input_eps; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L227)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4309205f39b217ca).

- [`astro\eraFw2xy`](../../docs/core_catalog/bindings/astro.lm2#L2589)

  **Call shape:**

  ```lm2
  astro\erfa\eraFw2xy(gamb := input_gamb; phib := input_phib; psi := input_psi; eps := input_eps; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_61da7f64009d3585).

- [`astro\eraGetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3780)

  **Call shape:**

  ```lm2
  astro\erfa\eraGetLeapSeconds(leapseconds := input_leapseconds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfaextra.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a8c0d5ac95784893).

- [`astro\eraIr`](../../docs/core_catalog/bindings/astro.lm2#L90)

  VectorMatrix/Initialization

  **Call shape:**

  ```lm2
  astro\erfa\eraIr(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L464) · [erfa.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7448f064615586d6).

- [`astro\eraLteceq`](../../docs/core_catalog/bindings/astro.lm2#L2765)

  **Call shape:**

  ```lm2
  astro\erfa\eraLteceq(epj := input_epj; dl := input_dl; db := input_db; dr := input_dr; dd := input_dd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_07ff2b10d45d65c3).

- [`astro\eraLtecm`](../../docs/core_catalog/bindings/astro.lm2#L1130)

  **Call shape:**

  ```lm2
  astro\erfa\eraLtecm(epj := input_epj; rm := input_rm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b0646f3beb0ed6da).

- [`astro\eraLteqec`](../../docs/core_catalog/bindings/astro.lm2#L2781)

  **Call shape:**

  ```lm2
  astro\erfa\eraLteqec(epj := input_epj; dr := input_dr; dd := input_dd; dl := input_dl; db := input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_bc07d0569f2bfc6b).

- [`astro\eraLtp`](../../docs/core_catalog/bindings/astro.lm2#L1140)

  **Call shape:**

  ```lm2
  astro\erfa\eraLtp(epj := input_epj; rp := input_rp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b7f2f61b98cebd22).

- [`astro\eraLtpb`](../../docs/core_catalog/bindings/astro.lm2#L1150)

  **Call shape:**

  ```lm2
  astro\erfa\eraLtpb(epj := input_epj; rpb := input_rpb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_8e021044852681f3).

- [`astro\eraLtpecl`](../../docs/core_catalog/bindings/astro.lm2#L1192)

  **Call shape:**

  ```lm2
  astro\erfa\eraLtpecl(epj := input_epj; vec := input_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d686904272bfb00e).

- [`astro\eraLtpequ`](../../docs/core_catalog/bindings/astro.lm2#L1202)

  **Call shape:**

  ```lm2
  astro\erfa\eraLtpequ(epj := input_epj; veq := input_veq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_c98496e6d1d2fc6d).

- [`astro\eraNum00a`](../../docs/core_catalog/bindings/astro.lm2#L1484)

  **Call shape:**

  ```lm2
  astro\erfa\eraNum00a(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_04dbe3231e82a72c).

- [`astro\eraNum00b`](../../docs/core_catalog/bindings/astro.lm2#L1491)

  **Call shape:**

  ```lm2
  astro\erfa\eraNum00b(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_46e1a617821dc77c).

- [`astro\eraNum06a`](../../docs/core_catalog/bindings/astro.lm2#L1498)

  **Call shape:**

  ```lm2
  astro\erfa\eraNum06a(date1 := input_date1; date2 := input_date2; rmatn := input_rmatn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7fb9df4aa33a644a).

- [`astro\eraNumat`](../../docs/core_catalog/bindings/astro.lm2#L1663)

  **Call shape:**

  ```lm2
  astro\erfa\eraNumat(epsa := input_epsa; dpsi := input_dpsi; deps := input_deps; rmatn := input_rmatn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f7e99c4c45207030).

- [`astro\eraP06e`](../../docs/core_catalog/bindings/astro.lm2#L3487)

  **Call shape:**

  ```lm2
  astro\erfa\eraP06e(date1 := input_date1; date2 := input_date2; eps0 := input_eps0; psia := input_psia; oma := input_oma; bpa := input_bpa; bqa := input_bqa; pia := input_pia; bpia := input_bpia; epsa := input_epsa; chia := input_chia; za := input_za; zetaa := input_zetaa; thetaa := input_thetaa; pa := input_pa; gam := input_gam; phi := input_phi; psi := input_psi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e73dd73718b7d56b).

- [`astro\eraP2pv`](../../docs/core_catalog/bindings/astro.lm2#L819)

  **Call shape:**

  ```lm2
  astro\erfa\eraP2pv(p := input_p; pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_03f0bbbee1018129).

- [`astro\eraP2s`](../../docs/core_catalog/bindings/astro.lm2#L876)

  **Call shape:**

  ```lm2
  astro\erfa\eraP2s(p := input_p; theta := input_theta; phi := input_phi; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fddd09db243795cd).

- [`astro\eraPb06`](../../docs/core_catalog/bindings/astro.lm2#L3336)

  **Call shape:**

  ```lm2
  astro\erfa\eraPb06(date1 := input_date1; date2 := input_date2; bzeta := input_bzeta; bz := input_bz; btheta := input_btheta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0617d01ad64e9ba2).

- [`astro\eraPdp`](../../docs/core_catalog/bindings/astro.lm2#L161)

  VectorMatrix/VectorOps

  **Call shape:**

  ```lm2
  astro\erfa\eraPdp(a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L502) · [erfa.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_46012da0a9b23792).

- [`astro\eraPfw06`](../../docs/core_catalog/bindings/astro.lm2#L3444)

  **Call shape:**

  ```lm2
  astro\erfa\eraPfw06(date1 := input_date1; date2 := input_date2; gamb := input_gamb; phib := input_phib; psib := input_psib; epsa := input_epsa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a9fed392bd892dfa).

- [`astro\eraPm`](../../docs/core_catalog/bindings/astro.lm2#L176)

  **Call shape:**

  ```lm2
  astro\erfa\eraPm(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1211587f2ddd1f98).

- [`astro\eraPmat00`](../../docs/core_catalog/bindings/astro.lm2#L1408)

  **Call shape:**

  ```lm2
  astro\erfa\eraPmat00(date1 := input_date1; date2 := input_date2; rbp := input_rbp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_725fd345760f7b12).

- [`astro\eraPmat06`](../../docs/core_catalog/bindings/astro.lm2#L1415)

  **Call shape:**

  ```lm2
  astro\erfa\eraPmat06(date1 := input_date1; date2 := input_date2; rbp := input_rbp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e13128b09ebee9e1).

- [`astro\eraPmat76`](../../docs/core_catalog/bindings/astro.lm2#L1517)

  **Call shape:**

  ```lm2
  astro\erfa\eraPmat76(date1 := input_date1; date2 := input_date2; rmatp := input_rmatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_431601e72cc80bd3).

- [`astro\eraPmp`](../../docs/core_catalog/bindings/astro.lm2#L118)

  **Call shape:**

  ```lm2
  astro\erfa\eraPmp(a := input_a; b := input_b; amb := input_amb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L505)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_89c0a274ef433bf9).

- [`astro\eraPpp`](../../docs/core_catalog/bindings/astro.lm2#L130)

  **Call shape:**

  ```lm2
  astro\erfa\eraPpp(a := input_a; b := input_b; apb := input_apb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5aea49dd05f0f6a2).

- [`astro\eraPpsp`](../../docs/core_catalog/bindings/astro.lm2#L834)

  **Call shape:**

  ```lm2
  astro\erfa\eraPpsp(a := input_a; s := input_s; b := input_b; apsb := input_apsb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_14a5de8fcc65b38e).

- [`astro\eraPr00`](../../docs/core_catalog/bindings/astro.lm2#L3156)

  **Call shape:**

  ```lm2
  astro\erfa\eraPr00(date1 := input_date1; date2 := input_date2; dpsipr := input_dpsipr; depspr := input_depspr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b711333f615992c4).

- [`astro\eraPv2p`](../../docs/core_catalog/bindings/astro.lm2#L552)

  **Call shape:**

  ```lm2
  astro\erfa\eraPv2p(pv := input_pv; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ccea65c4d349e75f).

- [`astro\eraPv2s`](../../docs/core_catalog/bindings/astro.lm2#L608)

  **Call shape:**

  ```lm2
  astro\erfa\eraPv2s(pv := input_pv; theta := input_theta; phi := input_phi; r := input_r; td := input_td; pd := input_pd; rd := input_rd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_72c52fa57a85e345).

- [`astro\eraPvdpv`](../../docs/core_catalog/bindings/astro.lm2#L565)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvdpv(a := input_a; b := input_b; adb := input_adb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_924e83b3e06c27a0).

- [`astro\eraPvm`](../../docs/core_catalog/bindings/astro.lm2#L621)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvm(pv := input_pv; r := input_r; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_f30f3d104f504308).

- [`astro\eraPvmpv`](../../docs/core_catalog/bindings/astro.lm2#L15)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvmpv(a := input_a; b := input_b; amb := input_amb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1650c429e91e1fce).

- [`astro\eraPvppv`](../../docs/core_catalog/bindings/astro.lm2#L27)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvppv(a := input_a; b := input_b; apb := input_apb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fc091eb467fb53e6).

- [`astro\eraPvtob`](../../docs/core_catalog/bindings/astro.lm2#L1884)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvtob(elong := input_elong; phi := input_phi; height := input_height; xp := input_xp; yp := input_yp; sp := input_sp; theta := input_theta; pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6f80fdd849af0442).

- [`astro\eraPvu`](../../docs/core_catalog/bindings/astro.lm2#L1107)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvu(dt := input_dt; pv := input_pv; upv := input_upv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_6255a08c7a492a19).

- [`astro\eraPvup`](../../docs/core_catalog/bindings/astro.lm2#L1094)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvup(dt := input_dt; pv := input_pv; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_173cbac2f675ecbe).

- [`astro\eraPvxpv`](../../docs/core_catalog/bindings/astro.lm2#L39)

  **Call shape:**

  ```lm2
  astro\erfa\eraPvxpv(a := input_a; b := input_b; axb := input_axb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_62a289c32c42fc7f).

- [`astro\eraPxp`](../../docs/core_catalog/bindings/astro.lm2#L142)

  **Call shape:**

  ```lm2
  astro\erfa\eraPxp(a := input_a; b := input_b; axb := input_axb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_914b5519b824f9c3).

- [`astro\eraRm2v`](../../docs/core_catalog/bindings/astro.lm2#L643)

  VectorMatrix/RotationVectors

  **Call shape:**

  ```lm2
  astro\erfa\eraRm2v(r := input_r; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L480) · [erfa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_0003c13aa1446c24).

- [`astro\eraRv2m`](../../docs/core_catalog/bindings/astro.lm2#L759)

  **Call shape:**

  ```lm2
  astro\erfa\eraRv2m(w := input_w; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1aad26e2bf9fe3b5).

- [`astro\eraRx`](../../docs/core_catalog/bindings/astro.lm2#L1161)

  VectorMatrix/BuildRotations

  **Call shape:**

  ```lm2
  astro\erfa\eraRx(phi := input_phi; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L452) · [erfa.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ffafccf0aa489ca5).

- [`astro\eraRxp`](../../docs/core_catalog/bindings/astro.lm2#L682)

  VectorMatrix/MatrixVectorProducts

  **Call shape:**

  ```lm2
  astro\erfa\eraRxp(r := input_r; p := input_p; rp := input_rp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L474) · [erfa.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_13a0b2a5781299af).

- [`astro\eraRxpv`](../../docs/core_catalog/bindings/astro.lm2#L656)

  **Call shape:**

  ```lm2
  astro\erfa\eraRxpv(r := input_r; pv := input_pv; rpv := input_rpv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_d4b1dfb196dac001).

- [`astro\eraRxr`](../../docs/core_catalog/bindings/astro.lm2#L71)

  VectorMatrix/MatrixOps

  **Call shape:**

  ```lm2
  astro\erfa\eraRxr(a := input_a; b := input_b; atb := input_atb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L470) · [erfa.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_9d724135dc16fb82).

- [`astro\eraRy`](../../docs/core_catalog/bindings/astro.lm2#L1181)

  **Call shape:**

  ```lm2
  astro\erfa\eraRy(theta := input_theta; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2878fa4197ef9687).

- [`astro\eraRz`](../../docs/core_catalog/bindings/astro.lm2#L1171)

  **Call shape:**

  ```lm2
  astro\erfa\eraRz(psi := input_psi; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_7af55ce6e6145a79).

- [`astro\eraSetLeapSeconds`](../../docs/core_catalog/bindings/astro.lm2#L3719)

  **Call shape:**

  ```lm2
  astro\erfa\eraSetLeapSeconds(leapseconds := input_leapseconds; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfaextra.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ad160e1e554f91c6).

- [`astro\eraSofaVersion`](../../docs/core_catalog/bindings/astro.lm2#L3729)

  * Returns the orresponding SOFA version * as defined in configure.ac * in string format

  **Call shape:**

  ```lm2
  astro\erfa\eraSofaVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [erfaextra.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L57) · [erfaextra.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_829cb52971946b97).

- [`astro\eraSxp`](../../docs/core_catalog/bindings/astro.lm2#L1236)

  **Call shape:**

  ```lm2
  astro\erfa\eraSxp(s := input_s; p := input_p; sp := input_sp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_3e7ffb75bee67400).

- [`astro\eraSxpv`](../../docs/core_catalog/bindings/astro.lm2#L1119)

  **Call shape:**

  ```lm2
  astro\erfa\eraSxpv(s := input_s; pv := input_pv; spv := input_spv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_013c165b836e2c08).

- [`astro\eraTpors`](../../docs/core_catalog/bindings/astro.lm2#L2731)

  Astronomy/Gnomonic

  **Call shape:**

  ```lm2
  astro\erfa\eraTpors(xi := input_xi; eta := input_eta; a := input_a; b := input_b; a01 := input_a01; b01 := input_b01; a02 := input_a02; b02 := input_b02)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L430) · [erfa.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L431)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_ab7954310ea5d9d6).

- [`astro\eraTporv`](../../docs/core_catalog/bindings/astro.lm2#L1613)

  **Call shape:**

  ```lm2
  astro\erfa\eraTporv(xi := input_xi; eta := input_eta; v := input_v; v01 := input_v01; v02 := input_v02)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a55945cd2b0f7321).

- [`astro\eraTpsts`](../../docs/core_catalog/bindings/astro.lm2#L2643)

  **Call shape:**

  ```lm2
  astro\erfa\eraTpsts(xi := input_xi; eta := input_eta; a0 := input_a0; b0 := input_b0; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_199e0fdcff3ffb67).

- [`astro\eraTpstv`](../../docs/core_catalog/bindings/astro.lm2#L1628)

  **Call shape:**

  ```lm2
  astro\erfa\eraTpstv(xi := input_xi; eta := input_eta; v0 := input_v0; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1a3f84e6700c045c).

- [`astro\eraTpxes`](../../docs/core_catalog/bindings/astro.lm2#L2534)

  **Call shape:**

  ```lm2
  astro\erfa\eraTpxes(a := input_a; b := input_b; a0 := input_a0; b0 := input_b0; xi := input_xi; eta := input_eta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fccf0ba41cb92f11).

- [`astro\eraTpxev`](../../docs/core_catalog/bindings/astro.lm2#L808)

  **Call shape:**

  ```lm2
  astro\erfa\eraTpxev(v := input_v; v0 := input_v0; xi := input_xi; eta := input_eta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L440)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_2748d3262367a39b).

- [`astro\eraTr`](../../docs/core_catalog/bindings/astro.lm2#L81)

  **Call shape:**

  ```lm2
  astro\erfa\eraTr(r := input_r; rt := input_rt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fe6e091c5096977d).

- [`astro\eraTrxp`](../../docs/core_catalog/bindings/astro.lm2#L694)

  **Call shape:**

  ```lm2
  astro\erfa\eraTrxp(r := input_r; p := input_p; trp := input_trp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_e40fc85faea00690).

- [`astro\eraTrxpv`](../../docs/core_catalog/bindings/astro.lm2#L668)

  **Call shape:**

  ```lm2
  astro\erfa\eraTrxpv(r := input_r; pv := input_pv; trpv := input_trpv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_39e7252d42c6300e).

- [`astro\eraVersion`](../../docs/core_catalog/bindings/astro.lm2#L3735)

  * Returns the package version * as defined in configure.ac * in string format

  **Call shape:**

  ```lm2
  astro\erfa\eraVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [erfaversion.c:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaversion.c#L9) · [erfaextra.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_a3fc426a4cda2cba).

- [`astro\eraVersionMajor`](../../docs/core_catalog/bindings/astro.lm2#L3744)

  * Returns the package major version * as defined in configure.ac * as integer

  **Call shape:**

  ```lm2
  astro\erfa\eraVersionMajor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [erfaextra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L36) · [erfaextra.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b4865be6302a62a2).

- [`astro\eraVersionMicro`](../../docs/core_catalog/bindings/astro.lm2#L3750)

  * Returns the package micro version * as defined in configure.ac * as integer

  **Call shape:**

  ```lm2
  astro\erfa\eraVersionMicro()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [erfaextra.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L50) · [erfaextra.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_fdd537f651c29220).

- [`astro\eraVersionMinor`](../../docs/core_catalog/bindings/astro.lm2#L3756)

  * Returns the package minor version * as defined in configure.ac * as integer

  **Call shape:**

  ```lm2
  astro\erfa\eraVersionMinor()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [erfaextra.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L43) · [erfaextra.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_1912fd28910e6539).

- [`astro\eraZp`](../../docs/core_catalog/bindings/astro.lm2#L184)

  **Call shape:**

  ```lm2
  astro\erfa\eraZp(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_4066e082bc59350a).

- [`astro\eraZpv`](../../docs/core_catalog/bindings/astro.lm2#L57)

  **Call shape:**

  ```lm2
  astro\erfa\eraZpv(pv := input_pv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_5d0bd9d99c1e60d3).

- [`astro\eraZr`](../../docs/core_catalog/bindings/astro.lm2#L95)

  **Call shape:**

  ```lm2
  astro\erfa\eraZr(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [erfa.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/science_extra_erfa.md#method-capi_b944969d956b00fb).

[All operator groups](../operators.en.md)
