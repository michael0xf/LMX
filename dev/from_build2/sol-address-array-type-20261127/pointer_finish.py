from build import *
tool=stage/'tool05/lmxtool-tool.exe'
tests=repo/'selfbuild/tests/graph'
label='pointer02'
with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    assert (tests/'pointer_type_expression.lm3').read_text(encoding='utf-8-sig') == (receipt/'pointer-depth.lm3').read_text(encoding='utf-8-sig')
    for target, validated in (
        ('pointer_type_expression','pointer-depth'),
        ('array_axis_sizes','array_axis_sizes'),
        ('array_axis_expression','array_axis_expression'),
        ('array_axis_grouped_call','array_axis_grouped_call'),
    ):
        assert (tests/(target+'.expected')).read_bytes() == (receipt/(label+'-'+validated+'.expected')).read_bytes(), target
    run(tool,label+'-manifest','manifest',repo/'selfbuild/inputs.list',repo/'selfbuild',repo/'selfbuild/inputs.sha256',timeout=120)
    run(tool,label+'-verify-manifest','verify',repo/'selfbuild/inputs.sha256',repo/'selfbuild',timeout=120)
