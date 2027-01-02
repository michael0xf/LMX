"""Stage only the pinned Node SFTP client runtime. No native modules or install scripts."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
FILES = {
    "ssh2": ["lib/client.js", "lib/Channel.js", "lib/agent.js", "lib/utils.js", "lib/protocol/**/*.js"],
    "asn1": ["lib/**/*.js"],
    "bcrypt-pbkdf": ["index.js"],
    "safer-buffer": ["safer.js"],
    "tweetnacl": ["nacl-fast.js"],
}


def replace_probe(path):
    # ssh2 uses a fixed sample key for its Ed25519 feature test. Generate a
    # transient pair for the same test, so the ZIP carries no key material.
    src = path.read_text()
    start = src.index("    const key =", src.index("const eddsaSupported ="))
    end = src.index("    const data = ", start)
    sign = "      sig = crypto.sign(null, data, key);"
    verify = "      verified = crypto.verify(null, data, key, sig);"
    if "BEGIN PRIVATE KEY" not in src[start:end] or src.count(sign) != 1 or src.count(verify) != 1:
        raise ValueError("Review the pinned ssh2 Ed25519 feature test")
    src = src[:start] + src[end:]
    path.write_text(src.replace(sign, "      const pair = crypto.generateKeyPairSync('ed25519');\n"
                                      "      sig = crypto.sign(null, data, pair.privateKey);")
                       .replace(verify, "      verified = crypto.verify(null, data, pair.publicKey, sig);"))


def install(abi):
    out = abi / "sftp"
    with tempfile.TemporaryDirectory(prefix="lmx-sftp-") as tmp:
        work = Path(tmp)
        for name in ("package.json", "package-lock.json"):
            shutil.copyfile(HERE / name, work / name)
        subprocess.run(["npm", "ci", "--ignore-scripts", "--omit=optional", "--no-audit", "--no-fund"],
                       cwd=work, check=True)
        modules = work / "node_modules"
        if {p.name for p in modules.iterdir() if p.is_dir()} != set(FILES):
            raise ValueError("Unexpected SFTP dependency tree")
        out.mkdir(exist_ok=True)
        for package, patterns in FILES.items():
            folder = modules / package
            for pattern in ["package.json", "LICENSE", *patterns]:
                files = sorted(folder.glob(pattern))
                if not files:
                    raise ValueError(f"Missing {package}/{pattern}")
                for source in files:
                    path = out / source.relative_to(work)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(source, path)
        replace_probe(out / "node_modules/ssh2/lib/protocol/constants.js")
        for name in ("index.mjs", "check.mjs", "README.md"):
            shutil.copyfile(HERE / name, out / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="staged abi/full")
    install(parser.parse_args().folder.resolve())
