"""Count the original GCC instructions executed by the single-threaded idle_l11.
Split at labels, calls and branches, including their fallthroughs. Update the total
without disturbing flags, registers or the red zone. System and external library
code isn't in the assembly, so this is an estimate of the whole process cost.
"""
import sys
infn=driver=False
block=[]
size=tracks=ends=0
def flush():
    global size
    if size:
        print(f'\tmovq %r11, idle_save(%rip)\n\tmovq idle_total(%rip), %r11\n\tleaq {size}(%r11), %r11\n\tmovq %r11, idle_total(%rip)\n\tmovq idle_save(%rip), %r11')
    sys.stdout.writelines(block)
    size=0
    block.clear()
for line in sys.stdin:
    x=line.strip()
    if x.startswith('.cfi_startproc'):
        infn=True
    if x.startswith('.cfi_endproc'):
        flush()
        infn=driver=False
    if x.endswith(':') and x.startswith('l_IdleLarge_'):
        driver=True
        sys.stdout.write(line)
        print('\tmovq $0, idle_total(%rip)')
        continue
    if not infn:
        sys.stdout.write(line)
        continue
    if x.endswith(':'):
        flush()
        sys.stdout.write(line)
    elif not x or x.startswith(('.','#')):
        block.append(line)
    else:
        op=x.split()[0]
        size+=1
        if driver and op.startswith('ret'):
            flush()
            print('\tmovq idle_total(%rip), %r11\n\tmovq %r11, idle_run(%rip)')
            print(line,end='')
            ends+=1
            continue
        block.append(line)
        if op.startswith(('j','ret','call','loop','ud2')):
            flush()
            if driver and op.startswith('call') and 'l_Collection_arena_thread_collect_' in x:
                tracks+=1
                print('\tmovq idle_total(%rip), %r11\n\tmovq idle_index(%rip), %r10\n\tmovq %r11, idle_samples(,%r10,8)\n\taddq $1, idle_index(%rip)')
flush()
assert tracks==ends==1, (tracks,ends)
