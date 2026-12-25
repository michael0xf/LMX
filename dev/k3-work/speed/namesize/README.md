# namesize (speed, 25 December): the table of names by address is sized once, from the bytes of the sources

The tool asks `arena_names_reserve` for rows by the size of the text (a name for six bytes) before it reads them; a table
that stands and is narrower is widened to that size at once; it grows as before if the guess was short. A program at run
asks nothing and starts as before. Generations equal, the tool’s lmx.lmx the same, 203 of 203 cases; peak resident set
of one translation 410 -> 377 MB (one loaded run). Seconds not measured.
