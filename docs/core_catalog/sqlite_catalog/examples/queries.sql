-- These concrete queries use --table adapters. Values should be bound by a
-- client. They query only the snapshot captured at query start.

-- API and implementation status for SQLite prepared statements.
SELECT s.entry_id,s.name,s.signature,p.status,p.c_gate,p.binding_path
FROM adapters__symbols s
JOIN adapters__active a ON a.snapshot_id=s.snapshot_id
LEFT JOIN adapters__adapter_plans p
  ON p.snapshot_id=s.snapshot_id AND p.entry_id=s.entry_id
WHERE s.component_id='base:sqlite3' AND s.name LIKE 'sqlite3_prepare%'
ORDER BY s.name;

-- Counts distinguish metadata records, callable contracts and actual states.
SELECT p.status,count(*) AS records
FROM adapters__adapter_plans p
JOIN adapters__active a ON a.snapshot_id=p.snapshot_id
GROUP BY p.status ORDER BY records DESC;

-- Every use of a C type, preserving its component scope.
SELECT t.component_id,t.c_spelling,s.name,u.role,u.ordinal
FROM adapters__types t
JOIN adapters__active a ON a.snapshot_id=t.snapshot_id
JOIN adapters__type_uses u ON u.snapshot_id=t.snapshot_id AND u.type_key=t.type_key
JOIN adapters__symbols s ON s.snapshot_id=u.snapshot_id AND s.entry_id=u.entry_id
WHERE t.c_spelling LIKE '%size_t%'
ORDER BY t.component_id,s.name,u.role,u.ordinal;

-- ABI families and proposed LMX types are separate searchable columns.
SELECT p.abi_family,p.abi_kind,p.lmx_type,count(*) AS uses
FROM adapters__adapter_parameters p
JOIN adapters__active a ON a.snapshot_id=p.snapshot_id
GROUP BY p.abi_family,p.abi_kind,p.lmx_type ORDER BY uses DESC;

-- Graph projection keeps repeated names and cycles as separate ordered edges.
SELECT e.subject_key,e.ordinal,hex(e.name_bytes) AS exact_name,e.object_key
FROM adapters__edges e
JOIN adapters__active a ON a.snapshot_id=e.snapshot_id
WHERE e.record_kind='field'
ORDER BY e.subject_key,e.ordinal LIMIT 30;

-- Exact retained LMX source, never a reconstructed approximation.
SELECT f.path,b.sha256,length(b.bytes) AS source_bytes,b.bytes
FROM adapters__files f
JOIN adapters__active a ON a.snapshot_id=f.snapshot_id
JOIN adapters__blobs b ON b.sha256=f.sha256
WHERE f.path='bindings/base_sqlite3.lm3';
