# Bind the statically typed, positional subset of com.mtk.map for Tool.
# Input is the library itself. No cursor or editing algorithm lives here.
# Pointers, lengths and preallocated records are the ABI of pages.lm2.
BEGIN {
    split("MapThrows MapSizeSum MapTreeAllocateId MapTreeLength MapStorageLocate MapStorageMoveAnchor MapStorageBoundary MapAnchorsSplit MapStorageDropEmpty MapAnchorsInserted MapAnchorsErased MapCursorPrepare MapCursorCreate MapCursorMove MapCursorCheck MapCursorPosition MapCursorAddress MapCursorRelease MapOwnerApply", a)
    for (i in a) want[a[i]]=1
    split("document Doc scope Doc leaf Page sibling Page destination Page next Page previous Page tail Page left Page right Page cursor Anchor bounds Bounds owner Doc request Edit values Edit location Place last Place receipt Receipt",a)
    for (i=1;i<=length(a);i+=2) type[a[i]]=a[i+1]
    result["MapStorageLocate"]="Place"
    result["MapStorageBoundary"]="Page"
    result["MapStorageDropEmpty"]="Page"
    result["MapOwnerApply"]="Receipt"
}
/^[^ #]/ {
    block=$1; sub(/:$/, "", block)
    take=block in want
    if (take) {
        if (++seen[block]!=1) exit 2
        print "\n" $0
        if (block!="MapThrows") print "    import: @MapTypes"
    }
    next
}
!take || /^ *#/ || NF==0 { next }
{
    if ($2==":@") {
        if (!($1 in type)) { print "missing type: " $0 > "/dev/stderr"; exit 3 }
        sub(/:@/,":@" type[$1])
    }
    if ($1=="return:" && $2=="@") sub(/@$/, "@" ((block in result)?result[block]:"Anchor"))
    if ($1=="throw:") { sub(/MapFailure\(/,"MapFailure((cast: (@char) "); sub(/$/,")") }
    gsub(/MapNil/,"0")
    sub(/\(merge\(@MapLocationModel, \(\)\)\)/,"document\\place")
    sub(/\(merge\(@MapCursorModel, \(\)\)\)/,"document\\fresh")
    sub(/\(merge\(@MapEditReceipt, \(\)\)\)/,"owner\\receipt")
    # A page has separate counts for values and anchors. The bounded anchor
    # vector reserves its entire capacity before the owner publishes a cursor.
    gsub(/length\(leaf\\slots\)/, "leaf\\used")
    gsub(/length\(tail\\slots\)/,"tail\\used")
    gsub(/length\(left\\slots\)/,"left\\used")
    gsub(/length\(leaf\\anchors\)/,"leaf\\held")
    gsub(/length\(right\\anchors\)/,"right\\held")
    sub(/MapVector\\reserve\(leaf\\anchors,/,"MapReserve\\reserve(leaf,")
    sub(/MapVector\\push\(leaf\\anchors,/,"MapPush\\push(leaf,")
    sub(/MapVector\\removeValue\(previous\\anchors,/,"MapRemove\\removeValue(previous,")
    sub(/MapVector\\removeValue\(leaf\\anchors,/,"MapRemove\\removeValue(leaf,")
    gsub(/length\(destination\\slots\)/,"destination\\used")
    gsub(/leaf\\anchors\[i\]/,"MapAnchorAt\\read(leaf i)")
    gsub(/right\\anchors\[i\]/,"MapAnchorAt\\read(right i)")
    gsub(/leaf\\anchors\[0\]/,"MapAnchorAt\\read(leaf 0)")
    # Direct calls replace the generic facade's untyped method references.
    while (match($0, /Map(Cursor|Vector|Storage|Tree|Size|Tag)\\[a-z][a-zA-Z]*\(/)) {
        text=substr($0,RSTART,RLENGTH)
        split(text,p,/\\/)
        target=p[1] toupper(substr(p[2],1,1)) substr(p[2],2,length(p[2])-2)
        $0=substr($0,1,RSTART-1) target "\\" p[2] substr($0,RSTART+RLENGTH)
    }
    print
}
END { for (b in want) if (!seen[b]) { print "Missing Mix group: " b > "/dev/stderr"; exit 4 } }
