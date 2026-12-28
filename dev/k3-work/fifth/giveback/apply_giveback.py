# apply_giveback.py KERNELFOLDER (over refs/opus/graph2x): after the graph of a start is read, the C library is asked to give the freed memory back to the system (opus and
# fable_pc, 28 December: 85 MB resident after the load of the tool, 70 after malloc_trim). One method of the platform's layer, `heap\given_back`, called once by the
# stub. Linux (glibc, the `default:` branch) malloc_trim(0); macOS malloc_zone_pressure_relief(NULL, 0); Windows _heapmin()
import io, os, sys

kernel = sys.argv[1]
if not os.path.exists(os.path.join(kernel, "platform.lm2")):
    sys.exit("apply_giveback.py: no kernel folder: " + kernel)


def mend(name, pairs):
    path = os.path.join(kernel, name)
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))


def method(body):
    return """                # the memory that was freed goes back to the system, not only to the library's free lists
                heap:
                    return: int
                    given_back:
""" + body + """                        return: 0
                    ---
"""


mend("platform.lm2", [
    ("""        include: "<windows.h>"
""", """        include: "<windows.h>"
        include: "<malloc.h>"
"""),
    ("""        include: "<mach-o/dyld.h>"
""", """        include: "<mach-o/dyld.h>"
        include: "<malloc/malloc.h>"
"""),
    ("""    default:
        include: "<dirent.h>"
""", """    default:
        include: "<dirent.h>"
        include: "<malloc.h>"
"""),
    ("""            win:
                # THE BELL""", """            win:
""" + method("                        c._heapmin()\n") + """                # THE BELL"""),
    ("""            mac:
                bell_made:
""", """            mac:
""" + method("                        c.malloc_zone_pressure_relief(c.NULL 0U)\n") + """                bell_made:
"""),
    ("""            default:
                bell_made:
""", """            default:
""" + method("                        c.malloc_trim(0U)\n") + """                bell_made:
"""),
])
mend("stub.lm2", [("""                arena\\program_graph := root
""", """                arena\\program_graph := root
                # the reading of the graph is over: what it took and freed goes back to the system
                Platform\\heap\\given_back()
""")])
print("ok the heap is given back after the load: platform, stub")
