r"""The three lines of the launch parameter of the first build, written into a checkout by exact anchors: the field `launch` of
ThreadFields (kernel/layout.lm2), its making in Message … create (kernel/message.lm2), the accessor beside `…\parent`
(kernel/thread.lm2). Usage: launch_parameter.py <checkout>
Each anchor must be there exactly once; nothing is written if one is not."""
from pathlib import Path
import sys

root = Path(sys.argv[1]).resolve()
kernel = root / "lmx-dev/kernel-3/kernel"
BACKSLASH = chr(92)
edits = [
    (kernel / "layout.lm2",
     "        entered_from :@@\n",
     "        entered_from :@@\n"
     "        # the launch record of the first build (ExecutorSettingsFields: the arguments and the environment), which the stub sets\n"
     "        # before it calls R0 and R0 reads. It is a runtime value, not an argument of the program and not a field of its graph:\n"
     "        # when mail exists the same record comes as an ordinary Message and the field goes. The Thread may keep it to its end:\n"
     "        # the close of a Thread reads no such slot (two native runs of the first build, 19 December, with and without a clearing,\n"
     "        # both released the Message)\n"
     "        launch :@@\n"),
    (kernel / "message.lm2",
     "                thread" + BACKSLASH + "entered_from := RuntimeRecords" + BACKSLASH + "arena_value_to_ref_ref" + BACKSLASH + "make(arena 0)\n",
     "                thread" + BACKSLASH + "entered_from := RuntimeRecords" + BACKSLASH + "arena_value_to_ref_ref" + BACKSLASH + "make(arena 0)\n"
     "                thread" + BACKSLASH + "launch := RuntimeRecords" + BACKSLASH + "arena_value_to_ref_ref" + BACKSLASH + "make(arena 0)\n"),
    (kernel / "thread.lm2",
     "            return: (cast: (@KernelLmx) (fields" + BACKSLASH + "parent)@)\n"
     "        children:\n",
     "            return: (cast: (@KernelLmx) (fields" + BACKSLASH + "parent)@)\n"
     "        # the launch record of the first build, which the stub sets before it calls R0; 0 where it set none\n"
     "        launch:\n"
     "            fields :@ThreadFields item_to_ref_ThreadFields" + BACKSLASH + "fields(item)\n"
     "            if: fields = 0\n"
     "                return: 0\n"
     "            return: (cast: (@KernelLmx) (fields" + BACKSLASH + "launch)@)\n"
     "        children:\n"),
]
texts = []
for path, old, new in edits:
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise SystemExit("%s: the anchor is there %d times, not once; nothing written" % (path.name, text.count(old)))
    texts.append((path, text.replace(old, new)))
for path, text in texts:
    path.write_text(text, encoding="utf-8", newline="\n")
    print("written:", path.relative_to(root).as_posix())
