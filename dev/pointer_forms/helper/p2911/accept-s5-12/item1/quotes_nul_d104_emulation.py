# The D-104 reader emulation for one expectation row (parser-suite is blocked by the tool segfault):
# run `graph 0 entry 0 -- p0 FIXTURE` directly, cut the l2_eternal_driver tail BY LENGTH (bytes, NUL-safe),
# compare the bytes against the expectation stdout_exact by length. This is parser_output of the fixed
# generation minus the segfaulting scan loop.
import json, subprocess
G="/opt/apps/LMX/build2/opus-lw/stage-linux-s5-12/opus-linux-s5-12-graph02/graph_trans-prod.exe"
REPO="/opt/apps/LMX/build2/opus-lw/str08-battery/repo"
exp=[e for e in json.load(open(REPO+"/tests/parser/current/expectations.json")) if e["path"].endswith("quotes_nul.lmx")]
for e in exp:
    src=REPO+"/"+e["path"]
    p=subprocess.run([G,"0","entry","0","--","p0",src],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    out=p.stdout
    i=out.find(b"\nl2_eternal_driver:")
    actual=out[:i+1] if i>=0 else out
    expected=e["stdout_exact"].encode("utf-8")
    ok=(p.returncode==e.get("exit",0)) and (actual==expected)
    print(e["path"],"rc",p.returncode,"exit-want",e.get("exit"),"raw-len",len(out),"NULs",out.count(b"\x00"),"cut-len",len(actual),"expected-len",len(expected),"STDOUT_MATCH",actual==expected,"VERDICT_GREEN" if ok else "VERDICT_RED")
