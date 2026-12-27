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
// field private HTable<String, File> selected =
// field private HashMap<String, String> exceptions =
// field HashMap<String, HashSet<String>> superParentException =
// method synchronized boolean removeException(String path)
// method synchronized boolean removeSelect(File file, String path)
// method synchronized boolean select(File file)
// method synchronized String isSelect2(File file, String path)
// method synchronized boolean isSelect(File file, String path)
// method synchronized String isSelect3(File file, String path)
// method public synchronized void cc2(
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
