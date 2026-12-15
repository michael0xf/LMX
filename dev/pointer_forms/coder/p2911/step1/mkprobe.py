"""coder, 5 Dec 2026. Scratch: the probe module of the registry unit -- the emit module's preamble, one exported
machine function for the check's --machine, and the whole block (blk_a.lm2 + blk_b.lm2). The block is checked here
in seconds before it is spliced into the emit module."""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r"C:\Nyasha_Planet\LMX"
head = io.open(os.path.join(HERE, "probes", "head.txt"), encoding="utf-8", newline="").read()
if not head.endswith("\n"):
    head += "\n"
dummy = "fn: probe_export () int\n    return: 0\nend: probe_export\n\n"
block = io.open(os.path.join(HERE, "blk_a.lm2"), encoding="utf-8", newline="").read() + io.open(os.path.join(HERE, "blk_b.lm2"), encoding="utf-8", newline="").read()
out = os.path.join(HERE, "probes", "registry_probe.lm2")
# the emit module's own function the block calls: in the real module it stands further down; the probe holds a stub
stub = "fn: lm_compiler_pub_commit (const: (char@: out_path)) int\n    return: 0\nend: lm_compiler_pub_commit\n"
io.open(out, "w", encoding="utf-8", newline="").write(head + dummy + block + stub)
print("probe written:", out, "block lines:", block.count("\n"))
