# What keeps the turn's kernel methods from being free of the graph (mac, 27 December 2026; over join227)

**How this was found.** The translator marks a method of the kernel free when neither it nor anything it calls reads the graph. A probe translator (the base of 228: d52cb02c7 with `opus/join227/join227.patch`; generations equal) printed, while translating the kernel, every method with a read of its own and every call of an asking method. So the paths below are the translator's own, all of them, not a reading by hand.

**The whole kernel** has 66 methods with a read of their own. From the ten methods that the turn of a program with letters calls, 437 asking methods are reached.

**Almost all of it goes through the interpreter.** The edges into it from outside: `Exchange` (`arena_method_inputs_value_words`, `arena_method_to_int_returns_add`, `arena_state_value_to_ref_byte_t`), `Door` (`arena_name_group_method_ran`, `state_name_value_said`), five of `InterpreterPost`. With those edges cut (that is point 2 of B, the incoming call by machine code) this is what is left:

| Method of the turn | Reads left, with the interpreter cut |
| --- | --- |
| `Exchange\post_names_actuals\formed`, `post_to…`, `post_lmx\formed`, `call\run`, `reply\run` | `Thread\item_to_ref_lmx\graph` only |
| `Thread\item_to_ref_lmx\graph` | itself |
| `Thread\made_to_ref_lmx\of` | itself, `item_to_ref_lmx\graph`, `arena_graph_body\row`, `item_entry\dispatch` |
| `Stub\begin\run` | itself |
| `Stub\finish\run` | `Thread\arena_graph_body\row`, `item_entry\dispatch` (by `Settle`, `Manager`, the thread's tick) |
| `Stub\again\turn` | itself, four of `Door`, `item_to_ref_lmx\graph` |

**What each of these reads** (the lines are of join227):
- `thread.lm2:113` `item_to_ref_lmx\graph`: `fields\graph`, the Thread's own graph, returned.
- `thread.lm2:41` `made_to_ref_lmx\of`: `own\program_graph := arena\program_graph`, handed to the new arena.
- `thread.lm2:982` `item_entry\dispatch`: `fields\graph` of the Thread it runs.
- `stub.lm2:402` `begin\run`: `arena\program_graph := root`: a **write**, marked by the field's name.
- `Thread\arena_graph_body\row` (`graph`), `Stub\again\turn` and the four of `Door` (their C takes the graph): not yet read line by line.

None of these, by the lines read, names the graph of the kernel: each takes the graph of its Thread or arena, which in an own product is the product's. **Not yet proved:** that nothing done with that pointer looks for a kernel cell; that is the next step, at these nine or ten places.

**So the order for B:** (1) the incoming call by machine code, with no edge to the interpreter; (2) the judge takes these places as reads of the Thread's own graph.

## The places, read by their text (join227)

| Place | What it does with the pointer | Looks for a cell of the kernel? |
| --- | --- | --- |
| `Thread\item_to_ref_lmx\graph` (thread.lm2:113) | returns the Thread's own graph | no: what its callers do is below |
| `Exchange\arena_root_path\method` (a caller of it, in every letter) | **walks from the root by the NAMES of the letter's path** | **yes, where the path names a cell of the kernel**: that is the one real case. Own only when every `post:` target is a method of the program, which the translator sees; finder's late refusals are the others |
| `Thread\made_to_ref_lmx\of` (:41) | copies `program_graph`, copies the graph, puts a row for the body, finds `main` | no name of the kernel; `main` is asked through `InterpreterPost` (thread.lm2:56), which is the incoming-call edge to cut |
| `Thread\item_entry\dispatch` (:982, :1013) | calls the body by the row of this graph, hands it `parent(graph)` | no: the row is found by the node, not by a name |
| `Calls\arena_graph_body\row` | a table of the arena keyed by the graph node | no |
| `Stub\begin\run` (stub.lm2:402) | writes `program_graph` | no read: marked by the field's name only (opus: let the judge ask the place) |
| `Stub\again\turn`, four of `Door` | `Door\item_to_int\turned` returns at `arena\door = 0`; the door is opened only by door.lm2:22 and :39 | dead in a program without `sys.door`; with it, the door reads a text of LMX and evaluates it: **keep such a program whole** |

So two conditions of the judge, both seen at translation: every `post:` target is a method of the program; no `sys.door`. Under them these places read only the Thread's own graph. **`parent(graph)`, the last open point, read:** the body installed for a Thread of `sys.thread` is `Thread\arena_lexical_result\letters` (thread.lm2:50), and it does not use its `lexical` argument at all, so what it is handed is not climbed. The other bodies (`Interpreter`'s and `ParserService`'s `serve`, `Deliver`'s `run`) come only with those features, which an own product without them does not reach.

## The condition of opus for the incoming call (27 December, by coder)

A `post:` whose target is known at the build has the TYPE of each actual and of each input known. Same TYPE: the call goes by the methods of B (and coder's `Calls\arena_formals_count_actuals_codes_to_int\placed`, `arena_type_answered_value_to_int\read`, main 8bcec1506), without the interpreter. Another TYPE: the translator writes the conversion at the actual, as for a direct call, and then the TYPEs are the same; where it cannot, the program keeps the interpreter, as today. **Never a refusal instead of an answer.** «own» is judged by mac.
