"""Identity probes on the current shared tool (haiku, 23 Dec 2026): do two spellings of one TYPE translate without a row?
And the negative control: the context test on the shared tool, which has no fix. One WSL program at a time; a start
only when the load is below 14 and at least 1500 MiB is available (Opus's rule for a run). Results in probes/results.tsv."""
import io, os, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
PROBES = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions/table/probes"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh"
ROOT = "/tmp/k3-root-haiku-sd3-131936"  # the root of the S-D3-1 check: its kernel sources hold the test of the context case
JOBS = [(n, "%s/%s.lm2" % (PROBES, n), n[:2]) for n in ["PA_int_to_int32", "PB_int32_to_int", "PC_long_to_int64",
        "PD_uint_to_uint32", "PE_ldouble_to_float", "PF_char_to_int8"]]
JOBS.append(("NEG_context_type_block", ROOT + "/lmx-dev/kernel-3/tests/context_type_block.lm2", "ContextTypeBlock"))


def wsl(script, *args):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script, "_"] + list(args),
                       capture_output=True, text=True, timeout=3000)
    return r.stdout.replace("\r", "")


def wait_clear():
    for _ in range(120):
        x = wsl('echo "$(cut -d" " -f1 /proc/loadavg) $(free -m | awk "NR==2{print \\$7}")"').split()
        if len(x) == 2 and float(x[0]) < 14 and int(x[1]) >= 1500:
            return True
        time.sleep(30)
    return False


def main():
    rows = []
    for name, path, group in JOBS:
        if not wait_clear():
            rows.append((name, "not started: WSL stayed busy 60 min", ""))
            break
        tag = "pr-%s-%d" % (name, int(time.time()))
        out = wsl('C=$(cat /home/mtk/k3-tool/COMMIT); bash %s "%s" "%s" %s "/tmp/k3-family/%s" > /tmp/k3-family/%s.run 2>&1; '
                  'echo "COMMIT $C"; cat /tmp/k3-family/%s.run' % (RUN, ROOT, path, group, tag, tag, tag), )
        head = [l for l in out.split("\n") if l.strip()][:6]
        rows.append((name, " | ".join(head)[:400], ""))
        print(name, "->", " | ".join(head)[:300], flush=True)
    with io.open(os.path.join(HERE, "probes", "results.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("program\toutcome\tnote\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    print("written probes/results.tsv")


if __name__ == "__main__":
    main()
