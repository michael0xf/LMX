"""Identity of the code loaded by one service process, compared with disk."""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess


RECONNECT_ACTION = "reconnect: /mcp → lmx-dev → Reconnect; if still stale, restart the session"
RESTART_ACTION = ("restart the session: tools/lmx_dev/mcp.json is read once at session start, "
                  "and Reconnect reuses the command read at start")
INFORMATION_NOTE = "runtimeConfig and bootstrap are information only: read per call; no reconnect needed"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_hash(path: Path) -> str | None:
    return digest(path.read_bytes()) if path.is_file() else None


def files_snapshot(root: Path, names: list[str]) -> dict:
    files = {name: file_hash(root / name) for name in names}
    return {"sha256": digest(json.dumps(files, sort_keys=True, separators=(",", ":")).encode()),
            "files": files}


def code_snapshot(root: Path, directory: str) -> dict:
    names = [path.relative_to(root).as_posix() for path in sorted((root / directory).glob("*.py")) if path.is_file()]
    return files_snapshot(root, names)


SHELL_MODULES = ("tools/lmx_dev/server.py", "tools/lmx_dev/server_state.py", "tools/lmx_dev/incidents.py",
                 "tools/lmx_dev/worker_client.py", "tools/lmx_dev/entry.py", "tools/lmx_dev/__main__.py")


def loaded_modules(root: Path) -> list[str]:
    """The shell: the modules whose code the running server process itself executes (H10).

    Every tool body runs in a fresh worker process (worker.py) on the current checkout, so implementation
    modules are not part of the shell and changing them does not make the server stale.
    """
    return [name for name in SHELL_MODULES if (root / name).is_file()]


def action_for(config_changed: bool, modules_changed: bool) -> str | None:
    """A changed mcp.json needs a new session, because Reconnect reuses the command read at start."""
    if config_changed:
        return RESTART_ACTION
    return RECONNECT_ACTION if modules_changed else None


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
        self.modules = loaded_modules(self.root)
        self.started = self.snapshot()

    def snapshot(self) -> dict:
        return {"configSha256": file_hash(self.config),
                "modules": files_snapshot(self.root, self.modules),
                "runtimeConfigSha256": file_hash(self.runtime_config) if self.runtime_config else None,
                "bootstrap": code_snapshot(self.root, "lmx-dev/bootstrap")}

    def status(self, tools: list[dict] | None = None) -> dict:
        current = self.snapshot()
        config_changed = current["configSha256"] != self.started["configSha256"]
        modules_changed = current["modules"] != self.started["modules"]
        runtime_changed = current["runtimeConfigSha256"] != self.started["runtimeConfigSha256"]
        bootstrap_changed = current["bootstrap"]["sha256"] != self.started["bootstrap"]["sha256"]
        result = {"implementation": "python", "startedAt": self.started_at,
                  "startedFromRevision": self.started_revision,
                  "configPath": self.config.relative_to(self.root).as_posix(),
                  "configSha256AtStart": self.started["configSha256"],
                  "configSha256Now": current["configSha256"],
                  "configChangedSinceStart": config_changed,
                  "loadedModules": self.modules,
                  "loadedModulesSha256AtStart": self.started["modules"]["sha256"],
                  "loadedModulesSha256Now": current["modules"]["sha256"],
                  "loadedModulesChangedSinceStart": modules_changed,
                  "runtimeConfigPath": relative_paths(str(self.runtime_config), self.root)
                      if self.runtime_config else None,
                  "runtimeConfigSha256AtStart": self.started["runtimeConfigSha256"],
                  "runtimeConfigSha256Now": current["runtimeConfigSha256"],
                  "runtimeConfigChangedSinceStart": runtime_changed,
                  "bootstrapSha256AtStart": self.started["bootstrap"]["sha256"],
                  "bootstrapSha256Now": current["bootstrap"]["sha256"],
                  "bootstrapChangedSinceStart": bootstrap_changed,
                  "note": INFORMATION_NOTE,
                  "stale": config_changed or modules_changed,
                  "action": action_for(config_changed, modules_changed),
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
