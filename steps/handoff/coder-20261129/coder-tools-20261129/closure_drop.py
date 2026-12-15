# Remove one closure from the lmx-dev service configuration so that the lead can register it again with another
# description (the writer is that of closure_gen05.py: indent 2, UTF-8, LF). Working tool of coder (2026-11-28).
#   python -I closure_drop.py CONFIG_JSON NAME BACKUP_PATH
import io
import json
import shutil
import sys


def main():
    config_path, name, backup = sys.argv[1:4]
    shutil.copy2(config_path, backup)
    config = json.load(io.open(config_path, encoding="utf-8"))
    if name not in config["closures"]:
        raise SystemExit("no such closure: " + name)
    del config["closures"][name]
    with io.open(config_path, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(config, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print("removed closure %s; closures left: %s; backup %s" % (name, ", ".join(config["closures"]), backup))


if __name__ == "__main__":
    main()
