#!/usr/bin/env python3
# dev/k3-work/mac-haiku/make_refusal_batches2.py (mac-haiku, 23 December 2026, for mac-numbers): the batches of the refusal cases after
# the values-first rewrite (decimal-type/refused/, 55 programs). A check batch of three programs (refused_add, control_assign,
# refused_if_decimal), whose single runs are made by the caller, and three batches of the other 52 programs. Each batch is one file:
# the modules one after another, one include line of each distinct include, and a driver unit DriverRefusal<k> whose run calls each
# module's run and prints its name and the number it returns; the driver returns how many differ. The batch's <batch>.sources holds
# the two library files that the cases use. Writes refusal-results/batches2/ and its manifest.tsv. Nothing is translated here.
#   python3 -B dev/k3-work/mac-haiku/make_refusal_batches2.py
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
REFUSED = HERE / "decimal-type" / "refused"
OUT = HERE / "refusal-results" / "batches2"
SOURCES = "decnumber/decContext.c\ndecnumber/decQuad.c\n"
CHECK = ["refused_add", "control_assign", "refused_if_decimal"]

spec = importlib.util.spec_from_file_location("mrb", HERE / "routes" / "make_route_batches.py")
mrb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mrb)


def batch_text(k, group):
    driver = f"DriverRefusal{k}"
    includes = []
    for _stem, _entry, _units, incs, _body in group:
        for inc in incs:
            if inc not in includes:
                includes.append(inc)
    out = includes + [""] if includes else []
    out += [f"# {driver} (mac-haiku, 23 December 2026): {len(group)} cases of the decimal TYPE, values first, one after another. Each prints its"
            " name and the number its run returns (0 holds); the driver returns how many of them differ.", ""]
    for stem, _entry, _units, _incs, body in group:
        out += [f"# ---- {stem}", body, ""]
    out += [f"{driver}:", "    import: @layout", "    return: int", "    run:", "        differs :int 0", "        code :int 0"]
    for stem, entry, _units, _incs, _body in group:
        out += [f"        code := {entry}()",
                f'        Platform\\text_code\\line("{stem} " (cast: (int) (code)))',
                "        if: code != 0",
                "            differs := differs + 1"]
    out.append("        return: differs")
    return "\n".join(out) + "\n"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    progs = []
    for path in sorted(REFUSED.glob("*.lm2")):
        entry, units, incs, body = mrb.read_program(path)
        progs.append((path.stem, entry, units, incs, body))
    check = [p for p in progs if p[0] in CHECK]
    rest = [p for p in progs if p[0] not in CHECK]
    if len(check) != 3 or len(rest) != 52:
        raise SystemExit(f"expected 3 check programs and 52 others, found {len(check)} and {len(rest)}")
    batches = [("Check", check)]
    for k in range(3):
        batches.append((str(k + 1), rest[k * len(rest) // 3:(k + 1) * len(rest) // 3]))
    manifest = ["program\tentry\tbatch\tdriver"]
    for k, group in batches:
        name = "check" if k == "Check" else f"batch{k}"
        (OUT / f"{name}.lm2").write_text(batch_text(k, group), encoding="utf-8")
        (OUT / f"{name}.sources").write_text(SOURCES, encoding="utf-8")
        for stem, entry, _units, _incs, _body in group:
            manifest.append(f"{stem}\t{entry}\t{name}\tDriverRefusal{k}\\run")
        print(f"{name}: {len(group)} programs -> {(OUT / (name + '.lm2')).relative_to(HERE)}")
    (OUT / "manifest.tsv").write_text("\n".join(manifest) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
