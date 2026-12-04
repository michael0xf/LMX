from pathlib import Path
import os
from build import *
label=os.environ.get('LMX_ADDRESS_BUILD','runtime01')
tool=stage/'tool02/lmxtool-tool.exe'
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    snapshot(label)
    run(tool,label,'build-runtime',repo,stage,bootstrap.parent,bootstrap,label,timeout=1400)
