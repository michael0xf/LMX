#!/usr/bin/env python3
"""The publication order of tools/build_site_index.py main() on a git-archive copy without the committed search index
(mac-sonnet's plan dev/k3-work/mac-sonnet/index-history/PLAN.md, step 1; mac-opus's order of 25 December).

    python3 -B build_copy.py COPY TRACKED_LIST REPORT_DIR STAGE_DIR

COPY          the copy: `git archive <head>` without html/search-index and without docs/core_catalog/**/*.gz
TRACKED_LIST  the tracked paths of the recorded head, one per line (`git ls-tree -r --name-only <head>`). The copy has no .git,
              so the candidates come from this list, not from `git ls-files` of a work tree (which would add untracked files).
REPORT_DIR    the inputs and the reports of this run (outside the copy)
STAGE_DIR     the staged site of the publication (must not exist; stage_site removes it if it does)

Order, as main() of tools/build_site_index.py: the repository's search index (run_site_search: the same call that wrote the
committed one), then stage_site, which copies the site and rebuilds a site-scoped index. The steps of main() that need git
(refresh_source_files: source provenance) and the link checks are not run: they write no search index. Nothing in tools/ is
changed: the module is imported from the copy, and its ROOT must be the copy.
"""
import importlib.util
import json
import sys
import time
from pathlib import Path
from urllib.parse import urljoin


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    copy, tracked_file, report_dir, stage = (Path(sys.argv[1]).resolve(), Path(sys.argv[2]),
                                             Path(sys.argv[3]).resolve(), Path(sys.argv[4]).resolve())
    if stage.exists():
        sys.exit(f"stage folder exists: {stage}")
    report_dir.mkdir(parents=True, exist_ok=True)
    spec = importlib.util.spec_from_file_location("site_index", copy / "tools" / "build_site_index.py")
    site = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(site)
    if Path(site.ROOT).resolve() != copy:
        sys.exit(f"ROOT of the module is {site.ROOT}, not the copy {copy}")
    candidates = [Path(line) for line in tracked_file.read_text(encoding="utf-8").splitlines() if line]

    phase = {}

    def done(name, started):
        # printed when each phase ends, so a later failure keeps the times of the phases before it
        phase[name] = round(time.perf_counter() - started, 2)
        print(json.dumps({"phase": name, "seconds": phase[name]}), flush=True)

    started = time.perf_counter()
    inputs = site.search_publication_inputs(root=copy, candidates=candidates)
    done("inputs_s", started)
    (report_dir / "inputs.json").write_text(json.dumps(inputs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8",
                                            newline="\n")

    started = time.perf_counter()
    repository_report = site.run_site_search(check=False, report=report_dir / "repository-index-report.json", inputs=inputs)
    done("repository_index_s", started)

    sitemap_url, = [line.split(None, 1)[1] for line in (copy / "robots.txt").read_text().splitlines()
                    if line.startswith("Sitemap: ")]
    base = urljoin(sitemap_url, "./")
    started = time.perf_counter()
    sitemap_content, docs = site.sitemap_document(base)
    done("sitemap_s", started)

    started = time.perf_counter()
    stage_report = site.stage_site(stage, docs, inputs)
    (stage / "sitemap.xml").write_bytes(sitemap_content)
    done("stage_s", started)

    summary = {"copy": str(copy), "indexed_paths": len(inputs["paths"]), "exclusions": len(inputs["exclusions"]),
               "repository_index": {k: v for k, v in repository_report.items() if k != "written"},
               "stage": stage_report, "phase_seconds": phase}
    (report_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8",
                                             newline="\n")
    print(json.dumps({"result": "PASS", **{k: v for k, v in summary.items() if k != "stage"}}, ensure_ascii=False))
    print(json.dumps({"stage": stage_report}, ensure_ascii=False))


if __name__ == "__main__":
    main()
