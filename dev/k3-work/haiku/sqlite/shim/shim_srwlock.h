/* shim_srwlock.h — haiku, 24 December 2026: the Slim reader/writer lock names that TinyCC 0.9.27's win32 headers lack, as the Windows SDK
   declares them (winnt.h, winbase.h). For the test only: sqlite3.c is not changed; wrap.c includes this file and then sqlite3.c. */
#ifndef HAIKU_SRWLOCK_SHIM_H
#define HAIKU_SRWLOCK_SHIM_H
#include <windows.h>
#ifndef _RTL_SRWLOCK_DEFINED
#define _RTL_SRWLOCK_DEFINED
typedef struct _RTL_SRWLOCK { PVOID Ptr; } RTL_SRWLOCK, *PRTL_SRWLOCK;
typedef RTL_SRWLOCK SRWLOCK, *PSRWLOCK;
#endif
#ifdef __cplusplus
extern "C" {
#endif
void WINAPI InitializeSRWLock(PSRWLOCK SRWLock);
void WINAPI AcquireSRWLockExclusive(PSRWLOCK SRWLock);
BOOLEAN WINAPI TryAcquireSRWLockExclusive(PSRWLOCK SRWLock);
void WINAPI ReleaseSRWLockExclusive(PSRWLOCK SRWLock);
ULONGLONG WINAPI GetTickCount64(void);
int __stdcall UuidCreate(void *Uuid);
int __stdcall UuidCreateSequential(void *Uuid);
#ifdef __cplusplus
}
#endif
#endif
