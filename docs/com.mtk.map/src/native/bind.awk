# Bind the statically typed, positional subset of com.mtk.map for Tool.
# Input is the library itself. No cursor or editing algorithm lives here.
# Pointers, lengths and preallocated records are the ABI of pages.lm2.
BEGIN {
    split("MapThrows MapSizeSum MapTreeAllocateId MapTreeLength MapStorageLocate MapStorageMoveAnchor MapStorageBoundary MapAnchorAt MapAnchorsSplit MapStorageDropEmpty MapAnchorsInserted MapAnchorsErased MapCursorPrepare MapCursorCreate MapCursorMove MapCursorCheck MapCursorPosition MapCursorAddress MapCursorRelease MapOwnerApply", a)
    for (i in a) want[a[i]]=1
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
    # The library declares every type. Refuse to infer one from a
    # variable name: e.g. "scope" on a document and on a cursor differ.
    if ($2==":@" || ($1=="return:" && $2=="@")) {
        print "missing type: " $0 > "/dev/stderr"; exit 3
    }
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
    gsub(/@Map(DocumentModel|ScopeModel|DocumentMessage)/, "@Doc")
    gsub(/@MapLocationModel/, "@Place")
    gsub(/@MapSpanModel/, "@Bounds")
    gsub(/@MapEditRequest/, "@Edit")
    gsub(/@MapEditReceipt/, "@Receipt")
    # In this ABI admitValues returns the prepared edit, including its item buffer.
    if (block=="MapOwnerApply" && $3 ~ /^MapStorage\\admitValues\(/) sub(/:@\[\]@/, ":@Edit")
    gsub(/@MapNodeModel/, "@Page")
    gsub(/@MapCursorModel/, "@Anchor")
    if (block=="MapAnchorAt") sub(/:lmx/, ":@@")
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
