# instance-arena: the interpreter makes its instances in the arena of the graph it reads

`python3 apply.py KERNEL` over instance-own and Astra's copier (with fast/instances.patch or without: the script sees which). instance-own had the interpreter call the maker of the Thread, one instance at a time; a
program read into an arena of its own (interpreter_check reads its texts so) has its Model in no arena of the Thread, and merge stopped the program: «lmx: merge: the copy could not be made». Now the declaration
makes all its instances by one `GraphTransfer\instances\make` in the arena of the graph; a bare name in a list and an element added by an assignment ask the same for one. Found by mac in the whole table.

State: being proven with the acceptance of fast/instances.patch (row interpreter_check).
