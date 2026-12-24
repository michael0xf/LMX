/* SQLite as the package of LMX takes it: third_party's sqlite3.c, unchanged, with its switches. Every switch stands here, so the
   build of a program needs none.
   TinyCC says that it is GCC and has no __uint128_t: SQLITE_DISABLE_INTRINSIC. A connection belongs to one Thread: THREADSAFE=2. */
#define SQLITE_DISABLE_INTRINSIC 1
#define SQLITE_THREADSAFE 2
#define SQLITE_OMIT_LOAD_EXTENSION 1
#define SQLITE_DQS 0
#if defined(_WIN32) && defined(__TINYC__)
/* the names of Windows that TinyCC 0.9.27 has neither in its headers nor in its import library. SQLite initializes each lock before
   it takes it, and takes it exclusively only: a critical section does the same */
#include <windows.h>
#define SRWLOCK CRITICAL_SECTION
#define InitializeSRWLock InitializeCriticalSection
#define AcquireSRWLockExclusive EnterCriticalSection
#define TryAcquireSRWLockExclusive TryEnterCriticalSection
#define ReleaseSRWLockExclusive LeaveCriticalSection
static BOOL WINAPI lmx_GetFileSizeEx(HANDLE file, LARGE_INTEGER *size) {
    DWORD high = 0, low;
    SetLastError(0);
    low = GetFileSize(file, &high);
    if (low == 0xFFFFFFFFu && GetLastError() != 0) return 0;
    size->QuadPart = ((LONGLONG)high << 32) | (LONGLONG)low;
    return 1;
}
/* asked only for the seed of the random numbers */
static ULONGLONG WINAPI lmx_GetTickCount64(void) { return (ULONGLONG)GetTickCount(); }
static void lmx_barrier(void) { static LONG volatile cell; InterlockedExchange((LONG *)&cell, 0); }
#define GetFileSizeEx lmx_GetFileSizeEx
#define GetTickCount64 lmx_GetTickCount64
#define SQLITE_MEMORY_BARRIER lmx_barrier()
#endif
#include "sqlite3.c"
