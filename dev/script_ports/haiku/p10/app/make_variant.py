"""Makes a bisecting variant of the assembled port: the core (from the first core marker to the platform block) is
replaced by a stub p10_cli. The full source is kept as full_variant_backup.lm2 beside it."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/normalize_lmx_closers.lm2')
BACKUP = Path('C:/Nyasha_Planet/LMX/build2/haiku-ports-20261129/p10/app/full_variant_backup.lm2')
text = SRC.read_text(encoding='utf-8')
if not BACKUP.exists():
    BACKUP.write_text(text, encoding='utf-8', newline='\n')
cut = text.index('# ---- 10_scan.lm2 ----')
os_at = text.index('\nos:\n')
stub = 'fn: p10_cli (int: argc; char@@: argv) int\n    return: 0\nend: p10_cli\n'
variant = text[:cut] + stub + text[os_at:]
SRC.write_text(variant, encoding='utf-8', newline='\n')
print('variant lines', variant.count('\n'))
