# thunks (speed, 25 December): the two text searches of the native rows find by the library, not byte by byte

`NativeThunks text_bytes_count_to_int fnptr` goes from `f` to `f` by `memchr`; `text_bytes_count_to_count line` compares
only where the first byte fits and finds the end of a line by `memchr`. Over main (207). The C of in204's translation the
same, lmx.lmx the same, generations equal, 179 cases pass; the two were 1.6 % and 1.5 % of a translation's samples and
are no longer among the first twenty.
