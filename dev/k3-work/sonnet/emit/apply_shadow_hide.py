#!/usr/bin/env python3
# apply_shadow_hide.py TREE (over refs/opus/233J): a text appended apart (S1) is looked up from the builder's shadow root, while the kernel's modules keep the owner's
# root as their parent. `seen_by_program` hides a kernel name by its topmost ancestor among the root's cells before system_end; climbing past the module it reached the
# owner's root and hid nothing, so a program saw a kernel TYPE by its bare name (programs/bare_type, refused in 232). The climb stops at the root behind too.
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/builder.lm2"
raw = path.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")

old = """                while: top\\parent != 0 && top\\parent != root
                    top := top\\parent
                k :size_t 0U
"""
new = """                # a module of the kernel hangs under the owner's root, which a shadow root stands for while a text is appended
                while: top\\parent != 0 && top\\parent != root && (root != arena\\shadow || top\\parent != arena\\shadow_of)
                    top := top\\parent
                k :size_t 0U
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
path.write_bytes(text.replace("\n", newline).encode("utf-8"))
print("applied shadow_hide: a program appended apart does not see the kernel's names")
