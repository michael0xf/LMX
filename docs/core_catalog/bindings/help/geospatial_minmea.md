# geospatial:minmea — method reference

Pinned source version: `1.0.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_ffe28c23608dfadc"></a>
## `minmea_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |
| `strict` | `native_bool` | True requires a checksum; false permits a sentence without one while still checking any checksum present. † |

**LMX result type:** `native_bool`.

```c
bool minmea_check ( const char * sentence , bool strict )
```

Check sentence validity and checksum. Returns true for valid sentences.

**Native result:** `bool`.

**Call shape [`minmea_check`](../geo.lm2#L3859):**

```lm2
geo\minmea\minmea_check(input_sentence input_strict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-44)

Source: [minmea.h:204](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L204) · [minmea.h:207](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_check](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L207)


<a id="method-capi_72612dea011e4473"></a>
## `minmea_checksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `uint8_t`.

```c
uint8_t minmea_checksum ( const char * sentence )
```

Calculate raw sentence checksum. Does not check sentence integrity.

**Native result:** `uint8_t`.

**Call shape [`minmea_checksum`](../geo.lm2#L3770):**

```lm2
geo\minmea\minmea_checksum(input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-29)

Source: [minmea.h:199](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L199) · [minmea.h:202](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_checksum](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L202)


<a id="method-capi_c1d1e5a55f0feeb5"></a>
## `minmea_getdatetime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tm` | `@tm` | Receives the UTC calendar date and time as a C calendar-time structure. † |
| `date` | `@const_struct_minmea_date` | GPS UTC calendar date supplying day, month and two-digit year. † |
| `time_` | `@const_struct_minmea_time` | GPS UTC time supplying hours, minutes, seconds and fractional seconds. † |

**LMX result type:** `int`.

```c
int minmea_getdatetime ( struct tm * tm , const struct minmea_date * date , const struct minmea_time * time_ )
```

Convert GPS UTC date/time representation to a UNIX calendar time.

**Native result:** `int`.

**Call shape [`minmea_getdatetime`](../geo.lm2#L4011):**

```lm2
geo\minmea\minmea_getdatetime(input_tm input_date input_time_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-643)

Source: [minmea.h:253](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L253) · [minmea.h:256](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_getdatetime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L256)


<a id="method-capi_d2bd8ac8ffe0feae"></a>
## `minmea_gettime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ts` | `@timespec` | Receives the Unix time in seconds and nanoseconds derived from the GPS date and time. † |
| `date` | `@const_struct_minmea_date` | GPS UTC calendar date supplying day, month and two-digit year. † |
| `time_` | `@const_struct_minmea_time` | GPS UTC time supplying hours, minutes, seconds and fractional seconds. † |

**LMX result type:** `int`.

```c
int minmea_gettime ( struct timespec * ts , const struct minmea_date * date , const struct minmea_time * time_ )
```

Convert GPS UTC date/time representation to a UNIX timestamp.

**Native result:** `int`.

**Call shape [`minmea_gettime`](../geo.lm2#L3996):**

```lm2
geo\minmea\minmea_gettime(input_ts input_date input_time_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-665)

Source: [minmea.h:258](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L258) · [minmea.h:261](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_gettime](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L261)


<a id="method-capi_a204273c8c74d68f"></a>
## `minmea_isfield`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Input character checked for membership in the NMEA data-field character set. † |

**LMX result type:** `native_bool`.

```c
static inline bool minmea_isfield ( char c )
```

Check whether a character belongs to the set of characters allowed in a sentence data field.

**Native result:** `bool`.

**Call shape [`minmea_isfield`](../geo.lm2#L3759):**

```lm2
geo\minmea\minmea_isfield(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minmea.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-310)

Source: [minmea.h:306](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L306) · [minmea.h:310](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_isfield](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L310)


<a id="method-capi_b16e16f90adabc8f"></a>
## `minmea_parse_gbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gbs` | Destination record receiving GPS fault-detection estimates for latitude, longitude and altitude, plus satellite error information. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

```c
bool minmea_parse_gbs ( struct minmea_sentence_gbs * frame , const char * sentence )
```

Parse a specific type of sentence. Return true on success.

**Native result:** `bool`.

**Call shape [`minmea_parse_gbs`](../geo.lm2#L3885):**

```lm2
geo\minmea\minmea_parse_gbs(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-395)

Source: [minmea.h:240](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L240) · [minmea.h:243](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gbs](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L243)


<a id="method-capi_c3d5f3b2f957ecaa"></a>
## `minmea_parse_gga`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gga` | Destination record receiving UTC time, position, fix quality, satellite count, dilution of precision and altitude. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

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

**Call shape [`minmea_parse_gga`](../geo.lm2#L3897):**

```lm2
geo\minmea\minmea_parse_gga(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-445)

Source: [minmea.h:245](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245) · [example.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L45)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gga](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L245)


<a id="method-capi_c0a964df13f1aeac"></a>
## `minmea_parse_gll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gll` | Destination record receiving latitude, longitude, UTC time and validity/mode indicators. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

```c
bool minmea_parse_gll ( struct minmea_sentence_gll * frame , const char * sentence )
```

**Native result:** `bool`.

**Call shape [`minmea_parse_gll`](../geo.lm2#L3909):**

```lm2
geo\minmea\minmea_parse_gll(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-502)

Source: [minmea.h:247](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gll](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L247)


<a id="method-capi_7bfd3430e1f19f99"></a>
## `minmea_parse_gsa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gsa` | Destination record receiving fix mode, active satellite identifiers and geometric dilution-of-precision values. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

```c
bool minmea_parse_gsa ( struct minmea_sentence_gsa * frame , const char * sentence )
```

**Native result:** `bool`.

**Call shape [`minmea_parse_gsa`](../geo.lm2#L3921):**

```lm2
geo\minmea\minmea_parse_gsa(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-472)

Source: [minmea.h:246](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gsa](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L246)


<a id="method-capi_7adef0d696e6d37a"></a>
## `minmea_parse_gst`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gst` | Destination record receiving pseudorange noise and position-error ellipse statistics. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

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

**Call shape [`minmea_parse_gst`](../geo.lm2#L3933):**

```lm2
geo\minmea\minmea_parse_gst(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-525)

Source: [minmea.h:248](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248) · [example.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L55)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gst](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L248)


<a id="method-capi_57b96ee0349422e6"></a>
## `minmea_parse_gsv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_gsv` | Destination record receiving visible satellite identifiers, elevation, azimuth and signal-to-noise values. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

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

**Call shape [`minmea_parse_gsv`](../geo.lm2#L3945):**

```lm2
geo\minmea\minmea_parse_gsv(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-545)

Source: [minmea.h:249](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249) · [example.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L77)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_gsv](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L249)


<a id="method-capi_22ea8328bbc6c294"></a>
## `minmea_parse_rmc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_rmc` | Destination record receiving UTC date/time, validity, position, ground speed, course and magnetic variation. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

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

**Call shape [`minmea_parse_rmc`](../geo.lm2#L3957):**

```lm2
geo\minmea\minmea_parse_rmc(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-416)

Source: [minmea.h:244](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244) · [example.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L24)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_rmc](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L244)


<a id="method-capi_802f6638a71ed755"></a>
## `minmea_parse_vtg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_vtg` | Destination record receiving true/magnetic ground course, ground speeds and positioning mode. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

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

**Call shape [`minmea_parse_vtg`](../geo.lm2#L3969):**

```lm2
geo\minmea\minmea_parse_vtg(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-583)

Source: [minmea.h:250](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250) · [example.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L94)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_vtg](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L250)


<a id="method-capi_18931d033ad88495"></a>
## `minmea_parse_zda`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `frame` | `@struct_minmea_sentence_zda` | Destination record receiving UTC time, calendar date and local time-zone offsets. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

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

**Call shape [`minmea_parse_zda`](../geo.lm2#L3981):**

```lm2
geo\minmea\minmea_parse_zda(input_frame input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-619)

Source: [minmea.h:251](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251) · [example.c:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L111)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_parse_zda](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L251)


<a id="method-capi_2c74ad8341cd0418"></a>
## `minmea_rescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_struct_minmea_float` | Fixed-point value represented by an integer numerator and its scale divisor. † |
| `new_scale` | `int_least32_t` | New divisor used to express the same fixed-point value, with truncation toward zero. † |

**LMX result type:** `int_least32_t`.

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

**Call shape [`minmea_rescale`](../geo.lm2#L3872):**

```lm2
geo\minmea\minmea_rescale(input_f input_new_scale)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minmea.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-266)

Source: [minmea.h:263](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L263) · [minmea.h:266](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266) · [example.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L30)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_rescale](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L266)


<a id="method-capi_22cb006ea8444816"></a>
## `minmea_scan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |
| `format` | `const_char_ptr` | Field-decoding pattern selecting characters, numbers, strings, date/time fields and optional fields. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `native_bool`.

```c
bool minmea_scan ( const char * sentence , const char * format , ... )
```

Scanf-like processor for NMEA sentences. Supports the following formats: c - single character (char *) d - direction, returned as 1/-1, default 0 (int *) f - fractional, returned as value + scale (struct minmea_float *) i - decimal, default zero (int *) s - string (char *) t - talker identifier and type (union minmea_type *) D - date (struct minmea_date *) T - time stamp (struct minmea_time *) _ - ignore this field ; - following fields are optional Returns true on success. See library source code for details.

**Native result:** `bool`.

**Call form `minmea_scan`:** variadic arguments require a finite typed specialization

**C implementation:** [minmea.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-88)

Source: [minmea.h:224](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L224) · [minmea.h:238](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_scan](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L238)


<a id="method-capi_268fe564b358c56c"></a>
## `minmea_sentence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `id` | `enum_minmea_sentence_id` | NMEA sentence-kind enumeration whose textual identifier is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * minmea_sentence ( enum minmea_sentence_id id )
```

Get sentence id as string.

**Native result:** `const char *`.

**Call shape [`minmea_sentence`](../geo.lm2#L3821):**

```lm2
geo\minmea\minmea_sentence(input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-370)

Source: [minmea.h:214](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L214) · [minmea.h:217](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_sentence](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L217)


<a id="method-capi_a933f08abb88d77f"></a>
## `minmea_sentence_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |
| `strict` | `native_bool` | True requires a checksum; false permits a sentence without one while still checking any checksum present. † |

**LMX result type:** `enum_minmea_sentence_id`.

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

**Call shape [`minmea_sentence_id`](../geo.lm2#L3847):**

```lm2
geo\minmea\minmea_sentence_id(input_sentence input_strict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-377)

Source: [minmea.h:219](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L219) · [minmea.h:222](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222) · [example.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L21)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_sentence_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L222)


<a id="method-capi_567659d9bef60a12"></a>
## `minmea_talker_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `talker` | `char_array_3_parameter` | Three-byte destination for the two-character talker identifier and terminating zero. † |
| `sentence` | `const_char_ptr` | NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. † |

**LMX result type:** `native_bool`.

```c
bool minmea_talker_id ( char talker [ 3 ] , const char * sentence )
```

Determine talker identifier.

**Native result:** `bool`.

**Call shape [`minmea_talker_id`](../geo.lm2#L3834):**

```lm2
geo\minmea\minmea_talker_id(input_talker input_sentence)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [minmea.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.c&lang=en#line-339)

Source: [minmea.h:209](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L209) · [minmea.h:212](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_talker_id](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L212)


<a id="method-capi_d7ad54cddeb8a504"></a>
## `minmea_tocoord`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_struct_minmea_float` | NMEA latitude or longitude in degrees-and-minutes fixed-point form, to convert to decimal degrees. † |

**LMX result type:** `float`.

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

**Call shape [`minmea_tocoord`](../geo.lm2#L4022):**

```lm2
geo\minmea\minmea_tocoord(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minmea.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-293)

Source: [minmea.h:289](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L289) · [minmea.h:293](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293) · [example.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L34)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_tocoord](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L293)


<a id="method-capi_5c12e8e371fabc52"></a>
## `minmea_tofloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_struct_minmea_float` | Fixed-point value represented by an integer numerator and its scale divisor. † |

**LMX result type:** `float`.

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

**Call shape [`minmea_tofloat`](../geo.lm2#L4028):**

```lm2
geo\minmea\minmea_tofloat(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [minmea.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminmea%2Fminmea.h&lang=en#line-282)

Source: [minmea.h:278](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L278) · [minmea.h:282](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/minmea/example.c#L36)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: NMEA 0183](https://en.wikipedia.org/wiki/NMEA_0183) · [Repository: minmea: minmea_tofloat](https://github.com/kosma/minmea/blob/a8745af0462870c1297fa4b8ee1ce13192485c3c/minmea.h#L282)
