# Probe f5_p115a (mac-haiku, 27 December 2026)

Not a coverage row. It checks one fact under the defect of `f5_c115a`: the `size_t` value `a`, obtained by casting the pointer `dp` (to the double `d`), is nonzero.

- Program: `programs/f5_p115a.lm2`; twin `twins/f5_p115a.lm3`; expectation `EXPECTED.tsv` (1 means `a != 0`).
- Result on kernel 227, both roads: translator 1, interpreter 1 (`rows-227-27dec-probe115.tsv`).
- The probe does not show that `a` equals the address of `d`; it shows that the value is nonzero. The defect report reads the cast as the stored address of `dp`, which the probe does not prove.
