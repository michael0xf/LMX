"""THE OTHER VARIANT, prepared and not laid (mac, 28 December; opus's proposal to fable_pc): after a turn ended by sys.endturn() the
actor sleeps as in 230, 1 ms at most and woken by the bell; the period is only for an actor with nothing due. It goes over the tree
that has apply.py (the mend `after sys.endturn the next step follows at once`, 42a1338bd).

Usage: python3 -I short-sleep.py KERNELFOLDER
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])


def edit(name, old, new):
    path = kernel / name
    raw = path.read_bytes()
    text = raw.decode('utf-8').replace('\r\n', '\n')
    assert text.count(old) == 1, (name, text.count(old), old[:120])
    text = text.replace(old, new)
    path.write_bytes((text.replace('\n', '\r\n') if b'\r\n' in raw else text).encode('utf-8'))


# the lane
edit('running_lane.lm2', '''                    if: own != 0 && own\\main_due != 0 && own\\door = 0 && Memory\\cell\\acquire(slot\\runner) = 0 && Exchange\\arena_waits_to_int\\awaited(own) = 0
                        continue
''', '''                    if: own != 0 && own\\main_due != 0 && Memory\\cell\\acquire(slot\\runner) = 0
                        # a short sleep as in 230, ended by the bell: «на endturn он засыпает но не на долго» (the author, 17 December)
                        Post\\box_milliseconds_to_int\\await(box 1U)
                        continue
''')
# the root after sys.endturn
edit('stub.lm2', '''                if: arena = 0 || arena\\door != 0 || Exchange\\arena_waits_to_int\\awaited(arena) != 0
                    Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (fields\\mail)@) Schedule\\item_arena_now_to_uint\\pause(Thread\\item_to_ref_lmx\\schedule(thread) arena Clock\\ulong\\now()))
''', '''                Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (fields\\mail)@) 1U)
''')
# the executor's loop
edit('executor.lm2', '''                    if: own != 0 && own\\turn_ended != 0 && own\\door = 0 && Exchange\\arena_waits_to_int\\awaited(own) = 0
                        continue
''', '''                    if: own != 0 && own\\turn_ended != 0
                        Post\\box_milliseconds_to_int\\await(box 1U)
                        continue
''')
