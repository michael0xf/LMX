# haiku state note (21-22 December 2026)

Shared on main: 182a57643 (parser_service, definition_collision_check, parser_stream), 5f63afbc8 (builder_pair), dfef8f097 (p0_right_tail), b910df996 (13 colon records in reader-own-reference.txt), 4c994ba97 (parser_set).

Held, not shared: parser_parallel (its Reader version exits 4: the canonical arena checksum changes; fifth has it); p0_colon (the operators and declarations by hand are not written yet; lines 119-140 wait for the author); parser_random (see parser_random/; the operations and the numerals are not compared; fifth's oracle and helper's operations_oracle.py are to read the blocks).

Tools: the kernel's fast check on a scratch tree of the shared tool's commit (run folders /tmp/k3-coder-fast-haiku-*; my scratch trees in the VM are removed when read). Lock and memory checked hourly (coord-log.md in scratch).

Next (if the budget allows): the hand-written expectations of p0_colon's operators (about a dozen); then the P0 cut, prepared, not merged (77 methods, fields.lm2, parser.lm2, ten layout records; the group Document keeps the seven).
