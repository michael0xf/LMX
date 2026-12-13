"""The two permitted kernel source trees, shared by acceptance and catalogue."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path, PurePosixPath


DEFAULT_TREE = "lmx-dev/kernel-draft"
KERNEL2_TREE = "lmx-dev/kernel-2"
KERNEL_TREES = (DEFAULT_TREE, KERNEL2_TREE)


@dataclass(frozen=True)
class KernelTree:
    root: Path
    name: str
    path: Path

    @property
    def acceptance(self) -> Path:
        return self.path / "tests/acceptance.lm2"

    @property
    def manifest(self) -> Path:
        return self.path / "bootstrap-check.json"

    @property
    def ledger(self) -> Path:
        return self.path / "module-ledger.json"

    @property
    def output(self) -> Path:
        return self.root / "build" / self.path.name

    @property
    def catalogue(self) -> Path:
        base = self.root / "build/lmx_dev/catalogue"
        return base / ("catalogue.sqlite" if self.name == DEFAULT_TREE else "kernel-2/catalogue.sqlite")

    def member(self, path: Path) -> Path:
        """Follow an input and refuse symlinks into a different tree or outside it."""
        actual = path.resolve()
        if not actual.is_relative_to(self.path):
            raise ValueError(f"Input escapes selected tree {self.name}: {path}")
        return actual


def select_tree(root: Path, value: str = DEFAULT_TREE, *, require_exists: bool = True) -> KernelTree:
    """Select only the two named repo-relative trees; never follow an alias to another tree."""
    root = Path(root).resolve()
    if not isinstance(value, str) or not value or "\0" in value:
        raise ValueError("--tree-root must name a permitted repository-relative tree")
    raw = value.replace("\\", "/")
    parts = PurePosixPath(raw)
    if parts.is_absolute() or ".." in parts.parts or ":" in raw:
        raise ValueError("--tree-root must name a permitted repository-relative tree")
    name = parts.as_posix().rstrip("/")
    if name not in KERNEL_TREES:
        raise ValueError("--tree-root must be lmx-dev/kernel-draft or lmx-dev/kernel-2")
    expected = root.joinpath(*PurePosixPath(name).parts)
    actual = expected.resolve()
    if actual != expected or not actual.is_relative_to(root):
        raise ValueError("Selected tree resolves through a link or outside its repository path")
    if require_exists and not actual.is_dir():
        raise ValueError(f"Selected tree does not exist: {name}")
    return KernelTree(root, name, actual)
