"""Check verdict and receipt parity using the same isolated permit and lock."""

import argparse
import asyncio
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from verify import CONFIG, ROOT, native_payload, session


TEST_PROGRAM = ROOT / "tools/lmx_dev/tests/fixture_process.py"
SOURCE = ROOT / "tools/lmx_dev/tests/probes/valid.lm2"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


def normalize(response, run_id, run_dir):
    if isinstance(response, str):
        if run_dir:
            response = response.replace(run_dir, "<run>").replace(run_dir.replace("\\", "/"), "<run>")
        if run_id:
            response = response.replace(run_id, "<id>")
        return response
    if isinstance(response, list):
        return [normalize(row, run_id, run_dir) for row in response]
    if isinstance(response, dict):
        return {normalize(key, run_id, run_dir): normalize(row, run_id, run_dir)
                for key, row in response.items() if key != "durationSeconds"}
    return response


async def observe(send, tool, arguments, native=False):
    envelope = await send("tools/call", {"name": tool, "arguments": arguments})
    clean = native_payload(envelope) if native else envelope
    observed = clean["structuredContent"]
    assert json.loads(clean["content"][0]["text"]) == observed
    receipt = observed.get("receipt")
    if receipt:
        path = Path(receipt)
        assert path.is_file(), path
        package = json.loads(path.read_bytes())
        assert package["execution"] == observed["execution"]
        assert package["result"] == observed["result"]
        extras = {}
        for name in ("inputs-before.json", "inputs-after.json", "output-guard-before.json"):
            if (path.parent / name).is_file():
                extras[name] = json.loads((path.parent / name).read_bytes())
        if observed.get("log") and Path(observed["log"]).is_file():
            extras["log"] = Path(observed["log"]).read_text(encoding="utf-8", errors="replace")
        return normalize({"answer": observed, "receipt": package, "evidence": extras},
                         observed.get("runId"), str(path.parent)), envelope
    return {"answer": observed}, envelope


async def same(left, right, tool, arguments, expected=None, kind=None):
    old, _ = await observe(left, tool, arguments)
    new, envelope = await observe(right, tool, arguments, native=True)
    if old != new:
        mismatch = ROOT / "build2/lmx_dev/previous-lmx-implementation/last-run-mismatch.json"
        save(mismatch, {"old": old, "new": new})
        raise AssertionError(f"{tool} {arguments} differs: {mismatch}")
    if expected:
        verdict = new["answer"]
        assert (verdict["execution"], verdict["result"]) == expected, verdict
    if kind:
        assert envelope["_meta"]["lmx-dev/incident"]["kind"] == kind, envelope
    return new


def op(mode="ok", *, copy_stage=False, adapter="", timeout=5):
    options = {
        "description": "Controlled producer for shared-runner parity",
        "argv": ["{graph}", "-B", str(TEST_PROGRAM), mode, "{run}/artifact.lm1", "{source}"],
        "cwd": "{stage}/src",
        "timeout": timeout,
        "rejected_codes": [2],
        "achieved_phase": "fixture phase",
        "suffixes": [".lm2"],
    }
    if mode in ("ok", "missing", "stale"):
        options.update(success_pattern="^FIXTURE complete$", artifacts=["{run}/artifact.lm1"])
    if copy_stage:
        options.update(copy_stage=True, artifacts=["{stage}/artifact.lm1"])
        options["argv"][4] = "{stage}/artifact.lm1"
    if adapter:
        options["hosted_exit_adapter"] = adapter
    return options


def test_config(folder):
    stage = folder / "stage"
    stage_src = stage / "src/l2src"
    stage_src.mkdir(parents=True)
    header = stage_src / "a.h.lm1"
    header.write_text("header", encoding="utf-8")
    manifest = folder / "stage.sha256"
    manifest.write_text(f"{sha(header)}  src/l2src/a.h.lm1\n", encoding="utf-8")
    producer = Path(sys.executable).resolve()
    pins = folder / "pins.sha256"
    pins.write_text(f"{sha(producer)}  {producer.as_posix()}\n", encoding="utf-8")
    return {
        "version": 1,
        "acceptedRevision": "fixture",
        "static": True,
        "runs": str(folder / "runs"),
        "permit": str(folder / "permit.json"),
        "lock": str(folder / "machine.lock.d"),
        "busy_markers": [str(folder / "busy.marker")],
        "stage": str(stage),
        "variables": {"graph": str(producer), "fe": str(producer)},
        "pins": {str(producer): sha(producer)},
        "memory_start_mb": 0,
        "memory_floor_mb": 0,
        "operations": {"check:syntax": op(), "check:static": op("check_ok", adapter="hosted-check-v1"),
                       "check:translate": op(), "bootstrap:smoke": op(copy_stage=True),
                       "bootstrap:selfHost": op(copy_stage=True)},
        "closures": {"fixture-candidate": {
            "role": "candidate", "static": True, "variables": {"graph": str(producer), "fe": str(producer)},
            "stage": str(stage), "stageManifest": str(manifest), "pinsManifest": str(pins),
            "pins": {str(manifest): sha(manifest), str(pins): sha(pins)},
        }},
    }


async def verify_permit_cli(python, native, left, right, path, settings):
    permit = Path(settings["permit"])
    lock = Path(settings["lock"])
    marker = Path(settings["busy_markers"][0])
    status = "tools/call", {"name": "service_status"}
    reason = "Окно проверки Δ"
    grant = ("permit", "--seconds", "120", "--reason", reason)

    def cli(program, *args, code=0):
        result = subprocess.run([*program, "--root", str(ROOT), "--config", str(path), *args],
                                cwd=path.parent, capture_output=True, encoding="utf-8", timeout=15,
                                env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        assert result.returncode == code, (args, result)
        return json.loads(result.stdout)

    async def agree():
        old = (await left(*status))["structuredContent"]
        new = native_payload(await right(*status))["structuredContent"]
        assert old == new, (old, new)
        return new

    for options, names in (((), {"accepted"}),
                           (("--closure", "fixture-candidate", "--closure", "fixture-candidate"),
                            {"fixture-candidate"}),
                           (("--closure", "accepted", "--closure", "fixture-candidate"),
                            {"accepted", "fixture-candidate"})):
        formats = []
        for program in (python, native):
            start = time.time()
            output = cli(program, *grant, *options)
            assert output == json.loads(permit.read_bytes()) and not lock.exists()
            assert start + 120 <= output.pop("expires") <= time.time() + 120
            assert output["reason"] == reason
            formats.append(output)
            state = await agree()
            assert state["compilerWindow"] == "permitted"
            assert {name for name, closure in state["closures"].items() if closure["admitted"]} == names
        assert formats[0] == formats[1], formats

    def refuse(*args):
        before = permit.read_bytes()
        assert cli(python, *args, code=1) == cli(native, *args, code=1)
        assert permit.read_bytes() == before

    refuse(*grant, "--closure", "missing-closure")
    refuse("permit", "--seconds", "0", "--reason", reason)
    refuse("permit", "--seconds", "86401", "--reason", reason)
    refuse("permit", "--seconds", "120", "--reason", "\u2003\t")
    marker.touch()
    refuse(*grant)
    marker.unlink()

    lock.mkdir()
    owner = lock / "lmx-dev-owner.json"
    owner.write_text("owner", encoding="utf-8")
    refuse(*grant)
    expected = cli(native, "close-window")
    assert cli(python, "close-window") == expected  # Already closed.
    assert owner.read_text(encoding="utf-8") == "owner" and not permit.exists()
    owner.unlink()
    lock.rmdir()
    cli(python, *grant)
    assert cli(native, "close-window") == expected and not permit.exists()
    assert (await agree())["compilerWindow"] == "closed"

    save(path, {**settings, "permit": permit.name, "lock": lock.name})
    try:
        cli(native, *grant)
        assert (await agree())["compilerWindow"] == "permitted" and not lock.exists()
        assert cli(python, "close-window") == expected and not permit.exists()
    finally:
        save(path, settings)
    print("Permit CLI parity: accepted and scoped grants, Unicode reasons, busy refusal and idempotent close.")


async def wait_until(predicate, seconds=10):
    deadline = time.monotonic() + seconds
    while not predicate():
        assert time.monotonic() < deadline
        await asyncio.sleep(.02)


async def verify_sandbox_build(native, path, settings):
    folder = path.parent
    core_lock = Path(settings["lock"])
    application_lock = core_lock.with_name("sandbox-build.lock.d")
    core_marker = Path(settings["busy_markers"][0])
    left = folder / "app one"
    right = folder / "app two"
    left.mkdir()
    right.mkdir()
    entry = folder / "fixture build.py"
    entry.write_text(
        "from pathlib import Path\nimport sys, time\n"
        "Path('started.txt').write_text(sys.argv[1], encoding='utf-8')\n"
        "if sys.argv[2] == 'wait':\n"
        "    while not Path('finish').exists():\n"
        "        time.sleep(0.02)\n"
        "print(sys.argv[2])\nraise SystemExit(2 if sys.argv[2] == 'fail' else 0)\n",
        encoding="utf-8",
    )

    async def start(work, kind):
        return await asyncio.create_subprocess_exec(
            *native, "--root", str(ROOT), "--config", str(path), "sandbox-build", "--cwd", str(work),
            "--", sys.executable, "-B", str(entry), "a value with spaces \u0394", kind,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        )

    core_lock.mkdir()
    core_marker.touch()
    try:
        process = await start(left, "wait")
        try:
            await wait_until((left / "started.txt").exists)
            assert application_lock.is_dir()
            attempt = await start(right, "fail")
            output, stderr = await asyncio.wait_for(attempt.communicate(), 12)
            assert attempt.returncode == 1, (output, stderr)
            refused = json.loads(output)
            assert refused["execution"] == "unavailable" and refused["result"] == "notRun"
            assert "Pipeline busy" in refused["message"] and not (right / "started.txt").exists()
        finally:
            (left / "finish").touch()
            output, stderr = await asyncio.wait_for(process.communicate(), 12)
        assert process.returncode == 0, (output, stderr)
        assert (left / "started.txt").read_text(encoding="utf-8") == "a value with spaces \u0394"
        assert Path(json.loads(output)["log"]).read_text(encoding="utf-8").strip() == "wait"
        assert not application_lock.exists() and core_lock.exists()

        process = await start(right, "fail")
        output, stderr = await asyncio.wait_for(process.communicate(), 12)
        assert process.returncode == 2 and b"usage:" not in stderr, (output, stderr)
        assert json.loads(output)["exitCode"] == 2 and not application_lock.exists()
        assert core_lock.exists()

        if os.name == "nt":
            cmd = (Path(os.environ["SystemRoot"]) / "System32/cmd.exe").as_posix()
            process = await asyncio.create_subprocess_exec(
                *native, "--root", str(ROOT), "--config", str(path), "sandbox-build", "--cwd", str(left),
                "--", cmd, "/d", "/c", "echo", "sandbox-cmd",
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
            )
            output, stderr = await asyncio.wait_for(process.communicate(), 12)
            assert process.returncode == 0, (output, stderr)
            assert Path(json.loads(output)["log"]).read_text(encoding="utf-8").strip() == "sandbox-cmd"
            assert not application_lock.exists()
    finally:
        core_marker.unlink()
        core_lock.rmdir()
    print("Sandbox slot: core plus one application, third refused, argv/log/exit preserved, lock released.")


async def cancellation(left, right, settings, args, folder, native, config):
    lock = Path(settings["lock"])
    runs = Path(settings["runs"])
    initial = set(runs.iterdir())
    waiting = asyncio.create_task(right("tools/call", {"name": "check_file", "arguments": args}))

    def child_file():
        paths = [(item / "artifact.lm1") for item in set(runs.iterdir()) - initial]
        return next((p for p in paths if p.is_file()), None)

    try:
        await wait_until(child_file)
        artifact = child_file()
        assert lock.is_dir()
        busy, _ = await observe(left, "check_file", args)
        assert busy["answer"]["message"] == f"Pipeline busy: {lock}", busy
        closed = subprocess.run([*native, "--config", str(config), "close-window"],
                                capture_output=True, encoding="utf-8", timeout=15, check=True)
        assert json.loads(closed.stdout)["compilerWindow"] == "closed"
        assert lock.is_dir() and not Path(settings["permit"]).exists()
        previous_write = artifact.stat().st_mtime_ns
        await wait_until(lambda: artifact.stat().st_mtime_ns != previous_write)
        await right("notifications/cancelled", {"requestId": right.last_id}, notify=True)
        await wait_until(lambda: not lock.exists())
    finally:
        waiting.cancel()
        try:
            await waiting
        except asyncio.CancelledError:
            pass
    assert await right("ping") == {}
    receipt = json.loads((artifact.parent / "receipt.json").read_bytes())
    assert receipt["execution"] == "cancelled", receipt
    first = artifact.stat().st_mtime_ns
    await asyncio.sleep(.25)
    assert artifact.stat().st_mtime_ns == first, "A descendant survived cancellation"
    log = (folder / "lmx-dev-errors.jsonl").read_text(encoding="utf-8")
    assert any(json.loads(line)["kind"] == "cancelled" for line in log.splitlines())


async def run(binary):
    python = [sys.executable, "-B", str(ROOT / "tools/lmx_dev/entry.py")]
    native = [str(binary)]
    # Read the deployed gates, but never run a compiler against a live permit.
    if not Path(json.loads(CONFIG.read_bytes())["permit"]).exists():
        async with session(python, CONFIG) as left, session(native, CONFIG) as right:
            await same(left, right, "check_file", {"file": str(SOURCE)}, ("unavailable", "notRun"), "notRun")
            for profile in ("smoke", "selfHost"):
                await same(left, right, "bootstrap", {"profile": profile}, ("unavailable", "notRun"), "notRun")
        print("Deployed configuration: both tools observe the closed compiler window.")

    where = ROOT / "build2/lmx_dev/native"
    with tempfile.TemporaryDirectory(dir=where, prefix="run-parity-") as temp:
        folder = Path(temp)
        path = folder / "config.json"
        settings = test_config(folder)
        source = folder / "input.lm2"
        source.write_text("source", encoding="utf-8")
        args = {"file": str(source)}
        permit = Path(settings["permit"])
        lock = Path(settings["lock"])
        marker = Path(settings["busy_markers"][0])
        phase = lambda val: {**args, "phase": val}

        def persist(open_window=True):
            save(path, settings)
            if open_window:
                save(permit, {"configHash": sha(path), "expires": time.time() + 600})
            else:
                permit.unlink(missing_ok=True)

        persist(False)
        await verify_sandbox_build(native, path, settings)
        async with session(python, path) as left, session(native, path) as right:
            await verify_permit_cli(python, native, left, right, path, settings)
            await same(left, right, "bootstrap", {}, ("unavailable", "notRun"), "notRun")
            persist()
            lock.mkdir()
            try:
                await same(left, right, "check_file", args, ("unavailable", "notRun"), "notRun")
            finally:
                lock.rmdir()
            marker.touch()
            try:
                await same(left, right, "check_file", args, ("unavailable", "notRun"), "notRun")
            finally:
                marker.unlink()
            await same(left, right, "check_file", {**args, "closure": "does-not-exist"},
                       ("unavailable", "notRun"), "notRun")
            await same(left, right, "check_file", {"file": str(folder / "absent.lm2")},
                       ("protocolError", "indeterminate"), "requestError")

            for phase_name in ("syntax", "static", "translate"):
                await same(left, right, "check_file", phase(phase_name), ("completed", "passed"))
            for profile in ("smoke", "selfHost"):
                await same(left, right, "bootstrap", {"profile": profile}, ("completed", "passed"))
            assert not (Path(settings["stage"]) / "artifact.lm1").exists()

            for mode, adapter, verdict, category in (
                ("reject", "", ("completed", "rejected"), "sourceRejected"),
                ("hosted_reject", "p0-v1", ("completed", "rejected"), "sourceRejected"),
                ("missing", "", ("protocolError", "indeterminate"), "serverError"),
                ("exit", "", ("protocolError", "indeterminate"), "serverError"),
                ("crash", "", ("crash", "indeterminate"), "producerError"),
                ("tree", "", ("timeout", "indeterminate"), "resourceLimit"),
            ):
                settings["operations"]["check:syntax"] = op(mode, adapter=adapter, timeout=.5 if mode == "tree" else 5)
                persist()
                await same(left, right, "check_file", args, verdict, category)

            for mode, verdict, category in (
                ("check_reject", ("completed", "rejected"), "sourceRejected"),
                ("check_parse", ("completed", "rejected"), "sourceRejected"),
                ("check_silent", ("protocolError", "indeterminate"), "serverError"),
                ("check_write_l1", ("protocolError", "indeterminate"), "serverError"),
                ("check_old", ("protocolError", "indeterminate"), "serverError"),
            ):
                settings["operations"]["check:static"] = op(mode, adapter="hosted-check-v1")
                persist()
                await same(left, right, "check_file", phase("static"), verdict, category)

            settings["environment"] = {"L2_FAIL_MALLOC": "1"}
            persist()
            await same(left, right, "check_file", phase("static"), ("unavailable", "notRun"), "notRun")
            del settings["environment"]
            settings["operations"]["check:syntax"] = op("ok")
            persist()
            state = (await left("tools/call", {"name": "service_status"}))["structuredContent"]
            named = "fixture-candidate"
            save(permit, {"scopedConfigHash": sha(path), "expires": time.time() + 600, "closures": [named],
                          "effectiveHashes": {named: state["closures"][named]["effectiveHash"]}})
            await same(left, right, "check_file", {**args, "closure": named}, ("completed", "passed"))
            unexpected = Path(settings["stage"]) / "src/extra.lm1"
            unexpected.write_text("extra", encoding="utf-8")
            try:
                await same(left, right, "check_file", {**args, "closure": named}, ("unavailable", "notRun"), "notRun")
            finally:
                unexpected.unlink()
            settings["operations"]["check:syntax"] = op("tree", timeout=30)
            persist()
            await cancellation(left, right, settings, args, folder, native, path)
            assert not lock.exists()
        journal = (folder / "lmx-dev-errors.jsonl").read_text(encoding="utf-8")
        entries = [json.loads(line) for line in journal.splitlines()]
        assert any(row["kind"] == "serverError" and row["receipt"] for row in entries)
    print("Runner parity: all check phases, smoke/selfHost routing, receipts, pin/stage refusal, "
          "source/producer/adapter faults, output guard, shared lock and descendant cancellation.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    asyncio.run(run(parser.parse_args().binary.resolve()))
