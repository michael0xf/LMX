-- A keyboard document at build time, not a claim about the whole Thread.
INSERT INTO lmx_catalogue(record_key,record_kind,predicate,name,value_text,evidence)
VALUES('@snapshot','snapshot','active','Commander.keys',lower(hex(randomblob(16))),'graph-observed');
INSERT INTO lmx_catalogue(record_key,record_kind,subject_key,predicate,value_text,evidence) VALUES
('meta:basis','attribute','@snapshot','basis','compile-input','written'),
('meta:compile','attribute','@snapshot','compile-token',(SELECT value_text FROM lmx_catalogue WHERE record_key='@snapshot'),'written'),
('meta:time','attribute','@snapshot','published-at',strftime('%Y-%m-%dT%H:%M:%fZ','now'),'written'),
('meta:root','attribute','@snapshot','graph-root-key','document','graph-observed'),
('coverage:graph','coverage','@snapshot','graph-topology','partial','graph-observed'),
('coverage:runtime','coverage','@snapshot','runtime-lmx','unavailable','not-analysed'),
('coverage:calls','coverage','@snapshot','call-targets','not-applicable','not-analysed'),
('coverage:effects','coverage','@snapshot','effects','not-applicable','not-analysed'),
('coverage:disk','coverage','@snapshot','disk-source','partial','written'),
('coverage:tests','coverage','@snapshot','tests','unavailable','not-analysed');
INSERT INTO lmx_catalogue(record_key,record_kind,subject_key,name,type_name,evidence)
VALUES ('document','node','document','keys','Document','graph-observed');
CREATE UNIQUE INDEX commander_keys ON lmx_catalogue(name) WHERE record_kind='node' AND type_name='HelpArticle';
