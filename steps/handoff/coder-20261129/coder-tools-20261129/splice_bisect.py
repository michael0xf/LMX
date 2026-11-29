# Bisect a behavioural difference of two generated C files of one program to one function: functions of the NEW file
# are replaced by the ACCEPTED ones in halves; the program (linked with the candidate runtime) is run after each
# splice. FAIL of a splice means the guilty function is still among the NEW ones kept.
#   python -I splice_bisect.py ACC_C NEW_C OUT_DIR ENTRY RT_DIR LIBC_O HEADER_DIR
import os
import subprocess
import sys

TMP = os.path.dirname(os.path.abspath(__file__))
GCC = "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"
DEFS = ["-Dmain=l2_generated_main", "-Dlmx_root_launch=l2_driver_root_launch", "-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped",
        "-Dlmx_merge_owned=l2_driver_merge_owned", "-Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned",
        "-Dlmx_merge_used_owned=l2_driver_merge_used_owned", "-Dlmx_service_post=l2_driver_service_post"]


def run_splice(acc, new, out, names, tag, entry, rt, libc, headers):
    c_file = os.path.join(out, "splice-%s.c" % tag)
    subprocess.run([sys.executable, "-I", os.path.join(TMP, "splice_functions.py"), acc, new, c_file, names], check=True, capture_output=True)
    obj = c_file[:-2] + ".o"
    exe = c_file[:-2] + ".exe"
    rc = subprocess.run([GCC, "-pipe", "-std=c99", "-O2", "-fstrict-aliasing", "-DLMX_OBSERVE_WALK=0", "-I" + headers] + DEFS +
                        ["-c", c_file, "-o", obj], capture_output=True)
    if rc.returncode:
        return "COMPILE-FAIL"
    rc = subprocess.run([GCC, obj, rt + "/driver.o", libc, "-Wl,--strip-debug", "-o", exe], capture_output=True)
    if rc.returncode:
        return "LINK-FAIL"
    done = subprocess.run([exe, "0", "entry", entry], capture_output=True, text=True, errors="replace")
    return "PASS" if done.returncode == 0 else "FAIL"


def main():
    acc, new, out, entry, rt, libc, headers = sys.argv[1:8]
    os.makedirs(out, exist_ok=True)
    total = int(subprocess.run([sys.executable, "-I", "-c", (
        "import io,re,sys;t=io.open(sys.argv[1],encoding='utf-8',errors='replace').read();"
        "print(max(int(x) for x in re.findall(r'^[A-Za-z_][A-Za-z_0-9 *]*\\bl2_m(\\d+)\\(', t, flags=re.M))+1)"), new], capture_output=True, text=True).stdout)
    suspects = list(range(total))
    print("functions: %d | accepted everywhere: %s | new everywhere: %s" % (
        total, run_splice(acc, new, out, "all", "all", entry, rt, libc, headers),
        run_splice(acc, new, out, "", "none", entry, rt, libc, headers)), flush=True)
    step = 0
    while len(suspects) > 1:
        half = suspects[:len(suspects) // 2]
        spec = ",".join(str(n) for n in half)
        step += 1
        verdict = run_splice(acc, new, out, spec, "s%d" % step, entry, rt, libc, headers)
        print("step %d: accepted bodies for %d functions (%s..%s) -> %s" % (
            step, len(half), "l2_m%d" % half[0], "l2_m%d" % half[-1], verdict), flush=True)
        if verdict == "PASS":
            suspects = half
        elif verdict == "FAIL":
            suspects = suspects[len(suspects) // 2:]
        else:
            print("the splice could not be built; stop")
            return 2
    print("the difference lives in one function of:", ["l2_m%d" % n for n in suspects])
    return 0


if __name__ == "__main__":
    sys.exit(main())
