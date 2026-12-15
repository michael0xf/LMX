from build import *
from tools.lmx_dev.runner import Unavailable
import time
tool=stage/'tool04/lmxtool-tool.exe'
rt=os.environ.get('LMX_RUNTIME_DYNAMIC','runtime07')
graph=os.environ.get('LMX_GRAPH_DYNAMIC','dynamic01')
for attempt in range(150):
    try:
        with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
            if not (stage/rt/'driver.o').is_file():
                snapshot(rt)
                run(tool,rt,'build-runtime',repo,stage,bootstrap.parent,bootstrap,rt,timeout=1400)
            snapshot(graph)
            run(tool,graph,'build-graph',repo,stage,bootstrap.parent,bootstrap,stage/rt,graph,timeout=900)
        break
    except Unavailable:
        if attempt == 149:
            raise
        time.sleep(2)
