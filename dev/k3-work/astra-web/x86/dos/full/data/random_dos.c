/* NOISE.SYS exposes the entropy-limited RANDOM$ DOS character device.
   Reject ordinary files with this name. The driver may return less than
   requested while its pool is filling. Never replace missing bytes with a
   clock sample, a fixed seed, rand() or the SQLite PRNG. */
#include <errno.h>
#include <fcntl.h>
#include <io.h>
#include <libc/getdinfo.h>
#include <stdint.h>
#include <string.h>
#include <unistd.h>
#include <sodium/core.h>
#include <sodium/crypto_pwhash.h>
#include <sodium/randombytes_sysrandom.h>
#include <sodium/utils.h>

int lmx_dos_random(void *ptr,size_t bytes)
{
    if (!bytes) return 0;
    if (!ptr) return -1;
    int fd=open("RANDOM$",O_BINARY|O_RDONLY|O_NOFOLLOW|O_NOINHERIT);
    int flags=fd<0 ? -1 : _get_dev_info(fd);
    int ok=flags!=-1 && (flags&_DEV_CDEV) && !(flags&(_DEV_NUL|_DEV_CLOCK|_DEV_STDIN|_DEV_STDOUT));
    unsigned char *out=ptr;
    for (size_t left=bytes; ok && left;) {
        size_t block=left<32?left:32;
        ssize_t n=read(fd,out,block);
        if (n<=0) { ok=0; break; }
        out+=n; left-=n;
    }
    if (fd>=0) close(fd);
    if (!ok) {
        sodium_memzero(ptr,bytes);
        errno=EAGAIN;
        return -1;
    }
    return 0;
}

/* randombytes_buf has no failure result. Reserve the allocator canary
   and password salt before entering the two synchronous sodium calls.
   The library and this unit never run scheduler callbacks. */
static unsigned char pending[32];
static size_t available;
static int reserve(size_t n)
{
    available=0;
    sodium_memzero(pending,sizeof pending);
    if (n>sizeof pending || lmx_dos_random(pending,n)) return -1;
    available=n;
    return 0;
}
static void entropy(void *out,size_t n)
{
    if (available && n<=available) {
        available-=n;
        memcpy(out,pending+available,n);
        sodium_memzero(pending+available,n);
    } else if (lmx_dos_random(out,n)) sodium_misuse();
}
static uint32_t number(void)
{
    uint32_t word;
    entropy(&word,sizeof word);
    return word;
}
static const char *provider(void) { return "dos-random$"; }
randombytes_implementation randombytes_sysrandom_implementation={
    .implementation_name=provider, .random=number, .buf=entropy
};

extern int lmx_dos_sodium_init_native(void);
int sodium_init(void)
{
    static int ready;
    if (ready) return 1;
    if (reserve(16)) return -1;
    int rc=lmx_dos_sodium_init_native();
    sodium_memzero(pending,sizeof pending);
    available=0;
    if (rc>=0) ready=1;
    return rc;
}
int lmx_dos_password_hash(char *out,const char *pass,unsigned long long len,
                          unsigned long long ops,size_t mem,int alg)
{
    if (sodium_init()<0 || reserve(crypto_pwhash_SALTBYTES)) return -1;
    int rc=crypto_pwhash_str_alg(out,pass,len,ops,mem,alg);
    sodium_memzero(pending,sizeof pending);
    available=0;
    return rc;
}
