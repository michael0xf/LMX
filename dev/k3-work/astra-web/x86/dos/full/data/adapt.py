"""Adapt only the staged package. A changed source must fail visibly."""
from pathlib import Path
import sys

root, out = map(Path, sys.argv[1:])
native = root / "docs/com.mtk.map/lmx_commander/native"
db = root / "lmx-dev/libraries/db"


def adapt(source, dest, replacements):
    text = source.read_text()
    for before, after in replacements:
        if before not in text:
            raise ValueError(f"{source}: missing {before!r}")
        text = text.replace(before, after)
    dest.write_text(text)


# DOS has no uid or Unix permission bits. Require a regular file, the
# exact configured Argon2id profile and per-operation password as before.
adapt(native / "port_db_rights.h", out / "inc/port_db_rights.h", [
    ("st.st_size<crypto_pwhash_STRBYTES", "(size_t)st.st_size<crypto_pwhash_STRBYTES"),
    ('"rights.sqlite3"', '"RIGHTS.DB"'),
    ('"root.argon2id"', '"ROOT.PWH"'),
    ('".root-%lu-%d.tmp",(unsigned long)getpid(),i', '"ROOT%02d.TMP",i'),
    ("#ifndef _WIN32", "#if !defined(_WIN32) && !defined(__DJGPP__)"),
    ("#include <sodium/utils.h>", """#include <sodium/utils.h>
extern int lmx_dos_password_hash(char *,const char *,unsigned long long,
                                  unsigned long long,size_t,int);"""),
    ("crypto_pwhash_str_alg(", "lmx_dos_password_hash("),
    ("if (dir<0 || sodium_init()<0) return -1;", "if (dir<0) return -1;"),
    ("if (fd<0) return errno==ENOENT?0:-1;", """if (fd<0) return errno==ENOENT?0:-1;
    if (sodium_init()<0) { close(fd); return -1; }"""),
    ('if (!next || !*next || strlen(next)>255)', '''if (sodium_init()<0) return nc_rights_fail("Требуется RANDOM$ (NOISE.SYS)");
    if (!next || !*next || strlen(next)>255)'''),
    ("    int fd=-1;", """    if (!ok) {
        sodium_memzero(hash,sizeof hash);
        close(dir);
        nc_rights_finish(db,0);
        return nc_rights_fail("Проверьте RANDOM$ и свободную память");
    }
    int fd=-1;"""),
    ("O_RDONLY|", "O_BINARY|O_RDONLY|"),
    ("O_EXCL|O_WRONLY|", "O_BINARY|O_EXCL|O_WRONLY|")
])
adapt(native / "port_db_demo.h", out / "inc/port_db_demo.h", [
    ("demo.sqlite3", "DEMO.DB"),
    ("ssh.sqlite3", "SSH.DB"),
    ('".demo-%lu-%d.tmp",(unsigned long)getpid(),i', '"DEMO%02d.TMP",i'),
    ("O_EXCL|O_WRONLY|", "O_BINARY|O_EXCL|O_WRONLY|")
])
# The same authorizer must recognize the short names even before the first
# system table exists and the connection can be classified by its schema.
adapt(db / "page.c", out / "page.c", [
    ('if (!sqlite3_stricmp(name,".lmx-ssh.sqlite3")',
     '''if (!sqlite3_stricmp(name,"LMX.DB") || !sqlite3_stricmp(name,"RIGHTS.DB") ||
        !sqlite3_stricmp(name,"SSH.DB") || !sqlite3_stricmp(name,".lmx-ssh.sqlite3")''')
])
# An uninstrumented native wait loop cannot run the scheduled reader on DOS.
adapt(db / "navigator.c", out / "navigator.c", [
    ('#include "navigator.h"', '#include "navigator.h"\n#include <sched.h>'),
    ("while (!lmdb_received(owner->next)) sqlite3_sleep(2);",
     "while (!lmdb_received(owner->next)) sched_yield();")
])
# COFF supports static alignment up to 16 bytes. This object contains
# scalar uint64_t constants for the portable reference C implementation.
source = root / "third_party/lmx_c99_compact/vendor/libsodium/src/libsodium"
adapt(source / "crypto_generichash/blake2b/ref/blake2b-compress-ref.c",
      out / "blake2b-compress-ref.c", [
          ("CRYPTO_ALIGN(64)\nstatic const uint64_t blake2b_IV",
           "CRYPTO_ALIGN(16)\nstatic const uint64_t blake2b_IV")
      ])
