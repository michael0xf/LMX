from build import *
tool=stage/'tool02/lmxtool-tool.exe'
runtime=stage/os.environ['LMX_ADDRESS_RUNTIME']
label=os.environ['LMX_ADDRESS_BUILD']
graph=stage/label/'graph_trans-prod.exe'
tests=repo/'selfbuild/tests/graph'
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    for stem in ('address_array_type_refs','typeof','struct_index'):
        run(tool,label+'-fixture-'+stem,'graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
            receipt/(label+'-fixture-'+stem),tests/(stem+'.lm3'),tests/(stem+'.expected'),'0','1',timeout=260)
    run(tool,'publish-manifest','manifest',repo/'selfbuild/inputs.list',repo/'selfbuild',repo/'selfbuild/inputs.sha256',timeout=120)
    run(tool,'publish-verify','verify',repo/'selfbuild/inputs.sha256',repo/'selfbuild',timeout=120)
