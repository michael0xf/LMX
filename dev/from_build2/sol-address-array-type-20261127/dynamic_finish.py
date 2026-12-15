from build import *
tool=stage/'tool04/lmxtool-tool.exe'
runtime=stage/'runtime10'
label='dynamic04'
graph=stage/label/'graph_trans-prod.exe'
tests=repo/'selfbuild/tests/graph'
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    for fixture, validated in (
        ('array_axis_expression','dynamic-axis-declaration'),
        ('array_axis_grouped_call','dynamic-axis-descriptor'),
        ('array_axis_sizes','array_axis_sizes'),
    ):
        if fixture != validated:
            assert (tests/(fixture+'.lm3')).read_text(encoding='utf-8-sig') == (receipt/(validated+'.lm3')).read_text(encoding='utf-8-sig'), fixture
        assert (tests/(fixture+'.expected')).read_bytes() == (receipt/(label+'-'+validated+'.expected')).read_bytes(), fixture
    stem='call_producer_once'
    run(tool,label+'-fixture-'+stem,'graph-check',repo,stage,bootstrap.parent,bootstrap,runtime,graph,
        receipt/(label+'-fixture-'+stem),tests/(stem+'.lm3'),tests/(stem+'.expected'),'0','1',timeout=260)
    run(tool,label+'-manifest','manifest',repo/'selfbuild/inputs.list',repo/'selfbuild',repo/'selfbuild/inputs.sha256',timeout=120)
    run(tool,label+'-verify-manifest','verify',repo/'selfbuild/inputs.sha256',repo/'selfbuild',timeout=120)
