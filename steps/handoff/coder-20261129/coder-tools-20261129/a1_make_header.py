# Working tool of coder for the slice P0/MIX A1: the record of the stream state goes into the P0 header that the build
# writes (the text of tools/build.lm2). The file given is not touched; the result is written to OUT.
#   python -I a1_make_header.py SRC OUT
import io
import sys

OLD = "end: LmP0Stack\\n\\nstruct: LmP0Dump\\n"
NEW = ("end: LmP0Stack\\n\\nstruct: LmP0StreamState\\n"
       "    # The state of the stream automaton at a returned boundary (lm_p0_parse_stream_step): the place in the source, the\\n"
       "    # line, the stacks, what is pending and the flags that were the locals of lm_p0_parse_stream.\\n"
       "    size_t: offset\\n"
       "    size_t: line\\n"
       "    @: LmP0IndentStack indent_stack\\n"
       "    @: LmP0Stack stack\\n"
       "    @: LmP0PendingDelimiter pending\\n"
       "    @: LmP0PendingMix pending_mix\\n"
       "    @: LmP0StreamEvent event\\n"
       "    int: has_last_physical_level\\n"
       "    int: group_base_set\\n"
       "    size_t: last_physical_level\\n"
       "end: LmP0StreamState\\n\\nstruct: LmP0Dump\\n")


def main():
    source, out = sys.argv[1:3]
    text = io.open(source, encoding="utf-8", newline="").read()
    if text.count(OLD) != 1:
        raise SystemExit("the anchor is met %d times" % text.count(OLD))
    io.open(out, "w", encoding="utf-8", newline="").write(text.replace(OLD, NEW))
    print("wrote %s" % out)


if __name__ == "__main__":
    main()
