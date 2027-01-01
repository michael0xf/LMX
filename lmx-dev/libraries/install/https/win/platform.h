#include "../curl_abi.h"
/* TinyCC's Win32 headers predate the Vista synchronisation declarations. */
#include <winsock2.h>
#include <ws2tcpip.h>
#include <stdio.h>
#include <time.h>
#ifdef __TINYC__
typedef unsigned short ADDRESS_FAMILY;
typedef struct { void *Ptr; } SRWLOCK, CONDITION_VARIABLE;
#define SRWLOCK_INIT {0}
DECLSPEC_IMPORT VOID WINAPI AcquireSRWLockExclusive(SRWLOCK *);
DECLSPEC_IMPORT VOID WINAPI ReleaseSRWLockExclusive(SRWLOCK *);
DECLSPEC_IMPORT VOID WINAPI InitializeConditionVariable(CONDITION_VARIABLE *);
DECLSPEC_IMPORT VOID WINAPI WakeConditionVariable(CONDITION_VARIABLE *);
DECLSPEC_IMPORT BOOL WINAPI SleepConditionVariableCS(CONDITION_VARIABLE *, CRITICAL_SECTION *, DWORD);
DECLSPEC_IMPORT BOOL WINAPI InitializeCriticalSectionEx(CRITICAL_SECTION *, DWORD, DWORD);
_CRTIMP int __cdecl _gmtime64_s(struct tm *, const __time64_t *);
#define gmtime_s _gmtime64_s
_CRTIMP int __cdecl strerror_s(char *, size_t, int);
_CRTIMP int __cdecl wcscpy_s(wchar_t *, size_t, const wchar_t *);
_CRTIMP int __cdecl wcsncpy_s(wchar_t *, size_t, const wchar_t *, size_t);
_CRTIMP int __cdecl freopen_s(FILE **, const char *, const char *, FILE *);
#endif

#ifndef IPV6_V6ONLY
#define IPV6_V6ONLY 27
#endif

/* Win64 is little-endian. The complete curl archive includes the capsule
   codec even when the current client makes no proxy requests. */
#if defined(__MINGW64__) && defined(__GNUC__) && defined(__BYTE_ORDER__) && __BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__
#undef ntohl
#define ntohl(x) __builtin_bswap32((unsigned int)(x))
#endif
