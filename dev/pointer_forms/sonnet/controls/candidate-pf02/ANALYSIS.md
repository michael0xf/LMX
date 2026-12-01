# pf02 differences by cause (78)

Read from RESULTS.md and the logs; a cause is the first thing that stops the program, so a later one can show
after it. The refusal controls that read `ok` here (L04_refusal, G2, G4, G5, G7, G9, G11) stop for one of these
causes, not by admission: they measure nothing yet.

## A. literal rank `[](k)` lost its element -- builder defect of 9a3673acb, fixed

Owner: mine, done. 8: D01_accept, D06_accept, D06_same_type, D07_accept, D07_same_type, D09_accept, D09_same_type, E2_same_type

## B1. a head with a program-name base read as a selector and refused (answer 2) -- builder defect, fixed; then B2

Owner: mine, done. 9: C14_accept, C14_absent, Q01_accept, Q01_absent, Q01_same_type, Q02_accept, Q02_absent, Q02_same_type, Q_order

## B2. program-name base: nothing composes the TypeRef from the written head (design 4.3) -- NOT in s5

Owner: to assign. 14: T01_accept, T01_absent, T01_assign, T03_accept, T03_absent, T05_accept, T05_identity, T06_accept, C09_accept, C09_absent, L03_null, L04_target, E3_same_type, G3_admits

## C. an Array declared without a value, or a ready empty one, compared with nil (run 4) -- NOT in s5

Owner: interpreter. 15: T04_absent, S1_empty, C03_absent, C05_absent, C06_absent, C07_absent, C08_absent, C10_absent, C11_absent, C13_absent, D08_absent, Z01_absent, Z02_empty, Z03_empty, Z04_empty

## D. a pointer without a value or with a literal one -- s5 pointer leaves AND the `nil` word (NIL-ITEM.md): these programs compare with `nil`, which no tree has yet

Owner: s5. 12: T02_absent, T02_assign, S1_null, C01_absent, C02_absent, C04_absent, C12_absent, L08_absent, L01_null, L07_null, L05_absent, L06_absent

## E. a typed pointer with a computed value (`@int: p @i`) -- s5 declaration records and their run

Owner: s5 + helper. 6: C04_address, C15_accept, C15_read, C15_write, L10_address, G8_admits

## F. a comparison of `typeof` (run 5) -- NOT in s5 beyond the description the record carries

Owner: to assign. 10: C_order, D02_same_type, D03_same_type, D04_same_type, D05_same_type, Z01_same_type, Z01_open, E1_same_type, E4_same_type, E5_order

## G. an Array value assigned into an Array place (run 4): no admission there -- NOT in s5; `lmx_types_admits` is ready for it

Owner: interpreter. 4: G1_admits, G1_keeps, G6_admits, G10_admits
