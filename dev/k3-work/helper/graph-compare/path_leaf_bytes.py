# path_leaf_bytes.py (helper, 29 December 2026; fifth's request for opus): path_words.py with the bytes of a leaf whose storage word is a pointer (48 bytes
# from it), so that the value is compared where the family names differ. A storage word below 65536 is a value itself and is printed as it is. Read only.
import gdb

_LEAF = '''
def leaf_bytes(node):
    sb = u(node + 16)
    if sb < 65536:
        print("  leaf storage word is a value: %d (0x%x)" % (sb, sb))
        return
    try:
        raw = gdb.selected_inferior().read_memory(sb, 48).tobytes()
        print("  leaf storage bytes (48 from 0x%x): %s" % (sb, raw.hex()))
    except gdb.MemoryError:
        print("  leaf storage unreadable at 0x%x" % sb)

'''

_SRC = open("/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare/path_words.py").read()
_SRC = _SRC.replace('print("  leaf: %s" % cell(node))', 'print("  leaf: %s" % cell(node)); leaf_bytes(node)')
_SRC = _SRC.replace("for p in paths:", _LEAF + "for p in paths:", 1)
exec(_SRC)
