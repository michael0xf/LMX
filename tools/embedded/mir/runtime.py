"""Use the same private Linux runtime as native Commander, also for c2m."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

GUI = Path('docs/com.mtk.map/lmx_commander/native/gui').resolve(strict=True)
sys.path.insert(0, str(GUI))
from musl_runtime import stage_runtime


def stage(out, mode):
    notices = out / 'licenses'
    notices.mkdir(parents=True)
    with TemporaryDirectory() as tmp:
        cache = Path(os.getenv('LMX_MUSL_CACHE') or tmp + '/cache')
        if mode != 'terminal':
            window = Path(tmp) / 'graphics'
            env = dict(os.environ, MUSL_LOADER='bundled', LMX_MUSL_CACHE=str(cache),
                       NC_FONT_TTF='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf')
            subprocess.run(['sh', GUI / 'prepare-musl.sh', window], env=env, check=True)
            shutil.copytree(window / 'licenses', notices, dirs_exist_ok=True)
            # prepare-musl.sh also leaves the original codec notices beside
            # the DSOs. Install one copy of each notice under licenses/.
            stage = out / 'window'
            stage.mkdir()
            for lib in window.glob('*.so*'):
                shutil.copy2(lib, stage / lib.name, follow_symlinks=False)
            shutil.copytree(window / 'alsa', stage / 'alsa')
            shutil.copyfile('/usr/share/doc/fonts-dejavu-core/copyright', notices / 'DejaVu.txt')
        if mode != 'graphics':
            work = Path(tmp) / 'xcb'
            stage_runtime(work, cache, xcb_only=True)
            term = out / 'terminal'
            term.mkdir()
            for lib in (work / 'runtime').glob('*.so*'):
                shutil.copy2(lib, term / lib.name)
            shutil.copy2(work / 'libc.so', term / 'ld-musl-x86_64.so.1')
            if mode == 'terminal':
                shutil.copytree(work / 'runtime/licenses', notices, dirs_exist_ok=True)


if __name__ == '__main__':
    stage(Path(sys.argv[1]), sys.argv[2])
