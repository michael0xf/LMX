# Compound assignments and steps of a field found by name (mac-opus, 27 December 2026)

For kernel 229, over `../store-name` and `../bare-local`. `o\n += v` and the other compound signs, `++o\n`, `o\n--` as statements, where `n` is found by name. LMX_semantics 14.2: the old value of the place is read, the operation is made, the place takes the result by the rules of `:=`.

- The operation is made in the TYPE of the usual conversions of C, a shift in that of the promoted left side. A written fraction beside a floating field takes the field's TYPE.
- No route from that TYPE to the field, an address, a division by zero, a field under `immutable`: words.
- The right side is computed first, the old value is read after it. A field of a known model does the same on both roads.
- `:=` with a written fraction, `d\x := 0.5`, goes too: it was refused, because such a number has no TYPE before a place takes it.

`kernel/names.lm2` `slot_bytes_count_spelled_value_kept_to_int\compounded`; `kernel/walk.lm2` `state_slot_indent_text_to_int_named\stored` takes the sign.

The interpreter needed nothing: it gives the same values and refuses the same programs.

Owed: the same as a value, `k :int (d\n += 1)`: words on both roads; a written fraction into a long double where it is wider than a double: words. The group, `(o\a o\b) := (1 2)`, is the next part.
