#!/usr/bin/env python3
"""Writes one attempt of the driver of a batch (examples batch, 23 December 2026) and its folder of copies:
    python3 -B dev/k3-work/mac-haiku/examples-batch/make_driver.py <label> <attempt> <name> ...
The label is the batch number, or Check for the cross-check. The driver is written to
dev/k3-work/mac-haiku/examples-batch/drivers/DriverBatch<label>_a<attempt>.lm2; the folder
build/examples/rerun-batch/<label>/a<attempt>/src/ gets copies of the programs' files and of the driver. Prints the driver's file
name, its entry and the folder, for run_batch.sh."""
import pathlib
import shutil
import sys

ROOT = pathlib.Path.cwd()
PROGRAMS = ROOT / "dev/k3-work/examples/programs"
HERE = ROOT / "dev/k3-work/mac-haiku/examples-batch"


def driver_text(label, names):
    unit = f"DriverBatch{label}"
    out = [
        'include: "<stddef.h>"',
        "",
        f"# {unit} (examples batch {label}, 23 December 2026): the programs of the batch one after another. Each prints its name",
        "# and the number its run returns (0 holds, anything else differs); the driver returns how many of them differ.",
        f"{unit}:",
        "    import: @layout",
        "    return: int",
        "    run:",
        "        differs :int 0",
        "        code :int 0",
    ]
    for name in names:
        out += [
            f"        code := {name.upper()}\\run()",
            f'        Platform\\text_code\\line("{name} " (cast: (int) (code)))',
            "        if: code != 0",
            "            differs := differs + 1",
        ]
    out.append("        return: differs")
    return "\n".join(out) + "\n"


def main():
    label, attempt, names = sys.argv[1], sys.argv[2], sys.argv[3:]
    if not names:
        sys.exit("no program names")
    unit = f"DriverBatch{label}"
    file_name = f"{unit}_a{attempt}.lm2"
    (HERE / "drivers").mkdir(parents=True, exist_ok=True)
    driver = HERE / "drivers" / file_name
    driver.write_text(driver_text(label, names), encoding="utf-8")
    folder = ROOT / "build/examples/rerun-batch" / label / f"a{attempt}"
    src = folder / "src"
    shutil.rmtree(src, ignore_errors=True)
    src.mkdir(parents=True)
    for name in names:
        shutil.copyfile(PROGRAMS / f"{name}.lm2", src / f"{name}.lm2")
    shutil.copyfile(driver, src / file_name)
    print(f"{file_name} {unit}\\run {src} {folder / 'work'}")


if __name__ == "__main__":
    main()
