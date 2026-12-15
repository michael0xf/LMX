"""Candidate A of the d5 fix as an overlay file, outside the repository tree: a copy of the repository's
lmx_graph_run.lm2 with one block of lmx_graph_work_capture_context replaced.

    python d5_cand_a.py REPO_RUN_LM2 OUT_RUN_LM2
"""
import sys

OLD = """    if: lmx_graph_work_data_find(g, frame, (cast: (c.Lmx@) frame\\data), name, @ slot) = 1U
        value := c.lmx_graph_get_in(g, frame\\data, slot)
        head := c.lmx_graph_name_of(g, value)
        if: c.lmx_graph_kind(g, value) = 4 && head != 0 && head != state\\w_int && head != state\\w_at
            return: 0
        return: lmx_graph_work_require(g, frame, name)
    ---
"""

NEW = """    if: lmx_graph_work_data_find(g, frame, (cast: (c.Lmx@) frame\\data), name, @ slot) = 1U
        value := c.lmx_graph_get_in(g, frame\\data, slot)
        head := c.lmx_graph_name_of(g, value)
        if: c.lmx_graph_kind(g, value) = 4 && head != 0 && head != state\\w_int && head != state\\w_at
            # A declaration of fn or sub whose argument the traversal computes is no reference the code can read before it
            # is applied: the name is required and nothing is bound to it yet. It takes the free row of such a name, and a
            # read reaches the declaration (lmx_graph_select_binding, lmx_graph_data_reach_next).
            if: (head != state\\w_fn && head != state\\w_sub) || lmx_graph_binding_method(g, (cast: (c.Lmx@) frame\\data), value) != 0 || lmx_graph_fn_written(g, value) != 0
                return: 0
            ---
        else:
            return: lmx_graph_work_require(g, frame, name)
        ---
    ---
"""


def main():
    text = open(sys.argv[1], encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("the block is found %d times" % text.count(OLD))
    open(sys.argv[2], "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("candidate A written: %d bytes" % len(text.replace(OLD, NEW).encode("utf-8")))


if __name__ == "__main__":
    main()
