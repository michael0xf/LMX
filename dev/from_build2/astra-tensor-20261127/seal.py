from pathlib import Path
import subprocess,sys
for command in [['docs/spec/patterns/tools/rebuild_manifests.py'],['build2/astra-tensor-20261127/stage_own.py'],['build2/astra-tensor-20261127/manifest_check.py'],['docs/spec/tools/register_assignment_examples.py','--check']]:
 subprocess.run([sys.executable,'-B','-X','utf8',*command],check=True)
subprocess.run(['git','-c','core.whitespace=trailing-space,space-before-tab,cr-at-eol','diff','--cached','--check'],check=True)
