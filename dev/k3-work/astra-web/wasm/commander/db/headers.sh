python3 -B - "$root" "$tmp" "$mongo" <<'PY'
from pathlib import Path
import re, runpy, sys
root, work, mongo = map(Path, sys.argv[1:])
wasi = root / "tools/embedded/wasi"
runpy.run_path(str(wasi/"ports/build.py"))["bson_headers"](work)
runpy.run_path(str(wasi/"openssl/build.py"))["prepare"](work, work)
src = mongo / "libmongoc/src/mongoc"
out = work / "mongoc"
out.mkdir()
version = (mongo.parent / "VERSION_CURRENT").read_text().strip()
config = {"MONGOC_ENABLE_SSL":"1", "MONGOC_ENABLE_CRYPTO":"1",
          "MONGOC_ENABLE_SSL_OPENSSL":"1", "MONGOC_ENABLE_CRYPTO_LIBCRYPTO":"1",
          "MONGOC_HAVE_SOCKLEN":"1", "MONGOC_SOCKET_ARG2":"void *", "MONGOC_SOCKET_ARG3":"size_t",
          "libmongoc_VERSION_FULL":version, "libmongoc_VERSION_PRERELEASE":"0"}
config.update(zip(("libmongoc_VERSION_MAJOR","libmongoc_VERSION_MINOR","libmongoc_VERSION_PATCH"), version.split(".")))
for name in ("mongoc-config.h","mongoc-version.h"):
    text = (src / (name+".in")).read_text()
    (out/name).write_text(re.sub(r"@(\w+)@", lambda m: config.get(m[1], "0"), text))
PY
