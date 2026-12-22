"""The graph tools of the service: catalogue_build, query_catalogue, graph_diff.

They have no producer. Their facts came from the temporary bootstrap, which has left; they return on the kernel's own graph (the
lead's decision, dev/k3-actors/fable/AFTER-THE-BOOTSTRAP-20261221.md section 4). Until then each answers `unavailable`.
"""
from __future__ import annotations

from pathlib import Path

NO_PRODUCER = "unavailable: no producer (the graph tools return on the kernel's own graph)"


def _none(operation: str) -> dict:
    return {"operation": operation, "execution": "unavailable", "result": "notRun", "message": NO_PRODUCER}


class GraphTools:
    def __init__(self, root: Path, config: Path | None = None, cancel=None):
        self.root = Path(root)

    def catalogue_build(self, *arguments) -> dict:
        return _none("catalogue_build")

    def query_catalogue(self, *arguments) -> dict:
        return _none("query_catalogue")

    def graph_diff(self, *arguments) -> dict:
        return _none("graph_diff")
