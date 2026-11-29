# Build and run two debug copies (baseline and new) of one generated C file and compare the sequences of the
# methods they enter: compile with the driver flags of the graph producer, link with the candidate runtime and libc,
# run root0, write both traces, print where the traces first differ and the tail of the new one.
#   python -I trace_pair.py BASE_C NEW_C OUT_DIR STAGE ROOT_ARGS
# STAGE holds headers/ and the label folders coder-gen04-rt02 (driver.o, driver-observe.o) and coder-gen04-feh01.
import os
import subprocess
import sys

GCC = "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"
DEFS = ["-Dmain=l2_generated_main", "-Dlmx_root_launch=l2_driver_root_launch", "-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped",
        "-Dlmx_merge_owned=l2_driver_merge_owned", "-Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned",
        "-Dlmx_merge_used_owned=l2_driver_merge_used_owned", "-Dlmx_service_post=l2_driver_service_post"]


def run(args, cwd, log):
    with open(os.path.join(cwd, log), "w") as handle:
        done = subprocess.run(args, cwd=cwd, stdout=handle, stderr=subprocess.STDOUT)
    return done.returncode


def main():
    base_c, new_c, out, stage, roots = sys.argv[1:6]
    os.makedirs(out, exist_ok=True)
    result = {}
    for tag, source in (("base", base_c), ("new", new_c)):
        c_file = os.path.join(out, tag + ".c")
        open(c_file, "wb").write(open(source, "rb").read())
        rc = run([GCC, "-pipe", "-std=c99", "-O0", "-DLMX_OBSERVE_WALK=0", "-I" + stage + "/headers"] + DEFS +
                 ["-c", c_file, "-o", os.path.join(out, tag + ".o")], out, tag + ".CC.log")
        if rc:
            print(tag, "compile failed")
            return 2
        rc = run([GCC, os.path.join(out, tag + ".o"), stage + "/coder-gen04-rt02/driver.o", stage + "/coder-gen04-feh01/l2_libc.o",
                  "-Wl,--strip-debug", "-o", os.path.join(out, tag + "-prod.exe")], out, tag + ".LD.log")
        if rc:
            print(tag, "link failed")
            return 2
        rc = run([os.path.join(out, tag + "-prod.exe")] + roots.split(" "), out, tag + ".run.log")
        text = open(os.path.join(out, tag + ".run.log"), encoding="utf-8", errors="replace").read().split("\n")
        result[tag] = (rc, [line for line in text])
    b, n = result["base"][1], result["new"][1]
    print("base exit %d, lines %d | new exit %d, lines %d" % (result["base"][0], len(b), result["new"][0], len(n)))
    first = next((i for i, (x, y) in enumerate(zip(b, n)) if x != y), min(len(b), len(n)))
    print("first differing line:", first)
    print("--- base around it:")
    for line in b[max(0, first - 6):first + 4]:
        print("  " + line[:150])
    print("--- new around it:")
    for line in n[max(0, first - 12):first + 10]:
        print("  " + line[:150])
    return 0


if __name__ == "__main__":
    sys.exit(main())
