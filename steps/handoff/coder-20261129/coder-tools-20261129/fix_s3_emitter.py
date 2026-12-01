# coder: repair two escape slips of a shell-written patch in selfbuild/src/l2src/l2_graph_tool.lm2 (the form feed
# that `\f` of `leave_storage\failure` became, and the real newlines that `\\n` of a fprintf format became).
#   python -I fix_s3_emitter.py REPO
import io
import sys

path = sys.argv[1] + '/selfbuild/src/l2src/l2_graph_tool.lm2'
data = io.open(path, 'rb').read()
assert b'\r' not in data
bad_field = b'leave_storage\x0cailure'
assert data.count(bad_field) == 1, data.count(bad_field)
data = data.replace(bad_field, b'leave_storage\\failure')
bad_format = b'c.fprintf(f, ")) != 0\n            %s\n", leave_failure)'
assert data.count(bad_format) == 1, data.count(bad_format)
data = data.replace(bad_format, b'c.fprintf(f, ")) != 0\\n            %s\\n", leave_failure)')
assert b'\x0c' not in data, 'a control byte is left'
io.open(path, 'wb').write(data)
print('repaired: the field name and the format of the explicit call emitter; control bytes left 0')
