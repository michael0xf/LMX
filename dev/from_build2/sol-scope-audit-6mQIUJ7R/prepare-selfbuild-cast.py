"""Prepare a receiving expression at its contract's value boundary."""

from pathlib import Path

job = Path(__file__).resolve().parent
name = Path("src/l2src/l2_frontend_resolve.lm2")
source = Path('C:\\Nyasha_Planet\\LMX\\selfbuild\\src\\l2src\\l2_frontend_resolve.lm2').read_text(encoding="utf-8")
output = Path('C:\\Nyasha_Planet\\LMX\\build2\\sol-p0-selfbuild-haiku\\private\\src\\l2src\\l2_frontend_resolve.lm2')


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one match for {old!r}")
    return text.replace(old, new)


source = replace(
    source,
    """    if: count > 0 && span\\values = 0 && span\\prepared = 0
        if: lm_compiler_value_body(body, (cast: (c.L2ValueSpan@@) (@ primary\\body)), (cast: (int@) (@ primary\\body_n))) != 0
            return: (cast: (int) (1))
        ---
    ---
""",
    """    if: count > 0 && span\\values = 0 && span\\prepared = 0
        if: frame != 0 && c.lm_compiler_frame_head((cast: (const: c.LmP0Node@) span\\node), "cast") != 0
            # The first item is the type. The value starts its own expression.
            c.LmP0Field@: first (cast: (c.LmP0Field@) body\\first_field)
            primary\\body := lm_compiler_value_fields_from(first, count, 1, (cast: (int@) (@ primary\\body_n)))
            if: primary\\body = 0
                return: 1
            ---
        else:
            if: lm_compiler_value_body(body, (cast: (c.L2ValueSpan@@) (@ primary\\body)), (cast: (int@) (@ primary\\body_n))) != 0
                return: 1
        ---
    ---
""",
)
source = replace(
    source,
    """fn: lm_compiler_value_fields_into (c.LmP0Field@: first; int: count; c.L2ValueSpan@: spans; int@: result_length) int""",
    """fn: lm_compiler_value_fields_into (c.LmP0Field@: first; int: count; int: operand_start; c.L2ValueSpan@: spans; int@: result_length) int""",
)
source = replace(
    source,
    """    while: used < count && f != 0
        item := spans + n
""",
    """    while: used < count && f != 0
        if: n = operand_start
            want_value := 1
        item := spans + n
""",
)
source = replace(
    source,
    """fn: lm_compiler_value_fields (c.LmP0Field@: first; int: count; int@: result_length) c.L2ValueSpan@""",
    """fn: lm_compiler_value_fields_from (c.LmP0Field@: first; int: count; int: operand_start; int@: result_length) c.L2ValueSpan@""",
)
source = replace(source, "lm_compiler_value_fields_into(first, count, spans, @ n)",
                 "lm_compiler_value_fields_into(first, count, operand_start, spans, @ n)")
source = replace(
    source,
    """end: lm_compiler_value_fields

# A body owns""",
    """end: lm_compiler_value_fields_from

fn: lm_compiler_value_fields (c.LmP0Field@: first; int: count; int@: result_length) c.L2ValueSpan@
    return: lm_compiler_value_fields_from(first, count, -1, result_length)
end: lm_compiler_value_fields

# A body owns""",
)
source = replace(source, "lm_compiler_value_fields_into(field, count, spans + n, @ one)",
                 "lm_compiler_value_fields_into(field, count, -1, spans + n, @ one)")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(source, encoding="utf-8", newline="\n")
