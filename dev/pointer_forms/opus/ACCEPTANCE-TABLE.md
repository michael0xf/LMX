# Acceptance of the documented declaration forms (preliminary)

Opus, 1 Dec 2026, FABLE-OPUS-POINTER-FORMS-20261201-01, point 2.

Scope:
- Sources of the forms: docs/spec/TYPE_DECLARATION_FORMS.md sections 1, 2 and 6, and L2 section 18.
- One program per form, in `forms/`, made by `gen_forms.py`.
- What is checked: acceptance only. The expectations of the values are Sonnet's controls, written from the document
  before a run.

Tools:
- clean graph: build2/opus-lw/stage-lw13n/opus-lw13n-graph02/graph_trans-prod.exe `run FILE 1`;
- the same programs on the published pwc02 (build2/opus-pw/stage-pwc02): every answer is identical;
- module translator: dev/leaf_writer/opus/l1/l2_check.sh on stage-lw13n.

Since pwc02 gives every answer identically, none of these refusals is an L1.3 regression. They are the state of the
published kernel.

## Clean graph (builder and interpreter)

| ID | Program (form; `int: done 1` follows) | Answer |
|---|---|---|
| T02 | `@int: left` | accepted |
| T04 | `[]int: values` | accepted |
| T07 | `[]int: values [1 2 3]` | accepted |
| T08 | `[]int: [1 2 3]` | accepted |
| C01 | `@@int: pp` | accepted |
| C02 | `@@@int: ppp` | accepted |
| C03 | `[]@int: pointers` | accepted |
| C05 | `[][]int: plane` | accepted |
| C06 | `[][][]int: arr` | accepted |
| C07 | `[][3]int: plane` | accepted |
| C08 | `[2][5]int: plane` | accepted |
| C11 | `[]@@int: chains` | accepted |
| C13 | `[]@: refs` | accepted |
| D01 | `[](1)int: [1 2 3 4]` | accepted |
| D02 | `@(2)int: ptr_to_ptr` | accepted |
| D03 | `[](1 + 2)int: volume` | accepted |
| D04 | `@(1 + 2)int: ptr3` | accepted |
| D05 | `[]int: sizes [2 2 3 3] ; [](sizes)int: customTypeArray` | accepted |
| D06 | `[](2)@(3)int: pointers` | accepted |
| D08 | `[5]@: voidarray` | accepted |
| D09 | `[](2)@(3): arr` | accepted |
| C04 | `@[]int: arrayPtr` | **build 2** |
| C12 | `@[]@int: pointerArrayPtr` | **build 2** |
| C14 | `@[]Model: modelsPtr` | **build 2** |
| D07 | `@(3)[](2)int: arrayPtr` | **build 2** |
| C10 | `[]@[]int: links` | **run 3** |
| C15 | `int: value 7 ; @int: p1 @value ; @@int: p2 @p1 ; @@@int: p3 @p2` | **run 3** |
| L01 | `@: p 0` (at the root) | **run 4** |
| L05 | `@size_t: count` | **run 3** |
| L06 | `@@: storage` | **run 3** |
| L07 | `@@int: q 0` | **run 3** |
| (earlier) | `int: i 5 ; @int: p @i` in a sub | **run 3** |

Patterns seen:
- every reference-to-Array head `@[`… is refused at build (2);
- a typed reference with an initializer value is refused at run (3): `@int: p @i`, `@@int: q 0`, `@int: p1 @value`;
- `@size_t:` and `@@:` are refused even without a value, while `@int:` and `@@int:` pass.

The Model forms are open; the programs may be wrong.
- T01, T03, T05, T06, C09, L03 and L04 answer `run 3` in every variant I tried:
  - Model as a reference: `@: Model (int: x 1)`;
  - Model as a DATA group field;
  - Model as a root block. A root block is a call, so that variant is wrong by construction.
- How a program names an existing Structure requirement for `@Model:` is for Sonnet to write in the controls.

## Module translator (machine functions, a local of the form)

| ID | Local | Answer |
|---|---|---|
| M01 | `@int: p 0` | accepted |
| M02 | `@@char: names 0` | accepted |
| M03b | `@size_t: count 0` | accepted (M03 used the reserved word `length`) |
| M04 | `@@: storage 0` | accepted |
| M05 | `@: p 0` | accepted |
| M06 | `[4]int: a` | **refused**: "a name glued to a value's index: an occurrence is selected by a path, s\[N]name" |
| M07 | `[2][3]int: plane` | **refused**, the same message |
| M09 | `@[4]int: ap 0` | **refused**, the same message |
| M08 | `[]int: values [1 2 3]` | **refused**: "unsupported body" |
| M10 | `[4]@int: pa` | **refused**: "unsupported body" |

Patterns seen:
- every pointer form of L2 section 18 is accepted in a module;
- sized Array heads `[N]T` are read as a name glued to an index;
- array locals are outside what a machine function body supports today. By Fable's review (95f59495f) there is no
  separate machine subset (L2_spec_ru.md:1148-1152), so these refusals are phase A findings.

The kernel sources use `c.array:` blocks and the postfix `T@:`; the inventory (part B) lists them.
