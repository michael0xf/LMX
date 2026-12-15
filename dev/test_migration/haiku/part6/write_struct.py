from pathlib import Path
BASE = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph")
OUT = Path("attempts/g8")
texts = {
"struct_actual_declaration": r'''@: Observed (
    int: before 0
    int: calls 0
    int: after 0
)
@: Counter (
    int: steps 0
)
@: Sum (
    int: a 1
    int: b 2
    add(Counter\steps := Counter\steps + a * 10 + b)
)
@: bump_case (
    return: int
    bump:
        Observed\calls := Observed\calls + 1
        return: 9
    end: bump
)
@: main_case (
    main:
        Observed\before := 1
        Sum\add(int: b bump_case\bump())
        Observed\after := 2
    end: main
)
main_case\main()
''',
"struct_actual_default_suppressed": r'''@: Observed (
    int: calls 0
)
@: bump_case (
    return: int
    bump:
        Observed\calls := Observed\calls + 1
        return: 9
    end: bump
)
@: Counter (
    int: steps 0
)
@: Sum (
    int: a bump_case\bump()
    int: b 2
    add(Counter\steps := Counter\steps + a * 10 + b)
)
@: main_case (
    main:
        Sum\add(7)
        Sum\add()
    end: main
)
main_case\main()
''',
"struct_actual_named_data": r'''@: Observed (
    int: before 0
    int: calls 0
    int: after 0
)
@: bump_case (
    return: int
    bump:
        Observed\calls := Observed\calls + 1
        return: 7
    end: bump
)
@: Box (
    int: q 1
)
@: Add (
    int: data 0
    int: other 5
    add(Box\q := other)
)
@: main_case (
    main:
        Observed\before := 1
        Add\add(data := bump_case\bump())
        Observed\after := 2
    end: main
)
main_case\main()
''',
"struct_actual_named_unknown_refused": r'''@: Observed (
    int: before 0
    int: calls 0
    int: after 0
)
@: bump_case (
    return: int
    bump:
        Observed\calls := Observed\calls + 1
        return: 7
    end: bump
)
@: Box (
    int: q 1
)
@: Step (
    int: x 5
    add(Box\q := x)
)
@: main_case (
    main:
        Observed\before := 1
        Step\add(data := bump_case\bump())
        Observed\after := 2
    end: main
)
main_case\main()
''',
"struct_launch_literal": r'''@: Observed (
    int: seen 0
    int: after 0
)
@: Total (
    int: sum 0
)
@: Host (
    int: v 0
    Add(Total\sum := Total\sum + v)
)
@: f_case (
    return: int
    f:
        Host\Add((int: v 5))
        Host\Add((int: v 3))
        return: Total\sum
    end: f
)
@: main_case (
    main:
        Observed\seen := f_case\f()
        Host\Add((int: v 4))
        Observed\after := Total\sum
    end: main
)
main_case\main()
''',
}
for name, code in texts.items():
    base = (BASE / (name + ".lm3")).read_text(encoding="utf-8").split("\n")
    comments = [l for l in base if l.lstrip().startswith("#")]
    out = "\n".join(comments) + "\n" + code
    (OUT / (name + ".lm3")).write_text(out, encoding="utf-8", newline="\n")
    print("wrote", name, len(comments), "comment lines")
