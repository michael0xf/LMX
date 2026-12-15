# Portable C seed kit: `lmx-c-kit-1`

This document specifies the builder and its contract. A usable release also
contains `manifest.json` and the complete generated payload named there.
The tracked [`seed/`](../../../seed/README.md) (4 Dec 2026) holds the generated C and headers of the accepted
Windows stage with a SHA-256 manifest; it is the candidate payload, not yet assembled in this kit format or built on
Linux. The
builder and this document alone are not an LMX seed kit. A successful test of
the builder with a small C program is not an LMX compiler or runtime acceptance
result.

The producer-side `assemble.py` freezes and packages an explicit, separately
accepted normal hosted tuple. Its required generated inputs, provenance checks
and pending-acceptance plan are described in [ASSEMBLY.md](ASSEMBLY.md). It does
not recover missing inputs or invoke the compiler. The new host uses only
`build.py` and the resulting verified local payload.

The assembled kit contains generated C, its required headers and other pinned
local inputs. A new host needs Python 3, a native GCC-compatible driver, the
driver's ordinary assembler/linker, and Linux libc development headers/libraries.
The supported host and target are Linux/x86_64. Other targets are refused.
Git, repository history, a preexisting LMX executable, and dialect-recovery
scripts are not build inputs.

## Invocation

```sh
python3 '/path with spaces/seed kit/build.py' --out '/different path/seed build'
```

`--kit DIR` overrides the kit root; by default it is the directory containing
`build.py`. `--manifest RELATIVE_PATH` defaults to `manifest.json`. The output
directory must be new or empty, outside the kit; it may not contain the kit.
Failed builds retain their evidence. Use a fresh output directory for a retry.

The compiler is selected by the first nonempty `LM_CC`, then `CC`, then `gcc`.
Each value names **one executable**, either a path or a name found on `PATH`.
It is never split into shell words. A compiler path containing spaces is valid;
`CC='gcc -O2'` is refused. Put flags in manifest argv items. A failing explicit
selection does not fall back to another compiler. The selected spelling is made
absolute before the build changes its working directory; symlink/basename
spelling is retained for drivers that inspect `argv[0]`.

## Manifest

The JSON object has the fields below. `copies` is optional and defaults to `[]`;
all other fields are required. Unknown fields and duplicate JSON keys are
errors. The example hashes below are placeholders, not a usable kit.

```json
{
  "format": "lmx-c-kit-1",
  "target": {"os": "linux", "arch": "x86_64"},
  "files": {
    "build.py": "<64 lowercase SHA-256 digits>",
    "SPEC.md": "<64 lowercase SHA-256 digits>",
    "src/seed.c": "<64 lowercase SHA-256 digits>",
    "include/seed.h": "<64 lowercase SHA-256 digits>",
    "data/launch.txt": "<64 lowercase SHA-256 digits>"
  },
  "sources": ["src/seed.c"],
  "header_roots": ["include"],
  "copies": [{"source": "data/launch.txt", "target": "bin/launch.txt"}],
  "steps": [
    {
      "name": "seed-object",
      "argv": ["@CC@", "-std=c99", "-O2", "-I@KIT@/include", "-c", "@KIT@/src/seed.c", "-o", "@OUT@/obj/seed.o"],
      "outputs": ["obj/seed.o"]
    },
    {
      "name": "seed-link",
      "argv": ["@CC@", "@OUT@/obj/seed.o", "-o", "@OUT@/bin/seed"],
      "outputs": ["bin/seed"]
    }
  ],
  "executables": ["bin/seed"]
}
```

`files` pins **every regular file in the kit except the manifest itself**. This
includes the shipped builder and documentation when they reside in the kit.
Extra, missing, modified, symlinked or special files are refused before the
compiler is invoked. Directories must also be ordinary directories. Files use
relative POSIX paths: no absolute path, backslash, colon, control character,
empty component, `.` component or `..` component. Spaces are preserved.

`sources` lists the translation units explicitly supplied to compiler steps;
each must occur in `files` and in a step's input arguments. C files included by
another translation unit belong in `files` but need not occur in `sources`.
`header_roots` lists existing relative directories allowed as explicit include
search roots; the list may be empty. The builder does not add implicit `-I`
arguments or search a repository for missing headers.

`copies` supplies byte-for-byte data sidecars, for example the hosted frontend's
`frontend/launch.txt` containing `0 entry 0 --` followed by a newline. Each entry
has exactly `source` (a pinned kit file) and `target` (an output-relative path).
The builder copies it after verification and before invoking the compiler,
sets mode `0644`, and records its source, destination, byte count and SHA-256.
Copy targets use the same path rules as compiler outputs and cannot collide
with them or with other copies. A copy never receives execution permission and
cannot satisfy an expected executable. Compiler steps may read a copied file
through `@OUT@/path`; the data are verified again at completion.

Steps execute in array order. Each needs a unique simple `name`, a list of argv
strings, and the relative output files it produces. Outputs cannot overwrite
each other, become each other's parent directories, or use the reserved `_kit`
directory. Every expected executable must be an output of a step.

## Arguments and path boundaries

Every step invokes `@CC@` directly as its first argv item. No shell, archiver,
download command, generated executable or repository helper is invoked by this
builder. Compilation and linking are expressed as separate compiler steps.

Within individual argv items, `@KIT@/path` supplies a pinned input file and
`@OUT@/path` supplies either a declared output, copied data, or an input produced
by an earlier step. Header search paths must name a declared `header_roots` entry. The path
forms can stand alone or follow `-I`, `-iquote`, `-isystem`, `-include`,
`-imacros`, `-o`, or `-MF` in the same argv item; separate option/value items
also work. Output writes require `-o` or `-MF`; each step needs an explicit `-o`.
Response files and literal file paths are refused. A single argv item never
splits at a space during substitution.

Ordinary path-free GCC options are accepted, including `-pthread`, library
names such as `-lm`, and `--param=NAME=VALUE`. Separate non-path values are
supported for `-x`, `-std`, `--param`, `-D`, `-U`, `-march`, `-mtune` and `-mcpu`.
Native-target overrides `-m32` and `-mx32`, preprocess/assembly-only modes,
external toolchain redirects, plugins and compiler wrappers are refused.

For reproducible embedded paths, these fixed forms are also supported, with
either `KIT` or `OUT` and a simple replacement label such as `.` or `kit`:

```text
-ffile-prefix-map=@KIT@=.
-fdebug-prefix-map=@KIT@=.
-fmacro-prefix-map=@KIT@=.
```

The builder starts every compiler process in the output directory. It supplies
only `PATH`, `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `SOURCE_DATE_EPOCH=0`, and a private
`TMPDIR` under `_kit`. Ambient `CPATH`, `C_INCLUDE_PATH`, `LIBRARY_PATH`,
`COMPILER_PATH`, `GCC_EXEC_PREFIX`, `CFLAGS`, `LDFLAGS`, loader injection variables
and other inherited settings are not passed through. GCC still uses its
ordinary installed system headers, libraries and toolchain. The selected
compiler and these system components are trusted host prerequisites; the kit
builder is not a sandbox for a malicious compiler or C source.

## Verification and receipts

Before invoking even `--version`, the builder validates the manifest, host,
output location, complete file inventory, all payload SHA-256 values and the
ordered argv plan. It then records the compiler executable hash, exact
`--version` output and `-dumpmachine` target; a non-Linux/x86_64 driver is refused.

Every command runs with `shell=False` and has separate stdout/stderr files in
`_kit/logs`. `_kit/receipt.json` records the verified input hashes, manifest and
builder hashes, selected compiler and version, exact argv arrays, working
directory, explicit environment, exit statuses, log hashes, timing and declared
output hashes. Data copies have separate source/target/hash/mode records. The
receipt is updated after each copy, after each command and on failure.
Validation failures before any compiler invocation print a refusal and do not
create a build directory. Later failures retain a receipt with `status: failed`.

Success requires every declared output to exist as a regular file, every
expected executable to have execution permission and an x86_64 little-endian
ELF64 header, and the payload, manifest and compiler to remain unchanged at the
final verification. Success records `status: passed`; it does not run the
resulting programs or assert their language/runtime semantics.

The manifest's hashes establish consistency with that manifest. They are not a
signature proving where a separately replaced manifest came from. Do not edit
the kit concurrently with a build. Reproducible inputs and commands also do not
promise identical binaries from different GCC, binutils or libc versions;
the receipt makes the actual selected environment reviewable.
