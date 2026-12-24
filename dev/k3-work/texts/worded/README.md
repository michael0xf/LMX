# A value is read by the TYPE it is given (24 December 2026)

Over ../alias: `apply.py KERNELFOLDER`, interpreter.lm2.

Astra's second review: under AddressSanitizer the interpreter reads beyond an allocated area in `Records\value\type_of`. `state_type_record_value_to_int\loaded` is given the TYPE of the bytes and yet looked at the word before them, to guess whether they are a record with the word of its TYPE. What machine code answered lies in an area of its own with nothing before it; the first element of an Array has someone else's memory there.

Now a TYPE that is given means bytes with nothing before them; 0 means that the word of the TYPE stands before the record, and is read. No word is looked for elsewhere.

**How it is seen.** The test interpreter_live runs a method of the program's own graph with two actuals, by its machine code. It answers 0 before and after: the fault shows only where memory is guarded. On macOS: `MALLOC_PROTECT_BEFORE=1 DYLD_INSERT_LIBRARIES=/usr/lib/libgmalloc.dylib`; on Linux `-fsanitize=address`. The kernel before ends there by a signal.

**All the tests of the interpreter under guarded memory** (macOS, Apple's guarded malloc, before and behind every area, built by clang -O0): 22 of 22 clean, the three of `decimal` with their package among them. What this sees: areas of `malloc` and `calloc`. What it does not see: a read from one record of an arena into another, for an arena is one area, and memory of the C stack.
