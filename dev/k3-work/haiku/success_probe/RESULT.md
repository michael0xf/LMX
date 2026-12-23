# The book's `success := 1` in user code (haiku, 23 December 2026, for fifth)

Book: html/LMX_semantics.en.md :2974 («For an executing Message, only user code sets `success`. ... `success = 1` is sufficient to stop the
Thread at the end of the turn») and :3055 («A final send followed by user `success := 1` still uses successful-turn publication»).

The program (`success_user.lm2`, the smallest one that writes it; the entry `SuccessProbe\run`):

    SuccessProbe:
        import: @layout
        return: int
        run:
            success := 1
            return: 0

## Translated as a whole (not a walk): generation 3 of the root-turns tree (`rt202311`, the tool's own C and text beside it)

- REFUSED, exit 15. The first lines of the translator:
  - `a form is not written yet: name success`
  - `in SuccessProbe\run`
  - `tool: exit 15`

## Interpreted (the same text with a main: block, through the interpreter check, `success_interp.lm2`)

- The test file is translated (exit 0) and run: `failed 1`, with the interpreter's words:
  - `a write to what is no place of an activation is not interpreted yet`
  - `flow 2`

## So

Neither the translator nor the interpreter has a form for `success := 1` written in user code today: the translator names the form it does not
write yet (`name success`), and the interpreter names the write it does not interpret (`a write to what is no place of an activation`).
A program with `success := 1` therefore has no answer here; the place is not reached by a name.

## Files

- `success_user.lm2`: the program. `success_interp.lm2`: the interpreter text in a test file (made by `make_success_interp.py`).
- `success_probe_run.sh`: translation by the tool beside its own C, build, run, and the interpreter check.
