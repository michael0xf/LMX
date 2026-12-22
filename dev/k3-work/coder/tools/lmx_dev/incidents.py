"""The native service's incident categories, journal and MCP advice in Python."""
from __future__ import annotations

import json
from pathlib import Path
import sys
from threading import Lock
import time
import uuid


_journal_lock = Lock()
ADVICE = {
    "serverError": ("LMX-DEV PYTHON SERVER ERROR", "The server could not establish a verdict. Inspect the server "
                    "or its integration and keep this incident and receipt before retrying."),
    "producerError": ("LMX-DEV PRODUCER CRASH", "Inspect the producer log and repair or replace the producer. "
                      "This is not a verdict on the source."),
    "notRun": ("LMX-DEV NOT RUN", "Read the reason and resolve the permission, pipeline, or producer condition before retrying."),
    "sourceRejected": ("LMX-DEV PRODUCER REJECTION", "Read the diagnostic or build log and correct the checked input."),
    "resourceLimit": ("LMX-DEV RESOURCE LIMIT", "Check the time and memory limits and the producer log before retrying."),
    "cancelled": ("LMX-DEV CANCELLED", "The owned job was cancelled. The receipt records the operation's last state."),
    "stale": ("LMX-DEV INPUTS CHANGED", "Repeat the check once on the intended inputs after the changes are settled."),
    "requestError": ("LMX-DEV REQUEST ERROR", "Correct the request using the diagnostic."),
    "notTranslated": ("LMX-DEV NOT TRANSLATED", "The note names a rule's refusal or a form not written yet; read it at its place."),
}


def category(payload: dict) -> str | None:
    status, result, execution = (payload.get(key) for key in ("status", "result", "execution"))
    if status == "indexError":
        return "serverError"
    if payload.get("compilerWindow") == "closed":
        reason = payload.get("reason", "") or ""
        # A clean clone intentionally has no former compiler configuration. The
        # separately reported source-only bootstrap route remains usable there.
        expected = ("Compiler window is closed.", "Compiler permit expired", "Configure accepted producers first:")
        if reason and not reason.startswith(expected):
            return "serverError"
    if status == "invalidRequest" or payload.get("message") in (
            "file must be an existing file inside the project",
            "This accepted producer does not support that file extension"):
        return "requestError"
    if result in ("rejected", "refused"):  # a source the producer refused: the parser and the tool answer «refused»
        return "sourceRejected"
    if result == "notTranslated":
        return "notTranslated"
    if execution == "unavailable":
        return "notRun"
    if execution == "protocolError":
        return "serverError"
    if execution == "crash":
        return "producerError"
    if execution == "cancelled":
        return "cancelled"
    if execution in ("timeout", "resourceLimit"):
        return "resourceLimit"
    if payload.get("stale"):
        return "stale"
    return None


def record(config: Path, operation: str, request_id, payload: dict, kind: str | None = None) -> dict | None:
    kind = kind or category(payload)
    if kind is None:
        return None
    incident_id = time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12]
    title, hint = ADVICE[kind]
    message = f"{title} [{incident_id}]. {hint}"
    if payload.get("message"):
        message += " Detail: " + payload["message"]
    if payload.get("receipt"):
        message += " Receipt: " + payload["receipt"]
    note = {"server": "lmx-dev-python", "incidentId": incident_id, "kind": kind,
            "operation": operation, "requestId": request_id, "receipt": payload.get("receipt"),
            "log": payload.get("log"), "message": message}
    rendered = json.dumps(note, ensure_ascii=False, separators=(",", ":"))
    with _journal_lock:
        print(rendered, file=sys.stderr, flush=True)
        try:
            config.parent.mkdir(parents=True, exist_ok=True)
            with (config.parent / "lmx-dev-errors.jsonl").open("a", encoding="utf-8") as journal:
                journal.write(rendered + "\n")
        except OSError as error:
            print("lmx-dev: cannot persist incident journal: " + str(error), file=sys.stderr, flush=True)
    return note
