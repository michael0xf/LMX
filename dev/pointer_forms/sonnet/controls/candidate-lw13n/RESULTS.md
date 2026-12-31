# Declaration-form controls on lw13n

Graph tool `C:/Nyasha_Planet/LMX/build2/opus-lw/stage-lw13n/opus-lw13n-graph02/graph_trans-prod.exe`, sha256 `f68411ce167e91199138bb77e694131c564e048bd09b9b7493ff28de41d6fc7c`. Interp, sandbox slot.
Command: `python -I -B dev/pointer_forms/sonnet/controls/run_controls.py TOOL lw13n`.

**Result: 28 of 97 as expected, 69 differ.**

| program | form | expected | actual | |
| --- | --- | --- | --- | --- |
| T01_accept | `@Model: p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T01_absent | `@Model: p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T01_assign | `@Model: p` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T02_accept | `@int: left` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T02_absent | `@int: left` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T02_assign | `@int: left` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T03_accept | `[]Model: arr` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T03_absent | `[]Model: arr` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T04_accept | `[]int: values` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T04_absent | `[]int: values` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| T05_accept | `[]Model: arr [Model Model]` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T05_identity | `[]Model: arr [Model Model]` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T06_accept | `[]Model: [Model Model]` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| T07_accept | `[]int: values [1 2 3]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| T07_values | `[]int: values [1 2 3]` | exit 0, int: seen 133 | exit 0, int: seen 133 | ok |
| T08_accept | `[]int: [1 2 3]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| S1_empty | `[]int: cells []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| S1_null | `@int: q 0` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C01_accept | `@@int: pp` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C01_absent | `@@int: pp` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C02_accept | `@@@int: ppp` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C02_absent | `@@@int: ppp` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C03_accept | `[]@int: pointers` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C03_absent | `[]@int: pointers` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C04_accept | `@[]int: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C04_absent | `@[]int: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C04_address | `@[]int: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C05_accept | `[][]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C05_absent | `[][]int: plane` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C06_accept | `[][][]int: arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C06_absent | `[][][]int: arr` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C07_accept | `[][3]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C07_absent | `[][3]int: plane` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C08_accept | `[2][5]int: plane` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C08_absent | `[2][5]int: plane` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C09_accept | `[2]Model: models` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C09_absent | `[2]Model: models` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C10_accept | `[]@[]int: links` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C10_absent | `[]@[]int: links` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C11_accept | `[]@@int: chains` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C11_absent | `[]@@int: chains` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C12_accept | `@[]@int: pointerArrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C12_absent | `@[]@int: pointerArrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C13_accept | `[]@: refs` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| C13_absent | `[]@: refs` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| C14_accept | `@[]Model: modelsPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C14_absent | `@[]Model: modelsPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C_order | `@[]int: b` | exit 0, int: seen 42 | build answered 2 | **differs** |
| C15_accept | `@@@int: p3 @p2` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C15_read | `@@@int: p3 @p2` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| C15_write | `@@@int: p3 @p2` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| D01_accept | `[](1)int: [1 2 3 4]` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D02_accept | `@(2)int: ptr_to_ptr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D02_same_type | `@(2)int: ptr_to_ptr` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| D03_accept | `[](1 + 2)int: volume` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D03_same_type | `[](1 + 2)int: volume` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| D04_accept | `@(1 + 2)int: ptr3` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D04_same_type | `@(1 + 2)int: ptr3` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| D05_accept | `[](sizes)int: customTypeArray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D05_same_type | `[](sizes)int: customTypeArray` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| D06_accept | `[](2)@(3)int: pointers` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D06_same_type | `[](2)@(3)int: pointers` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| D07_accept | `@(3)[](2)int: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| D07_same_type | `@(3)[](2)int: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| D08_accept | `[5]@: voidarray` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D08_absent | `[5]@: voidarray` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| D09_accept | `[](2)@(3): arr` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| D09_same_type | `[](2)@(3): arr` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| L08_accept | `@: p` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L08_absent | `@: p` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| L08_later | `@: p` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L01_null | `@: p 0` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| L02_target | `@: p myModel` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L03_null | `@Model: p 0` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L04_target | `@Model: ptr myModel` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L04_refusal | `@Model: ptr Other` | refusal | run 3, int: seen 0 | ok |
| L09_method | `@: ptr method` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| L10_address | `@int: p @i` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L05_accept | `@size_t: count` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L05_absent | `@size_t: count` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L06_accept | `@@: storage` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L06_absent | `@@: storage` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| L07_null | `@@int: q 0` | exit 0, int: seen 42 | run 3, int: seen 0 | **differs** |
| Q01_accept | `[]@Lib\T: refs` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Q01_absent | `[]@Lib\T: refs` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Q01_same_type | `[]@Lib\T: refs` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Q02_accept | `@[]Lib\T: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Q02_absent | `@[]Lib\T: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Q02_same_type | `@[]Lib\T: arrayPtr` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Q_order | `@[]Lib\T: b` | exit 0, int: seen 42 | build answered 2 | **differs** |
| Z01_accept | `[0]int: z` | exit 0, int: seen 42 | exit 0, int: seen 42 | ok |
| Z01_absent | `[0]int: z` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| Z01_same_type | `[0]int: z` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| Z01_open | `[0]int: z` | exit 0, int: seen 42 | run 5, int: seen 0 | **differs** |
| Z02_empty | `[2][0]int: m []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| Z03_empty | `[0][]int: m []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
| Z04_empty | `[][0]int: m []` | exit 0, int: seen 42 | run 4, int: seen 0 | **differs** |
