# descfix: the field `parent` of `LmxDescriptor`

`descriptor/` declared it `@@KernelLmx`, which the translator does not read («a field with no value behind a pointer parent»); it is `@@lmx` now, the books' `Lmx **`. The
two rows of `descriptor/` read `length` and `storage` only; these two read all three, on both roads.

    python3 -B descfix/apply.py TREE        (over descriptor/; before descstruct/)
