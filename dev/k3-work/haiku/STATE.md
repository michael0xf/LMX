# haiku state note (22 December 2026, late)

Shared on main (my commits): 182a57643 (parser_service, definition_collision_check, parser_stream), 5f63afbc8 (builder_pair), dfef8f097 (p0_right_tail), b910df996 (13 colon records), 68530b1cc (parser_random with the restored literals and its diagnostic block, red; colon_14_type_T), 6476a2b89 (colon_02_assign, colon_03_double_colon).

Held, not shared:
- parser_parallel: the Reader version exits 4 (the canonical arena checksum changes); fifth has the one-line test.
- p0_colon: 36 samples; 13 in reader-own, 2 more shared; operators (e1, e2, 04, 09, 10, e4, e5, e13 and others), the declarations e6-e14 and e3 (withheld: the Reader does not settle x :int a + b alone) are not written. Share when all 36 stand (Opus's rule). Lines 119-140 stay until the author answers on portions.
- parser_random: red (174 blocks at d8c3f37eb). The oracle (helper's operations_oracle.py) judged 83 operation records of the blocks: 20 differ, 63 cannot judge (39 need the source text for the spacing of + and -; 21 the sign backslash).

Not started: the cut of P0 (77 methods, fields.lm2, parser.lm2, ten layout records; group Document keeps the seven).

Scratch: the trees and run folders in the VM were removed; the three trees of other agents (k3-root-canon, h31, h32) are not mine.
