# battery-str09, item 3 — p0_same: linux-s5-14 (A) vs linux-str09 (B)

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.

    python3 -I p0_same.py GRAPH_s5-14 GRAPH_str09 REPO/tests/parser/current \
        REPO/tests/parser/current/expectations.json

(same script as battery-str08 item 3; corpus = the str08-battery snapshot.)

Result: `SAME 1461, DIFFERENT 18` (`p0_same.log`). The 18 DIFFERENT rows are
exactly six files × the three legs (plain, flags, nodes):

    quotes_block_n3.lmx  quotes_block_n4.lmx  quotes_block_n80.lmx
    string_mark_block.lmx
    blank_08a_blank_inside_block_text.lmx
    parts_constructs.lmx

all six the `=`-block-text files; every exit pair is `0 0` (both graphs accept;
the trees differ by the fenced atoms / the MIX shift). No quoted or non-block
file differs on any leg. Comparison total 1479 = the same 493 files × 3 as the
s5-14 acceptance run.
