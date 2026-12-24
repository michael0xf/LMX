/* shim_srwlock.h — haiku, 24 December 2026: what TinyCC 0.9.27's win32 headers lack for SQLite 3.54.1 on Windows, as the Windows SDK has it.
   The system functions come from the .def files that `tcc -impdef` writes from kernel32.dll and rpcrt4.dll (dev/k3-work/haiku/sqlite/win/),
   linked as inputs. The full fence is the one LMX uses on Windows: a locked instruction, InterlockedExchange (kernel/memory.lm2:591).
   sqlite3.c is not changed: wrap.c includes this file and then sqlite3.c. */
#ifndef HAIKU_SQLITE_WIN_SHIM_H
#define HAIKU_SQLITE_WIN_SHIM_H
#include <windows.h>
typedef struct { void *Ptr; } SRWLOCK;
typedef SRWLOCK *PSRWLOCK;
void WINAPI InitializeSRWLock(PSRWLOCK SRWLock);
void WINAPI AcquireSRWLockExclusive(PSRWLOCK SRWLock);
BOOLEAN WINAPI TryAcquireSRWLockExclusive(PSRWLOCK SRWLock);
void WINAPI ReleaseSRWLockExclusive(PSRWLOCK SRWLock);
ULONGLONG WINAPI GetTickCount64(void);
int __stdcall UuidCreate(void *Uuid);
int __stdcall UuidCreateSequential(void *Uuid);
VOID __faststorefence(VOID) { LONG v = 0; InterlockedExchange(&v, 0); }
#endif
