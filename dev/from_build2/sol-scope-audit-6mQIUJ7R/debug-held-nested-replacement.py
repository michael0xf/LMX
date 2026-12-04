from pathlib import Path
import re,sys,shutil
root=Path.cwd(); kit=root/'dev/pointer_forms/codex/p2911'
sys.path.insert(0,str(kit))
from check_compiled_return_contract import compile_image, run
job=root/'build2/sol-scope-audit-6mQIUJ7R/held-nested-call-preview'
stage=job/'closure'; prefix='opus-s5-held-nested-call-20261204-044131'; fe=stage/f'{prefix}-feh01'; driver=stage/f'{prefix}-rt02/driver.o'
cc=[shutil.which('gcc'),'-std=c99','-I',stage/'headers','-Werror=implicit-function-declaration']
base=job/'results/nested-replacement'; fixture=kit/'compiled-nested-call-gc.c'
for mode in ('sweep','no-sweep'):
    out=job/f'debug-{mode}'; out.mkdir()
    image=(base/'image.lm1').read_text(encoding='utf-8')
    def tap(match):
        text=match[0]
        label=match[1]
        text=re.sub(r'(        l2_status: lmx_graph_work_open_compiled[^\n]+\n)',lambda m:m[1]+f'        c.fprintf(c.stdout, "frame {label}: %d, nargs %zu\\n", l2_status, nargs)\n',text)
        text=text.replace('        l2_status: lmx_graph_work_finish',f'        c.fprintf(c.stdout, "body {label}: %d\\n", l2_status)\n        l2_status: lmx_graph_work_finish')
        text=text.replace('        return: lmx_call_result_value(lmx_call_arena, lmx_call_code, result, dest, out, result)', f'        l2_status: lmx_call_result_value(lmx_call_arena, lmx_call_code, result, dest, out, result)\n        c.fprintf(c.stdout, "result {label}: %d\\n", l2_status)\n        return: l2_status')
        return text
    (out/'image.lm1').write_text(re.sub(r'(?ms)^    fn: lm_graph_method(\d+) .*?^    end: lm_graph_method\1',tap,image),encoding='utf-8')
    c=fixture.read_text(encoding='utf-8')
    if mode=='no-sweep':
        c=re.sub(r'    Lmx \*orphan .*?(?=    printf)', '',c, flags=re.S)
    (out/'fixture.c').write_text(c,encoding='utf-8')
    obj=out/'replace.o'
    run(out/'fixture-cc.log',out,*cc,'-c','fixture.c','-o',obj)
    try: compile_image(stage,fe,driver,out,cc,obj)
    except RuntimeError as error: print(error)
    print(mode, '\n'.join(line for line in (out/'compiled.log').read_text().splitlines() if re.search(r'ENTRY|AFTER-SWEEP|^(result|frame|body) ',line)))
