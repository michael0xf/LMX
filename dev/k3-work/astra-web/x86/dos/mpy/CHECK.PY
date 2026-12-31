doc = 'count: 41\n'
doc = lmx.put_long(doc, 'count', lmx.get_long(doc, 'count') + 1)
if lmx.get_long(doc, 'count') != 42:
    raise ValueError('round trip failed')
try:
    lmx.get_long(doc, 'missing')
except ValueError:
    print('LMX MicroPython OK', doc)
else:
    raise ValueError('missing key accepted')
