#!/usr/bin/env python3
# the library of many files (examples, 27 December 2026; opus): on a missed name the tool reads public.lmx, takes the face lines of the asked names only, finds the module of each, reads the files that
# those modules need (by every module word they name, signature aliases too) into the frame `lmx_library`, and the face beside them; a package of one file stays as before. After library/apply.py.
# Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "tool.lm2"
text = open(p, newline="").read()
crlf = "\r\n" in text
if crlf:
    text = text.replace("\r\n", "\n")


def lay(old, new):
    global text
    assert text.count(old) == 1, (old[:90], text.count(old))
    text = text.replace(old, new)


lay("""                    if: Tool\\arena_errors_missing\\missing(answer\\errors) != 0 || (pending != 0 && Tool\\arena_errors_missing\\missing(answer\\unwritten) != 0)
                        return: 16
""", """                    made_out@ := made
                    return: 16
""")
lay("""                    result := Tool\\arena_root_folder_name_to_int\\framed(home root sources_folder library_name @library_settled)
""", """                    asked :@SysCompileFields (cast: (@SysCompileFields) ((cast: (@KernelLmx) made_read))\\storage)
                    result := Tool\\arena_root_library_to_int\\laid(home root sources_folder library_name @library_settled)
""")
lay("""                    if: result = 0
                        result := Tool\\arena_root_made\\compile(home root unchanged @made_read 0)
""", """                    if: result = 0 && length(root) != library_at
                        result := Tool\\arena_root_made\\compile(home root unchanged @made_read 0)
                    else: if: result = 0
                        # nothing of the library is named: what the walk found is told, as without it
                        Tool\\arena_errors\\report(home asked\\errors)
                        unwritten_left :int (cast: (int) (asked\\unwritten != 0 && length(asked\\unwritten) != 0U))
                        if: unwritten_left != 0
                            Tool\\arena_errors\\report(home asked\\unwritten)
                        result := 15
                        if: length(asked\\errors) != 0U
                            result := 11
                            if: Tool\\arena_errors_faults\\faulted(asked\\errors) != 0
                                result := 14
""")

CODE = r'''        # 1 where the byte may stand in a name
        char_to_int:
            byte :char
            return: int
            word:
                if: byte >= 'a' && byte <= 'z'
                    return: 1
                if: byte >= 'A' && byte <= 'Z'
                    return: 1
                if: byte >= '0' && byte <= '9'
                    return: 1
                return: (cast: (int) (byte = '_'))
        ---
        # THE LIBRARY BY NAME (opus, 26 December): the files of the package that the asked names need, with the face of those names only, are read into one frame of the root
        arena_root_library_to_int:
            arena :@KernelArena
            root :@KernelLmx
            @char: sources_folder
            name :@KernelLmx
            settled_out :@size_t
            return: int
            # 0 done, also where the program names nothing of the library: nothing is added then; else the tool's exit
            laid:
                base :@LowerText LowerOut\to_ref_text\new()
                if: base = 0 || LowerOut\text_word_to_int\add(base sources_folder) != 0 || LowerOut\text_char_to_int\put(base '/') != 0 || LowerOut\text_bytes_count_to_int\add(base (cast: (@char) name\storage) length(name)) != 0
                    return: 3
                face_path :@LowerText LowerOut\to_ref_text\new()
                if: face_path = 0 || LowerOut\text_word_to_int\add(face_path (cast: (@char) base\bytes)) != 0 || LowerOut\text_word_to_int\add(face_path "/public.lmx") != 0
                    return: 3
                face_size :size_t 0U
                face :@char Platform\path_out_count\read(face_path\bytes @face_size)
                # a package of one file, named as its folder, has no face file: it is read as it was
                if: face = 0
                    return: Tool\arena_root_folder_name_to_int\framed(arena root sources_folder name settled_out)
                lines :@LowerText LowerOut\to_ref_text\new()
                wanted :@LowerText LowerOut\to_ref_text\new()
                taken :@char (cast: (@char) Memory\count_size\allocate(face_size + 1U, 1U))
                if: lines = 0 || wanted = 0 || taken = 0
                    return: 3
                Memory\destination_value_count\fill(taken 0 face_size + 1U)
                # the program's side of the graph: every label it writes, and whether the program declares it — a field's declaration anywhere, or a block at the level of the root
                # or of a module (a frame and a call are written alike, so the place tells them apart). What it writes and does not declare is asked of the face
                size_t: deep := 0U, deep_room := 256U, held := 0U, held_room := 256U, seen := 0U, seen_room := 256U
                waiting :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(deep_room * sizeof(@), 1U))
                levels :@size_t (cast: (@size_t) Memory\count_size\allocate(deep_room, sizeof(size_t)))
                labels :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(held_room * sizeof(@), 1U))
                own :@char (cast: (@char) Memory\count_size\allocate(held_room, 1U))
                met :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(seen_room * sizeof(@), 1U))
                if: waiting = 0 || levels = 0 || labels = 0 || own = 0 || met = 0
                    return: 3
                waiting[0] := root
                levels[0] := 0U
                deep := 1U
                while: deep != 0U
                    deep := deep - 1U
                    node :@KernelLmx waiting[deep]
                    level :size_t levels[deep]
                    node_cells :@@ (cast: (@@) node\storage)
                    child :size_t 0U
                    if: node = root
                        child := arena\system_end
                    while: child < length(node)
                        label :@KernelLmx Names\arena_slot\lookup(arena node_cells + child)
                        kind :int Printer\arena_place\field(arena node_cells + child)
                        value :@KernelLmx (cast: (@KernelLmx) node_cells[child])
                        child := child + 1U
                        structured :int (cast: (int) (value != 0 && Records\value\type_of((cast: (@byte) value)) = Types\arena_to_ref_lmx\structure(arena)))
                        if: structured != 0
                            before :size_t 0U
                            while: before < seen && met[before] != value
                                before := before + 1U
                            if: before = seen
                                if: seen = seen_room
                                    seen_room := seen_room * 2U
                                    met_grown :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(seen_room * sizeof(@), 1U))
                                    if: met_grown = 0
                                        return: 3
                                    Memory\destination_source_count\copy((cast: (@byte) met_grown) (cast: (@byte) met) seen * sizeof(@))
                                    Memory\address\free(met)
                                    met := met_grown
                                met[seen] := value
                                seen := seen + 1U
                                if: deep = deep_room
                                    deep_room := deep_room * 2U
                                    waiting_grown :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(deep_room * sizeof(@), 1U))
                                    levels_grown :@size_t (cast: (@size_t) Memory\count_size\allocate(deep_room, sizeof(size_t)))
                                    if: waiting_grown = 0 || levels_grown = 0
                                        return: 3
                                    Memory\destination_source_count\copy((cast: (@byte) waiting_grown) (cast: (@byte) waiting) deep * sizeof(@))
                                    Memory\destination_source_count\copy((cast: (@byte) levels_grown) (cast: (@byte) levels) deep * sizeof(size_t))
                                    Memory\address\free(waiting)
                                    Memory\address\free(levels)
                                    waiting := waiting_grown
                                    levels := levels_grown
                                waiting[deep] := value
                                levels[deep] := level + 1U
                                deep := deep + 1U
                        if: label = 0 || Records\value\type_of((cast: (@byte) label)) != Types\arena_to_ref_lmx\characters(arena) || length(label) = 0U
                            continue
                        # type, length and parent are the kernel's words: the program writes them, the library does not give them
                        if: Printer\arena_name_word\equals(arena label "type") != 0 || Printer\arena_name_word\equals(arena label "length") != 0 || Printer\arena_name_word\equals(arena label "parent") != 0
                            continue
                        declared :int (cast: (int) (kind = Printer\field\declaration || kind = Printer\field\record))
                        if: declared = 0 && kind = Printer\field\frame && level < 2U && structured != 0
                            inner_cells :@@ (cast: (@@) value\storage)
                            inner_at :size_t 0U
                            while: declared = 0 && inner_at < length(value)
                                inner_kind :int Printer\arena_place\field(arena inner_cells + inner_at)
                                inner_label :@KernelLmx Names\arena_slot\lookup(arena inner_cells + inner_at)
                                if: inner_kind = Printer\field\declaration || inner_kind = Printer\field\record || (inner_label != 0 && Printer\arena_name_word\equals(arena inner_label "return") != 0)
                                    declared := 1
                                inner_at := inner_at + 1U
                        found_at :size_t 0U
                        while: found_at < held && labels[found_at] != label
                            found_at := found_at + 1U
                        if: found_at = held
                            if: held = held_room
                                held_room := held_room * 2U
                                labels_grown :@@KernelLmx (cast: (@@KernelLmx) Memory\count_size\allocate(held_room * sizeof(@), 1U))
                                own_grown :@char (cast: (@char) Memory\count_size\allocate(held_room, 1U))
                                if: labels_grown = 0 || own_grown = 0
                                    return: 3
                                Memory\destination_source_count\copy((cast: (@byte) labels_grown) (cast: (@byte) labels) held * sizeof(@))
                                Memory\destination_source_count\copy(own_grown own held)
                                Memory\address\free(labels)
                                Memory\address\free(own)
                                labels := labels_grown
                                own := own_grown
                            labels[held] := label
                            own[held] := 0
                            held := held + 1U
                        if: declared != 0
                            own[found_at] := 1
                asked_name :size_t 0U
                while: asked_name < held
                    mine :int (cast: (int) own[asked_name])
                    word_of :@KernelLmx labels[asked_name]
                    asked_name := asked_name + 1U
                    if: mine != 0
                        continue
                    asked_text :@char (cast: (@char) word_of\storage)
                    asked_count :size_t length(word_of)
                    at :size_t 0U
                    while: at < face_size
                        start :size_t at
                        while: at < face_size && face[at] != '\n'
                            at := at + 1U
                        stop :size_t at
                        at := at + 1U
                        first :size_t start
                        while: first < stop && face[first] = ' '
                            first := first + 1U
                        after :size_t first + asked_count
                        if: after + 6U >= stop || taken[start] != 0 || Memory\left_right_count\compare(face + first asked_text asked_count) != 0 || Memory\left_right_count\compare(face + after " :@ @(" 6U) != 0
                            continue
                        word :size_t after + 6U
                        word_end :size_t word
                        while: word_end < stop && Tool\char_to_int\word(face[word_end]) != 0
                            word_end := word_end + 1U
                        if: word_end = word
                            continue
                        taken[start] := 1
                        if: LowerOut\text_word_to_int\add(lines "        ") != 0 || LowerOut\text_bytes_count_to_int\add(lines face + first stop - first) != 0 || LowerOut\text_char_to_int\put(lines '\n') != 0
                            return: 3
                        if: LowerOut\text_bytes_count_to_int\add(wanted face + word word_end - word) != 0 || LowerOut\text_char_to_int\put(wanted '\n') != 0
                            return: 3
                        break
                Memory\address\free(waiting)
                Memory\address\free(levels)
                Memory\address\free(labels)
                Memory\address\free(own)
                Memory\address\free(met)
                if: lines\used = 0U
                    return: 0
                # the files: the folder's and those of its direct folders
                size_t: folders := 1U, visited := 0U, count := 0U, room := 64U
                dirs :@@char (cast: (@@char) Memory\count_size\allocate(32U * sizeof(@), 1U))
                paths :@@char (cast: (@@char) Memory\count_size\allocate(room * sizeof(@), 1U))
                texts :@@char (cast: (@@char) Memory\count_size\allocate(room * sizeof(@), 1U))
                sizes :@size_t (cast: (@size_t) Memory\count_size\allocate(room, sizeof(size_t)))
                if: dirs = 0 || paths = 0 || texts = 0 || sizes = 0
                    return: 3
                dirs[0] := (cast: (@char) base\bytes)
                while: visited < folders
                    here :@char dirs[visited]
                    visited := visited + 1U
                    directory :@ Platform\path\open_directory(here)
                    if: directory = 0
                        continue
                    entry :@char Platform\directory_to_ref_char\next_name(directory)
                    while: entry != 0
                        here_size :size_t Memory\text\measure(here)
                        entry_size :size_t Memory\text\measure(entry)
                        joined :@char (cast: (@char) Memory\count_size\allocate(here_size + entry_size + 2U, 1U))
                        if: joined = 0
                            return: 3
                        Memory\destination_source_count\copy(joined here here_size)
                        joined[here_size] := '/'
                        Memory\destination_source_count\copy(joined + here_size + 1U entry entry_size)
                        joined[here_size + entry_size + 1U] := 0
                        if: Tool\name_to_int\is_source(entry) != 0
                            if: count < room
                                paths[count] := joined
                                count := count + 1U
                        else:
                            if: visited = 1U && entry[0] != '.' && folders < 32U
                                dirs[folders] := joined
                                folders := folders + 1U
                        entry := Platform\directory_to_ref_char\next_name(directory)
                    Platform\directory\close(directory)
                k :size_t 0U
                while: k < count
                    one_size :size_t 0U
                    texts[k] := Platform\path_out_count\read(paths[k] @one_size)
                    sizes[k] := one_size
                    k := k + 1U
                # the modules: a name at the first column before a colon (`Name:`, `Name ::`), from every file but the public ones
                size_t: mods := 0U, mod_room := 1024U
                mod_name :@@char (cast: (@@char) Memory\count_size\allocate(mod_room * sizeof(@), 1U))
                mod_size :@size_t (cast: (@size_t) Memory\count_size\allocate(mod_room, sizeof(size_t)))
                mod_file :@size_t (cast: (@size_t) Memory\count_size\allocate(mod_room, sizeof(size_t)))
                needed :@char (cast: (@char) Memory\count_size\allocate(count + 1U, 1U))
                if: mod_name = 0 || mod_size = 0 || mod_file = 0 || needed = 0
                    return: 3
                Memory\destination_value_count\fill(needed 0 count + 1U)
                k := 0U
                while: k < count
                    path_text :@char paths[k]
                    base_at :size_t Tool\path_to_size_t\folder(path_text)
                    if: texts[k] != 0 && Memory\left_right_count\compare(path_text + base_at "public" 6U) != 0
                        body :@char texts[k]
                        pos :size_t 0U
                        while: pos < sizes[k]
                            if: Tool\char_to_int\word(body[pos]) != 0
                                end :size_t pos
                                while: end < sizes[k] && Tool\char_to_int\word(body[end]) != 0
                                    end := end + 1U
                                colon :size_t end
                                while: colon < sizes[k] && body[colon] = ' '
                                    colon := colon + 1U
                                word_size :size_t end - pos
                                if: colon < sizes[k] && body[colon] = ':' && mods < mod_room && !(word_size = 5U && Memory\left_right_count\compare(body + pos "const" 5U) = 0)
                                    mod_name[mods] := body + pos
                                    mod_size[mods] := word_size
                                    mod_file[mods] := k
                                    mods := mods + 1U
                            while: pos < sizes[k] && body[pos] != '\n'
                                pos := pos + 1U
                            pos := pos + 1U
                    k := k + 1U
                # the closure: the files of the asked modules, then of every module they name
                queue :@size_t (cast: (@size_t) Memory\count_size\allocate(count + 1U, sizeof(size_t)))
                if: queue = 0
                    return: 3
                size_t: head := 0U, tail := 0U
                seed :size_t 0U
                while: seed < wanted\used
                    seed_end :size_t seed
                    while: seed_end < wanted\used && wanted\bytes[seed_end] != '\n'
                        seed_end := seed_end + 1U
                    m :size_t 0U
                    found_in :size_t count
                    while: m < mods
                        if: mod_size[m] = seed_end - seed && Memory\left_right_count\compare(mod_name[m] wanted\bytes + seed seed_end - seed) = 0
                            if: found_in = count
                                found_in := mod_file[m]
                            # a public name whose module stands in two files of the library is no one's to pick: refused by words that name both
                            if: mod_file[m] != found_in
                                twice :@LowerText LowerOut\to_ref_text\new()
                                if: twice = 0 || LowerOut\text_word_to_int\add(twice "tool: the library has the module ") != 0 || LowerOut\text_bytes_count_to_int\add(twice wanted\bytes + seed seed_end - seed) != 0 || LowerOut\text_word_to_int\add(twice " in two files: ") != 0 || LowerOut\text_word_to_int\add(twice paths[found_in]) != 0 || LowerOut\text_word_to_int\add(twice " and ") != 0 || LowerOut\text_word_to_int\add(twice paths[mod_file[m]]) != 0
                                    return: 3
                                Platform\text_count\line(twice\bytes twice\used)
                                return: 11
                            if: needed[mod_file[m]] = 0
                                needed[mod_file[m]] := 1
                                queue[tail] := mod_file[m]
                                tail := tail + 1U
                        m := m + 1U
                    seed := seed_end + 1U
                while: head < tail
                    file :size_t queue[head]
                    head := head + 1U
                    body_of :@char texts[file]
                    place :size_t 0U
                    while: place < sizes[file]
                        if: body_of[place] = '#'
                            while: place < sizes[file] && body_of[place] != '\n'
                                place := place + 1U
                            continue
                        if: body_of[place] = '"'
                            place := place + 1U
                            while: place < sizes[file] && body_of[place] != '"' && body_of[place] != '\n'
                                place := place + 1U
                            place := place + 1U
                            continue
                        if: Tool\char_to_int\word(body_of[place]) = 0
                            place := place + 1U
                            continue
                        finish :size_t place
                        while: finish < sizes[file] && Tool\char_to_int\word(body_of[finish]) != 0
                            finish := finish + 1U
                        named_size :size_t finish - place
                        q :size_t 0U
                        while: q < mods
                            if: mod_size[q] = named_size && needed[mod_file[q]] = 0 && Memory\left_right_count\compare(mod_name[q] body_of + place named_size) = 0
                                needed[mod_file[q]] := 1
                                queue[tail] := mod_file[q]
                                tail := tail + 1U
                            q := q + 1U
                        place := finish
                # the frame: the needed files read into the Structure of the package's name, then the face of the asked names
                head_text :@LowerText LowerOut\to_ref_text\new()
                if: head_text = 0 || LowerOut\text_bytes_count_to_int\add(head_text (cast: (@char) name\storage) length(name)) != 0 || LowerOut\text_word_to_int\add(head_text ":\n") != 0
                    return: 3
                old :size_t length(root)
                refusal :@P0Document 0
                settled :size_t 0U
                if: Builder\arena_root_bytes_count_refusal\continued(arena root head_text\bytes head_text\used @refusal @settled) != 0 || length(root) != old + 1U
                    return: 3
                cells :@@ (cast: (@@) root\storage)
                frame :@KernelLmx (cast: (@KernelLmx) cells[old])
                k := 0U
                while: k < count
                    if: needed[k] != 0
                        part :size_t 0U
                        code :int Builder\arena_root_bytes_count_refusal\continued(arena frame texts[k] sizes[k] @refusal @part)
                        if: code = 2
                            Platform\path_line_text_detail\report(paths[k] refusal\line refusal\message "")
                            Document\document\close(refusal)
                            return: 9
                        if: code != 0
                            return: 3
                        settled_out@ := settled_out@ + part
                    k := k + 1U
                face_text :@LowerText LowerOut\to_ref_text\new()
                if: face_text = 0 || LowerOut\text_word_to_int\add(face_text "fun:\n    const:\n") != 0 || LowerOut\text_bytes_count_to_int\add(face_text (cast: (@char) lines\bytes) lines\used) != 0
                    return: 3
                face_part :size_t 0U
                if: Builder\arena_root_bytes_count_refusal\continued(arena frame face_text\bytes face_text\used @refusal @face_part) != 0
                    return: 3
                settled_out@ := settled_out@ + settled + face_part
                return: 0
        ---
'''
lay("""        # 1 where one of the diagnostics names a call that found no method
""", CODE + """        # 1 where one of the diagnostics names a call that found no method
""")
if crlf:
    text = text.replace("\n", "\r\n")
open(p, "w", newline="").write(text)
# `graph.names` is a library name by its package path (public.lmx): no longer among the words the walk says it does not write
w = folder / "walk.lm2"
walk = open(w, newline="").read()
assert walk.count(" foldl graph.names hasPrefix ") == 1
open(w, "w", newline="").write(walk.replace(" foldl graph.names hasPrefix ", " foldl hasPrefix "))
