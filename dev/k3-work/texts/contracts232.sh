# contracts232.sh ROOT [REPORT]: the three contracts that go out with kernel 232, laid in ROOT, the editions built, the manifest mended, every check of the documents asked. The first failure stops it.
# It commits nothing (texts)
set -e
here=$(cd "$(dirname "$0")" && pwd); cd "$1"
for part in copy-empty group-literal instance-own; do python3 -I "$here/$part/contract.py" .; done
python3 tools/build_semantics.py
python3 tools/docs_spec_manifest.py . fix
python3 tools/check_docs.py
python3 -B docs/spec/tools/verify_documentation.py --report "${2:-/dev/null}" > /dev/null
echo "the contracts of 232 lie, every check is green"
