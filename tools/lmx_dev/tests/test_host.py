"""host.py and host.sh: the one place that says how a phase is started on a system and how a path is written for it."""
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools.lmx_dev import host, lock_owner, native_syntax as ns, process

HERE = Path(__file__).resolve().parents[1]


class WindowsRouteTests(unittest.TestCase):
    """The commands of Windows, written out: they are what the service built before host.py."""

    def setUp(self):
        for name, value in (("windows", True), ("macos", False)):
            patch = mock.patch.object(host, name, lambda value=value: value)
            patch.start()
            self.addCleanup(patch.stop)

    def test_a_program_is_started_through_wsl_and_a_path_is_under_mnt(self):
        self.assertEqual(host.command("sh", "/mnt/c/x/s.sh", "a b"), ["wsl.exe", "-d", "Ubuntu", "--exec", "sh", "/mnt/c/x/s.sh", "a b"])
        self.assertEqual(host.path("C:\\Nyasha_Planet\\LMX\\x.lm2"), "/mnt/c/Nyasha_Planet/LMX/x.lm2")
        self.assertEqual(host.sha256_command("/opt/x"), ["wsl.exe", "-d", "Ubuntu", "--exec", "sha256sum", "/opt/x"])
        self.assertEqual(host.where(), "in WSL")

    def test_the_toolchain_is_the_one_of_the_vm(self):
        self.assertEqual(host.toolchain(), host.LINUX_TOOLCHAIN)


class DirectRouteTests(unittest.TestCase):
    def setUp(self):
        patch = mock.patch.object(host, "windows", lambda: False)
        patch.start()
        self.addCleanup(patch.stop)

    def test_a_program_is_started_directly_and_a_path_is_as_it_is(self):
        self.assertEqual(host.command("sh", "s.sh", "a b"), ["sh", "s.sh", "a b"])
        self.assertEqual(host.path(Path("/tmp/x.lm2")), str(Path("/tmp/x.lm2")))

    def test_a_program_the_system_lacks_is_none(self):
        self.assertIsNone(host.found(["lmx-no-such-program", "x"]))


class UnavailableTests(unittest.TestCase):
    def test_a_check_that_cannot_be_started_is_unavailable_and_nothing_passes(self):
        def absent(argv, **kwargs):
            raise FileNotFoundError(argv[0])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "a.lm2").write_text("x :int 1\n", encoding="utf-8")
            with mock.patch.object(host, "windows", lambda: False):
                answer = ns.check(root, "a.lm2", {"state": "fresh"}, runner=absent)
        self.assertEqual((answer["execution"], answer["result"], answer["syntax"]), ("unavailable", "notRun", None), answer)
        self.assertIn("cannot be started", answer["reason"])


class MacReadingTests(unittest.TestCase):
    VM_STAT = ("Mach Virtual Memory Statistics: (page size of 16384 bytes)\nPages free:                    64.\n"
               "Pages active:                 1000.\nPages inactive:                64.\nPages speculative:             64.\n")

    def test_the_free_memory_is_free_inactive_and_speculative_pages(self):
        with mock.patch.object(process, "_asked", lambda *argv: self.VM_STAT):
            self.assertEqual(process._mac_available_mb(), 3)
        with mock.patch.object(process, "_asked", lambda *argv: None):
            self.assertIsNone(process._mac_available_mb())

    def test_the_tree_of_a_process_is_summed_from_ps(self):
        listing = " 10 1 1024\n 11 10 2048\n 12 11 1024\n 13 1 9999\n"
        with mock.patch.object(process, "_asked", lambda *argv: listing):
            self.assertEqual(process._mac_tree_mb(10), 4)
            self.assertIsNone(process._mac_tree_mb(99))

    def test_the_start_of_a_process_and_a_zombie(self):
        done = subprocess.CompletedProcess([], 0, stdout="S    Wed Dec 23 10:00:00 2026\n")
        with mock.patch.object(lock_owner.subprocess, "run", lambda *args, **named: done):
            alive, start = lock_owner._mac_state(10)
        self.assertEqual((alive, lock_owner.time.localtime(start)[:5]), (True, (2026, 12, 23, 10, 0)))
        done = subprocess.CompletedProcess([], 0, stdout="Z    Wed Dec 23 10:00:00 2026\n")
        with mock.patch.object(lock_owner.subprocess, "run", lambda *args, **named: done):
            self.assertEqual(lock_owner._mac_state(10), (False, None))


@unittest.skipIf(os.name == "nt", "host.sh runs in the VM there, not on Windows")
class ShellHostTests(unittest.TestCase):
    def shell(self, text):
        return subprocess.run(["sh", "-c", f'here="{HERE}"; . "$here/host.sh"; {text}'], capture_output=True, text=True,
                              timeout=60, check=False)

    def test_a_time_limit_ends_the_program_with_124_and_an_exit_is_kept(self):
        self.assertEqual(self.shell("lmx_exec_timeout 1 sleep 30").returncode, 124)
        self.assertEqual(self.shell("lmx_exec_timeout 30 sh -c 'exit 7'").returncode, 7)

    def test_on_linux_the_compiler_gets_the_arguments_in_the_order_it_had(self):
        done = self.shell('lmx_host=Linux; lmx_cc echo /lib in.c out "-DA -DB" /x/libatomic.so -pthread')
        self.assertEqual(done.stdout, "-B/lib -DA -DB -o out in.c /x/libatomic.so -pthread\n", done.stderr)

    def test_the_hash_and_the_limit(self):
        done = self.shell('printf abc | $LMX_SHA && lmx_limit 4000000 && echo limited')
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout.split()[0], "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
        self.assertIn("limited", done.stdout)


if __name__ == "__main__":
    unittest.main()
