from pathlib import Path
import shutil
import subprocess

job=Path("build2/sol-scope-audit-6mQIUJ7R").resolve()
shared=job.parent
base=job/"tree-expression-common-operators"
updated=job/"tree-next-expression-forms-source"
patched=job/"overlay-expression-update"
updated.mkdir(exist_ok=False)
for filename in ("lmx_graph.lm2","lmx_graph_run.lm2","l2_graph_tool.lm2"):
    relative=Path("src/l2src")/filename
    target=updated/relative
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(patched/relative,target)
shutil.copyfile(shared/"sol-expression-update-sonnet/work/src/l2src/l2_graph_build.lm2",
                updated/"src/l2src/l2_graph_build.lm2")
(updated/"tools").mkdir(exist_ok=True)
shutil.copyfile(patched/"tools/build.lm2",updated/"tools/build.lm2")

p=job/"prepare-conditional.py"
s=p.read_text(encoding="utf-8")
s=s.replace('base = job / "tree-expression-common-operators"', 'base = job / "tree-next-expression-forms-source"')
s=s.replace('overlay = job / "overlay-conditional"', 'overlay = job / "overlay-next-expression-forms"')
s=s.replace('recipe_output = job / "overlay-conditional/tools/build.lm2"',
            'recipe_output = job / "overlay-next-expression-forms/tools/build.lm2"')
s=s.replace('c.calloc(169U, sizeof(char@))")','c.calloc(170U, sizeof(char@))")').replace('graph_names c.calloc(168U,', 'graph_names c.calloc(169U,')
s=s.replace('graph_names[167] := "lmx_graph_mark_separator"', 'graph_names[168] := "lmx_expr_update_form"')
s=s.replace('graph_names[168] := "lmx_expr_conditional_form"', 'graph_names[169] := "lmx_expr_conditional_form"')
s=s.replace('"lmx_graph", graph_names, 169, 1)', '"lmx_graph", graph_names, 170, 1)').replace('"lmx_graph", graph_names, 168, 1)', '"lmx_graph", graph_names, 169, 1)')
prep=job/"prepare-next-expression-forms.py"
prep.write_text(s,encoding="utf-8",newline="\n")
subprocess.run(["python","-I","-B",str(prep)],check=True)
shutil.copyfile(shared/"sol-expression-compact-update-haiku/private/src/l2src/p0_parser.lm2",
                job/"overlay-next-expression-forms/src/l2src/p0_parser.lm2")
for target in sorted((job/"overlay-next-expression-forms").rglob("*.lm2")):
    subprocess.run(["python","-I","-B","dev/leaf_writer/opus/l1/check_dedent.py",str(target)],check=True)

