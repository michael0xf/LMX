# The package's texts on coder's state (helper, 26 December 2026): six rows green, needs 222

Tool: /tmp/k3-coder-ew/gens/b/3/lmx, sha256 d13765548a3e9fe6a60b736eae0f9f800980e60212ec49e82015fdfb5fe29ef2 (read only: coder's folder,
nothing written there). Tree: /tmp/k3-coder-ew/tree, read through symlinks (kernel, third_party). The package is this folder, reached through a
libraries folder of the probe tree. Runner: check/run-pkg-text.sh (it reads the probes from the scratchpad where they were written; copy the
check folder to a folder of your own to run it elsewhere).

| row | what the caller reads back | result |
| --- | --- | --- |
| pkg_nul | out: 9 bytes, n 0 n n 0 n n 0 n (the bytes on both sides of each NUL); err empty | PASS |
| pkg_both | out: 4 bytes of o; err: 6 bytes of e (the two streams apart, each in its own text) | PASS |
| pkg_5mb | out: 5000000 bytes, the first and the last o; err empty | PASS |
| pkg_empty | out and err empty | PASS |
| pkg_same | status 1, code 0, out not empty (the layout of the caller) | PASS |
| pkg_notstarted | status 5, reason not empty | PASS |

The byte checks: each caller copies its field into a local Array (got := Result\out, an Array assigned by copy) and reads got[i] through a
cast to int and length(got) on the local (fable_pc's form, 26 December). Exit 0 means every check ran and passed; the acceptance refused no row.

On kernel 221 (main's tool) form 1 is refused at sys.resize, so this package needs 222. Main's lmx-dev/libraries/process stays at status and
code until 222 is out.
