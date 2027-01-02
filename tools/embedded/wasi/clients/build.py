"""Stage the optional, platform-independent Node.js database clients."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def build(abi):
    if not (abi / "contents.json").is_file():
        raise ValueError("Expected the staged abi/full directory")
    with tempfile.TemporaryDirectory(prefix="lmx-clients-") as tmp:
        work = Path(tmp)
        for name in ("package.json", "package-lock.json", "index.mjs", "redis.mjs", "README.md", "check.mjs"):
            shutil.copyfile(HERE / name, work / name)
        subprocess.run(["npm", "ci", "--omit=optional", "--ignore-scripts", "--no-fund", "--no-audit"],
                       check=True, cwd=work)
        modules = work / "node_modules"
        # Keep the runtime sources, package metadata and all license notices.
        # Development-only types and source maps add several MB to the ZIP.
        for path in modules.rglob("*"):
            if path.is_symlink() or path.suffix.lower() in (".node", ".so", ".dll", ".dylib", ".exe"):
                raise ValueError(f"Unexpected platform-specific dependency: {path}")
            if path.is_file() and (path.suffix in (".ts", ".map") or path.name == ".package-lock.json"
                                   or path.name.endswith(".test.js") or "test" in path.relative_to(modules).parts):
                path.unlink()
        destination = abi / "clients"
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(work, destination)


if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
