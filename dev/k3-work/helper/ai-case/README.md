# The ai case: `ai_message` (helper, 24 December 2026)

Program: `lmx-dev/kernel-3/programs/ai_message.lm2` (in this folder's tree: `dev/k3-work/helper/lmx-dev/kernel-3/programs/`). Table row: `dev/k3-work/helper/tools/lmx_dev/acceptance_cases.tsv`, last line:

    ai_message  ../programs/ai_message.lm2  AiMessage\run  0  packages: ai; ...

Base: join203 `e5183b3b1`, with the package `lmx-dev/libraries/ai/` (`ai.lm2`, `README.md`) taken from `1b5479bcf` (the author's patch of 24 December).

## Result

- `ai_message`: PASS (exit 0) with the generation-3 tool, on the join203 tree plus the ai package.
- Deliberate break 1 (`field\read` stops refusing a repeated field, `if: result != 0 && result = 0`): FAIL exit 16 (check 4: the reader's answer for a repeated method).
- Deliberate break 2 (a space allowed in the id, `ch != ' '` added to the identifier test): FAIL exit 19 (check 11).
- The breaks are in copies of the tree; the scratch tree and the shared files are unchanged. `ai_breaks.sh` reproduces both.

## What the checks are, and where the expected values come from

| check | exit on red | expected | source |
| --- | --- | --- | --- |
| 1 one good message | 1, 2 | the handler is called once with id `list-1` and method `tools/list`, no tool name; the method answers 7 | README: the handler gets `client`, `arena`, `action`, `id`; the method answers the handler's code. `TEXT_API.md`: `id`, `expression`, `invoke`, `method`. |
| 2 the dump of the permitted node | 3 | the dump is there and reads back (`sys.fromLmx`) into an equal one, whose `invoke` method is the same | `lmx-dev/kernel-3/kernel/sys.lm2`: "the text of a Structure … which fromLmx reads back into an equal one" |
| 3 a good message with arguments | 4–6 | method `tools/call`, name `get_spec_rule`, topic `runtime.text_api`, `max_chars` 8000; the method answers 7 | `TEXT_API.md` (the `rule-1` example): `params: name "get_spec_rule", arguments: topic …, max_chars 8000` |
| 4 a repeated method | 7, 8, 16 | the method answers 9 (the handler refuses), the handler gets no method, and the reader `ai.field\read` answers 0 for the repeated field | README: "Если поле … повторено … результат равен 0" (`field\read`, `field\text`) |
| 5 a repeated id | 9 | 0, the handler is not called | README: exactly one message with an id and an expression |
| 6 two expressions | 10 | 0, the handler is not called | README: one element in `expression` |
| 7 a text cut inside a quoted id | 12, 13 | 0, the handler is not called | README: a text that does not parse answers 0 and calls nothing |
| 8 a text cut at a word that still parses | 14, 15 | the handler is called and refuses (9) | README: the handler checks the operation |
| 9 an id of 32 characters | 17 | 7, the handler is called | README: the id is 1–32 characters |
| 10 an id of 33 characters | 18 | 0, the handler is not called | README: 1–32 |
| 11 an id with a space | 19 | 0, the handler is not called | README: ASCII letters, digits, `-` and `_` only |

Why check 4 reads the reader directly (`buffer[4]`): `ai.invocation\read` and the envelope both check the length of the nodes they read (`length(call) != 1U`, `length(packet) != 2U`, `length(action) != 1U`), so a repeated field is refused by those checks even when the reader's own repeated rule is removed. Only the reader's answer shows the rule itself, so the case reads it. Break 1 is seen only through that flag.

## Issues found while writing the case (for the team)

1. A `return: int` line inside a method body (here, `run:` followed by `return: int`) makes the whole program refuse at start with exit 24 and no text. The program never runs its first statement. `layout_import.lm2` and `array_pointer.lm2` have no such line in their method bodies. A probe that differed only in that line passed (`dbg_import`, `dbg_buffer` passed; `dbg_nested`, `dbg_flat`, `dbg_tick`, `dbg_alloc` failed). The debugging copy is in this folder: `ai_message_debug_exit24.lm2`. The exit code 24 has no message in the harness; a team reader should know it.
2. `ai.message\send` accepts `invo` at the end of a text as a word of the expression (it parses as a bare word). It then reaches the handler, which refuses it (9). The README's "does not parse" is therefore a quoted-string cut, not any cut. Check 7 uses that; check 8 documents the other case.
3. The handler follows `examples/agent.lm2`: `message:` formals in a group, `dispatch:` reading only its own formals and the package's readers, and copying what it keeps into the buffer that `run` gives as `client` (the README says the handler's addresses are valid only until it returns). Its `dispatch` reads no DATA of its owner; the first version did (`seen`, `step`), which made the translator count hidden formals (`method_ref_hidden`). That was the wrong reading of the refusal, and the case is the corrected one.

## What the case does not cover

- The reply with `correlation` (the README's last step of the handler): the case checks only what reaches the handler and what the method answers.
- The `http` side of `agent.lm2`; the request size and the client checks before `ai.message\send`.
