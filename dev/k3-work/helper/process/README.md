# The process package, its texts (helper, 26 December 2026): NEEDS 222

This folder is the texts version of process.command\run. out, err and reason come back to the caller as Arrays of characters, filled by
form 1 of fable_pc: sys.resize to the count, the bytes copied into the elements by c.memcpy, the Array assigned to the result by copy.
Main's lmx-dev/libraries/process stays at status and code until 222 is out: on kernel 221 form 1 is refused at sys.resize, and the
element step needed for reading one byte is not written there yet.

Checked on coder's state (the tool sha256 d13765548a3e9fe6a60b736eae0f9f800980e60212ec49e82015fdfb5fe29ef2, read only; the rows are in
check/): a NUL inside the output, an empty output, both streams apart (4 and 6 bytes), 5 MB, the same layout read back by the caller, and a
program that did not start (its reason text). Each row reads the text back by the caller with its length; the byte check waits for the
element step.

The caller names its result Result with the same fields in the same order (status, code, out, err, reason); that is what the kernel admits
today. A caller of another name, another order or another TYPE is an open fault of the kernel (kernel 221), not a rule of this package.
