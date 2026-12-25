/* wincrypt.h of the libsodium package for win32 (haiku, 24 December 2026, Opus's order). The pinned win32 TinyCC has no wincrypt.h in its winapi
 * headers, and no libsodium source takes a name from it: sodium/utils.c only includes it, under _WIN32. The file is empty on purpose: it lets the include
 * be found and declares nothing. A name that a source really needs is named first, then declared in a file of its own. */
