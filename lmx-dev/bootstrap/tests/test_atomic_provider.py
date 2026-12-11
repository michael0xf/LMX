"""Exercise pinned provider policy without running a compiler or ELF tools."""

import hashlib
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import atomic_provider as atomic


def fake_elf(path, kind=3, machine=62):
    header = bytearray(64)
    header[:4] = b"\x7fELF"
    header[4], header[5], header[6] = 2, 1 if sys.byteorder == "little" else 2, 1
    header[16:18] = kind.to_bytes(2, sys.byteorder)
    header[18:20] = machine.to_bytes(2, sys.byteorder)
    path.write_bytes(header)


class AtomicProviderTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.library = self.root / "libatomic.so.1.2.0"
        self.executable = self.root / "program"
        fake_elf(self.library)
        fake_elf(self.executable, kind=2)
        self.library_sha = hashlib.sha256(self.library.read_bytes()).hexdigest()

    def tools(self, soname="libatomic.so.1", exports=True):
        def run(tool, arguments, environment=None):
            if tool == "readelf":
                if Path(arguments[-1]) == self.library:
                    return ["readelf", *arguments], f" 0x (SONAME) Library soname: [{soname}]\n"
                return ["readelf", *arguments], (" 0x (NEEDED) Shared library: [libatomic.so.1]\n"
                                                   " 0x (NEEDED) Shared library: [libc.so.6]\n"
                                                   " 0x (RUNPATH) Library runpath: [/test path]\n")
            if tool == "nm":
                names = ["__atomic_load", "__atomic_store"]
                if exports:
                    names.append("__atomic_exchange")
                return ["nm", *arguments], "".join("000 T " + n + "@@LIBATOMIC_1.0\n" for n in names)
            if tool == "ldd":
                return ["ldd", *arguments], f" libatomic.so.1 => {self.library} (0x1234)\n"
            raise AssertionError(tool)
        return run

    def resolved(self):
        with patch.object(atomic.platform, "system", return_value="Linux"), \
                patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic.struct, "calcsize", return_value=8), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False), \
                patch.object(atomic, "_run", side_effect=self.tools()):
            return atomic.resolve_provider(self.library, self.library_sha)

    def test_marker_is_an_exact_line_and_crosses_chunk_boundaries(self):
        source = self.root / "large.c"
        data = (b"x" * ((1 << 20) - 12) + b"\n" + atomic.MARKER + b"\r\n" +
                b" " + atomic.MARKER + b"\n" + atomic.MARKER + b"\n" + atomic.MARKER)
        source.write_bytes(data)
        digest = hashlib.sha256(data).hexdigest()
        result = atomic.inspect_c(source, digest)
        self.assertTrue(result["marker"])
        self.assertEqual(result["markerCount"], 3)
        self.assertEqual(result["sha256"], digest)
        with self.assertRaisesRegex(ValueError, "recorded SHA"):
            atomic.inspect_c(source, "0" * 64)
        source.write_bytes(b"x" * ((1 << 20) + 2) + atomic.MARKER + b" ")
        self.assertFalse(atomic.inspect_c(source)["marker"])

    def test_resolve_pins_generic_abi_soname_and_exact_exports(self):
        provider = self.resolved()
        self.assertEqual(provider["path"], str(self.library))
        self.assertEqual(provider["sha256"], self.library_sha)
        self.assertEqual(provider["realFileName"], self.library.name)
        self.assertEqual(provider["soname"], "libatomic.so.1")
        self.assertEqual(provider["providerKind"], "gnu-libatomic-generic")
        self.assertEqual(set(provider["exports"]), {"__atomic_load", "__atomic_store", "__atomic_exchange"})
        atomic.check_provider(provider)

    def test_invalid_hash_machine_soname_and_missing_export_are_refused(self):
        with patch.object(atomic.platform, "system", return_value="Linux"), \
                patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic.struct, "calcsize", return_value=8), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False):
            with self.assertRaisesRegex(ValueError, "expected SHA"):
                atomic.resolve_provider(self.library, "0" * 64)
            with patch.object(atomic, "_run", side_effect=self.tools(soname="../libatomic.so.1")), \
                    self.assertRaisesRegex(ValueError, "safe libatomic"):
                atomic.resolve_provider(self.library, self.library_sha)
            with patch.object(atomic, "_run", side_effect=self.tools(exports=False)), \
                    self.assertRaisesRegex(ValueError, "lacks generic exports"):
                atomic.resolve_provider(self.library, self.library_sha)
            fake_elf(self.library, machine=183)
            with self.assertRaisesRegex(ValueError, "does not match host"):
                atomic.resolve_provider(self.library, hashlib.sha256(self.library.read_bytes()).hexdigest())

    def test_changed_or_missing_pinned_library_is_refused(self):
        provider = self.resolved()
        self.library.write_bytes(self.library.read_bytes() + b"modified")
        with self.assertRaisesRegex(ValueError, "changed"):
            atomic.check_provider(provider)
        self.library.unlink()
        with self.assertRaisesRegex(ValueError, "unavailable"):
            atomic.check_provider(provider)

    def test_changed_provider_during_inspection_is_refused(self):
        def change(tool, arguments, environment=None):
            result = self.tools()(tool, arguments, environment)
            if tool == "nm":
                self.library.write_bytes(self.library.read_bytes() + b"changed")
            return result
        with patch.object(atomic.platform, "system", return_value="Linux"), \
                patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic.struct, "calcsize", return_value=8), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False), \
                patch.object(atomic, "_run", side_effect=change), \
                self.assertRaisesRegex(ValueError, "changed since"):
            atomic.resolve_provider(self.library, self.library_sha)

    def test_inspect_elf_requires_or_forbids_needed_and_records_runpath(self):
        with patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic, "_run", side_effect=self.tools()):
            info = atomic.inspect_elf(self.executable, "libatomic.so.1", required=True)
            self.assertEqual(info["needed"], ["libatomic.so.1", "libc.so.6"])
            self.assertEqual(info["runpath"], ["/test path"])
            with self.assertRaisesRegex(ValueError, "Unmarked ELF"):
                atomic.inspect_elf(self.executable, "libatomic.so.1", required=False)
            with self.assertRaisesRegex(ValueError, "unexpected libatomic"):
                atomic.inspect_elf(self.executable, "libatomic.so.2", required=True)

    def test_missing_needed_and_nonempty_system_preload_are_refused(self):
        with patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic, "_run", return_value=(["readelf"],
                             " 0x (NEEDED) Shared library: [libc.so.6]\n")), \
                self.assertRaisesRegex(ValueError, "does not request exactly"):
            atomic.inspect_elf(self.executable, "libatomic.so.1", required=True)
        preload = self.root / "ld.so.preload"
        preload.write_text("/an/unexpected/library.so\n", encoding="utf-8")
        with patch.object(atomic, "SYSTEM_PRELOAD", preload), \
                self.assertRaisesRegex(ValueError, "Nonempty"):
            atomic._system_preload()

    def test_tool_invocation_uses_a_fixed_locale_and_refuses_failure(self):
        result = SimpleNamespace(returncode=0, stdout="ok", stderr="")
        with patch.object(atomic.shutil, "which", return_value="/bin/readelf"), \
                patch.object(atomic.subprocess, "run", return_value=result) as run:
            argv, text = atomic._run("readelf", ["-d", str(self.library)], {"PATH": "x", "LC_ALL": "ru_RU"})
            self.assertEqual(text, "ok")
            self.assertEqual(argv[1:], ["-d", str(self.library)])
            self.assertEqual(run.call_args.kwargs["env"]["LC_ALL"], "C")
            self.assertEqual(run.call_args.kwargs["timeout"], 30)
        with patch.object(atomic.shutil, "which", return_value=None), \
                self.assertRaisesRegex(ValueError, "unavailable"):
            atomic._run("readelf", [])

    def test_loader_cleans_environment_confirms_path_and_has_stable_receipt(self):
        provider = self.resolved()
        case = self.root / "case with spaces"
        case.mkdir()
        environment = {"PATH": "original", "LD_PRELOAD": "bad", "LD_AUDIT": "bad",
                       "LD_TRACE_LOADED_OBJECTS": "1", "GLIBC_TUNABLES": "bad"}
        with patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False), \
                patch.object(atomic, "_system_preload", return_value={"path": "/etc/ld.so.preload", "present": False,
                                                                       "sha256": None}), \
                patch.object(atomic, "_run", side_effect=self.tools()):
            try:
                cleaned, before = atomic.loader_preflight(self.executable, provider, case, environment)
            except OSError as error:
                self.skipTest(f"Host cannot create symlinks: {error}")
            self.assertNotIn("LD_PRELOAD", cleaned)
            self.assertNotIn("LD_AUDIT", cleaned)
            self.assertNotIn("LD_TRACE_LOADED_OBJECTS", cleaned)
            self.assertNotIn("GLIBC_TUNABLES", cleaned)
            self.assertEqual(cleaned["PATH"], "original")
            self.assertEqual(cleaned["LC_ALL"], "C")
            self.assertEqual(before["resolvedPath"], str(self.library))
            self.assertEqual(before["resolvedSha256"], self.library_sha)
            _, after = atomic.loader_preflight(self.executable, provider, case, cleaned)
            self.assertEqual(before, after)

    def test_loader_refuses_different_resolution_or_preexisting_link(self):
        provider = self.resolved()
        case = self.root / "case"
        case.mkdir()
        wrong = self.root / "wrong-provider"
        wrong.write_bytes(self.library.read_bytes())

        def tools(tool, arguments, environment=None):
            if tool == "ldd":
                return ["ldd", *arguments], f"libatomic.so.1 => {wrong} (0x456)\n"
            return self.tools()(tool, arguments, environment)

        with patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False), \
                patch.object(atomic, "_system_preload", return_value={"path": "/etc/ld.so.preload", "present": False,
                                                                       "sha256": None}), \
                patch.object(atomic, "_run", side_effect=tools):
            try:
                with self.assertRaisesRegex(ValueError, "different atomic provider"):
                    atomic.loader_preflight(self.executable, provider, case, {})
            except OSError as error:
                self.skipTest(f"Host cannot create symlinks: {error}")
        link = case / "atomic-provider" / "libatomic.so.1"
        link.unlink()
        link.symlink_to(wrong)
        with patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False), \
                patch.object(atomic, "_run", side_effect=self.tools()), \
                self.assertRaisesRegex(ValueError, "link does not name"):
            atomic.loader_preflight(self.executable, provider, case, {})

    def test_loader_refuses_unexpected_files_in_isolated_directory(self):
        provider = self.resolved()
        case = self.root / "case"
        case.mkdir()
        directory = case / "atomic-provider"
        directory.mkdir()
        (directory / "libc.so.6").write_bytes(b"unexpected")
        with patch.object(atomic.platform, "machine", return_value="x86_64"), \
                patch.object(atomic, "_unsafe_loader_path", return_value=False), \
                patch.object(atomic, "_run", side_effect=self.tools()), \
                self.assertRaisesRegex(ValueError, "unexpected entries"):
            atomic.loader_preflight(self.executable, provider, case, {})


if __name__ == "__main__":
    unittest.main()
