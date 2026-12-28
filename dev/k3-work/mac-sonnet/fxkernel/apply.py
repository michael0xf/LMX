# apply.py TREE (the root of a checkout): the bridge of the library of receivers as the kernel's package `fx` (libraries/fx/fx.lm2 of this folder), and the one line by which
# the library takes it. Over clean 230. The kernel's own tree is not changed; the note of an acceptance row is apply_acceptance.py, beside, for the one who lays tools/.
import pathlib, shutil, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
tree = pathlib.Path(sys.argv[1]).resolve()

package = tree / 'lmx-dev/libraries/fx'
package.mkdir(parents=True, exist_ok=True)
shutil.copyfile(here / 'libraries/fx/fx.lm2', package / 'fx.lm2')

def lay(name, old, new):
    p = tree / name
    s = p.read_text(encoding='utf-8')
    if new in s:
        return
    n = s.count(old)
    if n != 1:
        sys.exit('%s: %d places, 1 expected: %r' % (name, n, old[:80]))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# every file of the library that calls `FxKernel\` also takes a list of FxThrows, so the one line stands where all of them see it
lay('docs/spec/patterns/LMX_Fn_Receivers/src/failures.lmx', '# Shared finite throws lists', 'import: fx.*\n\n# Shared finite throws lists')

manifest = tree / 'tools/docs_spec_manifest.py'
if manifest.is_file():
    subprocess.run([sys.executable, str(manifest), str(tree), 'fix'], check=True)
print('fxkernel laid')
