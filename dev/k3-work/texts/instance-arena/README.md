# instance-arena: the interpreter makes its instances in the arena of the graph it reads

`python3 apply.py KERNEL` over instance-own and Astra's copier (with fast/instances.patch or without: the script sees which). instance-own had the interpreter call the maker of the Thread, one instance at a time; a
program read into an arena of its own (interpreter_check reads its texts so) has its Model in no arena of the Thread, and merge stopped the program: «lmx: merge: the copy could not be made». Now the declaration
makes all its instances by one `GraphTransfer\instances\make` in the arena of the graph; a bare name in a list and an element added by an assignment ask the same for one. Found by mac in the whole table.

`python3 apply_tests.py KERNEL3`: interpreter_check read its programs into an arena that is its own canonical one, whose values merge never copies (they are shared by all Threads); a program of a Thread never stands
there. The method `program` of the check opens its arena beside the canonical arena of the Thread, as two others of the same file do.

State (29 December, macOS): with the acceptance of fast/instances.patch: three generations equal, C c24a8ebc73d0cdf8; interpreter_check with both parts: failed 0, exit 0.
