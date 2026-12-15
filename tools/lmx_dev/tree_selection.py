"""The two permitted kernel source trees, shared by acceptance and catalogue."""
from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path, PurePosixPath


DEFAULT_TREE = "lmx-dev/kernel-3"
DRAFT_TREE = "lmx-dev/kernel-draft"
KERNEL_TREES = (DEFAULT_TREE, DRAFT_TREE)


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
        path = self.root / "build" / self.path.name
        if path.resolve() != path:
            raise ValueError("Selected output path must not resolve through a link")
        return path

    @property
    def catalogue(self) -> Path:
        base = self.root / "build/lmx_dev/catalogue"
        path = base / ("catalogue.sqlite" if self.name == DEFAULT_TREE else "kernel-draft/catalogue.sqlite")
        if path.resolve() != path:
            raise ValueError("Selected catalogue path must not resolve through a link")
        return path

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
        raise ValueError("--tree-root must be lmx-dev/kernel-3 or lmx-dev/kernel-draft")
    expected = root.joinpath(*PurePosixPath(name).parts)
    actual = expected.resolve()
    if actual != expected or not actual.is_relative_to(root):
        raise ValueError("Selected tree resolves through a link or outside its repository path")
    if require_exists and not actual.is_dir():
        raise ValueError(f"Selected tree does not exist: {name}")
    return KernelTree(root, name, actual)


def tree_for_source(root: Path, source: Path) -> KernelTree | None:
    """Infer a kernel tree from the written path and forbid cross-tree aliases."""
    root = Path(root).resolve()
    lexical = Path(os.path.abspath(root / source))
    actual = lexical.resolve()
    for name in KERNEL_TREES:
        expected = root.joinpath(*PurePosixPath(name).parts)
        if lexical.is_relative_to(expected):
            tree = select_tree(root, name)
            if not actual.is_relative_to(tree.path):
                raise ValueError("Source resolves outside its selected kernel tree")
            return tree
        if actual.is_relative_to(expected):
            raise ValueError("A kernel source must be named through its own tree")
    return None
