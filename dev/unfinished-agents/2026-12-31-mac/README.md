# Mac build scripts by Grok Build, 2026-12-31

These five drafts come from `~/LMX-mac-release` on the Mac. The local Grok Build
session for LMX records the commands and file edits that created each script
on 2026-12-30. Related releases include `a35bfdcab` and `1434a80a6`.
None of the five original file contents occurred in LMX history through
`a20e684e3ef73694ae7e0a4835286c6132fc1d96` or in the WSL draft manifests.

| Script | Purpose |
| --- | --- |
| `gcc-14`, `g++-14` | Run Homebrew GCC and G++ with the macOS 14 SDK. |
| `clang-x86_64` | Target Intel Macs with Clang and a macOS 11 deployment target. |
| `build-x86_64-gcc.sh` | Configure and build a cross compiler on Apple silicon for Intel Macs, then compile a probe. |
| `gcc-14-x86_64` | Invoke the resulting cross compiler. |

## Recovery

From this directory run `shasum -a 256 -c SHA256SUMS`. Extract
`grok-build/drafts-000.tar.xz` into an empty scratch directory.
Each row of `grok-build/paths.jsonl` lists the original path relative to the
home directory, the archived name relative to this directory after extraction
under `grok-build/`, and the original permission bits. The suffix before
`.txt` is the Git blob ID of the original bytes. Local home paths were
replaced with `/Users/USER`. Substitute the original home path before
checking the blob ID with `git hash-object --no-filters`.

Review paths before restoring execute permissions. The build script deletes
its build and installation directories and writes a probe under `/tmp`.
The scripts were syntax checked only. The GCC 14.2.0 source matched its
local tarball. Upstream sources, compiler output, packaged releases and
their checksums are excluded. The launch wrapper in the kits is generated
by `docs/com.mtk.map/http/network/kit/macos_launch.sh`.
