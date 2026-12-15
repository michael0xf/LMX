# Win64. Read P0 records at entry and the real builder result at return.
# Record layouts are in headers/l1src/p0.lm1.h.
set pagination off
set confirm off
python
import gdb
def integer(address, count=8):
    return int.from_bytes(gdb.selected_inferior().read_memory(address, count).tobytes(), "little")
def text_at(record):
    length = integer(record + 8)
    return gdb.selected_inferior().read_memory(integer(record), length).tobytes().decode()
class Composed(gdb.FinishBreakpoint):
    def __init__(self, fields):
        super().__init__(gdb.newest_frame(), internal=True)
        self.fields = fields
    def stop(self):
        print("ARRAY-INIT fields=%s builder=%d" % (",".join(self.fields), int(gdb.parse_and_eval("$eax"))))
        return False
class Declaration(gdb.Breakpoint):
    def stop(self):
        frame = int(gdb.parse_and_eval("$r9"))
        first = integer(frame)
        if not first or text_at(first) != "[]char":
            return False
        fields = []
        field = integer(integer(frame + 16))
        while field:
            node = integer(field)
            kind = integer(node, 4)
            flags = integer(node + 4, 4)
            if kind != 4 and not (flags & 3):
                record = integer(node + 16)
                if kind == 3:
                    fields.append(text_at(integer(record + 16)))
                else:
                    fields.append("node%d" % kind)
            field = integer(field + 8)
        if fields and fields[0] == "local":
            Composed(fields)
        return False
Declaration("*lm_graph_build_typed_composition", internal=True)
end
run
