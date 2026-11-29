# coder: the adapter of a machine body (lm_graph_emit_methods of l2_graph_tool.lm2) decides by the code object, not by
# a field of the local frame: a method object always reaches the adapter with its code part open (the dispatch of
# lmx_graph_invoke_data_value takes the entry of a method object for that body alone), so the machine body applies to a
# method object; any other code -- the whole source record, the declaration itself, reached through the entry installed
# on it -- runs by the executor of the open frame. (A field of a local frame value is not addressable in generated L1:
# l1trans wrote `l2_frame->body`, p.c error of 2026-11-26 08:20.)
#   python -I s3f_adapter.py FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text
old_comment = (
    "            # The machine body runs when the frame it opened holds the body it was written for: the code part of the\n"
    "            # method object the traversal made from this declaration. A launch that selected the whole source record\n"
    "            # (the declaration itself) opens another body: the executor of the open frame runs it, as the interpreter\n"
    "            # does (lmx_graph_method_run_value takes the body of the frame; the machine body would enter a body\n"
    "            # outside it and lmx_graph_work_scope refuses it).\n")
new_comment = (
    "            # The machine body is written for the code part of the method object the traversal made from this\n"
    "            # declaration, and it runs for a method object alone: the dispatch into an entry (lmx_graph_invoke_data_value)\n"
    "            # gives a method object that body. The entry is installed on the declaration too (below) and is inherited\n"
    "            # by the object; a launch that selected the whole source record, the declaration itself, reaches the\n"
    "            # adapter with that record open as the body: the executor of the open frame runs it, as the interpreter\n"
    "            # does (lmx_graph_method_run_value takes the body of the frame; the machine body would enter a body\n"
    "            # outside it and lmx_graph_work_scope refuses it).\n")
old_condition = "        if: lmx_graph_method(l2_g, lmx_call_code) != 0 && l2_frame\\\\body = lmx_graph_method_code(l2_g, lmx_call_code)\\n"
new_condition = "        if: lmx_graph_method(l2_g, lmx_call_code) != 0\\n"
assert text.count(old_comment) == 1, text.count(old_comment)
assert text.count(old_condition) == 1, text.count(old_condition)
text = text.replace(old_comment, new_comment).replace(old_condition, new_condition)
io.open(path, 'w', encoding='utf-8', newline='').write(text)
print('adapter: the comment and the condition replaced')
