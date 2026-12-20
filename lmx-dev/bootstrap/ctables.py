"""The C side of the bootstrap's typing: the scalar TYPE constants, the C function return TYPEs, the C constants
and the atomic operations (their argument counts), described once for every pass.

Pure data.  The compiler reads them to emit calls and constants; semantic.py reads them to type an expression without
emitting anything.  A C function or constant missing here is refused: "needs an explicit bootstrap ABI description".
"""

from __future__ import annotations

from model import Type

CALLBACK_TYPES = ("LmxCallback", "LmxPosixCallback", "LmxWin32Callback")
FOREIGN_TYPES = frozenset({"FILE", "pthread_t", "pthread_mutex_t", "pthread_mutexattr_t",
                           "pthread_cond_t", "pthread_condattr_t", "time_t", "clockid_t", "timespec",
                           "DWORD", "BOOL", "HANDLE", "ULONGLONG", "CRITICAL_SECTION",
                           "CONDITION_VARIABLE", "DIR", "dirent", *CALLBACK_TYPES})
STRUCT_TAGS = frozenset({"timespec", "dirent"})     # C names these only as struct NAME

INT = Type("scalar", "int")
CHAR = Type("scalar", "char")
FOREIGN_MEMBERS = {"timespec": {"tv_sec": Type("c", "time_t"), "tv_nsec": Type("scalar", "long")},
                   "dirent": {"d_name": Type("pointer", "", CHAR)}}
DOUBLE = Type("scalar", "double")
SIZE = Type("scalar", "size_t")
VOID = Type("void", "void")
# Explicit native ABI layout. This is separate from the language's lmx descriptor pointer.
STRUCTURE_REFERENCE = Type("pointer", "@", Type("c", "KernelLmx"))
C_RETURNS = {}
for _names, _type in (
    ("malloc calloc realloc memcpy memmove memset memchr bsearch", Type("pointer")),
    ("strdup strchr strrchr strstr strpbrk strtok strcpy strncpy strcat strncat strerror getenv fgets gets getcwd _getcwd", Type("pointer", "", CHAR)),
    ("strlen strspn strcspn fread fwrite strxfrm", SIZE),
    ("free exit _Exit abort rewind clearerr perror setbuf qsort srand", VOID),
    ("fopen freopen tmpfile", Type("pointer", "", Type("c", "FILE"))),
    ("printf fprintf sprintf snprintf vprintf vfprintf vsprintf vsnprintf puts putchar fputs fputc fgetc getc getchar ungetc feof ferror fclose fflush fseek fgetpos fsetpos remove rename setvbuf scanf fscanf sscanf vscanf vfscanf vsscanf strcmp strncmp strcoll memcmp atoi abs rand system atexit isalnum isalpha isblank iscntrl isdigit isgraph islower isprint ispunct isspace isupper isxdigit tolower toupper mblen mbtowc wctomb", INT),
    ("ftell atol labs strtol", Type("scalar", "long")),
    ("strtoul", Type("scalar", "ulong")),
    ("atoll llabs strtoll", Type("scalar", "longlong")),
    ("strtoull", Type("scalar", "ulonglong")),
    ("atof strtod", DOUBLE),
    ("strtof", Type("scalar", "float")),
    ("strtold", Type("scalar", "ldouble")),
):
    for _name in _names.split():
        C_RETURNS[_name] = _type
for _name in "acos asin atan atan2 cos sin tan acosh asinh atanh cosh sinh tanh exp exp2 expm1 log log10 log1p log2 logb sqrt cbrt hypot pow erf erfc tgamma lgamma ceil floor nearbyint rint round trunc fmod remainder copysign nan nextafter fdim fmax fmin fma fabs frexp ldexp modf scalbn scalbln".split():
    for _suffix, _type in (("", DOUBLE), ("f", Type("scalar", "float")), ("l", Type("scalar", "ldouble"))):
        C_RETURNS[_name + _suffix] = _type
C_CONSTANTS = {name: INT for name in "EOF SEEK_SET SEEK_CUR SEEK_END EXIT_SUCCESS EXIT_FAILURE BUFSIZ FILENAME_MAX TMP_MAX L_tmpnam RAND_MAX CHAR_BIT CHAR_MIN CHAR_MAX SCHAR_MIN SCHAR_MAX UCHAR_MAX SHRT_MIN SHRT_MAX USHRT_MAX INT_MIN INT_MAX UINT_MAX LDBL_MANT_DIG".split()}
C_CONSTANTS.update({"SIZE_MAX": SIZE, "NULL": Type("pointer"),
                    "stdin": Type("pointer", "", Type("c", "FILE")),
                    "stdout": Type("pointer", "", Type("c", "FILE")),
                    "stderr": Type("pointer", "", Type("c", "FILE"))})
# The generic-ABI atomic doors of libatomic: the kernel's calls name them with the size first
# (memory.lm2), the result through its pointer, and the order last; the answer is void.
C_ATOMIC_ADAPTER = {"__atomic_load": 4, "__atomic_store": 4, "__atomic_exchange": 5}
C_ATOMIC = {"__atomic_load_n": 2, "__atomic_exchange_n": 3, "__atomic_store_n": 3,
            "__atomic_fetch_add": 3, "__atomic_fetch_sub": 3}
C_CONSTANTS.update({name: INT for name in ("__ATOMIC_RELAXED", "__ATOMIC_ACQUIRE", "__ATOMIC_RELEASE", "__ATOMIC_ACQ_REL", "__ATOMIC_SEQ_CST")})
# The foreign header supplies the platform layout and prototypes. These facts
# retain the actual return TYPE; an opaque pthread_t is never guessed to be int.
for _name in ("pthread_create pthread_join pthread_detach pthread_equal pthread_mutex_init pthread_mutex_destroy "
              "pthread_mutex_lock pthread_mutex_trylock pthread_mutex_unlock pthread_mutexattr_init "
              "pthread_mutexattr_destroy pthread_mutexattr_settype pthread_cond_init pthread_cond_destroy "
              "pthread_cond_wait pthread_cond_timedwait pthread_cond_signal pthread_cond_broadcast "
              "pthread_condattr_init pthread_condattr_destroy pthread_condattr_setclock "
              "clock_gettime nanosleep sched_yield").split():
    C_RETURNS[_name] = INT
C_RETURNS.update({"pthread_self": Type("c", "pthread_t"), "Sleep": VOID,
    "GetCurrentThreadId": Type("c", "DWORD"), "GetTickCount64": Type("c", "ULONGLONG"),
    "GetLastError": Type("c", "DWORD"), "WaitForSingleObject": Type("c", "DWORD"),
    "CloseHandle": Type("c", "BOOL"), "MoveFileExA": Type("c", "BOOL"), "CreateThread": Type("c", "HANDLE"),
    "InitializeCriticalSection": VOID, "DeleteCriticalSection": VOID,
    "EnterCriticalSection": VOID, "LeaveCriticalSection": VOID,
    "InitializeConditionVariable": VOID, "SleepConditionVariableCS": Type("c", "BOOL"),
    "WakeConditionVariable": VOID, "WakeAllConditionVariable": VOID,
    "lmx_callback_release": INT, "lmx_callback_done": INT, "lmx_callback_arm": VOID, "lmx_callback_disarm": VOID,
    "lmx_callback_status": INT, "lmx_callback_call": INT,
    "lmx_callback_result": Type("pointer"),
    "lmx_allocations": SIZE, "lmx_growth": SIZE, "lmx_searches": SIZE, "lmx_name_rows": SIZE,
    "lmx_count_allocation": VOID, "lmx_count_growth": VOID, "lmx_count_search": VOID, "lmx_count_name_row": VOID})
C_RETURNS.update({"opendir": Type("pointer"), "readdir": Type("pointer", "", Type("c", "dirent")),
                  "closedir": INT})
C_CONSTANTS.update({name: INT for name in ("CLOCK_REALTIME", "CLOCK_MONOTONIC", "ETIMEDOUT", "EBUSY", "EINTR", "ERANGE", "errno", "PTHREAD_MUTEX_RECURSIVE")})
C_CONSTANTS.update({name: Type("c", "DWORD") for name in ("INFINITE", "WAIT_OBJECT_0", "WAIT_TIMEOUT")})
C_CONSTANTS.update({"lmx_callback_posix": Type("c", "LmxPosixCallback"),
                    "lmx_callback_win32": Type("c", "LmxWin32Callback")})
for _prefix, _type in (("UINT", "uint"), ("LONG", "long"), ("ULONG", "ulong"),
                        ("LLONG", "longlong"), ("ULLONG", "ulonglong")):
    C_CONSTANTS[_prefix + "_MAX"] = Type("scalar", _type)
    if not _prefix.startswith("U"):
        C_CONSTANTS[_prefix + "_MIN"] = Type("scalar", _type)
