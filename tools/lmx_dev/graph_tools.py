"""The graph tools of the service: catalogue_build, query_catalogue, graph_diff.

The first two stand on the kernel's own graph (catalogue.py): the producer reads a file and prints its rows, the service
stores and queries them. What needs the walk of an entry is not there yet and says so; graph_diff is the next slice.
"""
from __future__ import annotations

from pathlib import Path

from . import catalogue

NEXT_SLICE = "unavailable: graph_diff over the catalogue's rows is not written yet"


class GraphTools:
    def __init__(self, root: Path, config: Path | None = None, cancel=None):
        self.root = Path(root).resolve()
        self.config = config

    def _answer(self, operation: str, run) -> dict:
        from .runner import Unavailable
        try:
            return {"operation": operation, **run()}
        except Unavailable as error:
            return {"operation": operation, "execution": "unavailable", "result": "notRun", "message": str(error)}
        except (ValueError, RuntimeError, OSError) as error:
            return {"operation": operation, "execution": "unavailable", "result": "notRun", "message": str(error)[-600:]}

    def catalogue_build(self, scope=None, phase="syntax", entry="", offset=0, limit=100, tree_root="lmx-dev/kernel-3") -> dict:
        def run():
            if phase != "syntax" or entry:
                return {"execution": "unavailable", "result": "notRun", "message": catalogue.NEEDS_WALK}
            answer = catalogue.build(self.root, scope, tree_root, config=self.config)
            if "refused" in answer:
                answer["refusedCount"] = len(answer["refused"])
                answer["refused"] = answer["refused"][offset:offset + limit]
            return answer
        return self._answer("catalogue_build", run)

    def query_catalogue(self, query="", parameters=None, sql="", offset=0, limit=100, timeout_ms=1000,
                        tree_root="lmx-dev/kernel-3") -> dict:
        return self._answer("query_catalogue", lambda: catalogue.query(self.root, query, parameters, sql, offset, limit, timeout_ms))

    def graph_diff(self, *arguments) -> dict:
        return {"operation": "graph_diff", "execution": "unavailable", "result": "notRun", "message": NEXT_SLICE}
