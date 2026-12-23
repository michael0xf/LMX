"""Every acceptance row that expects the refusal exit 15 (`refused:15`), run on the shared translator and main's kernel root
(haiku, 23 December 2026): the translation exit, the refusal line and the translator's own refusal text (tool.out of the run
folder). Each row's test file is the program; its group is the entry's first name. Results: refusals-06613c4ca.tsv and the full
texts in refusals/<case>.txt. Usage: run_refused_rows.py (six at a time)."""
import io
import os
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ACC = "C:/Nyasha_Planet/LMX/tools/lmx_dev/acceptance_cases.tsv"
RUN = "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/family/run_family_tool.sh"
ROOT = "k3-root-haiku-main-140258"  # main at 06613c4ca, made from the commit the shared translator is built from


def wsl(script):
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--exec", "bash", "-c", script], capture_output=True, text=True, timeout=3000)
    return r.stdout.replace("\r", "")


def rows():
    out = []
    with io.open(ACC, encoding="utf-8") as f:
        next(f)
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 5 and parts[3] == "refused:15":
                out.append(parts)
    return out


def one(parts):
    case, testfile, entry, _, note = parts[0], parts[1], parts[2], parts[3], parts[4]
    group = entry.split("\\")[0]
    tag = "rr-%s-%d" % (re.sub(r"\W", "_", case), int(time.time() * 1000) % 100000000)
    prog = "/tmp/%s/lmx-dev/kernel-3/tests/%s" % (ROOT, testfile)
    text = wsl('bash %s "/tmp/%s" "%s" %s "/tmp/k3-family/%s" > /tmp/k3-family/%s.head 2>&1; cat /tmp/k3-family/%s.head; echo "===TOOLOUT"; cat /tmp/k3-family/%s/tool.out 2>/dev/null; echo "===END"'
               % (RUN, ROOT, prog, group, tag, tag, tag, tag))
    io.open(os.path.join(HERE, "refusals", case + ".txt"), "w", encoding="utf-8", newline="\n").write(text)
    head, _, rest = text.partition("===TOOLOUT")
    tool = rest.partition("===END")[0].strip()
    trans = re.search(r"translation exit (\d+)", head)
    refused = re.search(r"REFUSED-\d+: (.*)", head)
    words = " / ".join(l.strip() for l in tool.split("\n") if l.strip())[:600]
    return (case, trans.group(1) if trans else "none", refused.group(1)[:160] if refused else "", note, words)


def main():
    os.makedirs(os.path.join(HERE, "refusals"), exist_ok=True)
    rs = rows()
    print("rows with refused:15:", len(rs), flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(one, rs))
    with io.open(os.path.join(HERE, "refusals-06613c4ca.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("case\ttranslation_exit\trefusal_line\tacceptance_note\ttranslator_words\n")
        for r in results:
            f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    for r in results:
        print("%-34s exit=%-5s %s" % (r[0], r[1], (r[2] or r[4])[:110]), flush=True)


if __name__ == "__main__":
    main()
