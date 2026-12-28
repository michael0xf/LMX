"""A waiting actor looks again once in its period, 100 ms by default, not once a millisecond (mac, 28 December; the author's order by opus).

The period is a setting of the actor and stands beside its limit (ScheduleFields); no form of the language sets it yet, as none sets
the limit. A letter rings the bell of the box, so does a turn given back and now a request to stop; a limit of the turn or the time of
an awaited answer that is nearer than the period shortens the wait.

Usage: python3 -I apply.py KERNELFOLDER      (over base231: dev/k3-work/opus/base231)
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])


class Source:
    def __init__(self, name):
        self.path = kernel / name
        self.raw = self.path.read_bytes()
        self.text = self.raw.decode('utf-8').replace('\r\n', '\n')

    def edit(self, old, new):
        assert self.text.count(old) == 1, (self.path.name, self.text.count(old), old[:120])
        self.text = self.text.replace(old, new)

    def save(self):
        crlf = b'\r\n' in self.raw
        self.path.write_bytes((self.text.replace('\n', '\r\n') if crlf else self.text).encode('utf-8'))


layout = Source('layout.lm2')
layout.edit('''            started :@ulong, limit :@ulong
            state :@int
            lane :@@, body :@@
''', '''            started :@ulong, limit :@ulong
            # how long the actor sleeps before it looks again while it waits, milliseconds: a setting of the actor, beside its limit
            period :@ulong
            state :@int
            lane :@@, body :@@
''')
layout.save()

schedule = Source('schedule.lm2')
schedule.edit('''                fields\\limit := RuntimeRecords\\arena_value_to_ref_ulong\\make(arena limit)
''', '''                fields\\limit := RuntimeRecords\\arena_value_to_ref_ulong\\make(arena limit)
                # the default period (the author, 28 December): more often than that is suspicious
                fields\\period := RuntimeRecords\\arena_value_to_ref_ulong\\make(arena 100U)
''')
schedule.edit('''                return: (fields\\state)@
            ---
        item_to_int:
''', '''                return: (fields\\state)@
            ---
        item_arena_now_to_uint:
            item :@KernelLmx
            arena :@KernelArena
            now :ulong
            return: uint
            # how long a waiting actor sleeps now: its period, shortened by a limit of its turn or by the time of an answer that its arena awaits (arena 0 where
            # no answer is to be judged now). What else it waits for rings the bell of its box
            pause:
                fields :@ScheduleFields item_to_ref_ScheduleFields\\fields(item)
                if: fields = 0
                    return: 1U
                span :ulong (fields\\period)@
                if: (fields\\limit)@ != 0U && (fields\\state)@ = state\\waiting
                    gone :ulong Clock\\stamp_now\\read((fields\\started)@ now)
                    if: gone >= (fields\\limit)@
                        return: 1U
                    if: (fields\\limit)@ - gone < span
                        span := (fields\\limit)@ - gone
                if: arena != 0
                    due :ulong Exchange\\arena_now_to_ulong\\left(arena now)
                    if: due < span
                        span := due
                if: span = 0U
                    return: 1U
                return: (cast: (uint) span)
            ---
        item_to_int:
''')
schedule.save()

exchange = Source('exchange.lm2')
exchange.edit('''        arena_box_to_ref_ExchangeWait:
            arena :@KernelArena
            box :@KernelLmx
''', '''        arena_now_to_ulong:
            arena :@KernelArena
            now :ulong
            return: ulong
            # how long until the nearest awaited answer runs out of time, 0 where one has; the greatest number where none will
            left:
                nearest :ulong (cast: (ulong) -1)
                at :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                while: at != 0
                    if: at\\expiry != 0 && at\\told = 0 && at\\late != 0
                        if: now >= at\\expiry
                            return: 0U
                        if: at\\expiry - now < nearest
                            nearest := at\\expiry - now
                    at := at\\next
                return: nearest
        ---
        arena_waits_to_int:
            arena :@KernelArena
            return: int
            # 1 where an answer that was asked for has neither come nor run out: its letter rings the bell of the box
            awaited:
                at :@ExchangeWait (cast: (@ExchangeWait) arena\\waits)
                while: at != 0
                    if: at\\told = 0
                        return: 1
                    at := at\\next
                return: 0
        ---
        arena_box_to_ref_ExchangeWait:
            arena :@KernelArena
            box :@KernelLmx
''')
exchange.save()

lane = Source('running_lane.lm2')
lane.edit('''                    # it waits for a letter, a millisecond at the longest: the turns' own limits are counted as before
                    Post\\box_milliseconds_to_int\\await(box 1U)
''', '''                    # it waits for a letter or a stop, each of which rings the bell of the box, for its period at the longest; a stop asked during the step waits not
                    if: Thread\\item_to_int\\running(owner) = 0
                        continue
                    # THE PERIOD IS FOR A THREAD WITH NOTHING TO DO (fable_pc, 28 December). A turn ended by sys.endturn(), or a letter's turn before the main algorithm,
                    # leaves the main algorithm due: the next step follows at once - unless the Thread awaits an answer or a document, or its turn is lent
                    own :@KernelArena Thread\\item_to_ref_KernelArena\\arena(owner)
                    if: own != 0 && own\\main_due != 0 && own\\door = 0 && Memory\\cell\\acquire(slot\\runner) = 0 && Exchange\\arena_waits_to_int\\awaited(own) = 0
                        continue
                    Post\\box_milliseconds_to_int\\await(box Schedule\\item_arena_now_to_uint\\pause(schedule own Clock\\ulong\\now()))
''')
lane.save()

stub = Source('stub.lm2')
stub.edit('''                    Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (mine\\mail)@) 1U)
''', '''                    Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (mine\\mail)@) Schedule\\item_arena_now_to_uint\\pause(Thread\\item_to_ref_lmx\\schedule(thread) 0 Clock\\ulong\\now()))
''')
stub.edit('''                # «на endturn он засыпает но не на долго» (the author, 17 December: LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md): look and sleep shortly; a letter that comes wakes it (the bell of the box)
                Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (fields\\mail)@) 1U)
''', '''                # the turn ended by sys.endturn(): the program has its own work and goes on at once. Only one that awaits an answer or a document sleeps (the author, 17
                # December: LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md), and the answer's letter wakes it by the bell of the box
                if: arena = 0 || arena\\door != 0 || Exchange\\arena_waits_to_int\\awaited(arena) != 0
                    Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (fields\\mail)@) Schedule\\item_arena_now_to_uint\\pause(Thread\\item_to_ref_lmx\\schedule(thread) arena Clock\\ulong\\now()))
''')
stub.save()

executor = Source('executor.lm2')
executor.edit('''                    outcome :int item_entry_ticks_now\\step(item entry 1U Clock\\ulong\\now())
''', '''                    own :@KernelArena Thread\\item_to_ref_KernelArena\\arena(thread)
                    if: own != 0
                        own\\turn_ended := 0
                    mine :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(thread)
                    box :@KernelLmx 0
                    if: mine != 0
                        box := (cast: (@KernelLmx) (mine\\mail)@)
                    before :size_t 0U
                    if: box != 0
                        before := Post\\box_to_size_t\\head(box)
                    outcome :int item_entry_ticks_now\\step(item entry 1U Clock\\ulong\\now())
''')
executor.edit('''                    # R0 gets its next step in the next millisecond slot, as a Thread on its own lane does: the loop does not spin
                    Platform\\ms\\milliseconds(1U)
''', '''                    # R0 waits as a Thread on its own lane does: until the bell of its box or the end of its period; a turn that took a letter while more wait sleeps not
                    if: box != 0 && Post\\box_to_size_t\\head(box) != before && Post\\box_to_size_t\\inbox(box) != 0U
                        continue
                    if: Executor\\root_end\\running(thread) = 0
                        continue
                    if: own != 0 && own\\turn_ended != 0 && own\\door = 0 && Exchange\\arena_waits_to_int\\awaited(own) = 0
                        continue
                    Post\\box_milliseconds_to_int\\await(box Schedule\\item_arena_now_to_uint\\pause(Thread\\item_to_ref_lmx\\schedule(thread) Thread\\item_to_ref_KernelArena\\arena(thread) Clock\\ulong\\now()))
''')
executor.save()

parser = Source('parser_service.lm2')
parser.edit('''                    if: mine != 0
                        Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (mine\\mail)@) 1U)
                    else:
                        Platform\\ms\\milliseconds(1U)
''', '''                    span :ulong (cast: (ulong) Schedule\\item_arena_now_to_uint\\pause(Thread\\item_to_ref_lmx\\schedule(asker) 0 Clock\\ulong\\now()))
                    gone :ulong Clock\\stamp_now\\read(started, Clock\\ulong\\now())
                    if: gone < (slot\\limit)@ && (slot\\limit)@ - gone < span
                        span := (slot\\limit)@ - gone
                    if: mine != 0
                        Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (mine\\mail)@) (cast: (uint) span))
                    else:
                        Platform\\ms\\milliseconds((cast: (uint) span))
''')
parser.save()

control = Source('control.lm2')
control.edit('''                Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (fields\\mail)@) 10U)
''', '''                Post\\box_milliseconds_to_int\\await((cast: (@KernelLmx) (fields\\mail)@) Schedule\\item_arena_now_to_uint\\pause(Thread\\item_to_ref_lmx\\schedule(thread) 0 Clock\\ulong\\now()))
''')
control.save()

# a request to stop rings the bell of the one that is stopped: it may be asleep for its whole period
thread = Source('thread.lm2')
thread.edit('''                if: fields = 0
                    return: status\\invalid
                Memory\\flag_value\\store(fields\\running 0)
                if: (fields\\stopped)@ = 0U
                    (fields\\stopped)@ := now
                    if: now = 0U
                        (fields\\stopped)@ := 1U
                    ---
                item_deadline\\publish(item deadline)
                return: status\\ok
''', '''                if: fields = 0
                    return: status\\invalid
                ran :int Memory\\flag\\load(fields\\running)
                Memory\\flag_value\\store(fields\\running 0)
                if: (fields\\stopped)@ = 0U
                    (fields\\stopped)@ := now
                    if: now = 0U
                        (fields\\stopped)@ := 1U
                    ---
                item_deadline\\publish(item deadline)
                if: ran != 0 && (fields\\mail)@ != 0
                    box :@KernelLmx (cast: (@KernelLmx) (fields\\mail)@)
                    if: Post\\box_to_int\\enter(box) = Post\\status\\ok
                        Post\\box_to_int\\ring(box)
                        Post\\box_to_int\\leave(box)
                    ---
                return: status\\ok
''')
# sys.endturn says so in the arena, on every road (the interpreter's catches said it already)
thread.edit('''                point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\\landing)@)
                (fields\\leap_stop)@ := 1
                c.longjmp(point@, 1)
                return: status\\ok
        work_to_int:
''', '''                point :@c.jmp_buf (cast: (@c.jmp_buf) (fields\\landing)@)
                (fields\\leap_stop)@ := 1
                ending :@KernelArena item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: ending != 0
                    ending\\turn_ended := 1
                c.longjmp(point@, 1)
                return: status\\ok
        work_to_int:
''')
thread.save()
