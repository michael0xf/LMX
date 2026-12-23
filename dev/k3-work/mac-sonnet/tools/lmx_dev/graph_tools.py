"""The graph tools of the service: catalogue_build and query_catalogue.

They stand on the kernel's own graph (catalogue.py): the producer reads a file and prints its rows, the service
stores and queries them. With phase=static a second producer walks the program of the tree and the calls are stored too.
"""
from __future__ import annotations

from pathlib import Path

from . import catalogue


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
            if phase not in ("syntax", "static") or (entry and phase != "static"):
                return {"execution": "unavailable", "result": "notRun", "message": catalogue.NEEDS_WALK}
            answer = catalogue.build(self.root, scope, tree_root, config=self.config)
            if phase == "static" and answer.get("result") == "passed":
                answer["walk"] = catalogue.build_calls(self.root, tree_root, entry, config=self.config)
                if answer["walk"].get("result") == "notRun":
                    answer.update(execution="unavailable", result="notRun", message=answer["walk"]["message"])
            if "refused" in answer:
                answer["refusedCount"] = len(answer["refused"])
                answer["refused"] = answer["refused"][offset:offset + limit]
            return answer
        return self._answer("catalogue_build", run)

    def query_catalogue(self, query="", parameters=None, sql="", offset=0, limit=100, timeout_ms=1000,
                        tree_root="lmx-dev/kernel-3") -> dict:
        return self._answer("query_catalogue", lambda: catalogue.query(self.root, query, parameters, sql, offset, limit, timeout_ms))
