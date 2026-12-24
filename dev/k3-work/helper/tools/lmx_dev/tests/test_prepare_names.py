"""Unit tests for two fixes of prepare_case.sh, each with its own cases.

(a) PINNED, NOT CHANGED: a dotted entry (a case of the kernel's tests folder, entry `A\\b\\c`) keeps its form: the first backslash is the
    dot, the rest keep their backslashes, `A.b\\c()`. The tool takes that form; a dot for every backslash (`A.b.c()`) is refused by the
    tool (a form not written yet, exit 15: 18 rows of the table, checked on the regression tree). The test fixes the form.
(b) The kernel recipe's targets: a name of letters, digits and underscores, then a colon, at the depth of the names, gets its sources
    line. A line at that depth of another shape (a hyphen, a trailing comment) is not skipped: the preparation stops with its words.
    Before the fix a name with a digit, an underscore or a capital was skipped silently.

The tests run under Git Bash, as test_packages.py does. A python3 is needed only for a case file of a test folder (the closure of its
modules, case_closure.py): a shim named python3 runs the Python of this test run.
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOLS = pathlib.Path(__file__).resolve().parent.parent
PY = sys.executable.replace('\\', '/')


def repo_closure_script():
    """case_closure.py of the checkout: the folder tools/lmx_dev of the nearest parent folder that holds it (the tools of this folder
    do not carry it; the preparation takes it beside itself)."""
    for folder in pathlib.Path(__file__).resolve().parents:
        candidate = folder / 'tools' / 'lmx_dev' / 'case_closure.py'
        if candidate.is_file():
            return candidate
    return None


def repo_kernel_recipe():
    """lmx-dev/kernel-3/recipe.lm2 of the checkout: the nearest parent folder that holds it."""
    for folder in pathlib.Path(__file__).resolve().parents:
        candidate = folder / 'lmx-dev' / 'kernel-3' / 'recipe.lm2'
        if candidate.is_file():
            return candidate
    return None


def git_usr_bin(bash):
    """The usr/bin folder of a Git for Windows bash (see test_packages.py)."""
    folder = os.path.dirname(os.path.abspath(bash))
    if os.path.basename(folder).lower() == 'bin' and os.path.basename(os.path.dirname(folder)).lower() == 'usr':
        return folder
    beside = os.path.join(os.path.dirname(folder), 'usr', 'bin')
    return beside if os.path.isdir(beside) else None


def find_git_bash():
    for candidate in (shutil.which('bash'), 'C:/Git/usr/bin/bash.exe', 'C:/Program Files/Git/usr/bin/bash.exe',
                      'C:/Program Files/Git/bin/bash.exe'):
        if candidate and git_usr_bin(candidate) and os.path.isfile(candidate):
            return os.path.abspath(candidate)
    return None


BASH = find_git_bash()
GIT_TOOLS = git_usr_bin(BASH) if BASH else ''
SH = os.path.join(GIT_TOOLS, 'sh.exe') if GIT_TOOLS and os.path.isfile(os.path.join(GIT_TOOLS, 'sh.exe')) else None


def setUpModule():
    if not (BASH and SH and GIT_TOOLS):
        raise unittest.SkipTest('Git Bash (bash and sh with usr/bin beside them) is not on PATH')


def fwd(path):
    return str(path).replace('\\', '/')


KERNEL_RECIPE_TARGETS = """recipe:
    components: kernel
    targets:
        default:
            switches: "-x"
        Win_2:
            switches: "-y"
        # a comment at the depth of the names is no target
        mac9:
            switches: "-z"
    checks:
        tests: "x"
"""


class Preparation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = pathlib.Path(self.temp.name)
        self.shim = self.root / 'shim'
        self.shim.mkdir()
        (self.shim / 'python3').write_text('#!/bin/sh\nexec "%s" "$@"\n' % PY, encoding='utf-8', newline='\n')
        self.kernel = self.root / 'lmx-dev' / 'kernel-3'
        (self.kernel / 'kernel').mkdir(parents=True)
        (self.kernel / 'kernel' / 'dummy.lm2').write_text('Dummy:\n', encoding='utf-8', newline='\n')
        self.sources = self.root / 'case' / 'sources'
        # the tools the preparation takes beside itself: this folder's prepare_case.sh and packages.sh, and the checkout's case_closure.py
        self.tools = self.root / 'tools'
        self.tools.mkdir()
        for name in ('prepare_case.sh', 'packages.sh'):
            shutil.copy(TOOLS / name, self.tools / name)
        closure = repo_closure_script()
        self.assertIsNotNone(closure, 'case_closure.py of the checkout is not found beside this test')
        shutil.copy(closure, self.tools / 'case_closure.py')

    def prepare(self, case_file, entry, recipe=None):
        if recipe is not None:
            (self.kernel / 'recipe.lm2').write_text(recipe, encoding='utf-8', newline='\n')
        env = dict(os.environ)
        env['PATH'] = os.pathsep.join([fwd(self.shim), GIT_TOOLS, env.get('PATH', '')])
        env['LMX_DEV_TOOLS'] = fwd(self.tools)
        env.pop('LMX_CASE_PACKAGES', None)
        return subprocess.run([SH, fwd(self.tools / 'prepare_case.sh'), fwd(self.kernel), fwd(self.sources), fwd(case_file), entry],
                              env=env, capture_output=True, text=True, timeout=600)


class DottedEntryKeepsItsForm(Preparation):
    """(a): a case of the kernel's tests folder with an entry of two backslashes keeps the form the tool takes."""

    def test_the_first_backslash_is_the_dot_and_the_rest_keep_theirs(self):
        tests = self.kernel / 'tests'
        tests.mkdir()
        case = tests / 'case.lm2'
        case.write_text('Watchdog:\n', encoding='utf-8', newline='\n')
        result = self.prepare(case, 'Watchdog\\past\\run', recipe=KERNEL_RECIPE_TARGETS)
        self.assertEqual(result.returncode, 0, result.stderr)
        program = (self.sources / 'program.lm2').read_text(encoding='utf-8')
        self.assertEqual(program, 'Watchdog.past\\run()\n', 'the root line: the first backslash is the dot, the rest stay')


class TargetNamesGetTheirSources(Preparation):
    """(b): targets of letters, digits and underscores get the case's sources line; another shape stops the preparation."""

    def make_case_with_sources(self):
        kernel_case = self.kernel / 'kernel' / 'case.lm2'
        kernel_case.write_text('Main:\n', encoding='utf-8', newline='\n')
        (self.kernel / 'kernel' / 'case.sources').write_text('x.c\n', encoding='utf-8', newline='\n')
        return kernel_case

    def test_names_with_digits_underscores_and_capitals_each_get_one_sources_line(self):
        case = self.make_case_with_sources()
        result = self.prepare(case, 'Main\\run', recipe=KERNEL_RECIPE_TARGETS)
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = (self.sources / 'recipe.lm2').read_text(encoding='utf-8').split('\n')
        names = [i for i, line in enumerate(lines) if line.startswith('        ') and line.strip().endswith(':') and
                 line[8:9] not in (' ', '#')]
        self.assertEqual([lines[i].strip() for i in names], ['default:', 'Win_2:', 'mac9:'], 'the target names, in order')
        for i in names:
            self.assertEqual(lines[i + 1], '            sources: "x.c"', 'the sources line right after ' + lines[i].strip())
        self.assertEqual(sum(1 for line in lines if line.strip().startswith('sources:')), 3, 'one sources line a target')

    def test_a_target_name_of_another_shape_stops_with_its_words(self):
        case = self.make_case_with_sources()
        recipe = KERNEL_RECIPE_TARGETS.replace('        Win_2:', '        my-target:')
        result = self.prepare(case, 'Main\\run', recipe=recipe)
        self.assertEqual(result.returncode, 2, 'a target of another shape is refused, never skipped')
        self.assertIn('my-target', result.stderr, result.stderr)
        self.assertIn('another shape', result.stderr, result.stderr)

    def test_a_target_name_with_a_trailing_comment_is_refused_not_skipped(self):
        case = self.make_case_with_sources()
        recipe = KERNEL_RECIPE_TARGETS.replace('        Win_2:', '        win:  # the windows row')
        result = self.prepare(case, 'Main\\run', recipe=recipe)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn('another shape', result.stderr, result.stderr)


class CheckoutKernelRecipe(Preparation):
    """(b) on the checkout's own recipe: its targets (default, win, mac) each get the case's sources line, and the strict shape of the
    names takes every one of them (a target the shape refused would stop here)."""

    def test_every_target_of_the_kernels_recipe_gets_one_sources_line(self):
        recipe = repo_kernel_recipe()
        self.assertIsNotNone(recipe, 'lmx-dev/kernel-3/recipe.lm2 of the checkout is not found beside this test')
        shutil.copy(recipe, self.kernel / 'recipe.lm2')
        kernel_case = self.kernel / 'kernel' / 'case.lm2'
        kernel_case.write_text('Main:\n', encoding='utf-8', newline='\n')
        (self.kernel / 'kernel' / 'case.sources').write_text('x.c\n', encoding='utf-8', newline='\n')
        result = self.prepare(kernel_case, 'Main\\run')
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = (self.sources / 'recipe.lm2').read_text(encoding='utf-8').split('\n')
        names = [i for i, line in enumerate(lines) if line.startswith('        ') and line[8:9] not in (' ', '#') and line.endswith(':')]
        self.assertTrue(names, 'the targets of the recipe are in the output')
        for i in names:
            self.assertEqual(lines[i + 1], '            sources: "x.c"', 'the sources line right after ' + lines[i].strip())
        self.assertEqual(sum(1 for line in lines if line.strip().startswith('sources:')), len(names))


if __name__ == '__main__':
    unittest.main()
