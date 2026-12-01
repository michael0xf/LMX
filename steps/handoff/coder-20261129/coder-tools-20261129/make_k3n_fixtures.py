"""Sources of the K3n slice 1 fixtures (a Structure result described by a block: one expression returning an existing
Structure). Writes NAME.lm3 into OUT_DIR (LF, no BOM). The expected files are written later by k3n_take_expected.py
from the interpreter of the candidate after their values were derived by hand.

    python make_k3n_fixtures.py OUT_DIR [NAME ...]
"""
import io
import os
import sys

DATA = r'''D:
    Box:
        int: first 7
        int: second 9
    end: Box
    return:
        int: first
        int: second
    end: return
    C:
'''

DATA_SEEN = r'''D:
    int: seen 0
    Box:
        int: first 7
        int: second 9
    end: Box
    return:
        int: first
        int: second
    end: return
    C:
'''

FILES = {
    "sc_nested_identity.lm3": r'''# Entry Main: a result described by a block of places is the Structure the body returns, itself (the book
# #structure-result, #return-in-data; step 21.7 K3). D describes `return:` with `int: first` and `int: second`; C
# returns node\Box, a Structure with those fields. The caller receives that Structure, its identity and not a copy:
# the write through node\result changes D\Box\second. The root places are written and read by their explicit path (the
# book #binding-places). D\Box\second 11, observed 7, result is Box.
@: result 0
int: observed 0
''' + DATA + r'''        return: node\Box
    end: C
end: D
---
Main:
    node\result := D\C()
    node\result\second := 11
    node\observed := node\result\first
''',
    # The same call inside an emitted fn body: the native caller of K4 reads it by the common evaluator.
    "sc_nested_emitted_body.lm3": r'''# Entry Main: the call inside an emitted fn body (step 21.7 K4: a consumed structural call is read by the common
# evaluator from the written application). Bridge receives D\Box itself and writes its second field; Main reads 7.
# D\Box\second 11, result is Box, r 7.
@: result 0
int: r 0
''' + DATA + r'''        return: node\Box
    end: C
end: D
fn: Bridge () int
    node\result := D\C()
    node\result\second := 11
    return: 7
---
Main:
    node\r := Bridge()
''',
    # The returned Structure has a field more than the description names: the described fields are there.
    "sc_nested_extra_field.lm3": r'''# Entry Main: the returned Structure carries a field the description does not name (the book #fn-satisfies: extra
# candidate fields are allowed). D describes `int: first`, `int: second`; C returns node\Box, which also has `extra`.
# The call answers Box itself; its third field is kept. Box 7, 9, 5 -> second 11, observed 5.
@: result 0
int: observed 0
D:
    Box:
        int: first 7
        int: second 9
        int: extra 5
    end: Box
    return:
        int: first
        int: second
    end: return
    C:
        return: node\Box
    end: C
end: D
---
Main:
    node\result := D\C()
    node\result\second := 11
    node\observed := node\result\extra
''',
    # A returned Structure without a described field is refused where the body returns it; the effect stands.
    "sc_nested_missing_field.lm3": r'''# Entry Main: a returned Structure without a field the description names is not the described result (the book
# #structure-result). D describes `int: first`, `int: second`; C writes node\seen and returns node\Other, which has
# `first` and `third`. The call answers 4 and the effect stands: D\seen 1, result 0.
@: result 0
D:
    int: seen 0
    Box:
        int: first 7
        int: second 9
    end: Box
    Other:
        int: first 1
        int: third 3
    end: Other
    return:
        int: first
        int: second
    end: return
    C:
        node\seen := 1
        return: node\Other
    end: C
end: D
---
Main:
    node\result := D\C()
''',
    # A number is not a Structure with the described fields.
    "sc_nested_number.lm3": r'''# Entry Main: a number is not the Structure a block of places describes (the book #structure-result). D describes
# `int: first`, `int: second`; C writes node\seen and returns 7. The call answers 4 and the effect stands: D\seen 1.
@: result 0
D:
    int: seen 0
    return:
        int: first
        int: second
    end: return
    C:
        node\seen := 1
        return: 7
    end: C
end: D
---
Main:
    node\result := D\C()
''',
    "sc_nested_bare_return.lm3": r'''# Entry Main: a bare `return` leaves no result (the book #return-in-data, #structure-result). D describes a block
# of two places; C writes node\seen and returns without a value. The call answers 5 where its value is consumed and
# the effect stands: D\seen 1, result 0.
@: result 0
D:
    int: seen 0
    Box:
        int: first 7
        int: second 9
    end: Box
    return:
        int: first
        int: second
    end: return
    C:
        node\seen := 1
        return
    end: C
end: D
---
Main:
    node\result := D\C()
''',
    "sc_nested_end_of_body.lm3": r'''# Entry Main: the end of the body of a Structure creates no `return` (the book #return-in-data). D describes a
# block of two places; C writes node\seen and ends. The call answers 5 where its value is consumed and the effect
# stands: D\seen 1, result 0.
@: result 0
D:
    int: seen 0
    return:
        int: first
        int: second
    end: return
    C:
        node\seen := 1
    end: C
end: D
---
Main:
    node\result := D\C()
''',
    # A statement call: the result is not consumed, the body's return is still the described one.
    "sc_nested_statement.lm3": r'''# Entry Main: the call as a statement discards its result and completes as it did (the book #structural-call). D
# describes a block of two places; C writes node\seen and returns node\Box. Nothing is stored in result: D\seen 1,
# result 0, D\Box 7, 9.
@: result 0
''' + DATA_SEEN + r'''        node\seen := 1
        return: node\Box
    end: C
end: D
---
Main:
    D\C()
''',
    "sc_nested_statement_mismatch.lm3": r'''# Entry Main: the contract of a call is the one its data describes, consumed or not (the book #return-in-data,
# #structure-result). D describes `int: first`, `int: second`; C writes node\seen and returns node\Other, which has
# `first` and `third`. The statement call answers 4 and the effect stands: D\seen 1.
D:
    int: seen 0
    Other:
        int: first 1
        int: third 3
    end: Other
    return:
        int: first
        int: second
    end: return
    C:
        node\seen := 1
        return: node\Other
    end: C
end: D
---
Main:
    D\C()
''',
    # One place in the block is still a Structure description, not the scalar word.
    "sc_nested_one_field.lm3": r'''# Entry Main: a block of one place describes a Structure with one field, as two do (the book #structure-result: the
# form of the record decides, a block of places). D describes `return:` with `int: first`; C returns node\Solo. The
# caller receives Solo itself: the write through node\result changes D\Solo\first. Solo\first 11, observed 7.
@: result 0
int: observed 0
D:
    Solo:
        int: first 7
    end: Solo
    return:
        int: first
    end: return
    C:
        return: node\Solo
    end: C
end: D
---
Main:
    node\result := D\C()
    node\observed := node\result\first
    node\result\first := 11
''',
    "sc_nested_one_field_number.lm3": r'''# Entry Main: under a block of one place a number is still not the described Structure (the book #structure-result).
# D describes `return:` with `int: first`; C returns 7. The call answers 4: result 0, D\Solo\first 7.
@: result 0
D:
    Solo:
        int: first 7
    end: Solo
    return:
        int: first
    end: return
    C:
        return: 7
    end: C
end: D
---
Main:
    node\result := D\C()
''',
    # The explicit receiver call gives the code: the same data describes the result.
    "sc_nested_explicit_call.lm3": r'''# Entry Main: `call` and an ordinary Structure call return by one contract (the book #return-in-data). D describes a
# block of two places; `call(code := D\C)` answers D\Box itself. The write through node\result changes D\Box\second:
# D\Box\second 11, observed 7, result is Box.
@: result 0
int: observed 0
''' + DATA + r'''        return: node\Box
    end: C
end: D
---
Main:
    node\result := call(code := D\C)
    node\result\second := 11
    node\observed := node\result\first
''',
}


def main():
    out = sys.argv[1]
    names = sys.argv[2:] or sorted(FILES)
    os.makedirs(out, exist_ok=True)
    for name in names:
        text = FILES[name]
        assert "\r" not in text and text.endswith("\n"), name
        with io.open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
        print("%s %d lines" % (name, text.count("\n")))


if __name__ == "__main__":
    main()
