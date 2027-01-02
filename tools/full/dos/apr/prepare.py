"""Adapt private vendor copies for a single-process, single-threaded DJGPP runtime."""
from pathlib import Path
import sys

work = Path(sys.argv[1])
apr = work / 'apr-source'
net = apr / 'network_io/unix'


def replace(file, before, after, count=1):
    text = file.read_text()
    if text.count(before) != count:
        raise ValueError(f'Review the DJGPP adaptation of {file.name}: {before}')
    file.write_text(text.replace(before, after))


# Keep the guarded upstream C99 view, using the GNU dialect for DJGPP's
# off_t/offset_t declarations. The DOS compiler has no PIC mode.
xml = work / 'xml-source/CMakeLists.txt'
replace(xml, 'set(CMAKE_C_EXTENSIONS OFF)', 'set(CMAKE_C_EXTENSIONS ON)')
replace(xml, 'POSITION_INDEPENDENT_CODE ON', 'POSITION_INDEPENDENT_CODE OFF')

# APR checks both anonymous and file-backed shared memory before deciding
# APR_HAS_SHARED_MEMORY. FreeDOS has neither. Preserve its separate lock test.
configure = apr / 'configure'
text = configure.read_text()
decision = 'if test ".$ac_decision" = .; then'
if text.count(decision) != 3 or text.split("ac_decision_item='apr_lock")[0].count(decision) != 2:
    raise ValueError('Review the APR shared-memory checks')
text = text.replace(decision, 'if test -z "$ac_decision"; then\n'
                    '    ac_decision=APR_DOS_NO_SHARED_MEMORY\n'
                    '    ac_decision_msg=disabled\nfi\n' + decision, 2)
configure.write_text(text)
# Configure runs on Linux. Only the DOS adapter can check RANDOM$ at runtime.
replace(configure, 'if test -r "$apr_devrandom"; then',
        'if test "$apr_devrandom" = \'RANDOM$\'; then')
replace(apr / 'misc/unix/rand.c', '#if defined(HAVE_EGD)', '''#if defined(__DJGPP__)
    extern int lmx_dos_random(void *, size_t);
    return lmx_dos_random(buf, length) ? APR_EGENERAL : APR_SUCCESS;
#elif defined(HAVE_EGD)''')
signal = '        apr_signal(SIGCHLD, SIG_DFL); /* not sure if this is needed or not */'
replace(apr / 'threadproc/unix/proc.c', signal, '#ifdef SIGCHLD\n' + signal + '\n#endif')

# Watt-32 sockets do not share DJGPP's descriptor table or support FD_CLOEXEC.
replace(net / 'sockets.c', '#ifdef BEOS_R5', '#if defined(BEOS_R5) || defined(__DJGPP__)')
for macro in ('HAVE_SOCK_CLOEXEC', 'HAVE_ACCEPT4'):
    replace(net / 'sockets.c', f'#ifndef {macro}', f'#if !defined({macro}) && !defined(__DJGPP__)')
replace(net / 'sockopt.c', 'fcntl(sd,', 'fcntlsocket(sd,', 4)
for unix, watt in (('read', 'recv'), ('write', 'send')):
    replace(net / 'sendrecv.c', f'{unix}(sock->socketdes, buf, (*len))',
            f'{watt}(sock->socketdes, buf, (*len), 0)', 2)
# Select APR's own apr_socket_send fallback when writev works only on files.
replace(net / 'sendrecv.c', '#ifdef HAVE_WRITEV', '#if defined(HAVE_WRITEV) && !defined(__DJGPP__)')

# No system crypt(3) on DJGPP. Keep the algorithms implemented by APR-util.
# Unrecognised formats must never fall through to a plaintext comparison.
replace(work / 'apu-source/crypto/apr_passwd.c', '#if CRYPT_MISSING',
        '#if defined(__DJGPP__)\n        return APR_EMISMATCH;\n#elif CRYPT_MISSING')

# 386 has no xadd/cmpxchg. Keep the generic APR operations and serialize
# each word size with the Full scheduler even with the APR thread API off.
for name in ('mutex.c', 'mutex64.c'):
    replace(apr / 'atomic/unix' / name,
            '''#   define DECLARE_MUTEX_LOCKED(name, mem)
#   define MUTEX_UNLOCK(name)
#   warning Be warned: using stubs for all atomic operations''',
            '''#include <pthread.h>
static pthread_mutex_t guard = PTHREAD_MUTEX_INITIALIZER;
#define DECLARE_MUTEX_LOCKED(name, mem) if (pthread_mutex_lock(&guard)) abort()
#define MUTEX_UNLOCK(name) if (pthread_mutex_unlock(&guard)) abort()''')
