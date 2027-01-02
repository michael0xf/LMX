"""Adapt a private copy of the shared module loader to FAT and DJGPP."""
from pathlib import Path
import re
import sys

install, out = map(Path, sys.argv[1:])


def change(text, old, new, count=1):
    if text.count(old) != count:
        raise SystemExit("Unexpected upstream loader code: " + old)
    return text.replace(old, new)


unit = out / "src/install/install.lm2"
source = unit.read_text()
source = change(source, '".busy"', '"BUSY"')
# FreeDOS refuses mkdir for the 67-character directory containing DJGPP's
# SSP headers in C:\LMX\COMPACT. Keep the private staging name short.
# The permanent tag and its receipt remain compatible with existing installs.
source = change(source, r'req\temp "module"', r'req\temp "M"')
source = change(source, '".lmx-installed"', '"LMXINST.DAT"', 2)
# DJGPP also creates the destination directories when moving across
# parents. Reserve space for the whole path at install and removal time.
source = change(source, r'req\temp "removed"', r'req\temp "R"')
source = change(source, 'c.li_join(root @data[0] "modules")', 'c.li_dos_root(root @data[0])')
# Keep the v2 cache separate on 8.3 FAT. The offline media file is still
# MODULES.LMX and the HTTPS endpoint keeps its full name.
source = change(source, '"modules.v2.lmx"', '"MODULES2.LMX"', 2)
# Only module path joins use FAT aliases. Ordinary names containing @
# must keep their original meaning.
for args in (r"@path[0] req\root one", r"req\dest req\root @toolLabel[0]",
             r"@gccDest[0] req\root r\needs", r"@path[0] req\root @tag[0]"):
    source = change(source, f"c.li_join({args})", f"c.li_dos_module({args})")
# Both individual operations and each row of an explicit selection use the same DOS alias.
source = change(source, r"c.li_join(req\dest req\root @label[0])",
                r"c.li_dos_module(req\dest req\root @label[0])", 3)
source = change(source,
                r"c.li_join(path req\root @label[0]) = 0 || (create = 0 && c.li_folder(path) = 0) || (create >= 0 && c.li_private(path) = 0)",
                r"c.li_dos_target(path req\root req\target create) = 0")
# FAT cannot represent a foreign installation's entire tree. Keep the
# verified original payload intact, under an 8.3 entry in its own directory.
source = change(source, "            r :@Row wanted", r"""            r :@Row wanted
            if: c.strcmp(r\platform "any") != 0 && c.strcmp(r\platform c.LI_PLATFORM) != 0
                r\archive := "file"
                r\kind := "lmx"
                r\binary := c.li_dos_payload(r\path)
            else:
                if: c.strcmp(r\archive "file") = 0 && c.li_dos_component(r\binary c.strlen(r\binary)) = 0
                    r\binary := c.li_dos_payload(r\path)""")
source = change(source, r"&& c.li_save(@path[0] r\hash)",
                r"&& c.li_save(@path[0] r\hash) && c.li_dos_mark(dir r\name r\version)")
# Plans and diagnostics must name the same local file as the reader.
before, after = source.split("    payload:\n", 1)
source = before + "    payload:\n" + change(
    after, r"r\path", r"c.li_dos_source(req\folder r\name r\path)", 6)
# Only the three public verification paths use this port. As in the DOS
# data test, call the portable libsodium Ed25519 and SHA-256 routines
# directly. They require no secret, salt, secure allocator or random seed.
# mbedTLS still obtains its entropy from RANDOM$ and fails closed without it.
source = change(source, r" || crypto.sodium\start\init() < 0 || loader\session", r" || loader\session")
source = change(source, r" || crypto.sodium\start\init() < 0", "")
if "\nstandalone:\n" in source:
    source = change(source, "        if: crypto.sodium\\start\\init() < 0\n            return: 2\n", "")
public_calls = {
    "crypto_sign_ed25519_verify_detached", "crypto_hash_sha256_init",
    "crypto_hash_sha256_update", "crypto_hash_sha256_final", "crypto_hash_sha256_state",
    "sodium_hex2bin", "sodium_bin2hex",
}
calls = set(re.findall(r"\bc\.((?:crypto_|sodium_|randombytes)\w*)", source))
if calls != public_calls or re.search(r"crypto\.sodium\\", source):
    raise SystemExit("Recheck the public verification port against the current installer.")
unit.write_text(source)

files = (install / "port_install_files.h").read_text()
files = change(files, '".lmx-installed"', '"LMXINST.DAT"')
# No uid or Unix mode bits on FAT. As on Windows, refuse any link or
# non-directory at data/ and data/modules/ including on later launches.
files = change(files, '#ifdef _WIN32\n    return li_folder(p);',
               '#if defined(_WIN32) || defined(__DJGPP__)\n    return li_folder(p);', 2)
files = change(files, 'static char *li_receipt(', '#include "tags.h"\nstatic char *li_receipt(')
files = change(files, 'li_join(dir,root,label)', 'li_dos_module(dir,root,label)')
(out / "tags.h").write_bytes(Path(__file__).with_name("tags.h").read_bytes())
start = files.index("#include <sys/wait.h>")
end = files.index("#endif", start)
files = files[:start] + files[end:]
(out / "port_install_files.h").write_text(files)

archive = (install / "port_archive.h").read_text()
archive = change(archive, "#ifdef _WIN32", "#if defined(_WIN32) || defined(__DJGPP__)")
archive = change(archive, "if (!n || n > 255 ||", "if (!li_dos_component(s,n) ||")
(out / "port_archive.h").write_text(archive)

curl = (install / "port_curl.h").read_text()
curl = change(curl, "#define LI_SYSTEM_PEM_PATHS 1", "#define LI_SYSTEM_PEM_PATHS 0")
curl = change(curl, "O_WRONLY | O_CREAT | O_EXCL,", "O_BINARY | O_WRONLY | O_CREAT | O_EXCL,")
(out / "port_curl.h").write_text(curl)
