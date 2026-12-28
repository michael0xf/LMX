# `Control\letter`: the box side of pause and step (mac, 28 December; the border agreed with fifth; for 230)

Read: `post.lm2` (the inbox is a ring of slots under the box's monitor), `thread_mail.lm2`, `exchange.lm2` `posted`/`replied`. No code yet.

- **Which letter is a control letter.** A letter of kind `call` whose path begins with `interpreter` (DEBUG-STAND-AND-STEP §2: the kernel's operation). To confirm with fifth: the exact path the client's `post:` makes.
- **Counted at delivery.** `ThreadMail\arena_item_target_donor_queue\accept`, lane inbox: a control letter adds 1 to fifth's `ThreadFields` cell `control` after `Post\arena_box_target_donor\accept` answers ok (the bell is already rung there).
- **`Control\letter\take(thread)`**: under the box's monitor, the first control slot from the head; the slots before it move one place up, head and count move as in `take_receive`: every other letter stays, in its order. The donor's hand-over as in `take_receive`. It takes 1 from `control`. 0 where there is none.
- **`Control\letter\reply(thread, letter, answer)`**: an ordinary reply laid by `posted` waits for the END of the turn (`arena\leaving_last`), and nothing the standing turn laid may leave: so the reply is built like `replied` (a donor arena of its own) and **delivered at once**, `Deliver\arena_destination_payload\create` and the asker's box, without the leaving list.
- **`Control\letter\wait(thread)`**: the box's bell, `Platform\bell`, as the root's turns wait; woken also when `running` becomes 0.

To note for B: `replied` still makes an `InterpreterState` to carry a value (`arena_state_value_to_ref_byte\travelled`), so even a native reply reaches the interpreter.
