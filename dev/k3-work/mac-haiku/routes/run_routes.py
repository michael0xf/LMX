#!/usr/bin/env python3
# dev/k3-work/mac-haiku/routes/run_routes.py (mac-haiku, 23 December 2026, for mac's route matrix): runs the route programs of
# make_route_batches.py on one tool through the window and writes what the tool gives for each program.
#   python3 -B dev/k3-work/mac-haiku/routes/run_routes.py n539 <batches folder, absolute> <results folder, absolute>
# From the root of the checkout. The tool is the copy build/mac-haiku/routes-tool/n539/ (lmx, lmx.lmx and sources: a copy of
# build/mac-haiku/tool539/b, the tool of kernel 539cefe6e; the checksum of lmx goes to log.txt). The run on the old tools of mac's build
# (before, after) is not made: a run begun after 539cefe6e uses that commit's tool only. Every attempt is examples-batch/run_batch.sh with LMX_TOOL on that folder,
# one window job at a time. A refused program is dropped from its batch and the rest run again; a batch with a TinyCC error, or a
# refusal that names no program of the batch, is split in halves; a program with no line in the run's output runs alone. Before the
# batches, three programs with known answers run alone and in one batch, and the two must agree; if they do not, nothing else runs.
# Writes <results>/<tool>/observed.tsv (program, observed, how) and <results>/<tool>/log.txt. The work folders of the attempts stay
# under build/mac-haiku/routes-run/<tool>/ until they are read and removed by hand.
import hashlib
import importlib.util
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path.cwd()
HERE = ROOT / "dev/k3-work/mac-haiku"
ROUTES = HERE / "routes"
RUN_BATCH = HERE / "examples-batch/run_batch.sh"
WINDOW = ROOT / "dev/k3-work/texts/window/window.py"
TOOLS = ROOT / "build/mac-haiku/routes-tool"
RUNS = ROOT / "build/mac-haiku/routes-run"
# the three known-answer programs of the batch check: each must RUN alone on the tool (a refused program makes the whole check batch refused,
# so the check says nothing per program). route_int_ptr_decl was here until 23 December 2026; genG refuses it alone (no route from int to a
# declared pointer, its conversion table), so it is no check program on genG.
CHECK = ["route_int_int_decl", "control_int_double_call", "control_int_double_assign"]
BATCHES = 5

spec = importlib.util.spec_from_file_location("make_route_batches", ROUTES / "make_route_batches.py")
mrb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mrb)


def text(path):
    return path.read_text(encoding="utf-8", errors="replace") if path.exists() else ""


class Runner:
    def __init__(self, tool, batches, results):
        self.tool = tool
        self.out = results / tool
        self.attempts = self.out / "attempts"
        self.out.mkdir(parents=True, exist_ok=True)
        self.log = (self.out / "log.txt").open("w", encoding="utf-8")
        self.observed = {}
        self.singles = []
        self.progs = {}
        self.owner = {}
        self.order = []
        for line in (ROUTES / "routes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
            name = line.split("\t")[0]
            entry, units, incs, body = mrb.read_program(ROUTES / name)
            stem = pathlib.Path(name).stem
            self.progs[stem] = (stem, entry, units, incs, body)
            self.order.append(stem)
            for unit in units:
                self.owner[unit] = stem
        self.manifest = {}
        for k in range(BATCHES):
            rows = (batches / f"b{k}" / "manifest.tsv").read_text(encoding="utf-8").splitlines()[1:]
            self.manifest[k] = [row.split("\t")[0] for row in rows if row.strip()]

    def say(self, message):
        print(message, flush=True)
        self.log.write(message + "\n")
        self.log.flush()

    def pins(self):
        digest = hashlib.sha256((TOOLS / self.tool / "lmx").read_bytes()).hexdigest()
        self.say(f"tool {self.tool}: {TOOLS / self.tool} lmx sha256 {digest}")

    def window_run(self, tag, src, driver, entry):
        work = RUNS / self.tool / tag
        command = ["python3", "-B", str(WINDOW), "run", "--jobs", "1", "--minutes", "10", "--mib", "400",
                   f"mac-haiku: routes {self.tool} {tag}", "--",
                   "env", f"LMX_TOOL={TOOLS / self.tool}", "sh", str(RUN_BATCH), str(work), str(src), driver, entry]
        done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        status = text(work / "status").strip()
        if not status:
            status = f"NO STATUS (window exit {done.returncode}: {done.stderr.strip()[-300:]})"
        self.say(f"{tag}: {status}")
        return status, work

    def stage(self, tag, group):
        src = self.attempts / tag
        shutil.rmtree(src, ignore_errors=True)
        src.mkdir(parents=True)
        driver_text = mrb.batch_text(tag, group)
        for stem, entry, _, _, _ in group:
            if f"code := {entry}()" not in driver_text:
                raise SystemExit(f"{stem}: the driver does not call {entry}")
        driver = f"batch_{tag}.lm2"
        (src / driver).write_text(driver_text, encoding="utf-8")
        return src, driver, f"RouteDriver{tag}\\run"

    def refusals(self, work, stems):
        raw = text(work / "tool.out") + "\n" + text(work / "tool.err")
        lines = [line.strip() for line in raw.split("\n")]
        lines = [line for line in lines if line and not line.startswith(("tool: exit", "L1Unit prints"))]
        found, loose, words = {}, [], []
        for line in lines:
            if line.startswith(("in ", "at ")):
                place = line.split(" ", 1)[1].strip()
                phrase = " ".join(words + [line])
                stem = self.owner.get(place.split("\\")[0])
                if stem in stems:
                    found[stem] = found[stem] + " | " + phrase if stem in found else phrase
                else:
                    loose.append(phrase)
                words = []
            else:
                words.append(line)
        if words:
            loose.append(" ".join(words))
        return found, loose

    def driver_codes(self, work, stems):
        out = text(work / "run.out")
        codes = {}
        for stem in stems:
            hits = re.findall(r"^" + re.escape(stem) + r"\s+(-?[0-9]+)\s*$", out, re.M)
            codes[stem] = int(hits[0]) if len(hits) == 1 else None
        return codes

    def run_stems(self, tag, stems):
        pending = list(stems)
        attempt = 0
        while pending:
            attempt += 1
            name = f"{tag}A{attempt}"
            src, driver, entry = self.stage(name, [self.progs[s] for s in pending])
            status, work = self.window_run(name, src, driver, entry)
            if status.startswith("RAN"):
                codes = self.driver_codes(work, pending)
                for s in pending:
                    if codes[s] is None:
                        self.singles.append(s)
                    else:
                        self.observed[s] = (str(codes[s]), "batch")
                return
            if status.startswith("REFUSED"):
                found, loose = self.refusals(work, pending)
                if loose:
                    self.say(f"{name}: lines naming no program of the batch: {' || '.join(loose)}")
                if found:
                    for s, words in found.items():
                        self.observed[s] = ("refused: " + words, "batch")
                    pending = [s for s in pending if s not in found]
                    continue
                if len(pending) == 1:
                    self.observed[pending[0]] = ("refused, no name: " + " || ".join(loose), "batch")
                    return
                half = len(pending) // 2
                self.run_stems(name + "H1", pending[:half])
                self.run_stems(name + "H2", pending[half:])
                return
            if status.startswith("TCC"):
                if len(pending) == 1:
                    self.observed[pending[0]] = ("TCC", "batch")
                    return
                half = len(pending) // 2
                self.run_stems(name + "T1", pending[:half])
                self.run_stems(name + "T2", pending[half:])
                return
            for s in pending:
                self.observed[s] = (status, "batch")
            return

    def run_single(self, stem):
        entry = self.progs[stem][1]
        src = self.attempts / f"S_{stem}"
        shutil.rmtree(src, ignore_errors=True)
        src.mkdir(parents=True)
        shutil.copyfile(ROUTES / f"{stem}.lm2", src / f"{stem}.lm2")
        status, work = self.window_run(f"S_{stem}", src, f"{stem}.lm2", entry)
        if status.startswith("RAN"):
            value = re.search(r"RAN (-?\d+)", status)
            return (value.group(1) if value else status), "single"
        if status.startswith("REFUSED"):
            found, loose = self.refusals(work, [stem])
            return "refused: " + (found.get(stem) or " || ".join(loose)), "single"
        return status, "single"

    def check(self):
        alone = {stem: self.run_single(stem) for stem in CHECK}
        src, driver, entry = self.stage("CHK", [self.progs[s] for s in CHECK])
        status, work = self.window_run("CHK", src, driver, entry)
        batch = self.driver_codes(work, CHECK) if status.startswith("RAN") else {}
        agree = True
        for stem in CHECK:
            single_value = alone[stem][0]
            batch_value = batch.get(stem)
            self.say(f"check {stem}: alone {single_value} ({alone[stem][1]}), in the batch {batch_value}")
            if batch_value is None or str(batch_value) != single_value:
                agree = False
        if not agree:
            self.say("CHECK FAILED: the batch does not say the same as the single runs; nothing else runs")
            raise SystemExit(1)
        self.say("check passed: the three programs agree alone and in the batch")

    def run(self):
        self.pins()
        self.check()
        for k in range(BATCHES):
            self.run_stems(f"B{k}", self.manifest[k])
        for stem in list(self.singles):
            self.observed[stem] = self.run_single(stem)
        with (self.out / "observed.tsv").open("w", encoding="utf-8") as handle:
            handle.write("program\tobserved\thow\n")
            for stem in self.order:
                value, how = self.observed.get(stem, ("NOT RUN", "none"))
                handle.write(f"{stem}\t{value.replace(chr(9), ' ')}\t{how}\n")
        self.say(f"done: {len(self.order)} programs in {self.out / 'observed.tsv'}")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("n539", "walk", "genG"):
        raise SystemExit("usage: run_routes.py <n539|walk|genG> <batches folder, absolute> <results folder, absolute>")
    Runner(sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])).run()
