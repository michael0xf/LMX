# geospatial:minmea — method reference

Pinned source version: `1.0.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_ffe28c23608dfadc"></a>
## `minmea_check`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sentence` | `const char *` | Parameter of the source C declaration. |
| `strict` | `bool` | Parameter of the source C declaration. |

```c
bool minmea_check ( const char * sentence , bool strict )
```

Check sentence validity and checksum. Returns true for valid sentences.

**Native result:** `bool`.

**Call shape:**

```lm2
geo\minmea\minmea_check(sentence := input_sentence; strict := input_strict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:204](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L204) · [minmea.h:207](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)


<a id="method-capi_72612dea011e4473"></a>
## `minmea_checksum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
uint8_t minmea_checksum ( const char * sentence )
```

Calculate raw sentence checksum. Does not check sentence integrity.

**Native result:** `uint8_t`.

**Call shape:**

```lm2
geo\minmea\minmea_checksum(sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:199](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L199) · [minmea.h:202](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)


<a id="method-capi_c1d1e5a55f0feeb5"></a>
## `minmea_getdatetime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tm` | `struct tm *` | Parameter of the source C declaration. |
| `date` | `const struct minmea_date *` | Parameter of the source C declaration. |
| `time_` | `const struct minmea_time *` | Parameter of the source C declaration. |

```c
int minmea_getdatetime ( struct tm * tm , const struct minmea_date * date , const struct minmea_time * time_ )
```

Convert GPS UTC date/time representation to a UNIX calendar time.

**Native result:** `int`.

**Call shape:**

```lm2
geo\minmea\minmea_getdatetime(tm := input_tm; date := input_date; time_ := input_time_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:253](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L253) · [minmea.h:256](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)


<a id="method-capi_d2bd8ac8ffe0feae"></a>
## `minmea_gettime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ts` | `struct timespec *` | Parameter of the source C declaration. |
| `date` | `const struct minmea_date *` | Parameter of the source C declaration. |
| `time_` | `const struct minmea_time *` | Parameter of the source C declaration. |

```c
int minmea_gettime ( struct timespec * ts , const struct minmea_date * date , const struct minmea_time * time_ )
```

Convert GPS UTC date/time representation to a UNIX timestamp.

**Native result:** `int`.

**Call shape:**

```lm2
geo\minmea\minmea_gettime(ts := input_ts; date := input_date; time_ := input_time_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:258](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L258) · [minmea.h:261](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)


<a id="method-capi_a204273c8c74d68f"></a>
## `minmea_isfield`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `c` | `char` | Parameter of the source C declaration. |

```c
static inline bool minmea_isfield ( char c )
```

Check whether a character belongs to the set of characters allowed in a sentence data field.

**Native result:** `bool`.

**Call shape:**

```lm2
geo\minmea\minmea_isfield(c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:306](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L306) · [minmea.h:310](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)


<a id="method-capi_b16e16f90adabc8f"></a>
## `minmea_parse_gbs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_gbs *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_gbs ( struct minmea_sentence_gbs * frame , const char * sentence )
```

Parse a specific type of sentence. Return true on success.

**Native result:** `bool`.

**Call shape:**

```lm2
geo\minmea\minmea_parse_gbs(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:240](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L240) · [minmea.h:243](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)


<a id="method-capi_c3d5f3b2f957ecaa"></a>
## `minmea_parse_gga`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_gga *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_gga ( struct minmea_sentence_gga * frame , const char * sentence )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
    }
} break;

case MINMEA_SENTENCE_GGA: {
    struct minmea_sentence_gga frame;
    if (minmea_parse_gga(&frame, line)) {
        printf(INDENT_SPACES "$xxGGA: fix quality: %d\n", frame.fix_quality);
    }
    else {
        printf(INDENT_SPACES "$xxGGA sentence is not parsed\n");
    }
} break;

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_parse_gga(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:245](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245) · [example.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0a964df13f1aeac"></a>
## `minmea_parse_gll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_gll *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_gll ( struct minmea_sentence_gll * frame , const char * sentence )
```

**Native result:** `bool`.

**Call shape:**

```lm2
geo\minmea\minmea_parse_gll(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:247](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7bfd3430e1f19f99"></a>
## `minmea_parse_gsa`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_gsa *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_gsa ( struct minmea_sentence_gsa * frame , const char * sentence )
```

**Native result:** `bool`.

**Call shape:**

```lm2
geo\minmea\minmea_parse_gsa(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:246](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7adef0d696e6d37a"></a>
## `minmea_parse_gst`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_gst *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_gst ( struct minmea_sentence_gst * frame , const char * sentence )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
    }
} break;

case MINMEA_SENTENCE_GST: {
    struct minmea_sentence_gst frame;
    if (minmea_parse_gst(&frame, line)) {
        printf(INDENT_SPACES "$xxGST: raw latitude,longitude and altitude error deviation: (%d/%d,%d/%d,%d/%d)\n",
                frame.latitude_error_deviation.value, frame.latitude_error_deviation.scale,
                frame.longitude_error_deviation.value, frame.longitude_error_deviation.scale,
                frame.altitude_error_deviation.value, frame.altitude_error_deviation.scale);
        printf(INDENT_SPACES "$xxGST fixed point latitude,longitude and altitude error deviation"
               " scaled to one decimal place: (%d,%d,%d)\n",
                minmea_rescale(&frame.latitude_error_deviation, 10),
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_parse_gst(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:248](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248) · [example.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57b96ee0349422e6"></a>
## `minmea_parse_gsv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_gsv *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_gsv ( struct minmea_sentence_gsv * frame , const char * sentence )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
    }
} break;

case MINMEA_SENTENCE_GSV: {
    struct minmea_sentence_gsv frame;
    if (minmea_parse_gsv(&frame, line)) {
        printf(INDENT_SPACES "$xxGSV: message %d of %d\n", frame.msg_nr, frame.total_msgs);
        printf(INDENT_SPACES "$xxGSV: satellites in view: %d\n", frame.total_sats);
        for (int i = 0; i < 4; i++)
            printf(INDENT_SPACES "$xxGSV: sat nr %d, elevation: %d, azimuth: %d, snr: %f dbm\n",
                frame.sats[i].nr,
                frame.sats[i].elevation,
                frame.sats[i].azimuth,
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_parse_gsv(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:249](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249) · [example.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_22ea8328bbc6c294"></a>
## `minmea_parse_rmc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_rmc *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_rmc ( struct minmea_sentence_rmc * frame , const char * sentence )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
while (fgets(line, sizeof(line), stdin) != NULL) {
    printf("%s", line);
    switch (minmea_sentence_id(line, false)) {
        case MINMEA_SENTENCE_RMC: {
            struct minmea_sentence_rmc frame;
            if (minmea_parse_rmc(&frame, line)) {
                printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                        frame.latitude.value, frame.latitude.scale,
                        frame.longitude.value, frame.longitude.scale,
                        frame.speed.value, frame.speed.scale);
                printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                        minmea_rescale(&frame.latitude, 1000),
                        minmea_rescale(&frame.longitude, 1000),
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_parse_rmc(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:244](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244) · [example.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L24)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_802f6638a71ed755"></a>
## `minmea_parse_vtg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_vtg *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_vtg ( struct minmea_sentence_vtg * frame , const char * sentence )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
    }
} break;

case MINMEA_SENTENCE_VTG: {
   struct minmea_sentence_vtg frame;
   if (minmea_parse_vtg(&frame, line)) {
        printf(INDENT_SPACES "$xxVTG: true track degrees = %f\n",
               minmea_tofloat(&frame.true_track_degrees));
        printf(INDENT_SPACES "        magnetic track degrees = %f\n",
               minmea_tofloat(&frame.magnetic_track_degrees));
        printf(INDENT_SPACES "        speed knots = %f\n",
                minmea_tofloat(&frame.speed_knots));
        printf(INDENT_SPACES "        speed kph = %f\n",
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_parse_vtg(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:250](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250) · [example.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L94)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_18931d033ad88495"></a>
## `minmea_parse_zda`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `frame` | `struct minmea_sentence_zda *` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_parse_zda ( struct minmea_sentence_zda * frame , const char * sentence )
```

**Native result:** `bool`.

**Upstream usage excerpt:**

```c
   }
} break;

case MINMEA_SENTENCE_ZDA: {
    struct minmea_sentence_zda frame;
    if (minmea_parse_zda(&frame, line)) {
        printf(INDENT_SPACES "$xxZDA: %d:%d:%d %02d.%02d.%d UTC%+03d:%02d\n",
               frame.time.hours,
               frame.time.minutes,
               frame.time.seconds,
               frame.date.day,
               frame.date.month,
               frame.date.year,
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_parse_zda(frame := input_frame; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:251](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251) · [example.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c74ad8341cd0418"></a>
## `minmea_rescale`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `const struct minmea_float *` | Parameter of the source C declaration. |
| `new_scale` | `int_least32_t` | Parameter of the source C declaration. |

```c
static inline int_least32_t minmea_rescale ( const struct minmea_float * f , int_least32_t new_scale )
```

Rescale a fixed-point value to a different scale. Rounds towards zero.

**Native result:** `int_least32_t`.

**Upstream usage excerpt:**

```c
    printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
            frame.latitude.value, frame.latitude.scale,
            frame.longitude.value, frame.longitude.scale,
            frame.speed.value, frame.speed.scale);
    printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
            minmea_rescale(&frame.latitude, 1000),
            minmea_rescale(&frame.longitude, 1000),
            minmea_rescale(&frame.speed, 1000));
    printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
            minmea_tocoord(&frame.latitude),
            minmea_tocoord(&frame.longitude),
            minmea_tofloat(&frame.speed));
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_rescale(f := input_f; new_scale := input_new_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:263](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L263) · [minmea.h:266](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266) · [example.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L30)


<a id="method-capi_22cb006ea8444816"></a>
## `minmea_scan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sentence` | `const char *` | Parameter of the source C declaration. |
| `format` | `const char *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
bool minmea_scan ( const char * sentence , const char * format , ... )
```

Scanf-like processor for NMEA sentences. Supports the following formats: c - single character (char *) d - direction, returned as 1/-1, default 0 (int *) f - fractional, returned as value + scale (struct minmea_float *) i - decimal, default zero (int *) s - string (char *) t - talker identifier and type (union minmea_type *) D - date (struct minmea_date *) T - time stamp (struct minmea_time *) _ - ignore this field ; - following fields are optional Returns true on success. See library source code for details.

**Native result:** `bool`.

**Call form:** variadic arguments require a finite typed specialization

Source: [minmea.h:224](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L224) · [minmea.h:238](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)


<a id="method-capi_268fe564b358c56c"></a>
## `minmea_sentence`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `id` | `enum minmea_sentence_id` | Parameter of the source C declaration. |

```c
const char * minmea_sentence ( enum minmea_sentence_id id )
```

Get sentence id as string.

**Native result:** `const char *`.

**Call shape:**

```lm2
geo\minmea\minmea_sentence(id := input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:214](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L214) · [minmea.h:217](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)


<a id="method-capi_a933f08abb88d77f"></a>
## `minmea_sentence_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sentence` | `const char *` | Parameter of the source C declaration. |
| `strict` | `bool` | Parameter of the source C declaration. |

```c
enum minmea_sentence_id minmea_sentence_id ( const char * sentence , bool strict )
```

Determine sentence identifier.

**Native result:** `enum minmea_sentence_id`.

**Upstream usage excerpt:**

```c
int main(void)
{
    char line[MINMEA_MAX_SENTENCE_LENGTH];
    while (fgets(line, sizeof(line), stdin) != NULL) {
        printf("%s", line);
        switch (minmea_sentence_id(line, false)) {
            case MINMEA_SENTENCE_RMC: {
                struct minmea_sentence_rmc frame;
                if (minmea_parse_rmc(&frame, line)) {
                    printf(INDENT_SPACES "$xxRMC: raw coordinates and speed: (%d/%d,%d/%d) %d/%d\n",
                            frame.latitude.value, frame.latitude.scale,
                            frame.longitude.value, frame.longitude.scale,
                            frame.speed.value, frame.speed.scale);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_sentence_id(sentence := input_sentence; strict := input_strict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:219](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L219) · [minmea.h:222](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222) · [example.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L21)


<a id="method-capi_567659d9bef60a12"></a>
## `minmea_talker_id`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `talker` | `char [ 3 ]` | Parameter of the source C declaration. |
| `sentence` | `const char *` | Parameter of the source C declaration. |

```c
bool minmea_talker_id ( char talker [ 3 ] , const char * sentence )
```

Determine talker identifier.

**Native result:** `bool`.

**Call shape:**

```lm2
geo\minmea\minmea_talker_id(talker := input_talker; sentence := input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:209](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L209) · [minmea.h:212](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)


<a id="method-capi_d7ad54cddeb8a504"></a>
## `minmea_tocoord`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `const struct minmea_float *` | Parameter of the source C declaration. |

```c
static inline float minmea_tocoord ( const struct minmea_float * f )
```

Convert a raw coordinate to a floating point DD.DDD... value. Returns NaN for "unknown" values.

**Native result:** `float`.

**Upstream usage excerpt:**

```c
        printf(INDENT_SPACES "$xxRMC fixed-point coordinates and speed scaled to three decimal places: (%d,%d) %d\n",
                minmea_rescale(&frame.latitude, 1000),
                minmea_rescale(&frame.longitude, 1000),
                minmea_rescale(&frame.speed, 1000));
        printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                minmea_tocoord(&frame.latitude),
                minmea_tocoord(&frame.longitude),
                minmea_tofloat(&frame.speed));
    }
    else {
        printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
    }
} break;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_tocoord(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:289](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L289) · [minmea.h:293](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293) · [example.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L34)


<a id="method-capi_5c12e8e371fabc52"></a>
## `minmea_tofloat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `f` | `const struct minmea_float *` | Parameter of the source C declaration. |

```c
static inline float minmea_tofloat ( const struct minmea_float * f )
```

Convert a fixed-point value to a floating-point value. Returns NaN for "unknown" values.

**Native result:** `float`.

**Upstream usage excerpt:**

```c
                minmea_rescale(&frame.longitude, 1000),
                minmea_rescale(&frame.speed, 1000));
        printf(INDENT_SPACES "$xxRMC floating point degree coordinates and speed: (%f,%f) %f\n",
                minmea_tocoord(&frame.latitude),
                minmea_tocoord(&frame.longitude),
                minmea_tofloat(&frame.speed));
    }
    else {
        printf(INDENT_SPACES "$xxRMC sentence is not parsed\n");
    }
} break;

case MINMEA_SENTENCE_GGA: {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN. Source prerequisites: Текст NMEA в stdin; GPS-устройство не требуется.

**Call shape:**

```lm2
geo\minmea\minmea_tofloat(f := input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [minmea.h:278](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L278) · [minmea.h:282](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L36)
