# signed_numbers and fold_bases translated on Windows (haiku, 23 December 2026, for opus and mac-opus)

Correction of the first version of this note: the first Windows products were made by a walk, not by a whole translation. The translator looks
beside its own executable for its C and its text (`<name>.c`, `<name>.lmx`); the first Windows folder had only the text, so the translator said
`every method is walked, for: the program has no C and text of its own beside it` and wrote what the program reaches (822 KB, 87 text blocks). The
Linux tool had both beside it and took the kernel's C whole (3.1 MB, 294 text blocks). Both numbers were the walk and the whole, not the platforms.

## Commands (same recipe, same sources: recipe.lm2 with `components: kernel` and `program: test`; program.lm2, kernel/ and test/ compared byte for byte)

- Linux: `/tmp/k3-coder-fast-j156/generations/b/3/lmx <sources>/recipe.lm2 <sources> <sources>/program.lm2 <product>` in WSL. The tool's folder
  `generations/b/3/` holds `lmx` (the binary) with `lmx.c` and `lmx.lmx` beside it (the acceptance's own product).
- Windows: `lmx.exe <win sources>/recipe.lm2 <win sources> <win sources>/program.lm2 <win product>`, in a folder that holds `lmx.exe` (the win32
  build of that same `lmx.c`, `win_tool_build.sh`) and beside it `lmx.c` and `lmx.lmx`, both byte-equal to the generation's files.

## Result (with its own C and text beside the Windows tool; the translation takes the kernel's C whole, 4 s)

The Windows products differ from the Linux products in these lines only (`win_compare_product.sh` and the diffs):

| case | the lines | Linux | Windows |
|---|---|---|---|
| signed_numbers | text (lmx.lmx) line 40564 | `least_long :long -9223372036854775808` | `least_long :long 0` |
| signed_numbers | C line 63217 | `long least_long = (-9223372036854775807L - 1);` | `long least_long = 0;` |
| signed_numbers | C line 63222 | `... + 9223372036854775807L) != -1L)` | `... + 9223372036854775807LL) != -1)` |
| fold_bases | text (lmx.lmx) line 40530 | `e :longlong -1,` | `e :longlong 4294967295,` |
| fold_bases | C line 63168 | `long long e = -1LL;` | `long long e = 4294967295LL;` |
| both | C line 2 | `/* text 3311659 019755cd90822889 671 */` (signed) / `3310688 cb62730fc81e6f3f` (fold) | the Windows text's size and hash |

Everything else is byte for byte the same: signed_numbers differs in 6 lines of the C and 2 of the text; fold_bases in 4 lines of the C and 2 of
the text. The differing values are the two literals of the translator's host: on Windows the translator reads `-9223372036854775808` as 0 and `-1`
of a longlong as 4294967295 (a 4-byte long), and it writes the suffix of 9223372036854775807 as `LL` there.

Files: the Windows products are in the scratch folders (`case-<case>/product-win2`); the Linux products are the j156 acceptance's `product/`.
No binaries are kept in this folder.
