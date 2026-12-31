import lmx24 as lmx
doc = 'count: 41\n'
doc = lmx.put_long(doc, 'count', lmx.get_long(doc, 'count') + 1)
assert lmx.get_long(doc, 'count') == 42
try:
    lmx.get_long(doc, 'missing')
except ValueError:
    pass
else:
    raise AssertionError('missing key accepted')
print 'LMX CPython 2.4 OK', doc.strip()
