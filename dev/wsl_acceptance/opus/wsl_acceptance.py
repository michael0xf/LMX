"""Select one pinned toolchain for the short and full WSL acceptance commands."""

from __future__ import annotations

import os
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev"))
from c99 import tool_settings


def pinned_options(settings: dict) -> list[str]:
    profile = settings.get("wsl_tinycc")
    if not isinstance(profile, dict):
        raise ValueError("Configure wsl_tinycc in the machine c99.json (LMX_C99_CONFIG can select it)")
    for name in ("compiler", "tcc_library_dir", "atomic_library"):
        value = profile.get(name)
        if not isinstance(value, str) or not Path(value).is_absolute():
            raise ValueError(f"wsl_tinycc.{name} must be an absolute path")
    for name in ("compiler_sha256", "atomic_library_sha256"):
        value = profile.get(name)
        if not isinstance(value, str) or re.fullmatch(r"[a-fA-F0-9]{64}", value) is None:
            raise ValueError(f"wsl_tinycc.{name} must be a SHA-256 digest")
    return [
        "--cc", profile["compiler"],
        "--compiler-sha256", profile["compiler_sha256"],
        f"--compiler-arg=-B{profile['tcc_library_dir']}",
        "--atomic-library", profile["atomic_library"],
        "--atomic-library-sha256", profile["atomic_library_sha256"],
        "--cflag=-DLMX_USE_PTHREAD_TLS=1", "--ldflag=-pthread",
    ]


def acceptance_options(toolchain: str, arguments: list[str]) -> list[str]:
    supplied = {argument.split("=", 1)[0] for argument in arguments if argument.startswith("--")}
    if supplied & {"--profile", "--no-sanitizers", "--require-compiler-family"}:
        raise ValueError("Use --toolchain to select the WSL acceptance profile and compiler family")
    if toolchain == "checked":
        return ["--profile", "checked", "--cc", "gcc", "--require-compiler-family", "gcc", *arguments]
    if toolchain != "tinycc":
        raise ValueError(f"Unknown WSL acceptance toolchain: {toolchain}")

    options = ["--profile", "fast", "--require-compiler-family", "tcc",
               "--target-os", "linux", "--data-model", "lp64"]
    if "--help" in supplied or "-h" in arguments:
        return [*options, *arguments]
    compiler_pin = {"--cc", "--compiler-sha256"}
    library_pin = {"--atomic-library", "--atomic-library-sha256"}
    underlying = supplied & (compiler_pin | library_pin)
    if not underlying:
        options.extend(pinned_options(tool_settings()))
    elif not compiler_pin <= supplied:
        raise ValueError("An explicit TinyCC selection requires both --cc and --compiler-sha256")
    if supplied & library_pin and not library_pin <= supplied:
        raise ValueError("An explicit libatomic selection requires both --atomic-library and --atomic-library-sha256")
    if "--compiler-wrapper" in supplied and "--wrapper-sha256" not in supplied:
        raise ValueError("A TinyCC compiler wrapper requires --wrapper-sha256")

    if not supplied & {"--case", "--all-cases", "--lowered"}:
        options.extend(["--all-cases", "--lowered", "base", "--lowered", "c_call_one_actual"])
    return [*options, *arguments]


def main(config: str, toolchain: str, arguments: list[str]) -> int:
    try:
        selection = acceptance_options(toolchain, arguments)
    except (OSError, ValueError) as error:
        print(f"WSL acceptance: {error}", file=sys.stderr)
        return 2
    checker = ROOT / "lmx-dev/bootstrap/check_kernel_draft.py"
    os.execv(sys.executable, [sys.executable, "-B", str(checker), "--config", config,
                             "--timeout", "900", *selection])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
