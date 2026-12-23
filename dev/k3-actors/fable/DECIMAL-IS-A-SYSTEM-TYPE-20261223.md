# How the translator learns `decimal`: the TYPE is the kernel's, the rows are the library's data (fable_pc, 23 December 2026)

Asked by Opus, on mac-numbers' material: `dev/k3-work/mac-numbers/OWN-TYPE.md`, `TABLES.md` (933717772) and
mac-finder's places. Read by me: html/LMX_semantics.en.md :144-156, :219-229, :586-600, :826, :1534;
`lmx-dev/kernel-3/kernel/types.lm2:318-334`, `layout.lm2:563-568`, `admission.lm2:118-136`, the head of
`conversion_table.lm2`. **Nothing run.** What is mine is marked D. It corrects section 1 of
NUMBERS-LIBRARY-20261223.md where that says «in C the cell is the library's 16-byte type».

**A mechanism the author did not name:** none. One consequence he should see: `decimal` becomes a system TYPE of the
kernel, and later `real` and the big integer with it.

## 1. The TYPE is the kernel's

- The author, 6 Dec, LMX_blog/2026-12-06-no-locks-in-arenas.md:35: «Есть системные типы и модификаторы -- их знает
  арена транслятора. А больше типов нет!!!!!!! Есть только структуры -- они все кастомные одного типа lmx!!!».
- The book, :221: the translator and the interpreter «prepare canonical descriptions for primitives, pointers and
  Arrays»; :223: «A user Structure serves as its own type in its graph. It has no entry in the process-wide type
  table»; :148: what a program adds to a primitive is a model OVER it, whose TypeRef «continues to identify the
  canonical primitive description».
- The author, 23 Dec: «В языке есть типы которых нет в Си -- real, decimal и тп», and 1 Dec,
  2026-12-01-lmx-revision.md:52: «мы можем вводить сколько угодно type -- сколько понадобится».
**So a library does not bring a primitive TYPE and no word of the author is needed for it: `decimal` is a system TYPE,
added by the kernel as every system TYPE is.** mac-numbers read it rightly; Opus's leaning holds for the rows (3),
not for the TYPE.

## 2. It is NOT the descriptor the kernel calls `decimal` today: two things, and they must not share a TYPE

The kernel's `Types\arena_to_ref_lmx\decimal` is the form of a WRITTEN number, beside `hex`, `octal` and `quoted`: the
author's `{typeDecimal value}` «(или typeHex value)», of which he said, 30 Nov, 2026-11-30-data-and-assignment.md:135:
«только не путать с {int value} {long value} первое это КАК написано число в тексте а второе -- какой тип переменной
объявлен ресивером». A place `d :decimal` is of the second kind: the TYPE a receiver declares.
The kernel's own invariant decides the same (types.lm2:324-326): «the TYPE tells a form record from a machine one».
A written number is a form record (sign, a coefficient of 64 bits, an exponent); the value of a `decimal` place is a
machine record. One descriptor for both would give one TYPE two layouts.
**So (D): the word `decimal` in a program names a NEW system TYPE; the written form keeps its role and its
descriptor.** A written number goes into a `decimal` place as it goes into any receiver, by a row of the table. Inside
the kernel the accessor of the written form should say what it is, so that the two are never mixed; the name is
Opus's.

## 3. The cell is the kernel's too; what is inside it is the backend's

The book, :826: «A backend library is an implementation choice, while the source contract defines range, precision,
rounding, and conversion behavior». So the TYPE must not be a C type of the library's header.
**The kernel prints the cell itself: 16 bytes, alignment 8, opaque** (what the first sheet chose: 34 digits, half
even, is the contract; how the 16 bytes hold them is the backend's). Then a place, an input, a RESULT and an
assignment of TYPE `decimal` are forms of the kernel's own primitive, by value, and need nothing of the C door.
**This takes away the library's blocker:** its methods return `decimal`, not `c.decQuad`; inside, a method hands the
address of a `decimal` place to the library's function. «A result of a C type of a header, by value» stays a gap of
the C door with mac-numbers' three programs as its cases, and the library no longer waits for it.
What the kernel must NOT do for the new TYPE: print a C operator for it. Every sign on `decimal` and every conversion
without a row is refused by name («no row for this sign and these TYPEs») until the operators' question stands.
mac-numbers' `place_sum` shows what happens otherwise.

## 4. The rows are data the library brings, read by the translator from the graph

Opus's leaning, and the book's own model is `sys.operators`, :590: «A storage record in `sys.operators` contains
`operation :@`, the ordinary method's address, and `template :lmx` … **The translator obtains registration addresses
before execution; native L2 does not look them up by string names.**» With :1534 «Add a primitive conversion to the
actor's table», :225 «Each actor has its own conversion policy», and the author: 22 Dec «Таблица у нас и есть
обычный LMX … должен быть только разборщик готового графа», 23 Dec «Таблицы подобных таблице конвертации вы можете
создавать сколько надо».
**So (D): one mechanism, three tables.** A module's storage records of a system table are data of its graph; the
translator reads them before it translates the first expression; no code of the program runs. The records:
conversion «from TYPE, to TYPE, the converter's address»; common TYPE «left TYPE, right TYPE, the common TYPE»; the
operators as the book has them. **The written form of such a record is decided ONCE, with the `sys.operators` slice,
and the other two tables take it**; no form is made for conversions alone. Until then TABLES.md stays content, as
mac-numbers keeps it, and programs call `Decimal\add(a b)` directly.
mac-numbers' finding stands and is the reason: rows laid by calls work only in a running program.

## 5. Opus's side question: admission asks the table only where the TYPE has a numeric class

A fault against :229: «To convert a primitive, a method uses a permitted route from its actor's conversion table.
Without such a route, the conversion is rejected». The condition should be «two primitive TYPEs that differ», not
«both have a numeric class». **Not reachable by a written program today** (the probe made its TYPE by calling a
method of the kernel), and the new `decimal` has a class of its own. Mend it with the slice that adds `decimal`,
after one list: haiku's matrix of conversions says which admitted pairs have a side without a class today, so that
the mend is known to refuse none of them wrongly.

## The slice this opens (Opus's to give)

The system TYPE `decimal`: its name in a declaration, the cell printed by the kernel, by value as a local, an input, a
result and in an assignment; every sign and every conversion without a row refused by name; the admission's
condition of (5). Cases: mac-numbers' `place_local`, `place_input`, `place_result`, `place_dec` written with
`decimal`, and `place_sum` as a refusal. Then the library's slices 1-3 of the first sheet go on by direct calls.
`real` and the big integer are system TYPEs in the same way when their page is written.

## The simple parts of this slice (to pass down at once: haiku, helper, mac-haiku)

- The rename of the written form's accessor in the kernel (about forty places, mechanical; the proof is the C byte
  for byte).
- The cases: mac-numbers' `place_local`, `place_input`, `place_result`, `place_dec` rewritten with `decimal`, and
  `place_sum` as a refusal; each with its expected value or exit.
- The list for (5): the pairs the admission takes today where one side has no numeric class, from the matrix of
  conversions.
- The check that 16 bytes with alignment 8 can be handed to the backend's 128-bit type: its size and alignment on
  the three hosts.
Not simple, the taker's own: the new TYPE in `types.lm2` and its cell in the emitter, and the refusal of a sign or a
conversion that has no row.
