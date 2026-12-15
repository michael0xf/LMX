# Four runs of one suite program: its C from the accepted emission and from the new emission, each linked with the
# accepted runtime and with the candidate runtime; the suite's own compile flags (-O2 -fstrict-aliasing) and launch
# (`0 entry N`, `0 entry N walkroot 1`, cwd = a private directory). Working tool of coder (2026-11-27).
#   python -I matrix_run.py ACCEPTED_C NEW_C OUT_DIR ENTRY ACCEPTED_RT_DIR CANDIDATE_RT_DIR LIBC_O HEADER_DIR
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
    acc_c, new_c, out, entry, rt_a, rt_c, libc, headers = sys.argv[1:9]
    os.makedirs(out, exist_ok=True)
    for tag, source in (("acc", acc_c), ("new", new_c)):
        c_file = os.path.join(out, tag + ".c")
        open(c_file, "wb").write(open(source, "rb").read())
        rc = run([GCC, "-pipe", "-std=c99", "-O2", "-fstrict-aliasing", "-DLMX_OBSERVE_WALK=0", "-I" + headers] + DEFS +
                 ["-c", c_file, "-o", os.path.join(out, tag + ".o")], out, tag + ".CC.log")
        if rc:
            print(tag, "compile failed")
            return 2
        for rt_tag, rt in (("rtA", rt_a), ("rtC", rt_c)):
            exe = os.path.join(out, "%s-%s.exe" % (tag, rt_tag))
            rc = run([GCC, os.path.join(out, tag + ".o"), rt + "/driver.o", libc, "-Wl,--strip-debug", "-o", exe], out, "%s-%s.LD.log" % (tag, rt_tag))
            if rc:
                print(tag, rt_tag, "link failed")
                continue
            for root, args in (("root0", ["0", "entry", entry]), ("root1", ["0", "entry", entry, "walkroot", "1"])):
                rc = run([exe] + args, out, "%s-%s-%s.run.log" % (tag, rt_tag, root))
                text = open(os.path.join(out, "%s-%s-%s.run.log" % (tag, rt_tag, root)), encoding="utf-8", errors="replace").read()
                print("program %-3s runtime %-3s %-5s exit %d | %s" % (tag, rt_tag, root, rc, " ".join(text.split())[:110]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
