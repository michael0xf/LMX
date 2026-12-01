# Compaction of the memory index: the lines whose title holds none of the KEEP fragments move to a new archive index
# (one line each, unchanged); the index keeps the rest. Working tool of coder (2026-11-27).
#   python -I memory_compact.py MEMORY_DIR ARCHIVE_NAME
import io
import os
import sys

KEEP = [
    "CURRENT ORDER", "Generator slice", "G1 slice 1", "I am the lead", "Never stop", "Delegate to helper",
    "No new reviewers", "to_opus.md is outdated", "Cases follow mechanisms", "Simplifications = removals",
    "Discussion is not acceptance", "Letter vs reason", "One parser everywhere", "One graph", "No exceptions",
    "No narrowing refusals", "Norm before helper behaviour", "Read the ledger ruling first", "Graph baseline gate",
    "Verify helper claims", "Not-found must list search scope", "Read the whole function", "Mid-turn replies",
    "Commit signing rule", "Repo git identity is shared", "Author reads main checkout", "Branches v1/v2/v3",
    "Shell and text pitfalls", "Helper gates need FE", "Private stage isolation", "Builds: two at once",
    "Verify the staged set", "Packet defects", "Rewritten programs", "Probe answers", "Early path runs",
    "guillemets|«» only", "Archive index", "Docs edits log", "Semantics docs are generated", "Gates and builds",
    "P0 parser topics", "Build and port topics", "Stage + clean-graph map", "Search the journal widely",
    "Ask through observable mechanics", "Autonomous plan execution", "Migration rules need a book anchor",
    "Questions go to q/current", "Block-closing style rule", "No fixed limits", "No fixed ceilings",
    "Language words cannot bind", "Route change needs corpus replay", "Fixture and witness topics",
    "Integer contract", "Optimization thresholds", "Root code declares no Structure", "Typed nil",
    "No place signs", "Explicit path executes nothing", "Checks by level", "End of plan", "Value record adopted",
    "Self-answer encodings", "Structure in code executes", "Direct assignment changes type", "Marks take lists",
    "One parser; C priorities", "Final state check", "No automatic implements", "L1 language topics",
    "Self-build closes", "No module-scope by-value aggregate", "Read the legacy table", "P0 is inline",
    "Probe and replay toolkit", "gdb kernel call tracer", "Windows file cache limit", "Wide check G1/G2 procedure",
    "docs check grammar phase", "Helper tasks 2026-11-27", "Reference state check", "K2 seam",
]


def main():
    folder, archive = sys.argv[1], sys.argv[2]
    path = os.path.join(folder, "MEMORY.md")
    lines = [line for line in io.open(path, encoding="utf-8").read().split("\n") if line.strip()]
    keep, move = [], []
    for line in lines:
        title = line.split("](", 1)[0][3:] if line.startswith("- [") else line
        if any(fragment.lower() in title.lower() for fragment in KEEP):
            keep.append(line)
        else:
            move.append(line)
    body = "\n".join(move)
    io.open(os.path.join(folder, archive + ".md"), "w", encoding="utf-8", newline="\n").write(
        "---\nname: " + archive + "\n"
        "description: \"Archive index of 2026-11-27: memory pointers moved out of MEMORY.md on 2026-11-27 (closed slices, superseded sets, older states); grep it and the earlier archive indexes before saying a fact is not recorded\"\n"
        "metadata:\n  node_type: memory\n  type: reference\n---\n\n"
        "Moved out of MEMORY.md on 2026-11-27 to keep the index short; each line points at its own memory file.\n\n" + body + "\n")
    io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(keep) + "\n")
    print("kept", len(keep), "| moved", len(move), "| index bytes", os.path.getsize(path), "| archive bytes", os.path.getsize(os.path.join(folder, archive + ".md")))


if __name__ == "__main__":
    main()
