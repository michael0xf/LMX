# Win64. Check the Array/Structure dispatch at the real Graph index operation.
set pagination off
set confirm off
python
import gdb
def reg(name):
    return int(gdb.parse_and_eval("$" + name))
operations = []
class EndIndex(gdb.FinishBreakpoint):
    def stop(self):
        record = operations.pop()
        print("ARRAY-INDEX op=%s base-dense=%s target-from-base=%s status=%d" %
              (record["op"], ",".join(record["dense"]) or "unobserved",
               ",".join(record["target"]) or "unobserved", reg("eax")))
        return False
class Index(gdb.Breakpoint):
    def __init__(self, name):
        super().__init__("*lmx_graph_" + name, internal=True)
        self.operation = name
    def stop(self):
        base = reg("r8" if self.operation == "write_index_received" else "rdx")
        operations.append({"op": self.operation, "base": base, "dense": [], "target": []})
        EndIndex(gdb.newest_frame(), internal=True)
        return False
class EndQuery(gdb.FinishBreakpoint):
    def __init__(self, query, record):
        super().__init__(gdb.newest_frame(), internal=True)
        self.query, self.record = query, record
    def stop(self):
        answer = reg("rax")
        if self.query == "dense_array":
            self.record["dense"].append(str(int(answer != 0)))
        else:
            self.record["target"].append("same" if answer == self.record["base"] else "other" if answer else "null")
        return False
class Query(gdb.Breakpoint):
    def __init__(self, name):
        super().__init__("*lmx_graph_" + name, internal=True)
        self.query = name
    def stop(self):
        if operations and operations[-1]["base"] == reg("rdx"):
            EndQuery(self.query, operations[-1])
        return False
for operation in ("index_parts", "coordinate_offset", "write_index_received"):
    Index(operation)
for query in ("dense_array", "target"):
    Query(query)
end
run
