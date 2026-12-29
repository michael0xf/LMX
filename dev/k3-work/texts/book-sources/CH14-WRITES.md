# What chapters 13–15 say of writing into the graph (mac-opus, 29 December 2026; asked by fable_pc for OUTER-PLACE-IN-THE-FRAME)

Lines are those of html/LMX_semantics.ru.md at 29 December, 09:55. Chosen by reading from mac-finder's group B (112 sentences, most of them of other matters).
The author's words of the night of 29 December: «merge и создание актора никак не меняют чистый граф!!! Это операции кадра»; «из кадра ничего не уходит в чистый
граф без явного присваивания»; «Только "\" открывает ворота в чистый граф».

| Line | The sentence | Against his words |
| --- | --- | --- |
| 2467 | a Structure made in a frame, a result of `merge` too, lives as long as the frame; it is lost with the call unless it is written into the graph | agrees |
| 2552, 2597 | the written `copy` / `merge` stays in the graph; a path from outside reads what is written and does not see the result | agrees |
| 2995, 3037 | the written `import`, `copy`, `merge` stay in the graph, their results are not published | agrees |
| 2604 | the mutable source is not retained, and no third copy is made | agrees |
| 2613 | the map of the copy takes no frames of the caller, binds no arguments | agrees |
| 3069–3071 | an actor gets its own copies of what its code names; values of the maker's frame do not go into the copy | agrees; «какими они записаны в графе» |
| 3160 | a letter's root is attached by the program, if it wants it | agrees: an explicit act |
| 2577 | after `copy` a write through `copied\left` changes the shared record, which may stand in the clean graph | an explicit assignment by a path with `\`. **Doubtful: the path begins at a name of the frame, and what changes is the graph.** To be told |
| 2386 | `(d\length)@ := n` changes the real header of S | an explicit assignment through a pointer; the same doubt |
| 2400, 2416 | `sys.changeParent(@Struct, @Parent)` writes the field `parent` of a named Structure | a method that writes into the graph with no assignment. **Doubtful** |
| 3387 | the common rules of assignment let a program replace the Structures of `if`, `for`, `copy`, `merge`, `import` | an explicit assignment |
| 2442 | `:=` in CODE to a plain name writes the place of the frame | agrees |

Origin of the two sentences asked for (mac-finder): 13.1 «Весь путь…» with the kept pointer of a step came whole with 57ee70ed4b (14 December), a new paragraph with
nothing before it; 14.3.3 «Merge копирует весь используемый граф…» stands since the first commit of the book, 1103026c43 (3 December).
