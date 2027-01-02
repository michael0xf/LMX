"""Select every known ABI for release. Allow focused reruns of build diagnostics."""
import json
import os
import re
from inventory import MIR, build_ids, catalog_rows, require


def select(message, public):
    known = build_ids() | {MIR} | set(catalog_rows())
    selected = known
    filters = re.findall(r'\[probe=([a-z0-9_,-]+)\]', message)
    if filters and not public:
        names, = filters
        selected = set(names.split(','))
        require(selected <= known, 'Unknown probe target')
    return sorted(selected)


if __name__ == '__main__':
    wanted = select(os.getenv('MESSAGE',''), os.environ['STAGE'] == 'public')
    print('targets='+json.dumps(wanted))
    print('windows='+json.dumps([key for key in wanted if key.startswith('windows-')]))
