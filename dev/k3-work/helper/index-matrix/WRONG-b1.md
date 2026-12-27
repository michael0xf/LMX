# Index matrix, batch 1 (bare `@` over [6]int): the WRONG rows

Rows: 24; right: 4; WRONG: 20.
The rule (opus, 27 December): for a bare `@` over an Array, a refusal at translation or a stop by words with exit 16 is right;
a value, a fall (a core dump), or C that does not build is WRONG. Where a fall printed words first, the words are on the case run.err.

## ix_bare_int6_beyond_last

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        got :int p[5]\x
        if: got != 0
            return: 1
        return: 0
```

## ix_bare_int6_beyond_length

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        got :int p[6]\x
        if: got != 0
            return: 1
        return: 0
```

## ix_bare_int6_beyond_minus1

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        got :int p[-1]\x
        if: got != 0
            return: 1
        return: 0
```

## ix_bare_int6_beyond_zero

Verdict: WRONG. Observed: FAIL exit 139, expected 0. (exit 139: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        got :int p[0]\x
        if: got != 0
            return: 1
        return: 0
```

## ix_bare_int6_write_address_last

Verdict: WRONG. Observed: PASS. (silent accept: ran and returned 0)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[5] := @values
        return: 0
```

## ix_bare_int6_write_address_length

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[6] := @values
        return: 0
```

## ix_bare_int6_write_address_minus1

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[-1] := @values
        return: 0
```

## ix_bare_int6_write_address_zero

Verdict: WRONG. Observed: PASS. (silent accept: ran and returned 0)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[0] := @values
        return: 0
```

## ix_bare_int6_write_double_last

Verdict: WRONG. Observed: TCC /tmp/k3-coder-ix/out/ix_bare_int6_write_double_last/product/lmx.c:165560: error: cannot convert 'long double' to 'void *'. (C does not build)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[5] := 2.5
        return: 0
```

## ix_bare_int6_write_double_length

Verdict: WRONG. Observed: TCC /tmp/k3-coder-ix/out/ix_bare_int6_write_double_length/product/lmx.c:165560: error: cannot convert 'long double' to 'void *'. (C does not build)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[6] := 2.5
        return: 0
```

## ix_bare_int6_write_double_minus1

Verdict: WRONG. Observed: TCC /tmp/k3-coder-ix/out/ix_bare_int6_write_double_minus1/product/lmx.c:165560: error: cannot convert 'long double' to 'void *'. (C does not build)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[-1] := 2.5
        return: 0
```

## ix_bare_int6_write_double_zero

Verdict: WRONG. Observed: TCC /tmp/k3-coder-ix/out/ix_bare_int6_write_double_zero/product/lmx.c:165560: error: cannot convert 'long double' to 'void *'. (C does not build)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[0] := 2.5
        return: 0
```

## ix_bare_int6_write_int_last

Verdict: WRONG. Observed: PASS. (silent accept: ran and returned 0)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[5] := 7
        return: 0
```

## ix_bare_int6_write_int_length

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[6] := 7
        return: 0
```

## ix_bare_int6_write_int_minus1

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[-1] := 7
        return: 0
```

## ix_bare_int6_write_int_zero

Verdict: WRONG. Observed: PASS. (silent accept: ran and returned 0)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[0] := 7
        return: 0
```

## ix_bare_int6_write_text_last

Verdict: WRONG. Observed: PASS. (silent accept: ran and returned 0)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[5] := "xy"
        return: 0
```

## ix_bare_int6_write_text_length

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[6] := "xy"
        return: 0
```

## ix_bare_int6_write_text_minus1

Verdict: WRONG. Observed: FAIL exit 134, expected 0. (exit 134: a core dump or another exit, not the stop 16)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[-1] := "xy"
        return: 0
```

## ix_bare_int6_write_text_zero

Verdict: WRONG. Observed: PASS. (silent accept: ran and returned 0)

```
Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :@ @values
        p[0] := "xy"
        return: 0
```

