"""Count the instructions of NoMap.run at GCC -O0. Count jumps, including
untaken branches. No call of another method runs inside the measured loop."""
import sys

inside = False
seen = 0
block = []
size = 0


def emit():
    global size
    if size:
        print("\tmovq %r11, save_r11(%rip)")
        print("\tmovq steps(%rip), %r11")
        print(f"\tleaq {size}(%r11), %r11")
        print("\tmovq %r11, steps(%rip)")
        print("\tmovq save_r11(%rip), %r11")
    sys.stdout.writelines(block)
    block.clear()
    size = 0


for line in sys.stdin:
    text = line.strip()
    if text.startswith("l_NoMap_NoMap_run_") and text.endswith(":"):
        inside = True
        seen += 1
    if text.startswith(".cfi_endproc") and inside:
        emit()
        inside = False
    if not inside:
        sys.stdout.write(line)
    elif text.endswith(":"):
        emit()
        sys.stdout.write(line)
    else:
        block.append(line)
        if text and not text.startswith((".", "#")):
            size += 1
            if text.startswith(("j", "ret", "call")):
                emit()
assert seen == 1 and not inside
