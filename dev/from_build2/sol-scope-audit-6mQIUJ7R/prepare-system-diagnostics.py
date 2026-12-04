import hashlib
import re
import shutil
from pathlib import Path


job = Path(__file__).resolve().parent
relative = "src/l2src/lmx_graph_run.lm2"
source = (job / "system-namespace-preview" / relative).read_text(encoding="utf-8")


def replace(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)


replace(
    "if: c.lmx_graph_has_result(g, code) != 0\n        if: lmx_graph_result_type(g, code, @ result_abi, @ result_source) = c.LMX_TYPE_NONE",
    "if: c.lmx_graph_has_result(g, code) != 0 && lmx_graph_result_reference(g, code) = 0\n        if: lmx_graph_result_type(g, code, @ result_abi, @ result_source) = c.LMX_TYPE_NONE",
)
replace(r"""    # A result described by a block belongs to a structural launch alone, as the reference result does.
    if: result_description != 0 && (body != code || data = code)
        return: 5
    if: result != 0
        # The reference result (`return: @`) belongs to a structural launch alone (lmx_graph_launch_structure_value): an
        # ordinary Structure executed as code over a data that is not itself. A callable of the FN pool still declares a scalar.
        if: lmx_graph_reference_result_word(g, result) != 0
            if: body != code || data = code
                return: 5
            ---
        else:
            result_abi := (cast: (@) c.lmx_graph_scalar_binding(result, @ result_source))
            result_type := c.lmx_graph_scalar_type((cast: (const: c.LmxScalarABI@) result_abi))
            if: result_type = c.LMX_TYPE_NONE
                return: 5
            ---
        ---
    ---
    refs :=""", r"""    if: result_description != 0 && (body != code || data = code)
        return: 5
    int: reference_result lmx_graph_reference_result_word(g, result)
    if: reference_result != 0 && c.lmx_graph_method(g, code) = 0 && (body != code || data = code)
        return: 5
    if: result != 0 && reference_result = 0
        result_abi := (cast: (@) c.lmx_graph_scalar_binding(result, @ result_source))
        result_type := c.lmx_graph_scalar_type((cast: (const: c.LmxScalarABI@) result_abi))
        if: result_type = c.LMX_TYPE_NONE
            return: 5
        ---
    ---
    refs :=""")
replace("if: result != 0\n                destination := c.lmx_walk_result_storage(g\\arena, result_type,", "if: result != 0 && reference_result = 0\n                destination := c.lmx_walk_result_storage(g\\arena, result_type,")
replace("""                if: status = 0 && result != 0
                    status := lmx_graph_result_receive_as(g, result_type, result_abi, @ result_value)
                ---
""", """                if: status = 0 && result != 0
                    if: reference_result != 0
                        status := lmx_graph_result_receive(g, code, @ result_value)
                    else:
                        status := lmx_graph_result_receive_as(g, result_type, result_abi, @ result_value)
                    ---
                ---
""")

# Prepare the selected DATA's ordinary declarations without running its initializers.
replace("""        if: status = 0
            status := lmx_graph_check_levels(g, data, body, duplicate)
        if: status = 0
            status := lmx_graph_preflight_scope""", """        if: status = 0
            status := lmx_graph_check_levels(g, data, body, duplicate)
        if: status = 0 && data != body
            status := lmx_graph_space_declarations(g, data)
        if: status = 0
            status := lmx_graph_preflight_scope""")

# A declaration's written name precedes the initializer but does not evaluate.
# Resolve the numeric assignment destination separately after confirming its path is passive.
replace(r"""        i := 0U
        while: i < c.lmx_graph_count(scope) && c.lmx_graph_get_in(g, scope, i) != part
            raw := c.lmx_graph_get_in(g, scope, i)
            if: lmx_graph_call_passive_operand(g, body, part, raw) = 0
                return: 0
            i := i + 1U
        if: i = c.lmx_graph_count(scope)
""", r"""        i := 0U
        while: i < c.lmx_graph_count(scope) && c.lmx_graph_get_in(g, scope, i) != part
            raw := c.lmx_graph_get_in(g, scope, i)
            if: i = 0U && c.lmx_graph_declaration_place_name(g, (cast: (@) scope)) != 0 && c.lmx_graph_word_text(g, raw) = c.lmx_graph_declaration_place_name(g, (cast: (@) scope))
                i := i + 1U
                continue
            ---
            if: lmx_graph_call_passive_operand(g, body, part, raw) = 0
                return: 0
            i := i + 1U
        if: i = c.lmx_graph_count(scope)
""")

replace("# code). Nothing of target runs. found takes the check's answer (0, no refusal). 0, or 1/4/5 when it cannot be made.\nfn: lmx_graph_system_check (c.LmxGraph@: g; c.Lmx@: target; int@: found) int", "# code). Nothing of target runs. The result is a Structure of diagnostics.\nfn: lmx_graph_system_check (c.LmxGraph@: g; c.Lmx@: target; c.LmxWalkValue@: result) int")
replace(r"""    status := lmx_graph_compile_from(g, target, data, body, 0, 0, 0)
    lmx_graph_space_close(g, opened)
    if: status = 4
        return: 4
    found[0] := status
    return: 0
end: lmx_graph_system_check
""", r"""    char@: duplicate 0
    status := lmx_graph_compile_from(g, target, data, body, 0, 0, @ duplicate)
    lmx_graph_space_close(g, opened)
    if: status = 1 || status = 4
        return: status
    return: lmx_graph_check_result(g, status, duplicate, result)
end: lmx_graph_system_check

# The selected check stops at its first proven failure. Its result owns the
# diagnostic records. The execution boundary roots result while it is filled.
fn: lmx_graph_check_result (c.LmxGraph@: g; int: status; char@: duplicate; c.LmxWalkValue@: result) int
    c.Lmx@: issues c.lmx_graph_lmx(g, 0, (cast: (size_t) (status != 0)))
    c.Lmx@: issue 0
    @: code void 0
    @: name void 0
    if: issues = 0 || c.lmx_walk_value_cell(g\arena, (cast: (@) issues), result) != c.LMX_WALK_OK
        return: 4
    if: status = 0
        return: 0
    issue := c.lmx_graph_lmx(g, issues, 1U + (cast: (size_t) (duplicate != 0)))
    if: issue = 0 || c.lmx_graph_put_in(g, issues, 0U, (cast: (@) issue)) != 0
        return: 4
    code := c.lmx_graph_int(g, status)
    if: code = 0 || c.lmx_graph_name(g, code, "code", 4U) != 0 || c.lmx_graph_put_in(g, issue, 0U, code) != 0
        return: 4
    if: duplicate != 0
        name := c.lmx_graph_word_of(g, duplicate)
        if: name = 0 || c.lmx_graph_name(g, name, "name", 4U) != 0 || c.lmx_graph_put_in(g, issue, 1U, name) != 0
            return: 4
        ---
    ---
    return: 0
end: lmx_graph_check_result
""")
replace("    int: found 0\n    int: status 0\n    if: arena = 0 || result = 0", "    int: status 0\n    if: arena = 0 || result = 0")
replace("""        status := lmx_graph_system_check(g, target, @ found)
    if: status = 0
        status := c.lmx_expr_make_int(found, result)
""", """        status := lmx_graph_system_check(g, target, result)
""")
replace("fn: check (@: target) int` with an empty", "fn: check (@: target) lmx` with an empty")
replace('c.lmx_graph_put_in(g, decl, 2U, c.lmx_graph_word(g, "int", 3U))', 'c.lmx_graph_put_in(g, decl, 2U, c.lmx_graph_word(g, "lmx", 3U))')

stage = job / "tree-system-diagnostics-v1"
shutil.copytree(job / "tree-explicit-call-preflight-v4", stage)
path = stage / relative
path.write_text(source, encoding="utf-8", newline="\n")
manifest = stage / "inputs.sha256"
digest = hashlib.sha256(path.read_bytes()).hexdigest()
inputs, changes = re.subn(rf"(?m)^\S+( +\*?{re.escape(relative)})$", rf"{digest}\1", manifest.read_text(encoding="utf-8"))
assert changes == 1
manifest.write_text(inputs, encoding="utf-8", newline="\n")
print(stage)
