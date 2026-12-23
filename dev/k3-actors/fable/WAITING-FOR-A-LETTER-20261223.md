# WITHDRAWN, by the author's words of 17 December 2026

**This page is withdrawn. Do not build from it.** The author ruled on this very thing on 17 December, after a plan
of a separate waking mechanism inside Message had been approved
(LMX_blog/2026-12-17-waiting-endturn-short-sleep-no-wake.md; docs/spec/CORE.md #child-end-control-cells):
- «а какой смысл кого-то будить если все равно все выствляют родителям свои (обнуляют им кажется свой атом)? … Есть
  ли выигрыш от таких усложнений?»
- «По поводу ожидания  -- пока не надо лишних механизмов.Все равно ребенок должен дергать свой атом у родителя
  периодически -- он не может долго спать. Более быстрый обмен инофрмацией все равно придется делать другими
  способами»
- «то есть  на endturn он засыпает но не на долго -- не так чтобы будить прямо надо было»
- «типичный самый быстрый объект -- буфер отрисовки при анимации, все равно будет дергаться по развертке видеокарты
  или вообще либа сишная юзаться. А спать долго нельзя так как опрос идет постоянный»
So: no bell. A Thread looks and sleeps shortly. I wrote the page from the 16 December entry alone and did not have
his words on waiting searched first; the page itself named «the wait of the mail» as a mechanism he had not named,
which was the sign to look.
**What stands of it:** the catalogue of the seven places (finder's), and the measure: on Windows a sleep of «1 ms»
is a step of 15.6 ms, about 49 ms for each of 1958 sources. What is done for that (Opus, with speed): the short
sleep made truly short on Windows and a few looks with a yield before the first sleep, in the one method of the
platform. No ring, no wake.

---

The withdrawn text follows, kept only as a record.

# Waiting for a letter (fable_pc, 23 December 2026; for Opus)

Sources: the author, LMX_blog/2026-12-16-mail-only-synchronization.md; finder,
`dev/k3-work/finder/WAITS-CATALOGUE.md` (0395e6b7e), read by me. **Nothing run, and I have read none of the seven
loops in the code myself.** D marks what is mine. What I say of the platforms' calls is from memory and is to be
read in their manuals by who writes it.

**A mechanism the author did not name:** the wait of the mail. He named the mail as the one place of
synchronization; a wait for a letter is the other half of posting one. No lock is added.

## His words

- «Запомни что никаких локов кроме как в почте нигде в ядре нет.»
- «Не используйте Си-многопоточность, то есть сразу пишите в Message которая надстройка над выбранными Си
  реаизациями».
- «Все накладные расходы почты легко окупаются тем что вся уместная асинхронность касается довольно громоздких
  структур котороые сами по себе акторы».

## What there is (finder)

No Thread truly waits. Seven places sleep and look again:
- a millisecond at a time: the executor's loop over R0 (A1), the interpreter's wait for its Thread's end (A2), the
  parser service's wait for a reply (A3), the wait for a running child (A4), the settling of children (A5);
- ten milliseconds at a time: the watch of the process's deadline (A6);
- the spin of a box's own lock, which yields at every 64th try (A7). This one is the lock itself, held for a few
  instructions. It is not a wait for a letter and is left as it is.
fifth's root loop of today is one more of the first kind. And `running = 0` is a write into a cell: it wakes nobody.

## The primitive (D): one bell for each Thread

In the platform's layer, beneath the mail:
- **`wait(bell, until)`** sleeps until the bell is rung or the time comes, and says which.
- **`ring(bell)`** wakes the sleeper. **A ring that comes when nobody sleeps is kept**, and the next wait returns at
  once. The bell holds that one bit and nothing else.
A Thread waits for one thing at a time, so it needs one bell, made with the Thread and kept in its record.
The bell is not a lock: it guards no data. Whatever the platform's own call needs inside (a mutex beside a
condition) guards the bell's one bit and is never seen by kernel code.

**The rule that makes it right: the change first, then the ring; and after a wait the waiter reads the state
again.** The bell does not say why it rang. Three changes may be waited for, each made in ONE method, so that the
ring cannot be forgotten:

| The change | Whose bell is rung |
| --- | --- |
| a letter is put into a box | the Thread that owns the box |
| `running` of a Thread is set to 0 | that Thread |
| a Thread ends | its parent |

With the kept ring no wake is lost between «I looked and found nothing» and «I sleep», and the sleeper holds no lock
of a box while it goes to sleep.

**Under a stop** the wait decides nothing. It returns; the loop that called it reads `running`, as it does today,
and leaves. That is all a stop needs, and today it does not have it.

**The time** is the wait's own second argument: the limits that exist (a slot's limit, a child's deadline, the
process's deadline) are passed to it and are no longer counted in sleeps.

## The executor (D): the same primitive

The executor is the code that drives a Thread's turns. When a step did work, it steps again at once, with no sleep.
When a step found nothing to do, it waits on the bell of the Thread it drives. A letter to that Thread, its stop,
or the end of its child rings that bell. A turn lent to the interpreter is waited for the same way: the answer is a
letter.

## What wakes it on each system (from memory; to be read before it is written)

| System | The call |
| --- | --- |
| Linux, Android | a mutex and a condition of the POSIX threads, with a timed wait on the steady clock |
| macOS | the same; the steady clock for a condition is not offered there, so the timed wait is a relative one |
| Windows | an event that resets itself, and a wait on it with a time |

One text of LMX above them; the three bodies are in the platform module, as the sleep is today.

## How much it costs today: a number first

Up to a millisecond at every exchange, by the catalogue. Before a slice is cut, two measures (haiku):
1. two Threads exchange a thousand letters, each waiting for the other's: the time of one exchange today;
2. how many exchanges with the services one run of the tool makes on a small program (speed has the counters).
The product of the two is what a start pays to sleeping. If it is a share of the second that a start takes, this
goes before the other mends of the start.

## The slices

1. The bell in the platform module with its three bodies; a case with two Threads: a ring before the wait is kept;
   a wait with a time returns by the time; a thousand exchanges.
2. `post` rings the owner of the box. The parser service's wait for a reply (A3) uses it: the smallest of the seven,
   and the one the tool meets at every start.
3. A stop rings: every write of `running = 0` goes through one method.
4. The end of a Thread rings its parent: A2, A4, A5.
5. The executor's loop (A1), fifth's root loop, and the deadline's watch (A6).
**Proof of the whole:** no caller of the millisecond sleep is left in the kernel but the yield inside a box's lock.

**Simple parts, to pass down (haiku, helper, finder):** the two measures; the cases of slice 1; the list of the
places that write `running`, with file:line; the callers the catalogue could not trace (A1, C3, C5, B6).
Not simple: the three bodies of the bell; the one method for each of the three changes.

## Not decided here

WASM, where a program has one thread of the machine. Whether a box's lock should itself sleep instead of spinning:
it is held for a few instructions, and nothing shows that it must.

## A number that puts it first (Opus, 23 Dec; not mine)

On Windows the service that hands the text of a source takes about 49 ms for each source, spread evenly over 1958
of them, where Linux takes a small part of that: Windows sleeps in steps of 15.6 ms, so a wait of «1 ms» three
times a source is just that. That is about a minute and a half of sleeping in one run. **The bell goes before the
other mends of the start.**
