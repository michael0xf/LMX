# the programs of tests/ by both roads, as the books are checked (astra-web/books/check.py): TOOL and CC as run.sh sets them
import importlib.util, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location('check', 'dev/k3-work/astra-web/books/check.py')
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)
for name in sys.argv[1:]:
    print(Path(name).name, *check.measure((Path(name).read_text(), '', '')), sep='\t')
