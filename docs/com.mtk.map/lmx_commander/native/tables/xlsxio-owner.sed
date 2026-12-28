# Select the same MiniZip owner on Windows and POSIX. The checksum in
# build.sh pins these private interfaces to the reviewed vendor version.
/^#if defined(_WIN32) && !defined(USE_PTHREADS)/,/^#endif/d
/^#ifdef _WIN32$/,/^#endif/d
/^#ifdef USE_LIBZIP$/,/^\/\/replace part of a string$/d
/^  char\* filename;$/,/^  FILE\* pipe_write;$/c\
  zipFile zip;\
  int failed;
/^\/\/thread function used/,/^#define STYLE_ATTR_HELPER/c\
#include "port_xlsx_stream.inc"\
#ifndef WITHOUT_XLSX_STYLES\
#define STYLE_ATTR_HELPER(x) #x
s/fprintf(handle->pipe_write, /nc_sheet_emit(handle, /g
s/fwrite(handle->buf, 1, handle->buflen, handle->pipe_write);/nc_sheet_bytes(handle, handle->buf, handle->buflen);/
# Preserve CR from quoted CSV. XML normalizes a literal CR to LF.
s/str_replace(s, pos, 1, "");/str_replace(s, pos, 1, "\&#13;"); pos += 5;/
# An allocation failure must not silently turn a value into a blank cell.
/^  \/\/determine cell coordinate/i\
  if (format && !data) { handle->failed = 1; return; }
/^  cellcoord = get_A1col/a\
  if (!cellcoord) { handle->failed = 1; free(data); return; }
