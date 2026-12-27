# A direct call of a method of another owner is no border for a failure (mac-opus, 27 December 2026)

For kernel 228, over the stack 85046f0b0 (it needs `../owner-record`). Found by `opus` with the row `finally_records` of `mac-sonnet`.

A stranger that calls a method of an owner went through the entry of the method, `<group>_lm_entry`. The entry makes the places of the owner and links their records; and it puts the landing of a leap to nothing, because an address may be called by C or by the kernel, and no leap may pass their frames. So a failure below a direct call found no landing: under a `catch: interpreter:` the program was aborted, 134. 227 refused such a call by words.

Now there are two functions, written by one text:

- `<group>_lm_entry`, for an address: the border stays;
- `<group>_lm_called`, for a call written in the program: the places and the records, and no border. After a leap the guard above gives the top of the records back, as it did.

A method that is only called has no entry any more, and one whose address alone is taken has no second function.

The call straight under the catch, `x := Box\outer\broken(1)` beside `catch: interpreter:`, is refused as before, by words that are true now: «a method called from outside its owner stands itself under `catch: interpreter`; call it from a method of your own, and that one under the catch». To be written for 229.

Rows ACCEPTANCE-ROWS.tsv: six.

PROVED on the Mac, 27 December: generations equal, C 91c069fae6a35d2a; own rows 6 of 6, owner-record 21 of 21, need-shadow, pointer-input and assembly-refusal 5 of 5 each; the forms of Mix 70.69 thousand million instructions (70.47 without the part), their run answers 0; 207 neighbour rows with no difference but the two of ../owner-record/ACCEPTANCE-CHANGED.tsv. `finally_records` was not asked: the folder has no `finally:`.
