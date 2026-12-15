import subprocess, re, sys
from pathlib import Path
cases_given, sys.argv = sys.argv[1:], sys.argv[:1]
exec(open("run_matrix.py").read().split("FIELD = {")[0])
NAMES = ["lmx_graph_eval_assignment", "lmx_graph_eval_compound", "lmx_graph_eval_update", "lmx_graph_compound_write", "lmx_graph_update_write",
         "lmx_graph_store_source", "lmx_graph_eval_record", "lmx_expr_apply", "lmx_walk_value_bin", "lmx_graph_result_cell",
         "lmx_graph_place_store_scalar", "lmx_graph_store_path_scalar", "lmx_graph_scalar_store_cell", "lmx_graph_frame_leaf_store", "lmx_graph_place_name"]
(out / "names.txt").write_text("\n".join(NAMES) + "\n", encoding="utf-8", newline="\n")
(out / "trace.py").write_bytes((HERE / "values.py").read_bytes())
for case in cases_given:
    (out / "prog.lm3").write_bytes((HERE / ("t-%s.lm3" % case)).read_bytes())
    command = [posix(DRIVER), "--root", posix(ROOT), "sandbox-build", "--cwd", posix(out), "--", "C:/Qt/Tools/mingw1310_64/bin/gdb.exe",
               "-batch", "-nx", "-x", posix(out / "trace.py"), posix(GRAPH)]
    done = subprocess.run(command, capture_output=True, timeout=300, stdin=subprocess.DEVNULL)
    said = (done.stdout + done.stderr).decode("utf-8", "replace")
    found = re.search(r"^sandbox-build log:\s*(.+)$", said, re.M)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace") if found else said
    (out / (case + ".values.log")).write_text(log.replace("\r\n", "\n"), encoding="utf-8")
    print("==", case)
    print(log[log.find("TRACE-BEGIN"):log.find("TRACE-END")] or log[:400])
