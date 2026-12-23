"""Run the native cells and the interpreter cells one at a time on the pair root of the shared tool commit
(haiku, 23 Dec 2026). The full outputs are saved in the scratch folder; the summary is printed."""
import io
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = "C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family.sh"
BASE = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/conversions"


def wsl(script, *args):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script, "_"] + list(args),
                       capture_output=True, text=True, timeout=3000)
    return r.stdout


def main():
    commit = wsl("cat /home/mtk/k3-tool/COMMIT").strip()
    print("tool COMMIT:", commit)
    rootfile = os.path.join(SCR, "family-run", "interp-root-%s.txt" % commit)
    if not os.path.exists(rootfile):
        name = "k3-root-haiku-%s-%s" % (commit, time.strftime("%H%M%S"))
        out = wsl('R=/tmp/$1; mkdir -p "$R" && git -C /mnt/c/Nyasha_Planet/LMX archive %s lmx-dev/kernel-3 tools/lmx_dev '
                  '| tar -x -C "$R" && echo "root $R"' % commit, name)
        print(out.strip())
        io.open(rootfile, "w", encoding="utf-8", newline="\n").write(name + "\n")
    root = io.open(rootfile, encoding="utf-8").read().strip()
    tag = time.strftime("%H%M")
    script = ('C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
              'bash %s "/tmp/$1" "%s/programs/ConvCellsNat.lm2" ConvCellsNat "/tmp/k3-family/$2-nat" > /tmp/k3-family/$2-nat.run 2>&1; '
              'echo "NAT-RC=$?"; cat /tmp/k3-family/$2-nat.run; echo "NAT-OUT-LINES=$(wc -l < /tmp/k3-family/$2-nat/run.out 2>/dev/null)"'
              ) % (commit, RUN, BASE)
    nat = wsl(script, root, tag)
    io.open(os.path.join(SCR, "peel", "interp-native-%s.txt" % tag), "w", encoding="utf-8", newline="\n").write(nat)
    print("NATIVE:", nat.strip().split("\n")[-4:] if nat else "none")
    script2 = ('C=$(cat /home/mtk/k3-tool/COMMIT); [ "$C" = "%s" ] || { echo "TOOLCHANGED $C"; exit 3; }; '
               'bash %s "/tmp/$1" "%s/interp/InterpCells.lm2" InterpCells "/tmp/k3-family/$2-int" > /tmp/k3-family/$2-int.run 2>&1; '
               'echo "INT-RC=$?"; cat /tmp/k3-family/$2-int.run; echo "INT-OUT-LINES=$(wc -l < /tmp/k3-family/$2-int/run.out 2>/dev/null)"'
               ) % (commit, RUN, BASE)
    inter = wsl(script2, root, tag)
    io.open(os.path.join(SCR, "peel", "interp-interp-%s.txt" % tag), "w", encoding="utf-8", newline="\n").write(inter)
    print("INTERP:", inter.strip().split("\n")[-4:] if inter else "none")
    print("tag", tag, "root", root, "commit", commit)


if __name__ == "__main__":
    main()
