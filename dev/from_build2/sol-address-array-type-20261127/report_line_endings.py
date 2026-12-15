from pathlib import Path
import subprocess
p=Path('docs/spec/validation/array_storage_reference_report.json')
old=subprocess.check_output(['git','show','HEAD:'+p.as_posix()])
current=p.read_bytes()
if current != old and current.replace(bytes([13,10]),bytes([10]))==old:
    p.write_bytes(old)
    print('Restored the LF line endings changed by the reference test')
