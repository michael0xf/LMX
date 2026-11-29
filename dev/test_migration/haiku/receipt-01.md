# Расписка Haiku: пакет 01 переноса тестов (tests/l2)

Request ID: SONNET-HAIKU-TESTMIG-20261129-01 и -02; правила: коммит 4aa4dc814.
База: коммит 2b3f59f0a. Ревизия описи: 31e3e0679736da06f5ab4618144bca9a74326c21.
Прогонов, сборок и коммитов не было. Пишет только dev/test_migration/haiku/.

## Карточки (cards.tsv)

- класс A (текст готов): 7
- класс B0 (корневой вход, группа B0): 5
- класс B (класс B): 2
- класс C (отрицательный тест): 4
- класс E (не зарегистрирован): 2

## Тексты партии (batches/01)

| путь в репозитории | SHA-256 исходника (база) | SHA-256 текста | правок |
| --- | --- | --- | ---: |
| tests/l2/cdoor/c_call_one_actual_root.lm2 | 6a4d273282643f259bfe8cc5004ee6df10fa6198f70510cc59eba3709b33c770 | acf1d5cc5098e617749198c60759721061985f32310b0ec4d087428c982fce52 | 14 |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | dc61380145e112d5585cd50e5c2fb068312dd965b452f9e94e9b01c0a4bbc82c | 85e77c05ff11c4c6e4de74b94eacce1259932e5bcb1f77424d0a5c5c28fe4eef | 5 |
| tests/l2/cdoor/c_call_one_actual.lm2 | d4f76f553025af9010b83831e897b5c7b7d9029b9a7fb9d122f8ce7f3a81d498 | 109be494c2e3f4af7ce84af01d719f47056631636dc466ff2670cce1a63b19c1 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_values.lm2 | c26ec45a15fbc166a88f03b2a38ee9ed9a2cfe5c5b7039d5a28f2f11cb30e31a | 7fda03f62f22254bf74568ed104de136e8c9518ccdab22f8f0380408d8301bdc | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os_twins/sub_call_unit.lm2 | 21ed499f290fe8196cd9dc138e3b3ccb5ec85c9ea459c9042857838c266c267b | 9035fbdf1b9f2725f7ceabe0cf9d5128e91aff67029703d524f13b3585fde9d1 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_select_only.lm2 | 8cdeea782f9e161637448f10f3266b3b95d188166907a25be89c4785e839fd62 | 0322252a50b9d19d4da26a437eefc5ce0d67b52156bc3c45d7c1c6fa3c13b634 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_walk_values.lm2 | 29f62fd6775c852ac276f8886aa1812d30a16487dade963a4c190abf29c5eecb | 4f5117fdd8afbbf4ddf3a4dc3676c7c655fc4c8d0065f615e2e83bbd3096e77b | правка по правилу 9 (make_b0_texts.py) |

## Пары части 6 (batches/06/selfbuild/tests/, сведённые пары)

| путь | SHA-256 текста |
| --- | --- |
| selfbuild/tests/bits/bit_values.lm2 | 26ff3f18a2ec31bcf0f3b6c974ddb352111b72d99fd206b0e43068a4c87d6449 |
| selfbuild/tests/cdoor/c_call_one_actual.lm2 | 109be494c2e3f4af7ce84af01d719f47056631636dc466ff2670cce1a63b19c1 |
| selfbuild/tests/os/os_select_only.lm2 | 0322252a50b9d19d4da26a437eefc5ce0d67b52156bc3c45d7c1c6fa3c13b634 |
| selfbuild/tests/os_twins/sub_call_unit.lm2 | 9035fbdf1b9f2725f7ceabe0cf9d5128e91aff67029703d524f13b3585fde9d1 |

## Файлы расписки

- cards.tsv: fd21eae0abb18f99921d16c8b7772a63fb19d3b0c405f74fd583faf6a52fed27
- predef-consumers.tsv: 9024aceb427a07e64bd5cae9d76f28cc8d8001a2ec496cc888b209b88d885daf
- consumers.md: 29fc4ca93c44cc243ddc76d55163a9accc3afff5635c98f55fe5a9928080ca72
- questions.md: 480bf56a7e4d7d8ac61541c64df7ad5d5ab6916d3191c0b24e7711d8062cd460
- make_batch01.py: 2ffeca5c847887d66fdbf086d4ffba6b6938b7586c4f6288cdc67728636dc1fb
- make_b0_texts.py: 423486e9af67adf5defac92bbbe646b4aae0765058aec25288fcd9324b99f394
- walk_predef.py: 3f18305286579cd5ad05421b8a2de9f91e0791480ed5498ef62e9aa045db4280
- reach-predef.tsv: fb4e108051721adb314187bbea7b7aa7a421baa2adbd2bd5a67fea4224767e33
- reach-predef-summary.txt: 74bfcac5f8d26a1eca392057167c1b79ea0ce52fb1323c631f84013b8f51c2c7
- pairs06.py: 0499581c66e07ad2c8d4a719ab2788c446bbaa3a99a042cb0f275ea87c46beaa
- pairs-06.md: a4848089187d783424e18d9239e5d75da8901ba3353445779399684713be112f

Строк predef в l2src/tests из деревьев: 118 (файл predef-consumers.tsv).
