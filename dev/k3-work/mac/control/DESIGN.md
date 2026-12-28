# `Control\letter`: the box side of pause and step (mac, 28 December; the border agreed with fifth; for 230)

Read: `post.lm2` (the inbox is a ring of slots under the box's monitor), `thread_mail.lm2`, `exchange.lm2` `posted`/`replied`. No code yet.

- **Which letter is a control letter** (fable_pc, «Section 5 completed»): an ordinary `post` to the Thread that is to stand, `worker\sys.interpreter(mode := "debug", action := "next")`; a letter of kind `call` whose path is the ONE name `sys.interpreter`, compared by the address of the interned name. With the dot it cannot be a program's method. The actuals are named and are fifth's fields; the reply goes by the ask's `answer` route, by `reply`. The translator's side (the walk's and the interpreter's `post` take this ask without looking for a method) is opus's to assign.
- **Counted at delivery.** `ThreadMail\arena_item_target_donor_queue\accept`, lane inbox: a control letter adds 1 to fifth's `ThreadFields` cell `control` after `Post\arena_box_target_donor\accept` answers ok (the bell is already rung there).
- **`Control\letter\take(thread)`**: under the box's monitor, the first control slot from the head; the slots before it move one place up, head and count move as in `take_receive`: every other letter stays, in its order. The donor's hand-over as in `take_receive`. It takes 1 from `control`. 0 where there is none.
- **`Control\letter\reply(thread, letter, answer)`**: an ordinary reply laid by `posted` waits for the END of the turn (`arena\leaving_last`), and nothing the standing turn laid may leave: so the reply is built like `replied` (a donor arena of its own) and **delivered at once**, `Deliver\arena_destination_payload\create` and the asker's box, without the leaving list.
- **`Control\letter\wait(thread)`**: the box's bell, `Platform\bell`, as the root's turns wait; woken also when `running` becomes 0.

To note for B: `replied` still makes an `InterpreterState` to carry a value (`arena_state_value_to_ref_byte\travelled`), so even a native reply reaches the interpreter.

## Agreed with fifth (28 December)

`Control\letter\take(thread) : @KernelLmx` and `Control\letter\wait(thread)` (group `letter`, input thread); `Control\letter_answer\reply(thread letter answer)` (a group of its own). `ThreadFields\control :@int` is fifth's (message.lm2): I add at delivery and take away in `take`; fifth only loads it. `take` returns a Structure whose cells are the call's fields as written, each named: `action`, and for a write `stand`, `call`, `place`, `seen`, `value` (each a field of one cell). fifth reads nothing of the path. The client's spelling is answered above.
