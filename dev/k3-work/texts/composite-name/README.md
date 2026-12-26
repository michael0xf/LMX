# A numbered step was refused by chance (mac-opus, 26 December 2026)

`S\(1)field` behind a pointer was refused once in some runs with «an index on a field that is no Array» and a name of broken bytes; the next run was right.

The name of a numbered step is a Structure of two cells. The translator asked whether the last byte of the name is `[` without asking whether the name is a text, so it read a byte of an address: about one run in 256 the byte is `[`, and a right program is refused. One condition is added. The eleven other questions of the same kind stand behind a question about the kind of the cell.

Seen in `group_occurrence_written`, which is its row; a row that fails each time cannot be written, for the byte is the system's.
