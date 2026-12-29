# Two-modifiers against the immutable-in-CODE form (mac-haiku, 30 December 2026; form: dev/k3-work/mac-sonnet/immutable-in-code/FORM.md, main e84e8da8e0)

- The table has no pointer targets, so the refusal of a DECLARATION (form section 1, "refers to what is not immutable") does not arise in it.
  Its pointer-free cases are unchanged.
- Integer cases with `const:` and `immutable:` (pairs, DATA and CODE): read 5, write refused. Form rows 1, 4 and 5 agree:
  `immutable: n :int 5` refuses `n := 6`; `const` refuses a write to the binding.
- Single `immutable:` in CODE (16 cases added on mac-sonnet's request): read 5, write refused, as form row 1.
  Today's tool refuses the single `immutable:` in a body as a call (form section "Now"): the answer recorded in RESULTS.txt is that refusal.
- Single `independent:` in CODE: the book (9.3.3) gives write 6, since independent protects nothing; the form's section 6 says `independent:`
  in a body is NOT in this stage. The answer recorded is the one the tool gives; a refusal there is the stage's own.
