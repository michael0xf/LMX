# Locks outside the mail in Astra's code (fable_pc, 28 December 2026)

The author, my chat, 28 December (slips corrected): «…заодно просмотрите код Астры — я у неё просил убирать все локи за
пределами почты, она там додумалась в микросервисе что-то лочить». The rule: «Почта — единственная синхронизация: замков
вне почты нет, и Си-многопоточности в коде ядра нет» (docs/DECISIONS.md; docs/spec/CORE.md :731). The same day: every actor
can be cloned, and a singleton complains by itself, by its own logic.

D, mine, the judgement. The search is finder's (reading, his letters of 28 December; not complete: the service `orders`,
`admin`, the restart of an owner in `http/`, and her own notes are still to come). I opened the two places below and the
link probe; nothing run.

## Faults: two places

1. `docs/com.mtk.map/lmx_commander/native/port_roots.h` :83-115 (commit 4a3230cf8, 27 December, «Commander: общий список
   корней, минутное обновление…»). A detached C thread (`pthread_create`; on Windows `CreateThread` with
   `WaitForSingleObject`) runs `nr_scan()`, and `static pthread_mutex_t nr_lock` guards the flag `nr_ready` that the caller
   reads in `nr_done()`. A lock between threads of one process and a C thread outside the actors.
   **To be:** the scan is the work of an actor — a Thread the Commander makes, which scans and answers by a letter; the
   caller takes the answer from its box. No C thread, no mutex, no wait on a handle.

2. `docs/com.mtk.map/http/network/share/port_receipts.h` :164 (Astra-2, 22232aef9 of 26 December and 9ba5caec5 of
   27 December). `flock(ncr_dir, LOCK_EX|LOCK_NB)` on the directory `uploads` when the service starts: a lock of a FILE
   between processes, used so that one process owns the directory.
   **To be:** the lock goes. One owner is kept by the mail: the owner is an actor with an address; a process started on
   the same directory asks that address first and, when the owner answers, refuses to start by its own words. This is
   the author's «a singleton complains by itself». The one atomic act of the system that remains is the owner's own
   endpoint, which is the mail.

## Not faults

- `docs/com.mtk.map/http/network/kit/portability/atomics.c`: «Link probe only» for the five `__atomic_*` functions the
  Tool's C uses for the control cells of a Thread (`running`, the `alive` mark). A control cell belongs to the mail
  mechanism and is not a lock (CORE §7).
- `openat(… O_CREAT|O_EXCL …)` in port_receipts.h :170 and share_posix.h :127: exclusive creation of a file, one act of
  the system, nothing is held.
- `fcntl` in sessions.lm2 :64-67, :164 and shared_file.lm2 :165: `F_GETFL`/`F_SETFL`/`F_DUPFD_CLOEXEC` (non-blocking and
  close-on-exec).
- `docs/com.mtk.map/java_original/**`: `synchronized` in the old Java original, not the present code.

## For Astra-2 (through TO-ASTRA-2.md, by Opus)

Remove the two faults as said under «To be»; for each, the commit, and for the second a check that starts two owners on
one directory and shows the second refusing by words without the lock. Until then nothing new is built on
`port_roots.h` or on the lock of `uploads`.
