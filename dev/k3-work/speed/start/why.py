# Why a product starts whole: reads the lines WHY-* that a tool built with the reason prints (Walk state_asks_to_int judged and the places that ask),
# and says for each translation the verdict, the asking places and one shortest chain of calls from a method of the program to each. why.py FILE...
import collections, sys


def runs(path):
    sites, verdict, methods, edges, done = collections.defaultdict(set), None, {}, [], False
    for line in open(path, encoding="utf-8", errors="replace"):
        f = line.split()
        if not f or not f[0].startswith("WHY-"):
            continue
        if f[0] in ("WHY-SITE", "WHY-VERDICT") and done:
            yield sites, verdict, methods, edges
            sites, verdict, methods, edges, done = collections.defaultdict(set), None, {}, [], False
        if f[0] == "WHY-SITE":
            sites[int(f[2])].add(f[1])
        elif f[0] == "WHY-VERDICT":
            verdict = dict(zip(f[1::2], f[2::2]))
        elif f[0] == "WHY-M":
            methods[int(f[1])] = (int(f[2]), int(f[3]), int(f[4]), f[5])
            done = True
        elif f[0] == "WHY-E":
            edges.append((int(f[1]), int(f[2])))
            done = True
    if verdict:
        yield sites, verdict, methods, edges


def short(name):
    return name[2:] if name.startswith("l_") else name


for path in sys.argv[1:]:
    for sites, verdict, methods, edges in runs(path):
        print("==", path, verdict)
        if not verdict or verdict.get("own") == "1":
            continue
        calls = collections.defaultdict(list)
        for a, b in edges:
            calls[a].append(b)
        asking = lambda n: sites.get(n) or ({"asks"} if methods[n][1] else set())
        # breadth first from all the program's methods at once
        start = [n for n, m in methods.items() if m[0] == 0]
        back = {n: None for n in start}
        queue = collections.deque(start)
        while queue:
            n = queue.popleft()
            for to in calls[n]:
                if to in methods and to not in back:
                    back[to] = n
                    queue.append(to)
        roots_called = [short(m[3]) for n, m in methods.items() if m[0] == 1 and m[2]]
        if 0 in sites:
            print("   the root's own text asks:", sorted(sites[0]))
        if roots_called:
            print("   called by the root:", roots_called[:5])
        ends = [n for n in back if asking(n) and sites.get(n)]
        print("   program methods that ask: %d; asking places reached: %d" % (len(start), len(ends)))
        by_tag = collections.Counter(t for n in ends for t in sites[n])
        print("   places by kind:", dict(by_tag))
        shown = set()
        for n in ends:
            chain, at = [], n
            while at is not None:
                chain.append(short(methods[at][3])[:60])
                at = back[at]
            key = (tuple(sorted(sites[n])), methods[n][0])
            if key in shown:
                continue
            shown.add(key)
            print("   %s: %s" % ("+".join(sorted(sites[n])), " <- ".join(chain)))
