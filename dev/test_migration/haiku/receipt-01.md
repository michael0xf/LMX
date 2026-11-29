# Расписка Haiku: пакет 01 переноса тестов (tests/l2)

Request ID: SONNET-HAIKU-TESTMIG-20261129-01 и -02; правила: коммит 4aa4dc814.
База: коммит 2b3f59f0a. Ревизия описи: 31e3e0679736da06f5ab4618144bca9a74326c21.
Прогонов, сборок и коммитов не было. Пишет только dev/test_migration/haiku/.

## Карточки (cards.tsv)

- класс A (текст готов): 19
- класс B0 (корневой вход, группа B0): 0
- класс B (класс B): 33
- класс C (отрицательный тест): 8
- класс E (не зарегистрирован): 2

## Тексты партии (batches/01)

| путь в репозитории | SHA-256 исходника (база) | SHA-256 текста | правок |
| --- | --- | --- | ---: |
| tests/l2/cdoor/c_call_one_actual_root.lm2 | 6a4d273282643f259bfe8cc5004ee6df10fa6198f70510cc59eba3709b33c770 | acf1d5cc5098e617749198c60759721061985f32310b0ec4d087428c982fce52 | 14 |
| tests/l2/cdoor/c_call_one_actual.lm2 | d4f76f553025af9010b83831e897b5c7b7d9029b9a7fb9d122f8ce7f3a81d498 | ecdb84f288739fb9cd7dcc0f7907f1b0aec45bda562250124475276aea504f96 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_values.lm2 | c26ec45a15fbc166a88f03b2a38ee9ed9a2cfe5c5b7039d5a28f2f11cb30e31a | 4f647e6bf6b7ab31e35420cdf9341050eef3f57ee655ed52d6cac293b7afcb77 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os_twins/sub_call_unit.lm2 | 21ed499f290fe8196cd9dc138e3b3ccb5ec85c9ea459c9042857838c266c267b | 62fad40104669b0385c3ed975958f7f7dc6bef1e482948a065bb3f5a8fa53478 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_select_only.lm2 | 8cdeea782f9e161637448f10f3266b3b95d188166907a25be89c4785e839fd62 | c5bb6c2dc869f2a201879a7f6d80227079c02f87e6c5c9ad430205c779876f42 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_walk_values.lm2 | 29f62fd6775c852ac276f8886aa1812d30a16487dade963a4c190abf29c5eecb | 69f286de72ea9109f1b2c3f057257ba9cb0a3b628786857d9e045067256cae73 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | dc61380145e112d5585cd50e5c2fb068312dd965b452f9e94e9b01c0a4bbc82c | cf522bc4d0df5a5f8f35ac0c992a4e15af22dbaa95e73d2319f19bfd34281d4c | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_mixed_refused.lm2 | 5492a2183ededde630f1884f282556d5ddf0dfe131cb9c2b309fe58ffe73c3da | a128778e82e9abc12e8ec7554405a62480cc94bc41034a29a7bb3dc46604a42f | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/bits/bit_reference_refused.lm2 | 3ea46145ee7bb4ae5b660a04a8bf5e9e849874e513fc3ff1507126f36f74ab22 | 47da43af67ee576af1f7323f6805f1a557b3cb3f335b08e0a4ac7fa9b7e4fb5b | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_unknown_name_refused.lm2 | ee746e95e9645e9293227edf5afe8bdd11cbb6b00916f85258e12a4373e422da | afd5ccd217583c7380af553194d19f86cd9c9845d0409d8e48a16f28c9647720 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_branch_head_refused.lm2 | 3d3847c76305f4d75d75ad4e92ef993d07b5c68542c15cb007cf2ae152b834a4 | 9402810699e80914325ba026eac2478e80293e7bca72cd8674e1c46ef5891b12 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_branch_twice_refused.lm2 | 3688ec955c74f2c7706cfb516bd5d80551582735586e0665bdab70531790097a | afd6cba3e4a12761195dfc392c868f1dd86561ea7e32167c31b13fbcf68352a7 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_implements_refused.lm2 | d8385b3564b531fac8dd80ce7788c69f0ee439eba626c31c590877e801776f2b | a14ef5b86c01516894c6e6a84a67321b86797a7f5132c9999869d343b93380b5 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_second_block_refused.lm2 | f3d8af224718b15035d8d1b12d90542a195a3c8c75af2ebaa98f8cba11eab74e | 7baf09d20a449003e1cf2310835b2003cf34e5f1fcb06a2276f21d82cb625c65 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_unselected_invalid.lm2 | bffcbedb4223657c9ed6be0d5cac2e113d8d431dc16858515bb06cc4d08dfcc4 | bf06a514c57d9c922cf640c2036e6ffabf3f1564a17ecb56c72aaa1bf3b432a3 | правка по правилу 9 (make_b0_texts.py) |
| tests/l2/os/os_implements.lm2 | 710de9931428d446ad0b734bf272ff022b6b378fc5a1362b2ead1830f3a8e678 | 5bfb28f001939d471e8aca094550784636470bc586844b2eb82665f579f17c15 | партия 02 (make_b2_texts.py) |
| tests/l2/os/os_signatures_differ.lm2 | 4a0fbe06eb3ca40b0b586d627fc95fc680c806ca6b2cf711d4eaed76f0b71e55 | 82558365dadb91b3ac51af1dc43b92e40113f6ec93c08640cf7a4e31e1de5914 | партия 02 (make_b2_texts.py) |
| tests/l2/os/os_throws.lm2 | bbff78b9568d42bacaed54fc66a36607e0bfcbcaf20fcfe4dc8a71411e99808e | 56dad7d4845f3648d3d1763d6b5e69e4ec8e28967ed0d5b77852eea7e2747f6a | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/sub_call_os.lm2 | b1248c1c8663e369f93c9a829e5d6c55ee4493ca0327fb03028f8a834515a53c | 6b0da52b2e1e91807a9b9a73649790ee926e290ac973d15fd3f979a4eb7b1dc9 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/hidden_input_os.lm2 | a6d860a93b883b8b6586ae16d110200c7f0b7728f75fa4a02a8ab265d4b6e212 | 72fd5953dbd7c24a9c705fee982127aa103ecffdbf2032af35e2f48dae16e69c | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/hidden_input_unit.lm2 | 46f7f68860a1086d317c9b76c976e5c71e063e8ab230041c0d9098497610c255 | 8360dcaf9f433aa68fcf3ad322044c3ac00592b7f9ff3b692bdc6d30bb7b2abe | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/recursion_os.lm2 | b9c1cf45d90746b94163f3691796bd7070e085865f6494111ab3ad74ee4b27d7 | 9247dcb06f2affbf04afcd8a819ba2277d8f46e495d33c6eb982f3af4dd3fb79 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/recursion_unit.lm2 | 41342a758d4880c07eae0a85762c119b749215bb9e8a6c818163f6a7db60d7bf | 72e1c1257eeddc36e006620aaa92955b8cf97c7d95cc85ee997cd006e02740af | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/root_path_read_os.lm2 | 8ceb5dc7a1bcc31b78d7ac090d45ea03c8b1383c51b4adee2691ec376ab7c63e | b5e94e7d7e9ae245333b8d1ca69b0a664aa45109ea7efcbc5f1e729877b81860 | партия 02 (make_b2_texts.py) |
| tests/l2/os_twins/root_path_read_unit.lm2 | dbd9fec62388108756664f2cb71fa11439754dc895c9b5f63fd9851396da9fb5 | 863cc1a778e3454424ae17b2204faf0d306daec03cbc410490fd8d561dcf0254 | партия 02 (make_b2_texts.py) |
| tests/l2/suite/entry_large.lm2 | 4ce9a2230837f04320a8c2a0c601c14090519c6e1c3bbd53aa3d35022d54a903 | 7d130a16b85631601c240b2628ad7115c95deb4926fa98f02e414fe20bd43cea | партия 02 (make_b2_texts.py) |
| tests/l2/suite/entry_negative.lm2 | f6fc21f4f314a4b1581ede4251107723529fe9daec9de27e96c463299e4c6f0f | 099bcabdb69d66c5743546fdeb4791e2f7bc7b74c619554079b09ec908fd8981 | партия 02 (make_b2_texts.py) |
| tests/l2/os/os_duplicate_refused.lm2 | d6f88368f9aa20cef8237954788da27c95658748708dbfac4c5986d891d1f716 | 613641682fcfe27a40b9ac07073c94b9df013ebecef9f607e5c2693ca8dd2c0e | партия 02 (make_b2_texts.py) |

## Пары части 6 (batches/06/selfbuild/tests/, сведённые пары)

| путь | SHA-256 текста |
| --- | --- |
| selfbuild/tests/bits/bit_values.lm2 | b2e0893618b886556224005ae50c5c8ac474176d14c968edcf1c0f3497873100 |
| selfbuild/tests/cdoor/c_call_one_actual.lm2 | ecdb84f288739fb9cd7dcc0f7907f1b0aec45bda562250124475276aea504f96 |
| selfbuild/tests/os/os_select_only.lm2 | c5bb6c2dc869f2a201879a7f6d80227079c02f87e6c5c9ad430205c779876f42 |
| selfbuild/tests/os_twins/sub_call_unit.lm2 | 62fad40104669b0385c3ed975958f7f7dc6bef1e482948a065bb3f5a8fa53478 |
| selfbuild/tests/os/os_walk_values.lm2 | ac3c18c23afae7116192d3e552f4c41e87cd6eb890965d7696b76e84b6c451f7 |
| selfbuild/tests/bits/bit_mixed_refused.lm2 | a128778e82e9abc12e8ec7554405a62480cc94bc41034a29a7bb3dc46604a42f |
| selfbuild/tests/bits/bit_reference_refused.lm2 | 47da43af67ee576af1f7323f6805f1a557b3cb3f335b08e0a4ac7fa9b7e4fb5b |
| selfbuild/tests/os/os_unknown_name_refused.lm2 | afd5ccd217583c7380af553194d19f86cd9c9845d0409d8e48a16f28c9647720 |
| selfbuild/tests/os/os_branch_head_refused.lm2 | 9402810699e80914325ba026eac2478e80293e7bca72cd8674e1c46ef5891b12 |
| selfbuild/tests/os/os_branch_twice_refused.lm2 | afd6cba3e4a12761195dfc392c868f1dd86561ea7e32167c31b13fbcf68352a7 |
| selfbuild/tests/os/os_implements_refused.lm2 | a14ef5b86c01516894c6e6a84a67321b86797a7f5132c9999869d343b93380b5 |
| selfbuild/tests/os/os_second_block_refused.lm2 | 7baf09d20a449003e1cf2310835b2003cf34e5f1fcb06a2276f21d82cb625c65 |
| selfbuild/tests/os/os_unselected_invalid.lm2 | bf06a514c57d9c922cf640c2036e6ffabf3f1564a17ecb56c72aaa1bf3b432a3 |
| selfbuild/tests/os/os_implements.lm2 | 5bfb28f001939d471e8aca094550784636470bc586844b2eb82665f579f17c15 |
| selfbuild/tests/os/os_signatures_differ.lm2 | 82558365dadb91b3ac51af1dc43b92e40113f6ec93c08640cf7a4e31e1de5914 |
| selfbuild/tests/os/os_throws.lm2 | 56dad7d4845f3648d3d1763d6b5e69e4ec8e28967ed0d5b77852eea7e2747f6a |
| selfbuild/tests/os_twins/sub_call_os.lm2 | 6b0da52b2e1e91807a9b9a73649790ee926e290ac973d15fd3f979a4eb7b1dc9 |
| selfbuild/tests/os_twins/hidden_input_os.lm2 | 72fd5953dbd7c24a9c705fee982127aa103ecffdbf2032af35e2f48dae16e69c |
| selfbuild/tests/os_twins/hidden_input_unit.lm2 | 8360dcaf9f433aa68fcf3ad322044c3ac00592b7f9ff3b692bdc6d30bb7b2abe |
| selfbuild/tests/os_twins/recursion_os.lm2 | 9247dcb06f2affbf04afcd8a819ba2277d8f46e495d33c6eb982f3af4dd3fb79 |
| selfbuild/tests/os_twins/recursion_unit.lm2 | 72e1c1257eeddc36e006620aaa92955b8cf97c7d95cc85ee997cd006e02740af |
| selfbuild/tests/suite/entry_large.lm2 | 7d130a16b85631601c240b2628ad7115c95deb4926fa98f02e414fe20bd43cea |
| selfbuild/tests/suite/entry_negative.lm2 | 099bcabdb69d66c5743546fdeb4791e2f7bc7b74c619554079b09ec908fd8981 |

## Файлы расписки

- cards.tsv: 1bae0eaff7da61dd5be9a71921eb25794a0af662b7f59a6c9ee8fa3b4fa886b8
- predef-consumers.tsv: 9024aceb427a07e64bd5cae9d76f28cc8d8001a2ec496cc888b209b88d885daf
- consumers.md: 29fc4ca93c44cc243ddc76d55163a9accc3afff5635c98f55fe5a9928080ca72
- questions.md: b3b2ffe9f214dd72cafbb1784eaa77ed41597a51d071b46ae64b51ee9e8514df
- make_batch01.py: 2453f5e331ea9574fb05200ea4edf738dc90129089b32f5b26bca6c93042801b
- make_b0_texts.py: 06cd3a6c57ac63c13f447e01dbfc89fa819a8af6774fd7aaae9c28774308e091
- make_c_texts.py: 594ca87ebf061fc8b48c11de46bc4330ea4784cc05f379f0037a8071c2c3e3c9
- make_c2_texts.py: 1054a6bb3456c223adeaa7afa083037904ba63057074e432d39e486f3faf7230
- make_b2_texts.py: 9cb8111aa94d836e5853190edb360ad22675c396a03360695a47bea2a3bba2db
- make_selfbuild_walk.py: 8b0e1946f09a901496c218389412bfdb56f8cf92a08ec8c2ff150e16e816014e
- walk_predef.py: 3f18305286579cd5ad05421b8a2de9f91e0791480ed5498ef62e9aa045db4280
- reach-predef.tsv: fb4e108051721adb314187bbea7b7aa7a421baa2adbd2bd5a67fea4224767e33
- reach-predef-summary.txt: 74bfcac5f8d26a1eca392057167c1b79ea0ce52fb1323c631f84013b8f51c2c7
- pairs06.py: a0b761363990c8bda4ddca0b963666a2dc6eba6d91ebef8d5edfca89739b5e34
- pairs-06.md: 0e7517fea63c3fe06d0ccd66dafb661b44bc739d02e9878fb1a1d5a4111df8fe

Строк predef в l2src/tests из деревьев: 118 (файл predef-consumers.tsv).
