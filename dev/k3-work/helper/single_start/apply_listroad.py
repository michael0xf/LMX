#!/usr/bin/env python3
# apply_listroad.py (helper, 26 December 2026): the list road of the tool (DESIGN.md part B; opus's conditions of 26 December).
# It changes kernel/tool.lm2 of the TREE it is given, and nothing else: one start takes a list of cases, one per line
#   NAME TAB recipe TAB sources folder TAB program TAB product folder
# with three launch values: [0] the name, [1] the list file, [2] the seconds a case may take (0: none), and an optional fourth, [3], the places
# (1 to 9; default 2). The parent keeps `places` children at once, each child is a fork: its words go to NAME.words beside its product folder, and it translates its case as the single
# start does, then exits with the code of the translation. The parent prints one line per case, when the case ends:
#   case NAME exit N S.HH
# A case that the limit ends (SIGALRM) is 124; another signal is 128+signal; a case that could not start is 125.
# The exit of the start (opus, 26 December): 0 when every case ran to its end, whatever its code (a refusal is an answer; the codes are in the
# stream); 1 when the parent failed, or a child died by a signal or the limit, or could not start its case; 2, 3 or 4 when the start was
# refused before any case ran (launch values, memory, the list).
# The parent flushes its output before each fork (the children must not print the parent's buffered text twice).
# The single start (five launch values) is not changed. Usage: python3 -I apply_listroad.py TREE
# Refused when the tree has the list road already.
import sys, pathlib, hashlib

TREE = pathlib.Path(sys.argv[1])
TOOL = TREE / "lmx-dev/kernel-3/kernel/tool.lm2"

LAUNCH_ANCHOR = "                if: arguments = 0 || length(arguments) < 5U\n"
LAUNCH_NEW = r'''                # the list road (opus, 26 December): three launch values, the list file among them; the single start has five
                if: arguments != 0 && (length(arguments) = 3U || length(arguments) = 4U)
                    return: list_road\run(arena arguments)
'''

GROUPS_ANCHOR = "        name_to_int:\n"
GROUPS_NEW = r'''        # THE LIST ROAD (opus, 26 December 2026; design: dev/k3-work/cloud-fable-4/DESIGN.md, part B). One start of the tool takes a list of
        # cases, one per line: NAME TAB recipe TAB sources folder TAB program TAB product folder. Its launch values are the name, the list file
        # and the seconds a case may take (0: none). The parent keeps `places` children at once. Each child is a fork: it sends its words to
        # NAME.words beside its product folder, takes the limit of the case, and translates the case as the single start does. The parent
        # prints one line per case, when the case ends: `case NAME exit N S.HH`. The result of the start: 0 when every case ran to its end
        # (its code is in the line), 1 when the parent failed or a child died by a signal or the limit or could not start its case.
        # THE POSIX CALLS OF THE LIST ROAD (opus, 26 December 2026): the only calls of the list road that the Windows runtime lacks (fork, the
        # redirect of a child's words with its limit, waitpid). Each member is written under os: with the same inputs and return in both
        # branches; each body reads its inputs (the translator takes a method's inputs from its body, and a sibling group's call is one of
        # them), so the win branch has the same signature: it refuses (-1) and supported says 0 there, and the list road refuses with exit 2.
        ListPosix:
            os:
                win:
                    supported:
                        return: int
                        run:
                            return: 0
                        ---
                    fork_child:
                        return: int
                        run:
                            return: -1
                        ---
                    redirect:
                        words_path :@char
                        limit :size_t
                        return: int
                        run:
                            if: words_path = 0 || limit = 0U
                                return: -1
                            return: -1
                        ---
                    wait_child:
                        status :@int
                        return: int
                        run:
                            if: status = 0
                                return: -1
                            return: -1
                        ---
                default:
                    supported:
                        return: int
                        run:
                            return: 1
                        ---
                    fork_child:
                        return: int
                        run:
                            return: c.fork()
                        ---
                    redirect:
                        words_path :@char
                        limit :size_t
                        return: int
                        run:
                            words_fd :int c.open(words_path 577 420)
                            if: words_fd < 0
                                return: -1
                            c.dup2(words_fd 1)
                            c.dup2(words_fd 2)
                            c.close(words_fd)
                            if: limit > 0U
                                c.alarm((cast: (uint32_t) limit))
                            return: 0
                        ---
                    wait_child:
                        status :@int
                        return: int
                        run:
                            return: c.waitpid(-1 status 0)
                        ---
        ---
        list_road:
            arena :@KernelArena
            arguments :@KernelLmx
            return: int
            run:
                if: arena = 0 || arguments = 0 || (length(arguments) != 3U && length(arguments) != 4U)
                    return: 2
                # the list road needs the POSIX calls of ListPosix: the Windows tool refuses the list here (exit 2)
                if: ListPosix\supported\run() = 0
                    return: 2
                words :@@ (cast: (@@) arguments\storage)
                list_path :@char word\text((cast: (@KernelLmx) words[1]))
                seconds_text :@char word\text((cast: (@KernelLmx) words[2]))
                if: list_path = 0 || seconds_text = 0
                    Memory\address\free(list_path)
                    Memory\address\free(seconds_text)
                    return: 2
                limit :size_t 0U
                digits :size_t Memory\text\measure(seconds_text)
                at_digit :size_t 0U
                while: at_digit < digits
                    if: seconds_text[at_digit] < '0' || seconds_text[at_digit] > '9'
                        Memory\address\free(list_path)
                        Memory\address\free(seconds_text)
                        return: 2
                    limit := limit * 10U + (cast: (size_t) (seconds_text[at_digit] - '0'))
                    at_digit := at_digit + 1U
                Memory\address\free(seconds_text)
                listed :size_t 0U
                listing :@char Platform\path_out_count\read(list_path @listed)
                Memory\address\free(list_path)
                if: listing = 0
                    return: 4
                places :size_t 2U
                if: length(arguments) = 4U
                    places_text :@char word\text((cast: (@KernelLmx) words[3]))
                    if: places_text = 0 || Memory\text\measure(places_text) != 1U || places_text[0] < '1' || places_text[0] > '9'
                        Memory\address\free(places_text)
                        return: 2
                    places := (cast: (size_t) (places_text[0] - '0'))
                    Memory\address\free(places_text)
                running :size_t 0U
                failed :int 0
                lost :int 0
                slot_pid :@size_t (cast: (@size_t) Memory\count_size\allocate(places 8U))
                slot_name :@size_t (cast: (@size_t) Memory\count_size\allocate(places 8U))
                slot_start :@size_t (cast: (@size_t) Memory\count_size\allocate(places 8U))
                if: slot_pid = 0 || slot_name = 0 || slot_start = 0
                    Memory\address\free(listing)
                    return: 3
                at :size_t 0U
                while: at < listed
                    line_start :size_t at
                    line_end :size_t at
                    while: line_end < listed && listing[line_end] != 10
                        line_end := line_end + 1U
                    at := line_end + 1U
                    if: line_end = line_start || listing[line_start] = 35
                        continue
                    bounds :@size_t (cast: (@size_t) Memory\count_size\allocate(10U, 8U))
                    if: bounds = 0
                        failed := 1
                        continue
                    fields :size_t 0U
                    field_start :size_t line_start
                    scan :size_t line_start
                    while: scan <= line_end && fields < 5U
                        if: scan = line_end || listing[scan] = 9
                            bounds[fields * 2U] := field_start
                            bounds[fields * 2U + 1U] := scan
                            fields := fields + 1U
                            field_start := scan + 1U
                        scan := scan + 1U
                    if: fields != 5U
                        Memory\address\free(bounds)
                        failed := 1
                        continue
                    name_text :@char list_copy\run(listing bounds[0] bounds[1])
                    recipe_text :@char list_copy\run(listing bounds[2] bounds[3])
                    sources_text :@char list_copy\run(listing bounds[4] bounds[5])
                    program_text :@char list_copy\run(listing bounds[6] bounds[7])
                    product_text :@char list_copy\run(listing bounds[8] bounds[9])
                    Memory\address\free(bounds)
                    if: name_text = 0 || recipe_text = 0 || sources_text = 0 || program_text = 0 || product_text = 0
                        failed := 1
                        continue
                    # a place is free: when the places are full, the next child that ends is collected first
                    while: running >= places && lost = 0
                        collected :int list_collect\run(slot_pid slot_name slot_start places)
                        if: collected = 0
                            lost := 1
                        else:
                            if: collected = 2
                                failed := 1
                            running := running - 1U
                    if: lost != 0
                        failed := 1
                        continue
                    words_path :@char list_beside\run(product_text name_text)
                    if: words_path = 0
                        failed := 1
                        continue
                    started :size_t Clock\size_t\now()
                    # the words of the parent so far go out now, so that a child does not send them a second time
                    c.fflush(c.NULL)
                    child :int ListPosix\fork_child\run()
                    if: child = 0
                        if: ListPosix\redirect\run(words_path limit) < 0
                            c.exit(125)
                        own :@KernelArena Message\canonical_chunk_size\open(Types\arena_to_ref_KernelArena\canonical(arena), arena\chunk_size)
                        result :int 125
                        if: own != 0
                            result := arena_recipe_sources_program_product\translate(own recipe_text sources_text program_text product_text)
                        c.exit(result)
                    Memory\address\free(words_path)
                    if: child < 0
                        failed := 1
                        list_report\run(name_text 125 started)
                        Memory\address\free(name_text)
                        continue
                    slot :size_t 0U
                    while: slot < places && slot_pid[slot] != 0U
                        slot := slot + 1U
                    slot_pid[slot] := (cast: (size_t) child)
                    slot_name[slot] := (cast: (size_t) name_text)
                    slot_start[slot] := started
                    running := running + 1U
                while: running > 0U && lost = 0
                    collected :int list_collect\run(slot_pid slot_name slot_start places)
                    if: collected = 0
                        lost := 1
                    else:
                        if: collected = 2
                            failed := 1
                        running := running - 1U
                if: lost != 0
                    failed := 1
                Memory\address\free((cast: (@char) slot_pid))
                Memory\address\free((cast: (@char) slot_name))
                Memory\address\free((cast: (@char) slot_start))
                Memory\address\free(listing)
                return: failed
        ---
        # a text of the list between two positions, as a heap text of its own (0 where memory is short)
        list_copy:
            source :@char
            copy_from :size_t
            copy_until :size_t
            return: @char
            run:
                made :@char Memory\count_size\allocate(copy_until - copy_from + 1U, 1U)
                if: made = 0
                    return: 0
                Memory\destination_source_count\copy(made source + copy_from copy_until - copy_from)
                return: made
        ---
        # the words of a case: NAME.words beside its product folder, in the same folder as the product (0 where memory is short)
        list_beside:
            product :@char
            name :@char
            return: @char
            run:
                length_product :size_t Memory\text\measure(product)
                cut :size_t length_product
                while: cut > 0U && product[cut - 1U] = 47
                    cut := cut - 1U
                slash :size_t cut
                while: slash > 0U && product[slash - 1U] != 47
                    slash := slash - 1U
                name_length :size_t Memory\text\measure(name)
                made :@char Memory\count_size\allocate(slash + name_length + 8U, 1U)
                if: made = 0
                    return: 0
                Memory\destination_source_count\copy(made product slash)
                Memory\destination_source_count\copy(made + slash name name_length)
                Memory\destination_source_count\copy(made + slash + name_length ".words" 6U)
                return: made
        ---
        # the code of a child from the status its wait gave: its exit code; 124 for the limit (SIGALRM); 128 + the signal for another signal
        list_code:
            status :int
            return: int
            run:
                sig :int status - (status / 128) * 128
                if: sig = 0
                    return: (status / 256) - ((status / 256) / 256) * 256
                if: sig = 14
                    return: 124
                return: 128 + sig
        ---
        # the status of a child is bad when a signal ended it (the limit included) or it could not start its case (its exit is 125): 1, else 0
        list_died:
            status :int
            return: int
            run:
                sig :int status - (status / 128) * 128
                if: sig != 0
                    return: 1
                if: (status / 256) - ((status / 256) / 256) * 256 = 125
                    return: 1
                return: 0
        ---
        # the line of a case: `case NAME exit N S.HH`, its seconds from the clock of the start of the case (0 where memory is short)
        list_report:
            name :@char
            code :int
            started :size_t
            return: int
            run:
                ended :size_t Clock\size_t\now()
                took :size_t ended - started
                seconds :size_t took / 1000U
                hundredths :size_t (took - seconds * 1000U) / 10U
                out :@LowerText LowerOut\to_ref_text\new()
                if: out = 0
                    return: 0
                if: LowerOut\text_word_to_int\add(out "case ") != 0 || LowerOut\text_word_to_int\add(out name) != 0 || LowerOut\text_word_to_int\add(out " exit ") != 0 || LowerOut\text_number_to_int\write(out (cast: (size_t) code)) != 0 || LowerOut\text_word_to_int\add(out " ") != 0 || LowerOut\text_number_to_int\write(out seconds) != 0 || LowerOut\text_word_to_int\add(out ".") != 0
                    LowerOut\text_to_int\release(out)
                    return: 0
                if: hundredths < 10U && LowerOut\text_word_to_int\add(out "0") != 0
                    LowerOut\text_to_int\release(out)
                    return: 0
                if: LowerOut\text_number_to_int\write(out hundredths) != 0
                    LowerOut\text_to_int\release(out)
                    return: 0
                line :@char out\bytes
                Memory\address\free(out)
                Platform\text\line(line)
                Memory\address\free(line)
                return: 1
        ---
        # waits for any child of the list road; prints its line and frees its place: 1 when a child was collected, 0 when there is none
        list_collect:
            slot_pid :@size_t
            slot_name :@size_t
            slot_start :@size_t
            places :size_t
            return: int
            run:
                status :int 0
                ended :int ListPosix\wait_child\run(@status)
                if: ended <= 0
                    return: 0
                index :size_t 0U
                while: index < places && slot_pid[index] != (cast: (size_t) ended)
                    index := index + 1U
                if: index >= places
                    return: 0
                died :int list_died\run(status)
                list_report\run((cast: (@char) slot_name[index]) list_code\run(status) slot_start[index])
                Memory\address\free((cast: (@char) slot_name[index]))
                slot_pid[index] := 0U
                if: died != 0
                    return: 2
                return: 1
        ---
'''

INCLUDE_ANCHOR = 'include: "<stddef.h>"\n'
# opus, 26 December: the includes of every product are the same lines for all kernels, so a POSIX header written bare here reached the Windows
# products (the win32 cross runtime has no unistd.h). fcntl.h and sys/wait.h are POSIX only: written under os: as platform.lm2 writes its POSIX
# headers. The win branch is written too: a branch that is not written takes the default's lines (the translator did so: sys/wait.h reached
# the win branch of the header). unistd.h and stdint.h are already in the kernel (platform.lm2 default branch, arena.lm2): not written again.
INCLUDE_NEW = ('include: "<stddef.h>"\n'
               'os:\n'
               '    win:\n'
               '        include: "<fcntl.h>"\n'
               '    default:\n'
               '        include: "<fcntl.h>"\n'
               '        include: "<sys/wait.h>"\n')


# NOT USED since the ListPosix design (26 December): the two list groups stay common and the POSIX calls sit in ListPosix.
def os_split(groups):
    """The two groups that make POSIX calls (list_road, list_collect) go under an os: block: the default branch has them as they are,
    the win branch has stubs with the same signatures (the list road refuses on Windows with exit 2; the collector never runs there)."""
    def take(text, name):
        start = text.index("        " + name + ":\n")
        end = text.index("        ---\n", start) + len("        ---\n")
        return text[start:end], text[:start] + text[end:]

    def indent(block, n):
        return "".join((" " * n + line) if line.strip() else line for line in block.splitlines(keepends=True))

    road, rest = take(groups, "list_road")
    collect, rest = take(rest, "list_collect")
    stubs = '''        os:
            win:
                # the Windows tool has no list road: its POSIX calls (fork, waitpid, dup2, alarm) are not in the win32 runtime
                list_road:
                    arena :@KernelArena
                    arguments :@KernelLmx
                    return: int
                    run:
                        # the body reads the same inputs as the POSIX branch: the translator takes a method's hidden inputs from its body
                        if: arena = 0 || arguments = 0
                            return: 2
                        return: 2
                    ---
                list_collect:
                    slot_pid :@size_t
                    slot_name :@size_t
                    slot_start :@size_t
                    places :size_t
                    return: int
                    run:
                        if: slot_pid = 0 || slot_name = 0 || slot_start = 0 || places = 0U
                            return: 0
                        return: 0
                    ---
            default:
'''
    return stubs + indent(road, 8) + indent(collect, 8) + rest




MARKER = "list_road:"


def main():
    raw = TOOL.read_bytes()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")
    if MARKER in text:
        sys.exit("refused: %s already has the list road" % TOOL)
    for anchor in (LAUNCH_ANCHOR, GROUPS_ANCHOR, INCLUDE_ANCHOR):
        assert text.count(anchor) == 1, ("anchor not unique", anchor[:60], text.count(anchor))
    text = text.replace(LAUNCH_ANCHOR, LAUNCH_NEW + LAUNCH_ANCHOR)
    text = text.replace(GROUPS_ANCHOR, GROUPS_NEW + GROUPS_ANCHOR)
    text = text.replace(INCLUDE_ANCHOR, INCLUDE_NEW)
    TOOL.write_bytes(text.replace("\n", nl).encode("utf-8"))
    digest = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    print("applied to", TOOL)
    print("script sha256", digest[:16])


if __name__ == "__main__":
    main()
