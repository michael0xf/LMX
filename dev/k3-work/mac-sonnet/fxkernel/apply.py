# apply.py KERNELFOLDER: the two places of the walk that the module kernel/fxkernel.lm2 needs
import pathlib, sys
K = pathlib.Path(sys.argv[1]) / 'kernel'
def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != count:
        sys.exit('%s: %d places, %d expected: %r' % (name, n, count, old[:80]))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')
# a program sees the bridge bare, as the library on the system's side does
lay('walk.lm2', 'among(word "layout sys tls prototype include import end os external") != 0 || Modifiers',
    'among(word "layout sys tls prototype include import end os external FxKernel") != 0 || Modifiers')
# a compiled product that calls a name of the bridge carries the module
lay('walk.lm2', '''                if: at = 11U
                    return: "number\\\\power\\\\case"
                return: 0
''', '''                if: at = 11U
                    return: "number\\\\power\\\\case"
                if: at = 12U
                    return: "FxKernel"
                if: at = 13U
                    return: "FxKernelBody"
                return: 0
''')
print('fxkernel laid')
