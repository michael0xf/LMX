"""POSIX process-port check. Only synthetic values reach the child."""
import os
from pathlib import Path
import shutil
import subprocess as sp
from tempfile import TemporaryDirectory

PORT = Path(__file__).resolve().parent
DRIVER = r"""
#include "port_tree_agent.h"
#include <sys/wait.h>

int main(void) {
    int status;
    if (!lmx_agent_start()) return 2;
    if (!lmx_agent_pid) return 0;
    if (waitpid(lmx_agent_pid, &status, 0)<0) return 3;
    lmx_agent_pid=0;
    return !WIFEXITED(status) || WEXITSTATUS(status)!=0;
}
"""


def test(tmp):
    source = tmp/'launch.c'
    exe = tmp/'launch'
    source.write_text(DRIVER)
    sp.run([os.environ.get('CC', 'cc'), '-std=c99', '-D_GNU_SOURCE', '-I', PORT,
            source, '-o', exe], check=True)
    owner, agent, alias = tmp/'owner', tmp/'agent keys', tmp/'alias'
    owner.mkdir(mode=0o700)
    agent.mkdir(mode=0o700)
    alias.symlink_to(owner, target_is_directory=True)
    endpoint = dict(LMX_TREE_IP='127.0.0.1', LMX_TREE_PORT='8123',
                    LMX_MIX_IP='127.0.0.1', LMX_MIX_PORT='8124')
    local = dict(LMX_WWM_LOCAL='1', LMX_TREE_TOKEN='loopback-only')
    base = dict(endpoint, **local, LMX_TREE_AGENT=str(Path(shutil.which('env')).resolve()),
                LMX_TREE_AGENT_KEYS='agent-branch', LMX_MIX_KEYS='owner-branch',
                LMX_TREE_JOURNAL_KEYS='journal', LMX_WWM_TOKEN='owner-token')
    expected = dict(endpoint, LMX_TREE_MODE='agent', LMX_MIX_KEYS='agent-branch')

    def launch(config, result):
        proc = sp.run([exe], env=config, capture_output=True, text=True, timeout=10)
        assert proc.returncode == (2 if result is None else 0), proc
        assert dict(line.split('=', 1) for line in proc.stdout.splitlines()) == (result or {})

    launch(base, dict(expected, **local))
    secure = dict(base, LMX_TREE_CHANNEL=str(owner))
    for parent in (base, secure):
        launch(dict(parent, LMX_TREE_AGENT_CHANNEL=str(agent)),
               dict(expected, LMX_TREE_CHANNEL=str(agent)))
    launch(secure, None)
    for path in ('', owner, alias, source, tmp/'missing'):
        launch(dict(secure, LMX_TREE_AGENT_CHANNEL=str(path)), None)
    # A service without an agent may start without provisioning an agent key.
    del secure['LMX_TREE_AGENT']
    launch(secure, {})
    print('PASS isolated agent channel, no token fallback, aliases, explicit local client')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    with TemporaryDirectory() as scratch:
        test(Path(scratch))
