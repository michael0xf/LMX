# Расписка Haiku: пакет 01 переноса тестов (tests/l2)

Request ID: SONNET-HAIKU-TESTMIG-20261129-01 и -02; правила: коммит 4aa4dc814.
База: коммит 2b3f59f0a. Ревизия описи: 31e3e0679736da06f5ab4618144bca9a74326c21.
Прогонов, сборок и коммитов не было. Пишет только dev/test_migration/haiku/.

## Карточки (cards.tsv)

- класс A (текст готов): 20
- класс B0 (корневой вход, группа B0): 0
- класс B (класс B): 32
- класс C (отрицательный тест): 8
- класс E (не зарегистрирован): 2

## Тексты партии (batches/01)

| путь в репозитории | SHA-256 исходника (база) | SHA-256 текста | правок |
| --- | --- | --- | ---: |
| tests/l2/cdoor/c_call_one_actual_root.lm2 | 6a4d273282643f259bfe8cc5004ee6df10fa6198f70510cc59eba3709b33c770 | acf1d5cc5098e617749198c60759721061985f32310b0ec4d087428c982fce52 | 14 |
| tests/l2/cdoor/c_call_one_actual.lm2 | d4f76f553025af9010b83831e897b5c7b7d9029b9a7fb9d122f8ce7f3a81d498 | 109be494c2e3f4af7ce84af01d719f47056631636dc466ff2670cce1a63b19c1 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_values.lm2 | c26ec45a15fbc166a88f03b2a38ee9ed9a2cfe5c5b7039d5a28f2f11cb30e31a | 7fda03f62f22254bf74568ed104de136e8c9518ccdab22f8f0380408d8301bdc | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os_twins/sub_call_unit.lm2 | 21ed499f290fe8196cd9dc138e3b3ccb5ec85c9ea459c9042857838c266c267b | 9035fbdf1b9f2725f7ceabe0cf9d5128e91aff67029703d524f13b3585fde9d1 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_select_only.lm2 | 8cdeea782f9e161637448f10f3266b3b95d188166907a25be89c4785e839fd62 | 0322252a50b9d19d4da26a437eefc5ce0d67b52156bc3c45d7c1c6fa3c13b634 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_walk_values.lm2 | 29f62fd6775c852ac276f8886aa1812d30a16487dade963a4c190abf29c5eecb | 4f5117fdd8afbbf4ddf3a4dc3676c7c655fc4c8d0065f615e2e83bbd3096e77b | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | dc61380145e112d5585cd50e5c2fb068312dd965b452f9e94e9b01c0a4bbc82c | d657f1847720ec98c4597cea017aca88e9b55bf480c5e37c10af2df612dc63e6 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_mixed_refused.lm2 | 5492a2183ededde630f1884f282556d5ddf0dfe131cb9c2b309fe58ffe73c3da | 8005ce4f97cfda8ee2e6ed27a262eb9446618943b056a4edf6c0f94b3b10bafc | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_reference_refused.lm2 | 3ea46145ee7bb4ae5b660a04a8bf5e9e849874e513fc3ff1507126f36f74ab22 | f61b9ae009bcfde5f6a4a6eae2221ea44477780467b8c89d11f105ad5d851310 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_unknown_name_refused.lm2 | ee746e95e9645e9293227edf5afe8bdd11cbb6b00916f85258e12a4373e422da | 6e9c09645b614aa51ac596908464d0d5edd58862f02810189482b175797d785f | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_branch_head_refused.lm2 | 3d3847c76305f4d75d75ad4e92ef993d07b5c68542c15cb007cf2ae152b834a4 | 3b21dfff06da714502c248ec6bafc726147095eb57789b7c9263d6a730a5fa19 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_branch_twice_refused.lm2 | 3688ec955c74f2c7706cfb516bd5d80551582735586e0665bdab70531790097a | b06f428c2364557608dfc93d7b4e3783619169f7c5c708b89c1cd41a6d352203 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_implements_refused.lm2 | d8385b3564b531fac8dd80ce7788c69f0ee439eba626c31c590877e801776f2b | 69f153906dd023a2a11f0e3a614d41b990e54290e9cca75982fec0afbdc50dab | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_second_block_refused.lm2 | f3d8af224718b15035d8d1b12d90542a195a3c8c75af2ebaa98f8cba11eab74e | fa08faa8eae86a322c0458d95461cd6e4b8253dccebd8568921ffdcf4ac737cc | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_unselected_invalid.lm2 | bffcbedb4223657c9ed6be0d5cac2e113d8d431dc16858515bb06cc4d08dfcc4 | c56df26439683a9b3697a52a82ff543572873eb5e4b5058fda3bb3148447cf65 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_implements.lm2 | 710de9931428d446ad0b734bf272ff022b6b378fc5a1362b2ead1830f3a8e678 | 31fb9e4573efb534e2fc5789eb2e71d3659460861a41426b308e7111e6fb36b8 | партия 02 (make_b2_texts.py) |
| tests/l2/os/os_signatures_differ.lm2 | 4a0fbe06eb3ca40b0b586d627fc95fc680c806ca6b2cf711d4eaed76f0b71e55 | 0b9b4291c22cd1f88b766114e84ee718e89b4917474e1d4e3c780ba34913185a | партия 02 (make_b2_texts.py) |
| tests/l2/os/os_throws.lm2 | bbff78b9568d42bacaed54fc66a36607e0bfcbcaf20fcfe4dc8a71411e99808e | b76b743ae33bf41f9542e4f0bffebfb868a90db72a5769343990bf65064bbcf9 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/sub_call_os.lm2 | b1248c1c8663e369f93c9a829e5d6c55ee4493ca0327fb03028f8a834515a53c | 04817366dab99b939e636e3c0438057de10c3a0d7ff93e784d5102585bdb4068 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/hidden_input_os.lm2 | a6d860a93b883b8b6586ae16d110200c7f0b7728f75fa4a02a8ab265d4b6e212 | fde50a602df7f1d581bcbd1edcf0430a421fb6e8ce99084e5d93b40f25c81324 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/hidden_input_unit.lm2 | 46f7f68860a1086d317c9b76c976e5c71e063e8ab230041c0d9098497610c255 | 4916a6e669d678c55643d779ee913edea0b101342eb271b3b4a0e3e263f9b3ed | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/recursion_os.lm2 | b9c1cf45d90746b94163f3691796bd7070e085865f6494111ab3ad74ee4b27d7 | 587a5b4738df1210438ed5b1fa41be4261b8c7ebbffb5def1e55c43d38a30fbb | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/recursion_unit.lm2 | 41342a758d4880c07eae0a85762c119b749215bb9e8a6c818163f6a7db60d7bf | 5656cb33f1b8f0cb70e87bab46f8d699517f7903ceebd09e42b6d5452987438f | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/root_path_read_os.lm2 | 8ceb5dc7a1bcc31b78d7ac090d45ea03c8b1383c51b4adee2691ec376ab7c63e | b4aaee872166b3aee0b14e01cf439c7cebbe4b7a874efd895b0a149442b37cb3 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/root_path_read_unit.lm2 | dbd9fec62388108756664f2cb71fa11439754dc895c9b5f63fd9851396da9fb5 | 09ffef62a40d9422bed50173908cf592b2a6bd920a7560e01e150f7c03474a04 | партия 02 (make_b2_texts.py) |
| tests/l2/suite/entry_large.lm2 | 4ce9a2230837f04320a8c2a0c601c14090519c6e1c3bbd53aa3d35022d54a903 | 58fdcaa2f425c61590fa67919c56d83785602179780a804b184456b3e1341d58 | партия 02 (make_b2_texts.py) |
| tests/l2/suite/entry_negative.lm2 | f6fc21f4f314a4b1581ede4251107723529fe9daec9de27e96c463299e4c6f0f | ecdffc644c7066a38ff3a54ba226686307cfb792e6ac3288c2711d8b0bb7cbaf | партия 02 (make_b2_texts.py) |
| tests/l2/os/os_duplicate_refused.lm2 | d6f88368f9aa20cef8237954788da27c95658748708dbfac4c5986d891d1f716 | 7960768c570f0310c23309296b379fa40dc4bd387e614792eeea3670ddc70571 | партия 02 (make_b2_texts.py) |

## Пары части 6 (batches/06/selfbuild/tests/, сведённые пары)

| путь | SHA-256 текста |
| --- | --- |
| selfbuild/tests/bits/bit_values.lm2 | 26ff3f18a2ec31bcf0f3b6c974ddb352111b72d99fd206b0e43068a4c87d6449 |
| selfbuild/tests/cdoor/c_call_one_actual.lm2 | 109be494c2e3f4af7ce84af01d719f47056631636dc466ff2670cce1a63b19c1 |
| selfbuild/tests/os/os_select_only.lm2 | 0322252a50b9d19d4da26a437eefc5ce0d67b52156bc3c45d7c1c6fa3c13b634 |
| selfbuild/tests/os_twins/sub_call_unit.lm2 | 9035fbdf1b9f2725f7ceabe0cf9d5128e91aff67029703d524f13b3585fde9d1 |
| selfbuild/tests/os/os_walk_values.lm2 | 70311f2da0a4d3bcc50a1ad59df9ab69a091730f9f4afe1f1aa169b1e018de7a |
| selfbuild/tests/bits/bit_mixed_refused.lm2 | 8005ce4f97cfda8ee2e6ed27a262eb9446618943b056a4edf6c0f94b3b10bafc |
| selfbuild/tests/bits/bit_reference_refused.lm2 | f61b9ae009bcfde5f6a4a6eae2221ea44477780467b8c89d11f105ad5d851310 |
| selfbuild/tests/os/os_unknown_name_refused.lm2 | 6e9c09645b614aa51ac596908464d0d5edd58862f02810189482b175797d785f |
| selfbuild/tests/os/os_branch_head_refused.lm2 | 3b21dfff06da714502c248ec6bafc726147095eb57789b7c9263d6a730a5fa19 |
| selfbuild/tests/os/os_branch_twice_refused.lm2 | b06f428c2364557608dfc93d7b4e3783619169f7c5c708b89c1cd41a6d352203 |
| selfbuild/tests/os/os_implements_refused.lm2 | 69f153906dd023a2a11f0e3a614d41b990e54290e9cca75982fec0afbdc50dab |
| selfbuild/tests/os/os_second_block_refused.lm2 | fa08faa8eae86a322c0458d95461cd6e4b8253dccebd8568921ffdcf4ac737cc |
| selfbuild/tests/os/os_unselected_invalid.lm2 | c56df26439683a9b3697a52a82ff543572873eb5e4b5058fda3bb3148447cf65 |
| selfbuild/tests/os/os_implements.lm2 | 31fb9e4573efb534e2fc5789eb2e71d3659460861a41426b308e7111e6fb36b8 |
| selfbuild/tests/os/os_signatures_differ.lm2 | 0b9b4291c22cd1f88b766114e84ee718e89b4917474e1d4e3c780ba34913185a |
| selfbuild/tests/os/os_throws.lm2 | b76b743ae33bf41f9542e4f0bffebfb868a90db72a5769343990bf65064bbcf9 |
| selfbuild/tests/os_twins/sub_call_os.lm2 | 04817366dab99b939e636e3c0438057de10c3a0d7ff93e784d5102585bdb4068 |
| selfbuild/tests/os_twins/hidden_input_os.lm2 | fde50a602df7f1d581bcbd1edcf0430a421fb6e8ce99084e5d93b40f25c81324 |
| selfbuild/tests/os_twins/hidden_input_unit.lm2 | 4916a6e669d678c55643d779ee913edea0b101342eb271b3b4a0e3e263f9b3ed |
| selfbuild/tests/os_twins/recursion_os.lm2 | 587a5b4738df1210438ed5b1fa41be4261b8c7ebbffb5def1e55c43d38a30fbb |
| selfbuild/tests/os_twins/recursion_unit.lm2 | 5656cb33f1b8f0cb70e87bab46f8d699517f7903ceebd09e42b6d5452987438f |
| selfbuild/tests/suite/entry_large.lm2 | 58fdcaa2f425c61590fa67919c56d83785602179780a804b184456b3e1341d58 |
| selfbuild/tests/suite/entry_negative.lm2 | ecdffc644c7066a38ff3a54ba226686307cfb792e6ac3288c2711d8b0bb7cbaf |

## Файлы расписки

- cards.tsv: 8b438008a297c2ff6a3cfea55e863435ef6249234692dbf4ad7d6d646f8c7d07
- predef-consumers.tsv: 9024aceb427a07e64bd5cae9d76f28cc8d8001a2ec496cc888b209b88d885daf
- consumers.md: 29fc4ca93c44cc243ddc76d55163a9accc3afff5635c98f55fe5a9928080ca72
- questions.md: 9375b2e4762b437583dd6d129fbc812937f093a813c31cbb62459f39e29dc6d9
- make_batch01.py: 03d0be16a0d3eeff320bb48847c6782a41f12986d1c47bac7e685b747e1570d1
- make_b0_texts.py: 06cd3a6c57ac63c13f447e01dbfc89fa819a8af6774fd7aaae9c28774308e091
- make_c_texts.py: 594ca87ebf061fc8b48c11de46bc4330ea4784cc05f379f0037a8071c2c3e3c9
- make_c2_texts.py: 1054a6bb3456c223adeaa7afa083037904ba63057074e432d39e486f3faf7230
- make_b2_texts.py: 5a5fb5f6d47b39f2aab5c8dcff41e9ec3c3c14c28bb1a6250135ce92b60242f9
- make_selfbuild_walk.py: 8b0e1946f09a901496c218389412bfdb56f8cf92a08ec8c2ff150e16e816014e
- walk_predef.py: 3f18305286579cd5ad05421b8a2de9f91e0791480ed5498ef62e9aa045db4280
- reach-predef.tsv: fb4e108051721adb314187bbea7b7aa7a421baa2adbd2bd5a67fea4224767e33
- reach-predef-summary.txt: 74bfcac5f8d26a1eca392057167c1b79ea0ce52fb1323c631f84013b8f51c2c7
- pairs06.py: a4f21b8e2738580feedf62bf72f6f924efc30251f1d4d227ed87d20404e3ac86
- pairs-06.md: 8868f8548f729162e2771b154200637bfe61fb32194f4845f86f865031dcbac6

Строк predef в l2src/tests из деревьев: 118 (файл predef-consumers.tsv).
