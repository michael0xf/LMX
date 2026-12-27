# slot-type (mac-sonnet, 27 December 2026): for opus, 226. `type(S\x)` as a value reads the record that now stands in the slot

`python3 -I apply.py KERNELFOLDER`. walk.lm2, interpreter.lm2. BASE: kernel 224 (a705e6c4e); lays on 225 (677f60eed), after satisfies too.

- walk.lm2: `type(x)` of a path to a field that is no Array reads the TYPE of the record at run (the word before it); it was refused. Where a TYPE is
  needed to translate, the declared TYPE stands as before.
- interpreter.lm2: the group head of a raw view, `@[]@: a := @x, b := @y`, was refused as a call; it is typed now as the pointer to an open Array of
  addresses, so `target[0] := source[0]` runs.

Books s2177/05a and 05b give 17 and 7, compiled and interpreted.

Checked over 224 on the Mac: generations equal, interpreter check failed 0; main's own C written by the tool with this folder is byte for byte the same
(MAIN SAME), so the kernel's C grows in no place (astra_mcp was not built); 63 rows around type() and views, where 15 do not give the expected exit
through the interpreter and give the same without this folder.
