#!/usr/bin/env python3
# apply.py (mac-haiku, 28 December 2026; opus: 232): a required input past the sixty-fourth is refused by its own words, not by "does not supply".
# Usage: python3 apply.py KERNEL_DIR  (the folder kernel of lmx-dev/kernel-3; it may already carry the letter part). A second run changes nothing.
import pathlib, sys

OLD = '                                if: input_at > 63U || ((frame\\supplied >> input_at) & 1ULL) = 0ULL\n                                    return: Interpreter\\state_rule_to_int\\refuse(state "the call does not supply a required input")\n'
NEW = '                                if: input_at > 63U\n                                    return: Interpreter\\state_rule_to_int\\refuse(state "a required input past the sixty-fourth is not interpreted yet")\n                                if: ((frame\\supplied >> input_at) & 1ULL) = 0ULL\n                                    return: Interpreter\\state_rule_to_int\\refuse(state "the call does not supply a required input")\n'

def main():
    path = pathlib.Path(sys.argv[1]) / "interpreter.lm2"
    text = path.read_text(encoding="utf-8")
    if NEW in text:
        print("already applied:", path)
        return
    if text.count(OLD) != 1:
        sys.exit(f"{path}: the old block occurs {text.count(OLD)} times, expected 1")
    path.write_text(text.replace(OLD, NEW, 1), encoding="utf-8", newline="")
    print("applied:", path)

if __name__ == "__main__":
    main()
