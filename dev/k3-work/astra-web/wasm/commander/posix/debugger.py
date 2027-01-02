"""Use cooperative debugging in the single-threaded WASI Commander process.

Tool emits one common C translation for both targets. Keep the native graph,
NcApi protocol, Exchange mailbox and InterpreterDebug methods intact. In the
separate --run debugger child, send the same control letters to the current
Thread and poll the IDE at interpreter safe points. The parent can still stop
a blocked guest by killing that child. This does not implement sys.thread().
"""
from pathlib import Path
import re
import sys


def adapt(source):
    # Match definitions, not prototypes or Tool's entry wrappers. Re-resolve
    # generated names and graph access expressions on every build.
    targets = {
        'NcDebug_source_run', 'NcDebugTarget_program_execute',
        'InterpreterDebug_state_to_int_stand', 'InterpreterDebug_thread_to_int_wanted',
        'Exchange_item_end_turned', 'NcActivity_task_run',
    }
    signature = re.compile(
        r'^static [^\n;{()]+? (l_(' + '|'.join(sorted(targets))
        + r')_[0-9a-f]{16})\([^\n;]+\)\n\{\n.*?^\}', re.MULTILINE | re.DOTALL)
    found = {}
    for match in signature.finditer(source):
        key = match[2]
        if key in found:
            raise ValueError(f'ambiguous Commander definition: {key}')
        found[key] = match
    if set(found) != targets:
        raise ValueError(f'missing Commander definitions: {sorted(targets - set(found))}')

    def one(pattern, text):
        matches = list(re.finditer(pattern, text, re.MULTILINE))
        if len(matches) != 1:
            raise ValueError(f'unexpected Commander code for {pattern!r}')
        return matches[0]

    run = found['NcDebug_source_run'][0]
    stand = found['InterpreterDebug_state_to_int_stand'][0]
    wanted = found['InterpreterDebug_thread_to_int_wanted'][0]
    turn = found['Exchange_item_end_turned'][1]
    execute = found['NcDebugTarget_program_execute'][1]
    sleep = one(r'^    (l_Platform_ms_milliseconds_[0-9a-f]{16})\(4U\);$', run)[1]

    # Preserve Tool's own access to NcApi.Wire.worker and NcDebug.State,
    # initial pause, channel lifecycle and cleanup. Replace only worker
    # creation and the wait for its final result. sys.fromLmx returned a
    # separate source graph with no kernel prefix. Restore the owner's
    # boundary on return, as the child shares its arena with the controller.
    create = one(r'^    void \* other = l_sys_sys_thread_.*;$', run)
    store = one(r'^    \(\*.* = other;$', run)
    pause = one(r'^    l_NcDebug_command_send_.*"pause", 0\);$', run)
    pump = one(r'^    l_NcScript_control_pump_.*;$', run)
    close = one(r'^    l_NcScript_control_close_.*;$', run)
    cleanup = run.rindex('    (*', 0, close.start())
    result = one(r'^    return \*.*;$', run)
    if not (create.start() < store.start() < pause.start() < pump.start()
            < cleanup < close.start() < result.start()):
        raise ValueError('unexpected debugger lifecycle')
    owner = run[store.start():pause.end()]
    run_wasi = run[:create.start()] + f'''    void * other = me;
    wasi_debug_owner = lm0_graph;
    wasi_debug_ticks = 0;
{owner}
    {turn}(me, 1);
    size_t saved_kernel_end = arena->kernel_end;
    arena->kernel_end = 0;
    int status = {execute}(graph);
    arena->kernel_end = saved_kernel_end;
    wasi_debug_owner = 0;
''' + run[cleanup:result.start()] + '    return status;\n}'

    control = pump[0].strip().replace('lm0_graph', 'wasi_debug_owner')
    if 'wasi_debug_owner' not in control:
        raise ValueError('missing NcScript control graph')
    wait_at = one(r'^    l_Control_letter_wait_.*\(thread\);$', stand).start()
    fields_at = one(r'^    ThreadFields \* fields = .+;$', wanted).start()
    # At a stand deliver replies and read the next command. While the
    # program runs, check periodically for Pause without losing control of
    # tight loops. Outside a debugger run leave normal thread waits alone.
    stand_wasi = stand[:wait_at] + f'''    if (wasi_debug_owner) {{
        {turn}(thread, 0);
        {control}
        {sleep}(4U);
        continue;
    }}
''' + stand[wait_at:]
    wanted_wasi = wanted[:fields_at] + f'''    if (wasi_debug_owner && ++wasi_debug_ticks % 512 == 0) {{
        {turn}(thread, 0);
        {control}
    }}
''' + wanted[fields_at:]

    # NcActivity already executes entry(data) when it cannot start a
    # background thread. Choose that branch directly on this host, before
    # allocating a worker for every autosave or asking libc to start it.
    activity = found['NcActivity_task_run'][0]
    immediate = one(r'^    return entry\(data\);$', activity)
    one(r'^    KernelLmx \* lane = l_RunningWork_arena_entry_argument_prepare_.*;$', activity)
    activity_wasi = activity[:activity.index('{')] + '{\n' + immediate[0] + '\n}'
    replacements = {
        'NcActivity_task_run': activity_wasi,
        'NcDebug_source_run': run_wasi,
        'InterpreterDebug_state_to_int_stand': stand_wasi,
        'InterpreterDebug_thread_to_int_wanted': wanted_wasi,
    }
    first = min(replacements, key=lambda key: found[key].start())
    replacements[first] = ('static KernelLmx *wasi_debug_owner;\n'
                            'static unsigned wasi_debug_ticks;\n' + replacements[first])
    return signature.sub(lambda m: replacements.get(m[2], m[0]), source)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: debugger.py NATIVE_LMX_C WASI_COMMANDER_C')
    src, dst = map(Path, sys.argv[1:])
    if src.resolve() == dst.resolve() or (dst.exists() and src.samefile(dst)):
        sys.exit('refusing to overwrite the native translation')
    dst.write_text(adapt(src.read_text(encoding='utf-8')), encoding='utf-8')
