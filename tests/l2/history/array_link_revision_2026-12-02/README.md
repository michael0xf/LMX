# Incoming pending-source provenance — 2026-12-02 review

This directory preserves the historical manifest and the three migration
maps from that review. The 21 old LMX source copies were removed on
14 December after their current counterparts had been migrated.
[`retired_source_files.json`](../../../retired_source_files.json) records the
Git commit/path/hash needed to recover their original bytes. `manifest.json`
records the archive identity, incoming/current hashes, new revision IDs and
reasons. These are historical pending records, never current runner selection.
No parser/build/runtime PASS is implied by preserving them. Earlier history,
old exact P0 expectations and their goldens remain unchanged.
