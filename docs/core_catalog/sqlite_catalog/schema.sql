-- LMX SQLite catalogue v1. Tokens are replaced ONLY by quoted identifiers.
-- Values are always bound parameters. SQL INTEGER/REAL are search projections;
-- exact language/type/source encodings are BLOBs or complete JSON projections.
CREATE TABLE {{meta}} (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE {{snapshot}} (
  snapshot_id TEXT PRIMARY KEY CHECK(length(snapshot_id)>0),
  owner_key TEXT NOT NULL CHECK(length(owner_key)>0),
  source_mode TEXT NOT NULL CHECK(source_mode IN ('runtime-graph','lmx-catalog-metadata')),
  graph_lmx BLOB,
  coverage_json TEXT NOT NULL,
  source_digest TEXT NOT NULL,
  created_utc TEXT NOT NULL,
  CHECK(source_mode <> 'runtime-graph' OR graph_lmx IS NOT NULL)
);
CREATE TABLE {{active}} (
  singleton INTEGER PRIMARY KEY CHECK(singleton=1),
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id)
);
CREATE TABLE {{blobs}} (sha256 TEXT PRIMARY KEY, bytes BLOB NOT NULL);
CREATE TABLE {{files}} (
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id) ON DELETE CASCADE,
  path TEXT NOT NULL,
  sha256 TEXT NOT NULL REFERENCES {{blobs}}(sha256),
  role TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,path)
);
CREATE TABLE {{facts}} (
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id) ON DELETE CASCADE,
  record_key TEXT NOT NULL,
  record_kind TEXT NOT NULL CHECK(record_kind IN
    ('node','field','relation','attribute','coverage','source','type','arena-table','snapshot','text')),
  subject_key TEXT NOT NULL,
  predicate TEXT NOT NULL,
  object_key TEXT,
  ordinal INTEGER CHECK(ordinal IS NULL OR ordinal>=0),
  name_bytes BLOB,
  type_lmx BLOB,
  value_lmx BLOB,
  evidence TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,record_key),
  CHECK(record_kind <> 'node' OR (subject_key=record_key AND object_key IS NULL)),
  CHECK(record_kind <> 'field' OR ordinal IS NOT NULL)
);
CREATE UNIQUE INDEX {{field_slot}} ON {{facts}}(snapshot_id,subject_key,ordinal)
  WHERE record_kind='field';
CREATE INDEX {{fact_object}} ON {{facts}}(snapshot_id,object_key,predicate);
CREATE VIEW {{nodes}} AS SELECT snapshot_id,record_key AS node_key,
  name_bytes,type_lmx,value_lmx,evidence FROM {{facts}} WHERE record_kind='node';
CREATE VIEW {{edges}} AS SELECT snapshot_id,record_key AS edge_key,record_kind,
  subject_key,predicate,object_key,ordinal,name_bytes,type_lmx,value_lmx,evidence
  FROM {{facts}} WHERE record_kind IN ('field','relation','arena-table');
CREATE TABLE {{components}} (
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id) ON DELETE CASCADE,
  component_id TEXT NOT NULL,
  metadata_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,component_id)
);
CREATE TABLE {{symbols}} (
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id) ON DELETE CASCADE,
  entry_id TEXT NOT NULL,
  component_id TEXT NOT NULL,
  name TEXT NOT NULL,
  classification TEXT NOT NULL,
  return_type TEXT,
  signature TEXT NOT NULL,
  package TEXT NOT NULL,
  callable INTEGER NOT NULL CHECK(callable IN (0,1)),
  status TEXT NOT NULL,
  entry_json TEXT NOT NULL,
  placement_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,entry_id),
  FOREIGN KEY(snapshot_id,component_id) REFERENCES {{components}}(snapshot_id,component_id)
);
CREATE INDEX {{symbol_name}} ON {{symbols}}(snapshot_id,name,component_id);
CREATE TABLE {{parameters}} (
  snapshot_id TEXT NOT NULL,
  entry_id TEXT NOT NULL,
  ordinal INTEGER NOT NULL CHECK(ordinal>=0),
  name TEXT NOT NULL,
  c_type TEXT,
  declaration TEXT,
  parameter_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,entry_id,ordinal),
  FOREIGN KEY(snapshot_id,entry_id) REFERENCES {{symbols}}(snapshot_id,entry_id) ON DELETE CASCADE
);
CREATE TABLE {{types}} (
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id) ON DELETE CASCADE,
  type_key TEXT NOT NULL,
  component_id TEXT NOT NULL,
  c_spelling TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,type_key),
  UNIQUE(snapshot_id,component_id,c_spelling)
);
CREATE TABLE {{type_uses}} (
  snapshot_id TEXT NOT NULL,
  entry_id TEXT NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('return','parameter')),
  ordinal INTEGER NOT NULL,
  type_key TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,entry_id,role,ordinal),
  FOREIGN KEY(snapshot_id,entry_id) REFERENCES {{symbols}}(snapshot_id,entry_id) ON DELETE CASCADE,
  FOREIGN KEY(snapshot_id,type_key) REFERENCES {{types}}(snapshot_id,type_key)
);
CREATE INDEX {{type_use_type}} ON {{type_uses}}(snapshot_id,type_key);
CREATE TABLE {{headers}} (
  snapshot_id TEXT NOT NULL REFERENCES {{snapshot}}(snapshot_id) ON DELETE CASCADE,
  ordinal INTEGER NOT NULL,
  component_id TEXT NOT NULL,
  path TEXT NOT NULL,
  sha256 TEXT NOT NULL,
  metadata_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,ordinal)
);
CREATE TABLE {{adapter_plans}} (
  snapshot_id TEXT NOT NULL,
  entry_id TEXT NOT NULL,
  status TEXT NOT NULL,
  c_gate TEXT NOT NULL,
  binding_path TEXT NOT NULL,
  core_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,entry_id),
  FOREIGN KEY(snapshot_id,entry_id) REFERENCES {{symbols}}(snapshot_id,entry_id) ON DELETE CASCADE
);
CREATE TABLE {{abi_descriptors}} (
  descriptor_key TEXT PRIMARY KEY,
  descriptor_json TEXT NOT NULL
);
CREATE TABLE {{adapter_parameters}} (
  snapshot_id TEXT NOT NULL,
  entry_id TEXT NOT NULL,
  role TEXT NOT NULL CHECK(role IN ('return','parameter')),
  ordinal INTEGER NOT NULL,
  c_type TEXT,
  lmx_type TEXT,
  abi_kind TEXT,
  abi_family TEXT,
  direction TEXT,
  abi_key TEXT NOT NULL REFERENCES {{abi_descriptors}}(descriptor_key),
  descriptor_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,entry_id,role,ordinal),
  FOREIGN KEY(snapshot_id,entry_id) REFERENCES {{adapter_plans}}(snapshot_id,entry_id) ON DELETE CASCADE
);
CREATE INDEX {{adapter_abi}} ON {{adapter_parameters}}(snapshot_id,abi_family,abi_kind);
