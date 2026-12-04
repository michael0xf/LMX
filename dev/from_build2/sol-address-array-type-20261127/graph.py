from build import *
label=os.environ.get('LMX_ADDRESS_BUILD','graph01')
runtime=stage/os.environ.get('LMX_ADDRESS_RUNTIME','runtime01')
tool=stage/'tool02/lmxtool-tool.exe'
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    snapshot(label)
    run(tool,label,'build-graph',repo,stage,bootstrap.parent,bootstrap,runtime,label,timeout=900)
