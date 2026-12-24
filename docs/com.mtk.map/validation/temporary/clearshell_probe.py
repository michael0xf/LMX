# TEMPORARY — изолированный запуск выбора и планирования из Java ClearShell.
"""Only the Android UI and the queue consumer are replaced. No device I/O."""
from pathlib import Path
import subprocess
import tempfile

SOURCE = (Path(__file__).resolve().parents[4] /
          'dev/mixa_sandbox/lmx_commander/clearshell_reference/ClearShell/app/src/main/java')
ORIGINAL = (SOURCE / 'com/mtk/shell/FSync.java').read_text()


def method(name):
    start = ORIGINAL.index(name)
    brace = ORIGINAL.index('{', start)
    depth = 0
    for i in range(brace, len(ORIGINAL)):
        if '//' in ORIGINAL[ORIGINAL.rfind('\n', 0, i) + 1:i]:
            continue
        depth += (ORIGINAL[i] == '{') - (ORIGINAL[i] == '}')
        if depth == 0:
            return ORIGINAL[start:i + 1] + '\n'
    raise ValueError(name)


def probe():
    fields = '\n'.join(line for line in ORIGINAL.splitlines() if any(key in line for key in (
        'private HTable<String, File> selected =', 'private HashMap<String, String> exceptions =',
        'HashMap<String, HashSet<String>> superParentException =')))
    original = ''.join(map(method, [
        'synchronized boolean removeException(String path)',
        'synchronized boolean removeSelect(File file, String path)',
        'synchronized boolean select(File file)',
        'synchronized String isSelect2(File file, String path)',
        'synchronized boolean isSelect(File file, String path)',
        'synchronized String isSelect3(File file, String path)',
        'public synchronized void cc2(']))
    source = """
import java.io.File;
import java.util.*;
import com.mtk.map.HTable;
import com.mtk.map.Array;
class FSync {
    static class ClearShell { static class Adapter {} void log(String s){} }
    ClearShell clearShell = new ClearShell();
    boolean pause;
    void invalidate(String s){}
    void invalidPlace(ClearShell.Adapter a){throw new AssertionError();}
    record CopyAction(File src,File dest){}
    record MoveAction(File src,File dest){}
    record MoveOverwriteAction(File src,File dest){}
    record OverwriteAction(File src,File dest){}
    Map<File,File> queue = new HashMap<>();
    void putAction(Object action){
        CopyAction copy=(CopyAction)action;
        queue.put(copy.src(),copy.dest());
    }
""" + fields + '\n' + original + """
    public static void main(String[] args) throws Exception {
        FSync fs=new FSync();
        File root=new File("tree").getAbsoluteFile(), dir=new File(root,"a");
        File leaf=new File(dir,"again"), target=new File("out").getAbsoluteFile();
        if(!dir.mkdirs() || !target.mkdir() || !leaf.createNewFile()) throw new AssertionError();
        if(!fs.select(root) || !fs.removeSelect(dir,dir.getAbsolutePath()) || !fs.select(leaf))
            throw new AssertionError();
        fs.cc2(target,false,false,null);
        if(fs.queue.size()!=2 || !new File(target,"tree").equals(fs.queue.get(root))
           || !new File(target,"again").equals(fs.queue.get(leaf))) throw new AssertionError(fs.queue);
        System.out.println("ClearShell FSync.cc2: tree -> out/tree, tree/a/again -> out/again");
    }
}
"""
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / 'FSync.java'
        p.write_text(source)
        subprocess.run(['java', '-m', 'jdk.compiler/com.sun.tools.javac.Main', '-proc:none',
                        '-sourcepath', SOURCE, '-d', tmp, p], check=True, cwd=tmp)
        subprocess.run(['java', '-cp', tmp, 'FSync'], check=True, cwd=tmp)


if __name__ == '__main__':
    probe()
