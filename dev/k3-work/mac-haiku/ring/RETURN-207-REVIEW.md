# Обзор пробы возврата на 207 (только чтение; предсказание, не измерение)

Сделан workflow `return-207-probe-review` (wf_e3e49f37-840) по коммиту d68226d63: две читалки и один проверяющий.
Прогонов не было. Итог: 32 утверждения подтверждены, 3 оспорены, 1 неясно. Полный прогон таблицы на пробе покажет,
какие строки реально покраснеют; опус ждёт красные только в `conversions` и `cast_places`.

## Утверждения (найдено читалками)

- Line 226 adds the status of the address-to-int row: 0 when the row is stored, 1 when it cannot be written. The — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/conversion_table.lm2:226 (commit d68226d63); see also lines`
- On the normal path line 226 adds 0: 'int' is marked before the build is called, and the spelled lookup finds i — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/types.lm2:359, 433, 469, 726-731 (commit d68226d63)`
- A nonzero total stops the arena's type setup. The system step returns 1, start returns that failure, and its c — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/types.lm2:469-470 and 314-315; /Users/mtk0xf/nyahska_planet`
- If line 226 adds 0 while no bare-to-int row was stored, the build and the arena start succeed, but the address — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/conversion_table.lm2:122-126, 139-140, 184-185; /Users/mtk0`
- The test and acceptance evidence pin the row. A self-test expects the bare-to-int row, and the cast_places acc — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/conversion_table.lm2:79-81; /Users/mtk0xf/nyahska_planet/git`
- With the row missing, the program is refused at the first such receiving statement the walk reaches. For the r — `/Users/mtk0xf/nyahska_planet/git/LMX/tools/lmx_dev/acceptance_cases.tsv:361 (origin/main); /Users/mtk0xf/nyahska_planet/`
- Ten lines in walk.lm2 begin their refusal with 'the conversion table has no route from the TYPE'. Only line 74 — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/walk.lm2:1775, 1843, 2705, 6909, 7428, 7666, 7923, 7935, 15`
- A return of a value into an int result reaches the route check at 7428 only when all of these hold: a single-v — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/walk.lm2:7361-7363, 7367-7369, 7375-7377, 7378-7414, 7416-7`
- routed_into decides by the TYPE of the value. An unknown TYPE is admitted. A number goes through the integral  — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/walk.lm2:4222-4370 (4259-4261, 4283-4284, 4302-4340, 4370);`
- The wrapper with the 'routed' label, state_route_to_int, has no caller under lmx-dev/kernel-3/kernel at d68226 — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/kernel/walk.lm2:4166-4179, 4199-4205, 4222 (commit d68226d63)`
- Scope: 768 rows in the origin/main acceptance table; all 768 test files resolve at d68226d63 (lmx-dev/kernel-3 — `/Users/mtk0xf/nyahska_planet/git/LMX/tools/lmx_dev/acceptance_cases.tsv (origin/main)`
- cast_places (exit 0): an address is cast to size_t, and pointers are read into size_t and int places, includin — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/cast_places.lm2:52,64,68,73,76,80,85`
- cast_address_width (exit 0): one address is cast to size_t, int, uchar, ushort, long, ulong, ulonglong and uin — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/cast_address_width.lm2:8-15`
- physical (exit 0): pointers are cast to uintptr_t for alignment checks. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/physical.lm2:120,122`
- c_type_place (exit 0): the address of a C mutex struct is cast to uintptr_t. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/c_type_place.lm2:45`
- walk_check (exit 0): a pointer is cast to size_t and stored into a size_t array. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/walk_check.lm2:49`
- routed_places (exit 0): a pointer is cast to size_t. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/routed_places.lm2:15`
- terra_arena_page_index (exit 0): a page-aligned address is computed from a pointer cast to uintptr_t. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/terra_arena_page_index.lm2:32`
- sljit_wide (exit 0): an address is read as a long and compared with a machine-code result. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/sljit_wide.lm2:580-581`
- interpreter_check (exit 0): the embedded program casts an address to size_t and then reads a pointer into a si — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_check.lm2:341 (text inside a string literal, run`
- interpreter_stopped (exit 0): the address of a pointer is cast to ulonglong and passed to snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_stopped.lm2:37,42 (inner declared at L34)`
- interpreter_bare (exit 0): a method address and a pointer are converted to integers, in the outer program and  — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_bare.lm2:45`
- interpreter_number (exit 0): the address of a method is read as an integer (uintptr_t, and int comparisons) in — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_number.lm2:40,42,44,46,51`
- interpreter_records (exit 0): two pointers and several addresses are converted to uintptr_t and ulonglong. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_records.lm2:27,77 (first and second are :@ point`
- interpreter_reach (exit 0): the addresses of two pointers are cast to ulonglong for the text printed by snprin — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_reach.lm2:27 (first, second are :@ at L12-13)`
- interpreter_zero (exit 0): the addresses of two pointers are cast to ulonglong for snprintf (same pattern as i — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_zero.lm2:27 (first, second are :@ at L12-13)`
- interpreter_index (exit 0): the addresses of two pointers are cast to ulonglong for snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_index.lm2:26 (first, second are :@ at L11-12)`
- interpreter_through (exit 0): the addresses of two pointers are cast to ulonglong for snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_through.lm2:26 (first, second are :@ at L11-12)`
- interpreter_kept (exit 0): the addresses of two pointers are cast to ulonglong for snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_kept.lm2:87 (first, second are :@ at L72-73)`
- interpreter_owner (exit 0): the addresses of two pointers are cast to ulonglong for snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_owner.lm2:62 (first, second are :@ at L47-48)`
- interpreter_parent (exit 0): the addresses of two pointers are cast to ulonglong for snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_parent.lm2:26 (first, second are :@ at L11-12)`
- interpreter_steps (exit 0): the addresses of two pointers are cast to ulonglong for snprintf. — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_steps.lm2:27 (first, second are :@ at L12-13)`
- interpreter_pointers (exit 0): a pointer place declared :@int is cast to uintptr_t and then ulonglong for the  — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/interpreter_pointers.lm2:75 (held is :@int at L70)`
- Borderline, not in the main list: a pointer difference cast to or returned as an integer (q - p, end - text).  — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/family/pointer_family.lm2:310 (exit 0); /Users/mtk0xf/nyahsk`
- Excluded from the main list: pointer null and equality tests cast to int; field or path reads that are not add — `/Users/mtk0xf/nyahska_planet/git/LMX/lmx-dev/kernel-3/tests/prefix_address_path.lm2:16,21; /Users/mtk0xf/nyahska_planet/`
- Dev-only (not counted as main rows): 997 case names occur only in TSV copies under dev/k3-work and are absent  — `/Users/mtk0xf/nyahska_planet/git/LMX/dev/k3-work/coder/tools/lmx_dev/acceptance_cases.tsv; /Users/mtk0xf/nyahska_planet/`

## Проверка

- **wrong**: 1. Scope: 768 acceptance rows; all test files resolve at d68226d63; trees identical to origin/main; 22 main ro — Verified: origin/main tools/lmx_dev/acceptance_cases.tsv has 768 data rows; all 768 test paths resolve at d68226d63 once '../' is normalized against lmx-dev/kernel-3/tests (704 direct, 58 '../programs' rows, 6 '../../lib
- **wrong**: 6. walk_check (exit 0): a pointer is cast to size_t and stored into a size_t array (L49; own is :@KernelArena  — walk_check.lm2:49 is 'stats[14] := (cast: (size_t) own)'. The 'own' in scope is 'own :int' at L30, in group root_path_to_int (L27); L21-22 pass 0 and 1 for it. The method file (L35 to L108) declares no other own. 'own :@
- **unclear**: 26. Dev-only: 997 case names occur only in dev/k3-work TSV copies and are absent from origin/main; 60 carry ad — Verified: all nine named examples exist in dev/k3-work TSVs and are absent from origin/main's table. cast_paren expects exit 7; cast_noparen is refused:15 'not written yet' (dev/k3-work/haiku/cast-cases/rows.tsv). Counts
- **wrong**: 32. Refused at the first such receiving statement; walk.lm2:7428 is the refusal for cast_places.lm2:46; accept — Row 361 text matches: refused:11 '...from the TYPE of the initial value to the declared TYPE p in RefusedPointerLong run'. Those words come from walk.lm2:7923 and 7935 (declaration path), and refuse (4692-4698) records t

Подтверждено: 32 из 36.
