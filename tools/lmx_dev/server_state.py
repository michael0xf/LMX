"""Identity of the code loaded by one service process, compared with disk."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess


ACTION = "reconnect: /mcp → lmx-dev → Reconnect; if still stale, restart the session"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_hash(path: Path) -> str | None:
    return digest(path.read_bytes()) if path.is_file() else None


def code_snapshot(root: Path, directory: str) -> dict:
    files = {path.relative_to(root).as_posix(): file_hash(path)
             for path in sorted((root / directory).glob("*.py")) if path.is_file()}
    return {"sha256": digest(json.dumps(files, sort_keys=True, separators=(",", ":")).encode()),
            "files": files}


def revision(root: Path) -> str | None:
    result = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10)
    return result.stdout.strip() if result.returncode == 0 else None


def relative_paths(value, root: Path):
    """Relativize path values without changing exact Markdown rule text."""
    prefix = str(root.resolve())
    if isinstance(value, str):
        if value == prefix:
            return "."
        for separator in ("/", "\\"):
            if value.startswith(prefix + separator):
                return value[len(prefix) + 1:].replace("\\", "/")
        return value
    if isinstance(value, list):
        return [relative_paths(item, root) for item in value]
    if isinstance(value, dict):
        return {relative_paths(key, root): (item if key == "text" else relative_paths(item, root))
                for key, item in value.items()}
    return value


class ServerState:
    def __init__(self, root: Path, runtime_config: Path | None = None):
        self.root = root.resolve()
        self.config = self.root / "tools/lmx_dev/mcp.json"
        self.runtime_config = runtime_config
        self.started_at = datetime.now(timezone.utc).isoformat()
        self.started_revision = revision(self.root)
        self.started = self.snapshot()

    def snapshot(self) -> dict:
        return {"configSha256": file_hash(self.config),
                "runtimeConfigSha256": file_hash(self.runtime_config) if self.runtime_config else None,
                "service": code_snapshot(self.root, "tools/lmx_dev"),
                "bootstrap": code_snapshot(self.root, "lmx-dev/bootstrap")}

    def status(self, tools: list[dict] | None = None) -> dict:
        current = self.snapshot()
        result = {"implementation": "python", "startedAt": self.started_at,
                  "startedFromRevision": self.started_revision,
                  "configPath": self.config.relative_to(self.root).as_posix(),
                  "configSha256AtStart": self.started["configSha256"],
                  "configSha256Now": current["configSha256"],
                  "runtimeConfigPath": relative_paths(str(self.runtime_config), self.root)
                      if self.runtime_config else None,
                  "runtimeConfigSha256AtStart": self.started["runtimeConfigSha256"],
                  "runtimeConfigSha256Now": current["runtimeConfigSha256"],
                  "serviceSha256AtStart": self.started["service"]["sha256"],
                  "serviceSha256Now": current["service"]["sha256"],
                  "bootstrapSha256AtStart": self.started["bootstrap"]["sha256"],
                  "bootstrapSha256Now": current["bootstrap"]["sha256"],
                  "stale": current != self.started, "action": ACTION,
                  "tools": tools or []}
        return result


async def declared_tools(mcp) -> list[dict]:
    result = []
    for tool in await mcp.list_tools(run_middleware=False):
        description = tool.description or ""
        schema = tool.parameters
        result.append({"name": tool.name, "descriptionSha256": digest(description.encode()),
                       "parameters": sorted(schema.get("properties", {})),
                       "inputSchemaSha256": digest(json.dumps(schema, sort_keys=True,
                                                              separators=(",", ":")).encode())})
    return sorted(result, key=lambda row: row["name"])
