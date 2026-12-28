# two `return:` in one group (haiku, 27 Dec 2026; opus's task, section 74 of WALK-NOTES-20261222)

Read only, in C:/Nyasha_Planet/worktrees/join228 (never written):

- `Walk\state_group_to_int\declares_result` (walk.lm2, the definition near line 27856): answers 1 at the first DATA field named `return`
  of a group, and so says nothing about how many there are.
- `Walk\state_group_to_ref_lmx\result` (walk.lm2, the definition near line 27875): loops over the group's slots; for the first
  `return` field it reads the TYPE (`Walk\state_slot_origin_to_ref_lmx\head`) and returns it. A second `return` field is never looked at:
  today two lines silently give the TYPE of the first one. This is the silent case of the rule.
- Where a refusal of a TYPE gets its words: the walk sets `state\stepped` to a code (`stepped_group` at line 11447, `stepped_result` at
  line 11554, `stepped_word`, `stepped_kept`, `stepped_bare`, `stepped_own`, `stepped_before` elsewhere). The code becomes a refusal text
  in a place I have not found yet. Walk's texts come from `Walk\state_text_text_to_ref_lmx\library(state "<library>" "<key>")`
  (lines 3555, 4386 show `"Arrays"` and `"refused_destination_source_to_int"`). The new words need a key in such a library, and the line
  numbers of the two returns must be printed: a number must be written in words through the existing text writers.

Item 4 (the two kernel files with a repeated line):

- programs/root_own_local.lm2: group `RootOwnLocal` has `return: int` at lines 5 and 30, both at the group's DATA level (4 spaces).
  The second line is never read today, so removing it keeps the current behaviour. As written, the new rule would refuse the file.
- tests/package_file_root.lm2: group `PackageFileRoot` has `return: int` at lines 4 and 10, both at DATA level. The same: the second
  line is never read today; removing it keeps the behaviour. The `both` group inside has its own `return: int` (line 7): another group's.

Open before the script can write anything: the words mechanism (which library, which key, how a line number is written). The dry-run
script apply.py only checks the anchors; it writes nothing.
