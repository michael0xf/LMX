"""231, the writer of the C (kernel/tool.lm2): the two constants of the text beside the binary, written after the header line.

The header line (`/*@ text*/`, `/* text <length> <hash> <items> <writer> */`) is written by the tool at tool.lm2:1999 through
Splice\\text_count_items_to_ref_char\\headline; this patch adds, right after that header and before the C text, two lines:

    static const unsigned long long lm_text_length = <length of the text beside the binary>ULL;
    static const unsigned long long lm_text_hash = 0x<FNV-1a of that text, the one headline writes>ULL;

Nobody reads them in 231; the start of 232 compares them with the text it reads. They are `static` (opus, 28 December): two C texts linked into one
program must not clash by name. Under -Wall a static constant that nobody reads gives a warning; none of our builds uses -Wall, and 232 reads them.
A graph without text writes no header (head = 0), so it writes none of these lines either.

splice.lm2 is not changed: its comparison builds the header by headline itself and cuts its last 20 bytes, so the header it compares with stays the same.

Usage: python3 -I apply_writer_consts.py TREE   (TREE is a COPY of a checkout; the script refuses a path inside the shared checkout)
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1]).resolve()
shared = pathlib.Path('C:/Nyasha_Planet/LMX').resolve()
if tree == shared or shared in tree.parents:
    sys.exit('refused: the tree is inside the shared checkout; give a copy')
p = tree / 'lmx-dev/kernel-3/kernel/tool.lm2'
b = p.read_bytes()
crlf = b'\r\n' in b
s = b.decode('utf-8').replace('\r\n', '\n')
anchor = '''                    if: result = 0 && head != 0 && LowerOut\\text_word_to_int\\add(headed head) != 0
                        result := 3
'''
assert s.count(anchor) == 1, s.count(anchor)
block = '''                    # 231: the two constants written after the header, the length of the text and its first hash (the FNV-1a of headline, the same function).
                    # Nobody reads them yet: the start of 232 compares them. A graph without text has no header, so it writes none of these lines
                    if: result = 0 && head != 0
                        consts_hash :uint64_t L1CName\\fnv\\hash((cast: (@char) said\\storage) length(said))
                        consts :@LowerText LowerOut\\to_ref_text\\new()
                        if: consts = 0
                            result := 3
                        if: consts != 0 && (LowerOut\\text_word_to_int\\add(consts "static const unsigned long long lm_text_length = ") != 0 || LowerOut\\text_number_to_int\\write(consts length(said)) != 0 || LowerOut\\text_word_to_int\\add(consts "ULL;\\n") != 0 || LowerOut\\text_word_to_int\\add(consts "static const unsigned long long lm_text_hash = 0x") != 0 || Splice\\text_value_to_int\\hexed(consts consts_hash) != 0 || LowerOut\\text_word_to_int\\add(consts "ULL;\\n") != 0 || LowerOut\\text_bytes_count_to_int\\add(headed consts\\bytes consts\\used) != 0)
                            result := 3
                        if: consts != 0
                            LowerOut\\text_to_int\\release(consts)
'''
s = s.replace(anchor, anchor + block)
p.write_bytes(s.replace('\n', '\r\n' if crlf else '\n').encode('utf-8'))
print('applied: the two constants after the header in', p)
