#ifndef LMX_WIN_BCRYPT_H
#define LMX_WIN_BCRYPT_H
#include <windows.h>
typedef LONG NTSTATUS;
#define BCRYPT_SUCCESS(x) ((LONG)(x) >= 0)
#define BCRYPT_USE_SYSTEM_PREFERRED_RNG 2
DECLSPEC_IMPORT LONG WINAPI BCryptGenRandom(void *, PUCHAR, ULONG, ULONG);
#endif
