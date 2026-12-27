#!/usr/bin/env python3
# the text of a graph beyond the stored items is written from a view (splice.lm2 joined): the view's parent is empty, so a reference into a package (`@(Impl\seven)`) reached no root and no text was
# made; then the tool could not compare its own C and walked every method (+53e9 instructions for one field). The writer is told the true root (examples, 26 December; opus). Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new, count=1):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == count, (name, old[:90], text.count(old))
    texts[name] = text.replace(old, new)


lay("layout.lm2", """        WriterState:
            # 1 where the text written is that of a saved graph (sys.toLmx)""", """        WriterState:
            # not 0 where the Structure written is a view of the root's cells: the root that paths are written from and that the view's children have for parent
            of_root :@KernelLmx
            # 1 where the text written is that of a saved graph (sys.toLmx)""")
lay("layout.lm2", """            own_product :int, own_candidate :int
""", """            own_product :int, own_candidate :int
            # not 0 while the writer writes a view of the root's cells (splice.lm2 joined): the true root
            writer_root :@KernelLmx
""")
# the writer's state is told the true root where the arena holds one
lay("writer.lm2", """                state\\saved := saved
""", """                state\\saved := saved
                state\\of_root := arena\\writer_root
""")
# told and pathed: the root is the view's true one
lay("writer.lm2", """                root :@KernelLmx (state\\forms + 0U)\\node
""", """                root :@KernelLmx (state\\forms + 0U)\\node
                if: state\\of_root != 0
                    root := state\\of_root
""", 2)
lay("splice.lm2", """                rest :@KernelLmx Writer\\arena_structure\\text(arena view)
""", """                arena\\writer_root := root
                rest :@KernelLmx Writer\\arena_structure\\text(arena view)
                arena\\writer_root := 0
""")
for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
