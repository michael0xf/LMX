from pathlib import Path
base=Path('build2/sol-address-array-type-20261127')
dst=Path('selfbuild/tests/graph')
source=(base/'type-and-array.lm3').read_text(encoding='utf8')
expected=(base/'type-and-array.expected').read_text(encoding='utf8')
assert 'int: equal 1' in expected and 'int: upper 3' in expected and 'int: lower 5' in expected
(dst/'address_array_type_refs.lm3').write_text(source,encoding='utf8',newline=chr(10))
(dst/'address_array_type_refs.expected').write_text(expected,encoding='utf8',newline=chr(10))
