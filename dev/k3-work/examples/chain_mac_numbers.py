#!/usr/bin/env python3
# mac-numbers' parts of 26 December over 225, laid in its order (groupval, arrow, signature, numbers3); their apply.py takes the tree's root, gen1w gives the kernel folder.
# usage: chain_mac_numbers.py KERNELFOLDER
import pathlib, subprocess, sys, tempfile

kernel = pathlib.Path(sys.argv[1]).resolve()
here = pathlib.Path(__file__).resolve().parent.parent / "mac-numbers"
with tempfile.TemporaryDirectory() as tree:
    (pathlib.Path(tree) / "lmx-dev").mkdir()
    (pathlib.Path(tree) / "lmx-dev" / "kernel-3").symlink_to(kernel.parent)
    for part in ("groupval", "arrow", "signature", "numbers3"):
        done = subprocess.run([sys.executable, "-I", str(here / part / "apply.py"), tree], capture_output=True, text=True)
        if done.returncode != 0:
            sys.exit("%s: %s" % (part, (done.stderr or done.stdout).strip().splitlines()[-1]))
