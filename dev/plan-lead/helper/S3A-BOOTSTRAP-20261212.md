# S3A-BOOTSTRAP — the crash of the intern template clause: the full diagnosis for the lead (12 December 2026)

**CLOSED 12 December, the lead's diagnosis on Windows: NOT a translator fault.** The cause was kernel code: the
writer of a type row (`link`) wrote seven fields of the nine-slot record and the writer of the family records
(`fill`) seven of the nine — the `template` and `rank` slots of S3a held what the allocator had left (0xbaadf00d
on Windows, 0 on Linux), and the read of the field dereferences the slot content (the slot holds an @ record; the
second dereference unwraps it), so a garbage or null slot content crashed the scan. Fixed in S3a by kernel code:
`link` takes the template as its eighth input and writes `template` and `rank`, `fill` writes them 0, and the
clause of the template identity is the plain compare in the scan (the S3a commit `433cd6a0e` on `wip/helper-s3a`, after `4b1fb8245`; binding,
static and binding_draft green; the section 8 receipts below stand as the record of the wrong trail). The class of
REPORT-S5A section 9 item 4 ("the bootstrap flow fragility") is struck as false: both crashes it cited were
faults of kernel code read through the wrong glass — the lower_draft segfault was the holder of a step taken as
the slot (S5a-2 F1), this one the unwritten fields. **A row whose writer forgets a field can be caught at the
writer**: the length of the record is known (`sizeof(KernelTypeFields) / sizeof(@)`), and a count of the fields
the writer wrote against it is a mechanical check at every write site — it stays a code-review discipline for
now, not a run-time matter.


The fault: the template-equality clause of the intern row scan (REPORT-S3A §1.8.5) cannot be lowered by the
Python bootstrap — every spelling of it crashes the compiled program at run time with SIGSEGV inside the
generated C of the intern method `body_l_Types_arena_family_bytes_alignment_target_sha_9a840c546c42`
(types.lm2, `Types\arena_family_bytes_alignment_target_shape_requirements_template\canonical\intern`).
The kernel design is not in question; the clause is inert while no caller passes a template (S3a has none
until the builder item), so the worktree carries it aside with a deferral note (commit `4b1fb8245` on
`wip/helper-s3a`).

## The spellings tried (each crashes; the patches are in `s3a/bootstrap/`)

The green base for spellings 2–3b is commit `4b1fb8245` (the clause out, the note in). Spelling 1 is the
state of commit `c7aed198e` (the whole item-2 ground plus the fence spelling); its diff is
`spelling-1-local-compare-with-fence.patch` (against `806d603da`, applyable by cherry-pick of the commit).

1. **spelling-1-local-compare-with-fence.patch** — the compare through a local, with a fence inside the
   branch, inside the scan:

   ```
                               if: left_right\equal((cast: (@lmx) \fields\axes) shape) != 0
                                   @lmx: row_template (cast: (@lmx) \fields\template)
                                   if: row_template = template
                                       return: item
                                   ---
   ```

2. **spelling-2-local-no-fence.patch** — the same without the fence (apply on `4b1fb8245`):

   ```
                               @lmx: row_template (cast: (@lmx) \fields\template)
                               if: row_template = template
                                   return: item
   ```

3. **spelling-3-sibling-call.patch** — the compare moved to a sibling method of the group
   (`template_of\of(item)`, the method stays written in the worktree) (apply on `4b1fb8245`):

   ```
                               if: template_of\of(item) = template
                                   return: item
   ```

4. **spelling-3b-sibling-call-with-fence.patch** — the same with the trailing fence.

All four: translate clean (the batch validation passes), compile clean, SIGSEGV at run time. Without any
of them the census and the small cases pass (`4b1fb8245` green).

## The smallest repro: small cases crash, the census is not needed

`--case binding --case static` on the crashing state: **both SIGSEGV (exit −11)** — the ordinary small
sources of the reference suffice; the entries are `BindingCheck\run` and `StaticCheck\run`. The full census
(`--case binding_draft`, the entry `BindingDraftCheck\run`, the 174 modules) crashes the same way. The
receipt of the small-case crash: `verification-20261212-182137-beb1d348a0ad`. One module suffices for the
census shape: `LMX_KERNEL_TEST_MODULES` = the first module (actual_attempt.lm2) crashes; the crash is
inside the first module's bind, after its name is printed.

## The tcc −g diagnosis

```
/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc -g -B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc \
  -std=c99 -Wall -pthread -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o program2 translated.c \
  /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 -lm
LMX_KERNEL_TEST_ROOT=<worktree> LMX_KERNEL_TEST_MODULES=<modules> stdbuf -o0 ./program2
```

dmesg (the fenceless spelling, run 180816): `program2[15761]: segfault at 0 ip 00000000005c2d49 … error 4
in program2[1c2d49,400000+788000]` — a NULL dereference, address exactly 0. The containing symbol (nm,
runtime addresses): `body_l_Types_arena_family_bytes_alignment_target_sha_9a840c546c42` at `0x5c1119`,
the fault 7216 bytes in. The instruction (see `faulting-instruction-objdump.txt`):

```
5c2d2d: mov -0x8c8(%rbp),%rax
5c2d34: add $0x38,%rax          ; offset 56 = the eighth slot = fields\template
5c2d38: mov (%rax),%rcx         ; load the template value
5c2d3b: mov %rcx,-0x8d0(%rbp)
5c2d42: mov -0x8d0(%rbp),%rax
5c2d49: mov (%rax),%rcx         ; THE FAULT: dereferences the loaded template value (rax = 0)
```

The compare compiles into a dereference of the loaded slot value — the generated C excerpt (the whole
intern body, 154 lines) is `generated-c-intern-body-excerpt.c` next to this file. The LMX statement is a
pure compare; the lowering produces a load-and-deref chain, and on the row where the eighth slot is read
from a record whose template slot holds 0… the chain dereferences it. The defect is in the Python
bootstrap's flow lowering of this method shape, the REPORT-S5A §9 item 4 class («the flow-based lowering of
the draft breaks when a writer grows new flow with writes and calls; a bootstrap item, not a kernel one»).

## The receipts (copies in `C:/Users/mtkra/.codex/receipts/s3a-bootstrap-20261212/`)

| run | state | result |
| --- | --- | --- |
| verification-20261212-180020-1d06681cae07 | spelling 1 (fence) | binding_draft SIGSEGV (−11) |
| verification-20261212-180253-62bdef37d4fb | both hunks reverted | binding_draft **passed** (0) |
| verification-20261212-180610-076f47c33538 | spelling 2 (no fence) | binding_draft SIGSEGV (−11) |
| verification-20261212-180816-5220dba25fca | spelling 2 | binding_draft SIGSEGV (−11); the binary the diagnosis was taken from |
| verification-20261212-181132-64b0e46a757b | spelling 3 (sibling call) | binding_draft SIGSEGV (−11) |
| verification-20261212-181402-608b490e84bc | the clause out, the note in | binding_draft **passed** (0) |
| verification-20261212-182137-beb1d348a0ad | the minimal clause back | `--case binding --case static` both SIGSEGV — the small repro |
