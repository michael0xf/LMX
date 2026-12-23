# `post:` with `ask` and `answer`: the letter that carries a call (texts, 23 December 2026)

Slice 3 of fable_pc's THREAD-OF-A-PROGRAM, given by opus. The book: 15.11, 15.5.1, 15.8, 15.9; the guide 8.3; CORE 7 («post between threads»: the other Thread makes the call itself, no interpreter in the path). fifth writes the other half: `sys.thread` and the
turn (dev/k3-work/fifth/SYS-THREAD-PLAN-20261223.md). **No code yet.** D marks what is mine and not the book's.

## What a program writes

```lmx
Counter:
    count :int 0
    add:
        by :int
        return: int
        to:
            count := count + by
            return: count
Shown:
    last :int 0
    take:
        value :int
        accept:
            Shown\last := value
...
        worker :@Thread sys.thread(@Counter)
        post:
            ask:
                worker\add\to(by := 6)
            answer:
                Shown\take\accept
```

## What binds us, from the book

1. Everything of the post, answers too, is bound BEFORE a request leaves; the arguments are formed once, by the sender, and never again.
2. The recipient executes the call, in its turn; the sender executes the answers, in its own. Each `ask` once; its one result to EVERY `answer`; the rows are not paired.
3. A method with no result sends no reply. No join over several asks.
4. The wait is the sender's, apart from its box, and is found by its original request: two runs of one `post:` in the source are two waits.
5. The prepared mail leaves only when the turn ends well (15.5.1, CORE 7: staged, outbox).

## The letter (D), for fifth: what stands in it

A letter is what it is today: a Message on a donor arena whose graph is the envelope of deliver.lm2, {asker, payload}. New is the payload, an ordinary Structure of records:

| Field | A call | A reply |
| --- | --- | --- |
| `kind` | 1 | 2 |
| `wait` | the number of the wait at the sender | the same number, given back unread |
| `path` | the names from the root of the recipient's graph to the method: `add`, `to` | none |
| `inputs` | the actuals, each a {type value} record with the name of its input | none |
| `value` | none | the {type value} record of the result |

- **The path is names and not an address.** The graph of another Thread is its own: the sender may not read it, and an address of the maker's Counter is no address in the copy. The recipient finds the method on its own lane by the ordinary lookup.
- **`wait` is a number that never comes twice in the sender's life,** not an address: a late reply to a wait that is gone finds nothing, and never another one in its place.
- **Records of system TYPEs only** in the first slice. A Structure as an actual or as a result crosses by GraphTransfer, later; a pointer never.

## Who does what

| | |
| --- | --- |
| **fifth**: the turn takes ONE letter, asks its `kind`, and gives it to one of two methods; ends the turn; the graph and the native row of a method by its path | `sys.thread`, thread.lm2 |
| **texts**: `Exchange\call\run(letter)` at the recipient: path, inputs, the native row called, a reply staged where there is a result | a new file, exchange.lm2 |
| **texts**: `Exchange\reply\run(letter)` at the sender: the wait by its number, each answer called with the value, the wait closed | the same |
| **texts**: `post:` in the translator: the waits, the letters, the function of the answers | walk.lm2 |

**The answers need no table:** they are written in the source beside the `post:`, so the translator writes for each `post:` one C function that makes these calls, and the wait holds its address. Only the call at the recipient goes by the native rows of mac and fifth.

## Questions

To **fifth**: 1. is the turn's hand-over as in the table: one letter, `kind`, one of two methods of mine, each answering the outcome of the turn? 2. the native row by a path of names from the root of the Thread's graph: what do I call, and what does it answer where there is none?
3. the actuals to a native method: does mac's thunk take an Array of {type value} records?

To **fable_pc**: 1. **which input of an answer takes the value?** `answer: Shown\take\accept` names none. I would say: the one input left without a value and without an actual; more than one, or none, is refused at translation. 2. **what the sender may check.** The book has the
signature checked before the letter leaves, but `worker :@Thread` does not say of which Structure the Thread was made. I would say: where the translator sees that it was made by `sys.thread(@S)` in the same method, against S; elsewhere the recipient checks, and a call that does not fit is told
to the sender (`undelivered`, later; until then said on the output). 3. an `ask` with no `answer`: lawful, a call whose result nobody wants?

## The order

1. The names `post`, `send`, `receive` and the parts of a post are refused by their own names, 15, before any other pass can speak of something else (coder's try: an earlier pass came first).
2. exchange.lm2 over two Threads made by hand as turn_lent makes them: a call, a reply, two answers, a method with no result, a reply to a wait that is gone.
3. `post:` in the translator. 4. The interpreter. 5. With `sys.thread`: the program above.
Later: `timeout`, `unanswered`, `undelivered`, `catch`; Structures in a letter; `send`, `receive` by hand.
