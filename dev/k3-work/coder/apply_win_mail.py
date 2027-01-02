# apply_win_mail.py TREE (over in234): the Windows branch of the mail's sleeping lock, on what every Windows has (NT 4, TinyCC's headers and .def): a CRITICAL_SECTION and
# auto-reset events. SRWLOCK and CONDITION_VARIABLE are in neither. Only kernel/platform.lm2 `os: win:` changes; the gate is as it was
#   - the block: the CRITICAL_SECTION, then two places of a waiter, each an event and a mark; only the owner of a box and the one who closes it wait
#   - wait: takes a free place, resets its event, marks it, leaves the section, waits to the deadline, enters and frees the place: a signal between the leaving and the
#     waiting stays in the event and is not lost
#   - one and all: called with the section held, and what is waited for changes under the same section; the event of every marked place is set (a false wake is allowed, the
#     callers ask again): `all` wakes the owner and the closer, and one who came later has a place and an event of his own, so he takes nobody's wake
#   - a wait that ends by the deadline: the caller looks again under the section before it says no (the gate does); a signal left in the event is reset by the next wait
#   - the deadline is of a clock that does not step back and is counted again at every wait; longer than a DWORD is cut to 4294967294 ms and waited again
#   - the third way (no free place, or the second event cannot be made) leaves the section for a millisecond and is a false wake; it is counted in the block, and `destroy`
#     says the count to stderr where it is not 0
#   - destroy is called by the closer after `drain`, which has waited out everyone else who registered
import io, os, sys

tree = sys.argv[1]
path = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "platform.lm2")
raw = io.open(path, "r", encoding="utf-8", newline="").read()
s = raw.replace("\r\n", "\n")


def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:200])
    s = s.replace(old, new)


swap(r'''                mail_bytes:
                    return: size_t
                    read:
                        return: sizeof(c.SRWLOCK) + sizeof(c.CONDITION_VARIABLE)
''', r'''                # the sleeping lock of a mail box on what every Windows has: a CRITICAL_SECTION, then two places of a waiter, each an auto-reset event and a mark. Only the
                # owner of the box and the one who closes it wait
                mail_bytes:
                    return: size_t
                    read:
                        return: sizeof(c.CRITICAL_SECTION) + 2U * sizeof(c.HANDLE) + 3U * sizeof(int)
''')

# the count of those who entered: InterlockedExchangeAdd has no body in TinyCC's headers (there it is `_InterlockedExchangeAdd`, which nobody defines), and its
# libtcc1 for Windows has no __atomic_fetch_add_4; InterlockedCompareExchange has a body there and is in every Windows
swap(r'''                    add:
                        return: (cast: (int) c.InterlockedExchangeAdd((cast: (@c.LONG) word) delta))
''', r'''                    # a compare-exchange until nobody came between: TinyCC's headers give InterlockedExchangeAdd no body, and InterlockedCompareExchange one
                    add:
                        seen :int word@
                        while: (cast: (int) c.InterlockedCompareExchange((cast: (@c.LONG) word) (cast: (c.LONG) (seen + delta)) (cast: (c.LONG) seen))) != seen
                            seen := word@
                        return: seen
''')

start = s.index(r'''                mail_pair:
                    block :@byte
                    return: int
                    condition:
                        c.InitializeConditionVariable((cast: (@c.CONDITION_VARIABLE) (block + sizeof(c.SRWLOCK))))
''')
stop = s.index(r'''                stack_low:
''', start)
new = r'''                mail_pair:
                    block :@byte
                    return: int
                    condition:
                        events :@@ (cast: (@@) (block + sizeof(c.CRITICAL_SECTION)))
                        events[0] := c.CreateEventA(c.NULL 0 0 c.NULL)
                        return: (cast: (int) (events[0] = 0))
                mail_native:
                    block :@byte
                    return: int
                    init:
                        c.InitializeCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                        if: Platform\mail_pair\condition(block) != 0
                            c.DeleteCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                            return: 1
                        return: 0
                    destroy:
                        events :@@ (cast: (@@) (block + sizeof(c.CRITICAL_SECTION)))
                        place :int 0
                        while: place < 2
                            if: events[place] != 0
                                if: c.CloseHandle(events[place]) = 0
                                    return: 1
                                events[place] := 0
                            place += 1
                        marks :@int (cast: (@int) (block + sizeof(c.CRITICAL_SECTION) + 2U * sizeof(c.HANDLE)))
                        if: marks[2] != 0
                            c.fprintf(c.stderr "mail: a third waiter %d times\\n" marks[2])
                        c.DeleteCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                        return: 0
                    lock:
                        c.EnterCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                        return: 0
                    unlock:
                        c.LeaveCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                        return: 0
                    one:
                        return: Platform\mail_native\all(block)
                    all:
                        events :@@ (cast: (@@) (block + sizeof(c.CRITICAL_SECTION)))
                        marks :@int (cast: (@int) (block + sizeof(c.CRITICAL_SECTION) + 2U * sizeof(c.HANDLE)))
                        place :int 0
                        while: place < 2
                            if: marks[place] != 0
                                if: c.SetEvent(events[place]) = 0
                                    return: 1
                            place += 1
                        return: 0
                mail_native_until:
                    block :@byte
                    until :uint64_t
                    return: int
                    wait:
                        now :uint64_t Platform\uint64_t\read()
                        if: now >= until
                            return: 0
                        events :@@ (cast: (@@) (block + sizeof(c.CRITICAL_SECTION)))
                        marks :@int (cast: (@int) (block + sizeof(c.CRITICAL_SECTION) + 2U * sizeof(c.HANDLE)))
                        place :int 0
                        while: place < 2 && marks[place] != 0
                            place += 1
                        if: place < 2 && events[place] = 0
                            events[place] := c.CreateEventA(c.NULL 0 0 c.NULL)
                        if: place = 2 || events[place] = 0
                            # a third waiter is none of the gate's (or the second event cannot be made): he lets the others work a moment and is woken falsely
                            marks[2] := marks[2] + 1
                            c.LeaveCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                            c.Sleep(1U)
                            c.EnterCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                            return: 0
                        if: c.ResetEvent(events[place]) = 0
                            return: 1
                        marks[place] := 1
                        mine :@ events[place]
                        left :uint64_t until - now
                        if: left > 4294967294ULL
                            left := 4294967294ULL
                        c.LeaveCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                        waited :c.DWORD c.WaitForSingleObject(mine (cast: (c.DWORD) left))
                        c.EnterCriticalSection((cast: (@c.CRITICAL_SECTION) block))
                        marks[place] := 0
                        return: (cast: (int) (waited != c.WAIT_OBJECT_0 && waited != c.WAIT_TIMEOUT))
                    ---
'''
s = s[:start] + new + s[stop:]
assert "SRWLOCK" not in s and "ConditionVariable" not in s and "InterlockedExchangeAdd(" not in s
if "\r\n" in raw:
    s = s.replace("\n", "\r\n")
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("ok the Windows mail waits on a critical section and events")
