"""Exercise a generated header and static library through a worked-example recipe."""
import contextlib
import io
from pathlib import Path
import shutil
import tempfile
import unittest

from check_worked_examples import run_native


@unittest.skipUnless(shutil.which("cmake") and shutil.which("cc"), "CMake and a C compiler are required")
class WorkedNativeProfilesTests(unittest.TestCase):
    def test_two_consumers_share_one_fresh_profile_and_use_its_generated_header(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            profile = project / "profile"
            profile.mkdir()
            (profile / "CMakeLists.txt").write_text(
                'cmake_minimum_required(VERSION 3.20)\n'
                'project(worked_fixture LANGUAGES C)\n'
                'file(WRITE "${CMAKE_CURRENT_BINARY_DIR}/fixture.h" '
                '"#define FIXTURE_VALUE 42\\nint fixture(void);\\n")\n'
                'add_library(fixture STATIC fixture.c)\n'
                'target_include_directories(fixture PUBLIC "${CMAKE_CURRENT_BINARY_DIR}")\n',
                encoding="utf-8")
            (profile / "fixture.c").write_text(
                '#include "fixture.h"\nint fixture(void) { return FIXTURE_VALUE; }\n', encoding="utf-8")
            (project / "example.c").write_text(
                '#include <assert.h>\n#include <stdio.h>\n#include <stdlib.h>\n'
                '#include <string.h>\n#include "fixture.h"\n'
                'int main(void) { assert(fixture() == 42); '
                'assert(getenv("WORKED_EXAMPLE_VALUE") != NULL); '
                'assert(strcmp(getenv("WORKED_EXAMPLE_VALUE"), "42") == 0); '
                'puts("42"); return 0; }\n', encoding="utf-8")
            recipe = {"run_environment": {"WORKED_EXAMPLE_VALUE": "42"},
                      "cmake": {"source_dir": "profile", "targets": ["fixture"],
                                "include_dirs": ["."], "archives": ["libfixture.a"]}}
            examples = [{"id": name, "c99": "example.c", "build": recipe, "stdout": "42\n"}
                        for name in ("first", "second")]
            with contextlib.redirect_stdout(io.StringIO()):
                results = run_native(project, examples, project / "output")
            self.assertEqual([row["status"] for row in results], ["PASS", "PASS"])
            configurations = {tuple(command) for row in results for command in row["commands"]
                              if command[:2] == ["cmake", "-S"]}
            builds = {tuple(command) for row in results for command in row["commands"]
                      if command[:2] == ["cmake", "--build"]}
            self.assertEqual(len(configurations), 1)
            self.assertEqual(len(builds), 1)
            self.assertEqual(len(list((project / "output").glob("cmake-*"))), 1)
            for row in results:
                self.assertIn("-pedantic-errors", row["commands"][-1])
                self.assertIn("-UNDEBUG", row["commands"][-1])
                self.assertEqual(row["run_environment"], {"WORKED_EXAMPLE_VALUE": "42"})


if __name__ == "__main__":
    unittest.main()
