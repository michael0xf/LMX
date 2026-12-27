"""Unit tests for the package road of the LMX acceptance tooling (Git Bash on Windows).

packages.sh (packages_write, packages_apply) is run the way the tools run it: sourced by bash.
prepare_case.sh is run by sh with the packages of a case. Every folder the tests need is made by
tempfile and removed after the test. The machine row is taken from sys.platform, never fixed here.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGES_SH = os.path.join(TOOLS_DIR, 'packages.sh')
PREPARE_CASE_SH = os.path.join(TOOLS_DIR, 'prepare_case.sh')

TAB = '\t'
# the variables of the LMX tools: a run starts without them and sets only the ones it needs
LMX_VARIABLES = ('LMX_LIBRARIES', 'LMX_PACKAGES', 'LMX_CASE_PACKAGES', 'LMX_CASE_WAY',
                 'LMX_CASE_KERNEL', 'LMX_DEV_TOOLS', 'CFLAGS', 'LIBS', 'LMX_CSOURCES')
# the row of this machine, as packages.sh takes it; a platform that names no row of its own takes default
MACHINE_ROW = {'win32': 'win', 'linux': 'linux', 'darwin': 'mac'}.get(sys.platform, 'default')
OTHER_ROW = 'linux' if MACHINE_ROW != 'linux' else 'mac'
needs_machine_row = unittest.skipIf(MACHINE_ROW == 'default', 'this platform names no machine row')

def git_usr_bin(bash):
    """The usr/bin folder of a Git for Windows bash, where sed, tr, grep, awk and cp are: the folder of bash.exe itself when it is
    usr/bin (C:/Git/usr/bin/bash.exe), else usr/bin beside its bin folder (C:/Program Files/Git/bin/bash.exe). None for other bashes
    (the WSL launcher in System32 has neither)."""
    folder = os.path.dirname(os.path.abspath(bash))
    if os.path.basename(folder).lower() == 'bin' and os.path.basename(os.path.dirname(folder)).lower() == 'usr':
        return folder
    beside = os.path.join(os.path.dirname(folder), 'usr', 'bin')
    return beside if os.path.isdir(beside) else None


def find_git_bash():
    """The first bash of Git for Windows: on PATH, then in the usual installations."""
    for candidate in (shutil.which('bash'), 'C:/Git/usr/bin/bash.exe', 'C:/Program Files/Git/usr/bin/bash.exe',
                      'C:/Program Files/Git/bin/bash.exe'):
        if candidate and git_usr_bin(candidate) and os.path.isfile(candidate):
            return os.path.abspath(candidate)
    return None


BASH = find_git_bash()
GIT_TOOLS = git_usr_bin(BASH) if BASH else ''
SH = os.path.join(GIT_TOOLS, 'sh.exe') if GIT_TOOLS and os.path.isfile(os.path.join(GIT_TOOLS, 'sh.exe')) else None
# Git Bash keeps sed, tr, grep, awk and cp in usr/bin; that folder leads the PATH of every run
if os.name != 'nt' and os.environ.get('LMX_PREPARE'):
    # under WSL the preparation program is a Linux product (26 December): the same tests run with the system's bash and sh, which carry
    # sed, tr, grep, awk and cp themselves; without LMX_PREPARE the module is skipped as before
    BASH = shutil.which('bash')
    GIT_TOOLS = ''
    SH = shutil.which('sh')

# packages_apply on a set of flags: the values before the call are kept, the rows of the file are added
APPLY_SCRIPT = ("CFLAGS='-O2 -DOLD'; LIBS='-lm'; LMX_CSOURCES='kernel.c'; "
                '. "$1" && packages_apply "$2" && '
                "printf '%s\\n%s\\n%s\\n' \"$CFLAGS\" \"$LIBS\" \"$LMX_CSOURCES\"")


def setUpModule():
    # the tests run only under Git Bash: when bash has no usr/bin beside it (the WSL launcher, say), nothing is run; under WSL with LMX_PREPARE
    # the system's bash and sh are the ones above (26 December), and GIT_TOOLS is empty there
    if not (BASH and SH) or (os.name == 'nt' and not os.path.isdir(GIT_TOOLS)):
        raise unittest.SkipTest('Git Bash (bash and sh with usr/bin beside them) is not on PATH; under WSL set LMX_PREPARE')


def fwd(path):
    """A path as the shell takes it: forward slashes."""
    return path.replace('\\', '/')


def comparable(path):
    """A path in one form for comparison: Git Bash prints C:/x as /c/x and the temporary folder as /tmp/x,
    and Windows names do not differ by case."""
    match = re.match(r'^/([A-Za-z])(/.*)?$', path)
    if match:
        path = match.group(1).upper() + ':' + (match.group(2) or '/')
    elif path == '/tmp' or path.startswith('/tmp/'):
        path = tempfile.gettempdir() + path[len('/tmp'):]
    return os.path.normcase(os.path.normpath(path))


def bash_env(**extra):
    """The environment of one run: the LMX variables of the caller are dropped; Git Bash's tools lead the PATH."""
    env = {name: value for name, value in os.environ.items()
           if name.upper() not in LMX_VARIABLES and name.upper() != 'PATH'}
    env['PATH'] = os.pathsep.join(part for part in
                                  (GIT_TOOLS, os.path.dirname(BASH), os.environ.get('PATH', '')) if part)
    env.update(extra)
    return env


def run_bash(script, *args, env=None):
    """bash -c SCRIPT, with the arguments as $1, $2 ..., the way the tools source and call packages.sh."""
    return subprocess.run([BASH, '-c', script, 'packages-test', *args], stdin=subprocess.DEVNULL,
                          capture_output=True, encoding='utf-8', errors='replace',
                          env=env if env is not None else bash_env(), timeout=300)


def run_sh(args, env):
    """sh with the arguments: the way the acceptance runs prepare_case.sh."""
    return subprocess.run([SH, *args], stdin=subprocess.DEVNULL, capture_output=True,
                          encoding='utf-8', errors='replace', env=env, timeout=600)


def call_packages_write(package_dir, name, rows_file, env=None):
    return run_bash('. "$1" && packages_write "$2" "$3" "$4"',
                    fwd(PACKAGES_SH), fwd(package_dir), name, fwd(rows_file), env=env)


def write_text(path, text):
    """Writes the text as it is: no newline is translated, so a CRLF row stays CRLF."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as handle:
        handle.write(text)


def read_text(path):
    with open(path, encoding='utf-8', newline='') as handle:
        return handle.read()


def rows_of(path):
    """The rows of a rows file in file order, as (kind, value); folders and files are compared as paths."""
    pairs = []
    for line in read_text(path).splitlines():
        kind, _, value = line.partition(TAB)
        if kind in ('include', 'folder', 'source'):
            value = comparable(value)
        pairs.append((kind, value))
    return pairs


def values(rows, kind):
    return [value for row_kind, value in rows if row_kind == kind]


class PackageFixture(unittest.TestCase):
    """The package folder tiny in a libraries folder, and a rows file beside it; all of it is removed after the test."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='packages-test-')
        self.libraries = os.path.join(self.root, 'libraries')
        self.pkg = os.path.join(self.libraries, 'tiny')
        self.rows = os.path.join(self.root, 'tiny.rows')
        os.makedirs(self.pkg)

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def set_defines(self, text):
        write_text(os.path.join(self.pkg, 'tiny.defines'), text)

    def set_sources(self, text):
        write_text(os.path.join(self.pkg, 'tiny.sources'), text)

    def write_result(self, env=None):
        return call_packages_write(self.pkg, 'tiny', self.rows, env=env)

    def write_rows(self, env=None):
        result = self.write_result(env)
        self.assertEqual(result.returncode, 0, result.stderr)
        return rows_of(self.rows)

    def assert_refused(self, result, *named):
        self.assertEqual(result.returncode, 2, f'exit status {result.returncode}; stderr: {result.stderr!r}')
        self.assertTrue(result.stderr.strip(), 'a refusal says why on stderr')
        for text in named:
            self.assertIn(text, result.stderr)


class PackageRows(PackageFixture):
    """packages_write: the rows of one package, resolved for this machine."""

    @needs_machine_row
    def test_machine_row_gives_defines_and_libraries_and_includes_join_default(self):
        for name in ('inc_shared', 'inc_default', 'inc_machine'):
            os.makedirs(os.path.join(self.pkg, name))
        self.set_defines(
            'default.defines=-DFROM_DEFAULT\n'
            'default.libraries=deflib\n'
            'default.include=./inc_shared\n'
            'default.include=./inc_default\n'
            f'{MACHINE_ROW}.defines=-DFROM_MACHINE\n'
            f'{MACHINE_ROW}.libraries=machlib\n'
            f'{MACHINE_ROW}.include=./inc_shared\n'
            f'{MACHINE_ROW}.include=./inc_machine\n')
        rows = self.write_rows()
        self.assertEqual(values(rows, 'defines'), ['-DFROM_MACHINE'])
        self.assertEqual(values(rows, 'libraries'), ['machlib'])
        expected = [comparable(os.path.join(self.pkg, name)) for name in ('inc_default', 'inc_machine', 'inc_shared')]
        self.assertEqual(sorted(values(rows, 'include')), sorted(expected), 'each include once, from both rows')

    def test_default_rows_alone_are_taken_on_this_machine(self):
        os.makedirs(os.path.join(self.pkg, 'inc'))
        self.set_defines('default.defines=-DONLY_DEFAULT\ndefault.libraries=onlylib\ndefault.include=./inc\n')
        rows = self.write_rows()
        self.assertEqual(values(rows, 'defines'), ['-DONLY_DEFAULT'])
        self.assertEqual(values(rows, 'libraries'), ['onlylib'])
        self.assertEqual(values(rows, 'include'), [comparable(os.path.join(self.pkg, 'inc'))])

    def test_library_with_a_def_beside_the_package_gives_one_folder_row_before_it(self):
        # the win32 TinyCC has no advapi32: the .def that names it, as the library is named, lies beside the package
        write_text(os.path.join(self.pkg, 'advapi32.lib.def'), 'LIBRARY advapi32.dll\nEXPORTS\n    SystemFunction036\n')
        self.set_defines('default.libraries=advapi32.lib otherlib\n')
        rows = self.write_rows()
        self.assertEqual(rows, [('folder', comparable(self.pkg)), ('libraries', 'advapi32.lib'), ('libraries', 'otherlib')])

    def test_two_libraries_with_a_def_beside_the_package_give_one_folder_row(self):
        write_text(os.path.join(self.pkg, 'alpha.lib.def'), 'LIBRARY alpha.dll\nEXPORTS\n    a\n')
        write_text(os.path.join(self.pkg, 'beta.lib.def'), 'LIBRARY beta.dll\nEXPORTS\n    b\n')
        self.set_defines('default.libraries=alpha.lib beta.lib\n')
        rows = self.write_rows()
        self.assertEqual(rows, [('folder', comparable(self.pkg)), ('libraries', 'alpha.lib'), ('libraries', 'beta.lib')])

    def test_library_without_a_def_beside_the_package_gives_no_folder_row(self):
        self.set_defines('default.libraries=m\n')
        self.assertEqual(self.write_rows(), [('libraries', 'm')])

    def test_rows_of_another_machine_are_not_taken(self):
        self.set_defines(f'default.defines=-DDEFAULT\n{OTHER_ROW}.defines=-DOTHER\n{OTHER_ROW}.libraries=otherlib\n')
        rows = self.write_rows()
        self.assertEqual(values(rows, 'defines'), ['-DDEFAULT'])
        self.assertEqual(values(rows, 'libraries'), [])

    def test_dot_slash_path_is_in_package_and_other_path_in_libraries(self):
        os.makedirs(os.path.join(self.libraries, 'common', 'inc'))
        for name in ('zeta.c', 'mid.c'):
            write_text(os.path.join(self.pkg, name), '')
        write_text(os.path.join(self.libraries, 'common', 'alpha.c'), '')
        self.set_defines('default.include=common/inc\n')
        self.set_sources('./zeta.c\ncommon/alpha.c\n./mid.c\n')
        rows = self.write_rows(env=bash_env(LMX_LIBRARIES=fwd(self.libraries)))
        # file order, not sorted order: zeta and mid are in the package, alpha is in LMX_LIBRARIES
        self.assertEqual(values(rows, 'source'), [comparable(os.path.join(self.pkg, 'zeta.c')),
                                                  comparable(os.path.join(self.libraries, 'common', 'alpha.c')),
                                                  comparable(os.path.join(self.pkg, 'mid.c'))])
        self.assertEqual(values(rows, 'include'), [comparable(os.path.join(self.libraries, 'common', 'inc'))])

    def test_comments_blank_lines_crlf_and_leading_spaces_are_accepted(self):
        self.set_defines('\r\n# the rows of tiny\r\n\r\n   default.defines=-DSPACED\r\n'
                         '  # an indented comment\r\n\r\ndefault.libraries=spacedlib   \r\n')
        self.set_sources('# the sources\r\n\r\n   ./b.c\r\n./a.c   \r\n')
        for name in ('a.c', 'b.c'):
            write_text(os.path.join(self.pkg, name), '')
        rows = self.write_rows()
        self.assertEqual(values(rows, 'defines'), ['-DSPACED'])
        self.assertEqual(values(rows, 'libraries'), ['spacedlib'])
        self.assertEqual(values(rows, 'source'), [comparable(os.path.join(self.pkg, 'b.c')),
                                                  comparable(os.path.join(self.pkg, 'a.c'))])


class PackageRowRefusals(PackageFixture):
    """packages_write refuses what it cannot read: exit status 2 and the reason on stderr, never a skipped row."""

    def test_source_file_that_is_not_there_is_refused(self):
        self.set_sources('./missing.c\n')
        self.assert_refused(self.write_result(), 'missing.c')

    def test_include_folder_that_is_not_there_is_refused(self):
        self.set_defines('default.include=./nofolder\n')
        self.assert_refused(self.write_result(), 'nofolder')

    def test_row_with_an_unknown_row_name_is_refused(self):
        self.set_defines('default.defines=-DOK\nlinx.defines=-DTYPO\n')
        self.assert_refused(self.write_result(), 'linx.defines=-DTYPO', 'tiny.defines')

    def test_row_with_an_unknown_kind_is_refused(self):
        self.set_defines('default.cflags=-DX\n')
        self.assert_refused(self.write_result(), 'default.cflags', 'tiny.defines')

    def test_library_written_as_a_path_is_refused(self):
        for text, named in (('default.libraries=sub/lib\n', 'sub/lib'),
                            ('default.libraries=sub\\lib\n', 'sub\\lib')):
            with self.subTest(text=text):
                self.set_defines(text)
                self.assert_refused(self.write_result(), 'a library is a name', named)

    def test_two_defines_rows_of_the_chosen_row_are_refused(self):
        self.set_defines('default.defines=-DA\ndefault.defines=-DB\n')
        self.assert_refused(self.write_result(), 'default.defines')

    @needs_machine_row
    def test_two_libraries_rows_of_the_machine_row_are_refused(self):
        self.set_defines(f'{MACHINE_ROW}.libraries=alpha\n{MACHINE_ROW}.libraries=beta\n')
        self.assert_refused(self.write_result(), f'{MACHINE_ROW}.libraries')

    def test_path_outside_the_package_without_LMX_LIBRARIES_is_refused(self):
        self.set_defines('default.include=shared/inc\n')
        self.assert_refused(self.write_result(env=bash_env()), 'LMX_LIBRARIES')
        self.set_defines('')
        self.set_sources('common/alpha.c\n')
        self.assert_refused(self.write_result(env=bash_env()), 'LMX_LIBRARIES')

    def test_package_folder_that_is_not_there_is_refused(self):
        result = call_packages_write(os.path.join(self.libraries, 'absent'), 'absent', self.rows)
        self.assert_refused(result, 'absent')


class MachineRowOfBash(unittest.TestCase):
    """The machine row that packages.sh takes under this bash is the one sys.platform names."""

    def test_bash_names_the_row_of_this_platform(self):
        result = run_bash('. "$1" && packages_machine', fwd(PACKAGES_SH))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), MACHINE_ROW)


class PackagesApply(PackageFixture):
    """packages_apply: the rows of a case, added to the flags of its compile."""

    def test_apply_appends_flags_libraries_and_sources_keeping_the_values_there(self):
        write_text(self.rows, 'defines\t-DNEW=1 -DTWO\ninclude\tC:/work/inc_one\ninclude\tC:/work/inc_two\n'
                              'libraries\tdeclib\nsource\tC:/work/extra.c\n')
        result = run_bash(APPLY_SCRIPT, fwd(PACKAGES_SH), fwd(self.rows))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(),
                         ['-O2 -DOLD -DNEW=1 -DTWO -IC:/work/inc_one -IC:/work/inc_two',
                          '-lm -ldeclib',
                          'kernel.c C:/work/extra.c'])

    def test_folder_row_gives_a_folder_to_search_before_its_library(self):
        write_text(self.rows, 'folder\tC:/work/sodium\nlibraries\tadvapi32.lib\n')
        result = run_bash(APPLY_SCRIPT, fwd(PACKAGES_SH), fwd(self.rows))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), ['-O2 -DOLD', '-lm -LC:/work/sodium -ladvapi32.lib', 'kernel.c'])

    def test_missing_or_empty_rows_file_changes_nothing(self):
        unchanged = ['-O2 -DOLD', '-lm', 'kernel.c']
        result = run_bash(APPLY_SCRIPT, fwd(PACKAGES_SH), fwd(os.path.join(self.root, 'absent.rows')))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), unchanged)
        write_text(self.rows, '')
        result = run_bash(APPLY_SCRIPT, fwd(PACKAGES_SH), fwd(self.rows))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), unchanged)


class PrepareCaseWithPackages(unittest.TestCase):
    """prepare_case.sh with the packages of a case (LMX_CASE_PACKAGES): the rows, the modules and the recipe."""

    def setUp(self):
        # the rows of a case's packages are written by the preparation program now (26 December): the test needs it, and a program is
        # built only under WSL (tools/lmx_dev/prepare_program.sh), so without LMX_PREPARE this class is skipped, not failed
        if not os.environ.get('LMX_PREPARE'):
            self.skipTest('LMX_PREPARE names no preparation program (build or keep it with tools/lmx_dev/prepare_program.sh, under WSL)')
        self.root = tempfile.mkdtemp(prefix='prepare-case-test-')
        self.kernel3 = os.path.join(self.root, 'kernel-3')
        self.kernel = os.path.join(self.kernel3, 'kernel')
        self.libraries = os.path.join(self.root, 'libraries')
        self.sources = os.path.join(self.root, 'sources')
        # the case file is the one .lm2 of the kernel folder, so no python3 is needed to prepare it
        self.case = os.path.join(self.kernel, 'case.lm2')
        write_text(os.path.join(self.kernel3, 'recipe.lm2'),
                   'recipe:\n    components: kernel\n    product: "lmx.c"\n    checks:\n')
        write_text(self.case, 'value = 1\n')
        first = os.path.join(self.libraries, 'first')
        write_text(os.path.join(first, 'first.defines'), 'default.defines=-DFIRST=1\n')
        write_text(os.path.join(first, 'first.sources'), './native.c\n')
        write_text(os.path.join(first, 'native.c'), '')
        write_text(os.path.join(first, 'a_mod.lm2'), 'a = 1\n')
        write_text(os.path.join(first, 'b_mod.lm2'), 'b = 2\n')
        write_text(os.path.join(first, 'tests', 't.lm2'), 't = 3\n')
        write_text(os.path.join(self.libraries, 'second', 'second.defines'),
                   'default.defines=-DSECOND=1\ndefault.libraries=seclib\n')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def prepare(self, env):
        return run_sh([fwd(PREPARE_CASE_SH), fwd(self.kernel3), fwd(self.sources), fwd(self.case), 'Case.run'], env)

    def test_case_packages_rows_modules_and_recipe(self):
        result = self.prepare(bash_env(LMX_PACKAGES=fwd(self.libraries), LMX_LIBRARIES=fwd(self.libraries),
                                       LMX_CASE_PACKAGES='first second'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(rows_of(self.sources + '.packages'),
                         [('defines', '-DFIRST=1'),
                          ('source', comparable(os.path.join(self.libraries, 'first', 'native.c'))),
                          ('defines', '-DSECOND=1'),
                          ('libraries', 'seclib')])
        first = os.path.join(self.sources, 'first')
        self.assertEqual(read_text(os.path.join(first, 'a_mod.lm2')), 'a = 1\n')
        self.assertEqual(read_text(os.path.join(first, 'b_mod.lm2')), 'b = 2\n')
        self.assertFalse(os.path.exists(os.path.join(first, 'tests')), 'the tests folder of a package is not copied')
        self.assertFalse(os.path.exists(os.path.join(self.sources, 'second')),
                         'a package of rows only has no folder in the case')
        recipe = read_text(os.path.join(self.sources, 'recipe.lm2')).splitlines()
        self.assertIn('    packages: first', recipe)
        self.assertFalse(any('second' in line for line in recipe), 'the recipe names only the package with modules')
        self.assertEqual(read_text(os.path.join(self.sources, 'program.lm2')), 'Case.run()\n')

    def test_packages_folder_defaults_to_the_libraries_beside_kernel_3(self):
        result = self.prepare(bash_env(LMX_CASE_PACKAGES='first'))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(rows_of(self.sources + '.packages'),
                         [('defines', '-DFIRST=1'),
                          ('source', comparable(os.path.join(self.libraries, 'first', 'native.c')))])
        self.assertEqual(read_text(os.path.join(self.sources, 'first', 'a_mod.lm2')), 'a = 1\n')

    def test_package_folder_that_is_not_there_is_refused(self):
        result = self.prepare(bash_env(LMX_PACKAGES=fwd(self.libraries), LMX_CASE_PACKAGES='absent'))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn('absent', result.stderr)

    def test_refused_rows_of_a_package_stop_the_preparation(self):
        write_text(os.path.join(self.libraries, 'second', 'second.defines'), 'linx.defines=-DX\n')
        result = self.prepare(bash_env(LMX_PACKAGES=fwd(self.libraries), LMX_CASE_PACKAGES='second'))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn('linx.defines', result.stderr)


if __name__ == '__main__':
    unittest.main()
