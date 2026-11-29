"""S2-RECEIPT-TRACES.md: the hand-written text of S2-RECEIPT-TRACES.head.md and the launch table made from the
summaries of trace_launch.py.

    python -I -B gen_s2_doc.py CANDIDATE_LAUNCH_DIR BASE_LAUNCH_DIR [BASE_LAUNCH_DIR ...]
"""
from pathlib import Path
import hashlib
import re
import sys

HERE = Path(__file__).resolve().parent


def sections(directory):
    """(program, route) -> (binary line, outcome line, launch lines) of one summary."""
    found, key = {}, None
    for line in (Path(directory) / "summary.txt").read_text(encoding="utf-8").split("\n"):
        head = re.match(r"== (\w+)-(interp|native): (\S+) (\w+) \| source (\w+)", line)
        if head:
            key = (head.group(1), head.group(2))
            found[key] = {"binary": head.group(4), "source": head.group(5), "outcome": "", "launches": []}
        elif key and re.match(r"   (NO EXIT|exit )", line):
            found[key]["outcome"] = line.strip()
        elif key and re.match(r"   \d+ (invoke_data_value|launch_prepared) ", line):
            found[key]["launches"].append(line.strip())
    return found


def parts(line):
    shape = re.match(r"\d+ (\w+) code (.*?) \| code parent (.*?) \| DATA (.*?) \(its parent .*?\) \| "
                     r"DATA is the code's parent: (\w+)(?: \| body (.*?))? \| (status \d+|NO ANSWER)$", line)
    clean = lambda text: re.sub(r"@0x[0-9a-f]+", "", text or "").replace("body of @: D", "D")
    assert shape, line
    function, code, parent, data, same, body, status = shape.groups()
    return function, clean(code), clean(parent), clean(data), same, clean(body), status


def answered(outcome):
    said = re.findall(r"'(?:l2_eternal_driver: exit (\d+), expected (\d+)|graph: run answered (\d+)|(lmx: R0 was stopped)[^']*)'",
                      outcome)
    text = []
    for code, expected, run, stopped in said:
        if code:
            text.append("выход %s" % code)
        if run:
            text.append("run answered %s" % run)
        if stopped:
            text.append("R0 остановлен")
    if not said and outcome.startswith("exit 0"):
        return "выход равен ожидаемому"
    return ", ".join(text)


def rows(found, label):
    out = []
    for (program, route), section in found.items():
        for line in section["launches"]:
            function, code, parent, data, same, body, status = parts(line)
            if function != "launch_prepared" and any(parts(other)[0] == "launch_prepared" and parts(other)[1] == code
                                                     for other in section["launches"]):
                continue
            out.append("| `%s` | %s | %s | `%s` | `%s` | `%s` | %s | %s |"
                       % (program, label, route, code, parent, data, "да" if same == "yes" else "нет",
                          status.split()[-1]))
    return out


def routes_agree(found):
    said = []
    for (program, route), section in found.items():
        if route != "native":
            continue
        other = found[(program, "interp")]
        left = [parts(line) for line in other["launches"]]
        right = [parts(line) for line in section["launches"]]
        said.append((program, left == right))
    return said


def main():
    candidate = sections(sys.argv[1])
    base = {}
    for directory in sys.argv[2:]:
        base.update(sections(directory))
    text = (HERE.parent / "S2-RECEIPT-TRACES.head.md").read_text(encoding="utf-8").rstrip("\n")
    table = ["", "", "## Запуски", "",
             "Одна строка на запуск (`lmx_graph_launch_prepared`, а где его нет — `lmx_graph_invoke_data_value`; когда есть",
             "оба, их code, parent и DATA совпадают, и показан первый). `D` — тело записи `@: D`. «=» — DATA совпадает с",
             "физическим родителем code.", "",
             "| Программа | Ядро | Маршрут | code | parent code | DATA | = | статус |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    table += rows(candidate, "`s2k01`") + rows(base, "`s1k04`")
    table += ["", "Строки запусков interp и native кандидата совпадают: " + ", ".join(
        "`%s` %s" % (program, "да" if same else "**нет**") for program, same in routes_agree(candidate)) + ".", "",
        "## Прогоны и бинарники", "",
        "| Программа | Ядро | Маршрут | бинарник | исходник | итог |", "| --- | --- | --- | --- | --- | --- |"]
    for found, label in ((candidate, "`s2k01`"), (base, "`s1k04`")):
        for (program, route), section in found.items():
            table.append("| `%s` | %s | %s | `%s` | `%s` | %s |" % (
                program, label, route, section["binary"], section["source"], answered(section["outcome"])))
    out = HERE.parent / "S2-RECEIPT-TRACES.md"
    out.write_text(text + "\n".join(table) + "\n", encoding="utf-8", newline="\n")
    data = out.read_bytes()
    assert not [c for c in data if c < 32 and c not in (9, 10)]
    print(out, hashlib.sha256(data).hexdigest())


main()
