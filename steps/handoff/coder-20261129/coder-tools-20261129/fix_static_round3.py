"""Round 3: the truncated import line of the runner edit (verify_pins dropped by the rename)."""
import io

T = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/"
path = T + "patch_static_service.py"
text = io.open(path, "r", encoding="utf-8", newline="").read()
old = "from .closures import (Refused, admit, key as same_path, listing, require, select, stage_inventory, validate,\n"
new = ("from .closures import (Refused, admit, key as same_path, listing, require, select, stage_inventory, validate,\n"
       "                       verify_pins, verify_producer)\n")
if text.count(old) != 1:
    raise SystemExit("found %d times" % text.count(old))
text = text.replace(old, new)
# the closing line of the former import is now doubled: the replacement text keeps its own second line
old2 = new + "                       verify_producer)\n"
if text.count(old2) != 1:
    raise SystemExit("second line: found %d times" % text.count(old2))
text = text.replace(old2, new)
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("import repaired")
