"""Tests for sqlite3_by_python.py, the stand-in for the sqlite3 command-line program.

Standard library only. Each test runs the stand-in as a subprocess inside its own
temporary directory, which is removed afterwards. The stand-in is found from this
file's own location (its parent folder).

Run: python tests/test_sqlite3_by_python.py
"""

import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

TESTS_DIR = os.path.dirname(os.path.abspath(__file__))
STAND_IN = os.path.normpath(os.path.join(TESTS_DIR, os.pardir, "sqlite3_by_python.py"))


class StandInTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="sqlite3_by_python_test_")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def path(self, name):
        return os.path.join(self.tmp, name)

    def run_standin(self, args, stdin=b""):
        """Run the stand-in with args and stdin bytes; return (status, stdout, stderr)."""
        proc = subprocess.run(
            [sys.executable, STAND_IN] + list(args),
            input=stdin,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=self.tmp,
            timeout=120,
        )
        return (proc.returncode,
                proc.stdout.decode("utf-8"),
                proc.stderr.decode("utf-8"))

    def test_sqlite_version_flag(self):
        rc, out, err = self.run_standin(["--sqlite-version"])
        self.assertEqual(rc, 0, err)
        self.assertEqual(out, sqlite3.sqlite_version + "\n")

    def test_group_concat_prints_one_line(self):
        db = self.path("t.db")
        rc, out, err = self.run_standin(
            [db, "CREATE TABLE t(v TEXT);", "INSERT INTO t VALUES('x'),('y'),('z');"])
        self.assertEqual((rc, out), (0, ""), err)
        rc, out, err = self.run_standin(
            [db, "SELECT GROUP_CONCAT(v, ',') FROM (SELECT v FROM t ORDER BY v);"])
        self.assertEqual((rc, out), (0, "x,y,z\n"), err)

    def test_null_is_empty_field(self):
        rc, out, err = self.run_standin([":memory:", "SELECT 1, NULL, 'a';"])
        self.assertEqual((rc, out), (0, "1||a\n"), err)

    def test_float_fields_print_as_python_prints_them(self):
        rc, out, err = self.run_standin([":memory:", "SELECT 1.5, 2.0;"])
        self.assertEqual((rc, out), (0, "1.5|2.0\n"), err)

    def test_several_statements_on_one_line(self):
        rc, out, err = self.run_standin(
            [":memory:"], stdin=b"SELECT 1; SELECT 2; SELECT 3;\n")
        self.assertEqual((rc, out), (0, "1\n2\n3\n"), err)

    def test_comments_before_between_and_after_statements(self):
        sql = (
            "-- before the first statement\n"
            "SELECT 1; /* between, on the same line */ -- note\n"
            "-- between, on its own line; with a semicolon\n"
            "SELECT 2;\n"
            "SELECT 3; -- trailing comment\n"
            "/* trailing block comment */\n"
            "-- last line\n"
        )
        rc, out, err = self.run_standin([":memory:"], stdin=sql.encode("utf-8"))
        self.assertEqual((rc, out), (0, "1\n2\n3\n"), err)

    def test_semicolon_in_string_and_comment_does_not_split(self):
        sql = "SELECT 'a;b'; -- c; d\nSELECT 'e''f;g';\n"
        rc, out, err = self.run_standin([":memory:"], stdin=sql.encode("utf-8"))
        self.assertEqual((rc, out), (0, "a;b\ne'f;g\n"), err)

    def test_trigger_body_is_one_statement(self):
        sql = (
            "CREATE TABLE a(x); CREATE TABLE log(y);\n"
            "CREATE TRIGGER tr AFTER INSERT ON a BEGIN INSERT INTO log VALUES(new.x); END;\n"
            "INSERT INTO a VALUES(7);\n"
            "SELECT y FROM log;\n"
        )
        rc, out, err = self.run_standin([self.path("trig.db")], stdin=sql.encode("utf-8"))
        self.assertEqual((rc, out), (0, "7\n"), err)

    def test_readonly_reads_existing_file(self):
        db = self.path("ro.db")
        rc, out, err = self.run_standin([db, "CREATE TABLE t(x); INSERT INTO t VALUES(1);"])
        self.assertEqual(rc, 0, err)
        rc, out, err = self.run_standin(["-readonly", db, "SELECT x FROM t;"])
        self.assertEqual((rc, out), (0, "1\n"), err)

    def test_readonly_refuses_update_and_keeps_file(self):
        db = self.path("ro2.db")
        rc, out, err = self.run_standin([db, "CREATE TABLE t(x); INSERT INTO t VALUES(1);"])
        self.assertEqual(rc, 0, err)
        with open(db, "rb") as handle:
            before = handle.read()
        rc, out, err = self.run_standin(["-readonly", db, "UPDATE t SET x = 2;"])
        self.assertEqual(rc, 1, err)
        self.assertEqual(out, "")
        self.assertIn("Error:", err)
        self.assertIn("readonly", err)
        with open(db, "rb") as handle:
            self.assertEqual(handle.read(), before)

    def test_readonly_missing_file_is_error_and_not_created(self):
        db = self.path("missing.db")
        rc, out, err = self.run_standin(["-readonly", db, "SELECT 1;"])
        self.assertEqual(rc, 1, err)
        self.assertIn("Error:", err)
        self.assertFalse(os.path.exists(db))

    def test_missing_file_is_created_without_readonly(self):
        db = self.path("new.db")
        rc, out, err = self.run_standin([db, "CREATE TABLE t(x);"])
        self.assertEqual((rc, out), (0, ""), err)
        self.assertTrue(os.path.exists(db))

    def test_init_dev_null_gives_nothing_to_run(self):
        rc, out, err = self.run_standin(["-init", "/dev/null", ":memory:", "SELECT 5;"])
        self.assertEqual((rc, out), (0, "5\n"), err)

    def test_init_file_runs_before_the_sql(self):
        init = self.path("init.sql")
        with open(init, "w", encoding="utf-8") as handle:
            handle.write("CREATE TABLE i(x); INSERT INTO i VALUES(5);\n")
        rc, out, err = self.run_standin(["-init", init, ":memory:", "SELECT x FROM i;"])
        self.assertEqual((rc, out), (0, "5\n"), err)

    def test_sql_arguments_persist_between_runs(self):
        db = self.path("persist.db")
        rc, out, err = self.run_standin(
            [db, "CREATE TABLE p(x);", "INSERT INTO p VALUES(42);"])
        self.assertEqual((rc, out), (0, ""), err)
        rc, out, err = self.run_standin([db, "SELECT x FROM p;"])
        self.assertEqual((rc, out), (0, "42\n"), err)

    def test_sql_argument_without_semicolon_runs(self):
        rc, out, err = self.run_standin([":memory:", "SELECT 9"])
        self.assertEqual((rc, out), (0, "9\n"), err)

    def test_no_database_means_memory(self):
        rc, out, err = self.run_standin([], stdin=b"SELECT 4;\n")
        self.assertEqual((rc, out), (0, "4\n"), err)

    def test_empty_input_prints_nothing(self):
        rc, out, err = self.run_standin([":memory:"], stdin=b"  -- nothing here\n")
        self.assertEqual((rc, out), (0, ""), err)

    def test_batch_and_bail_are_accepted(self):
        rc, out, err = self.run_standin(["-batch", "-bail", ":memory:", "SELECT 3;"])
        self.assertEqual((rc, out), (0, "3\n"), err)

    def test_utf8_on_standard_input(self):
        rc, out, err = self.run_standin(
            [":memory:"], stdin="SELECT '\u0416';\n".encode("utf-8"))
        self.assertEqual((rc, out), (0, "\u0416\n"), err)

    def test_dot_command_is_refused(self):
        rc, out, err = self.run_standin(
            [":memory:"], stdin=b"SELECT 1;\n  .tables  \nSELECT 2;\n")
        self.assertEqual((rc, out), (1, "1\n"), err)
        self.assertIn(
            "Error: dot-commands are not supported by this stand-in: .tables", err)

    def test_blob_output_is_refused(self):
        rc, out, err = self.run_standin([":memory:", "SELECT X'0102';"])
        self.assertEqual((rc, out), (1, ""), err)
        self.assertIn("Error: blob output is not supported by this stand-in", err)

    def test_unknown_option_exits_2_with_usage(self):
        rc, out, err = self.run_standin(["-nosuchoption", ":memory:", "SELECT 1;"])
        self.assertEqual((rc, out), (2, ""), err)
        self.assertIn("usage: sqlite3_by_python.py", err)

    def test_first_error_stops_the_run(self):
        rc, out, err = self.run_standin(
            [":memory:", "SELECT 1; SELECT * FROM nosuch; SELECT 2;"])
        self.assertEqual((rc, out), (1, "1\n"), err)
        self.assertIn("Error: no such table: nosuch", err)


if __name__ == "__main__":
    sys.stderr.write("python %s (%s)\n" % (sys.version.split()[0], sys.platform))
    unittest.main()
