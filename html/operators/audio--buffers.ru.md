# Буферы и источники данных

Буферы и источники данных — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Группа: `audio`.

Источник данных предоставляет PCM через общий интерфейс чтения и позиционирования. Обычный буфер хранит готовые кадры, кольцевой буфер связывает производителя и потребителя, а менеджер ресурсов управляет загруженными и потоковыми источниками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_cute_sound.lm3) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-buffers"></a>
## Буферы и источники данных


<a id="family-audio-buffer"></a>
### Буферы PCM

- `audio\ma_paged_audio_buffer_read_pcm_frames`
- `audio\ma_audio_buffer_alloc_and_init`
- `audio\ma_audio_buffer_at_end`
- `audio\ma_audio_buffer_config_init`
- `audio\ma_audio_buffer_get_available_frames`
- `audio\ma_audio_buffer_get_cursor_in_pcm_frames`
- `audio\ma_audio_buffer_get_length_in_pcm_frames`
- `audio\ma_audio_buffer_init`
- `audio\ma_audio_buffer_init_copy`
- `audio\ma_audio_buffer_map`
- `audio\ma_audio_buffer_ref_at_end`
- `audio\ma_audio_buffer_ref_get_available_frames`
- `audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`
- `audio\ma_audio_buffer_ref_get_length_in_pcm_frames`
- `audio\ma_audio_buffer_ref_init`
- `audio\ma_audio_buffer_ref_map`
- `audio\ma_audio_buffer_ref_seek_to_pcm_frame`
- `audio\ma_audio_buffer_ref_set_data`
- `audio\ma_audio_buffer_ref_uninit`
- `audio\ma_audio_buffer_ref_unmap`
- `audio\ma_audio_buffer_seek_to_pcm_frame`
- `audio\ma_audio_buffer_uninit`
- `audio\ma_audio_buffer_uninit_and_free`
- `audio\ma_audio_buffer_unmap`
- `audio\ma_paged_audio_buffer_config_init`
- `audio\ma_paged_audio_buffer_data_allocate_and_append_page`
- `audio\ma_paged_audio_buffer_data_allocate_page`
- `audio\ma_paged_audio_buffer_data_append_page`
- `audio\ma_paged_audio_buffer_data_free_page`
- `audio\ma_paged_audio_buffer_data_get_head`
- `audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`
- `audio\ma_paged_audio_buffer_data_get_tail`
- `audio\ma_paged_audio_buffer_data_init`
- `audio\ma_paged_audio_buffer_data_uninit`
- `audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`
- `audio\ma_paged_audio_buffer_get_length_in_pcm_frames`
- `audio\ma_paged_audio_buffer_init`
- `audio\ma_paged_audio_buffer_seek_to_pcm_frame`
- `audio\ma_paged_audio_buffer_uninit`


<a id="family-audio-memory"></a>
### Память

- `audio\cs_free_audio_source`


<a id="family-audio-buffer-size"></a>
### Размеры и длительность буферов

- `audio\ma_calculate_buffer_size_in_frames_from_descriptor`
- `audio\ma_calculate_buffer_size_in_frames_from_milliseconds`
- `audio\ma_calculate_buffer_size_in_milliseconds_from_frames`


<a id="family-audio-source"></a>
### Общий интерфейс источника

- `audio\ma_data_source_config_init`
- `audio\ma_data_source_get_current`
- `audio\ma_data_source_get_cursor_in_pcm_frames`
- `audio\ma_data_source_get_cursor_in_seconds`
- `audio\ma_data_source_get_data_format`
- `audio\ma_data_source_get_length_in_pcm_frames`
- `audio\ma_data_source_get_length_in_seconds`
- `audio\ma_data_source_get_loop_point_in_pcm_frames`
- `audio\ma_data_source_get_next`
- `audio\ma_data_source_get_next_callback`
- `audio\ma_data_source_get_range_in_pcm_frames`
- `audio\ma_data_source_init`
- `audio\ma_data_source_is_looping`
- `audio\ma_data_source_node_config_init`
- `audio\ma_data_source_node_init`
- `audio\ma_data_source_node_is_looping`
- `audio\ma_data_source_node_set_looping`
- `audio\ma_data_source_node_uninit`
- `audio\ma_data_source_seek_pcm_frames`
- `audio\ma_data_source_seek_seconds`
- `audio\ma_data_source_seek_to_pcm_frame`
- `audio\ma_data_source_seek_to_second`
- `audio\ma_data_source_set_current`
- `audio\ma_data_source_set_loop_point_in_pcm_frames`
- `audio\ma_data_source_set_looping`
- `audio\ma_data_source_set_next`
- `audio\ma_data_source_set_next_callback`
- `audio\ma_data_source_set_range_in_pcm_frames`
- `audio\ma_data_source_uninit`


<a id="family-audio-ring"></a>
### Кольцевые буферы

- `audio\ma_duplex_rb_init`
- `audio\ma_duplex_rb_uninit`
- `audio\ma_rb_acquire_read`
- `audio\ma_rb_acquire_write`
- `audio\ma_rb_available_read`
- `audio\ma_rb_available_write`
- `audio\ma_rb_commit_read`
- `audio\ma_rb_commit_write`
- `audio\ma_rb_get_subbuffer_offset`
- `audio\ma_rb_get_subbuffer_ptr`
- `audio\ma_rb_get_subbuffer_size`
- `audio\ma_rb_get_subbuffer_stride`
- `audio\ma_rb_init`
- `audio\ma_rb_init_ex`
- `audio\ma_rb_pointer_distance`
- `audio\ma_rb_reset`
- `audio\ma_rb_seek_read`
- `audio\ma_rb_seek_write`
- `audio\ma_rb_uninit`


<a id="family-audio-resource"></a>
### Управление ресурсами

- `audio\ma_resource_manager_config_init`
- `audio\ma_resource_manager_data_buffer_get_available_frames`
- `audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`
- `audio\ma_resource_manager_data_buffer_get_data_format`
- `audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`
- `audio\ma_resource_manager_data_buffer_init`
- `audio\ma_resource_manager_data_buffer_init_copy`
- `audio\ma_resource_manager_data_buffer_init_ex`
- `audio\ma_resource_manager_data_buffer_init_w`
- `audio\ma_resource_manager_data_buffer_is_looping`
- `audio\ma_resource_manager_data_buffer_result`
- `audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`
- `audio\ma_resource_manager_data_buffer_set_looping`
- `audio\ma_resource_manager_data_buffer_uninit`
- `audio\ma_resource_manager_data_source_config_init`
- `audio\ma_resource_manager_data_source_get_available_frames`
- `audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`
- `audio\ma_resource_manager_data_source_get_data_format`
- `audio\ma_resource_manager_data_source_get_length_in_pcm_frames`
- `audio\ma_resource_manager_data_source_init`
- `audio\ma_resource_manager_data_source_init_copy`
- `audio\ma_resource_manager_data_source_init_ex`
- `audio\ma_resource_manager_data_source_init_w`
- `audio\ma_resource_manager_data_source_is_looping`
- `audio\ma_resource_manager_data_source_result`
- `audio\ma_resource_manager_data_source_seek_to_pcm_frame`
- `audio\ma_resource_manager_data_source_set_looping`
- `audio\ma_resource_manager_data_source_uninit`
- `audio\ma_resource_manager_data_stream_get_available_frames`
- `audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`
- `audio\ma_resource_manager_data_stream_get_data_format`
- `audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`
- `audio\ma_resource_manager_data_stream_init`
- `audio\ma_resource_manager_data_stream_init_ex`
- `audio\ma_resource_manager_data_stream_init_w`
- `audio\ma_resource_manager_data_stream_is_looping`
- `audio\ma_resource_manager_data_stream_result`
- `audio\ma_resource_manager_data_stream_seek_to_pcm_frame`
- `audio\ma_resource_manager_data_stream_set_looping`
- `audio\ma_resource_manager_data_stream_uninit`
- `audio\ma_resource_manager_get_log`
- `audio\ma_resource_manager_init`
- `audio\ma_resource_manager_next_job`
- `audio\ma_resource_manager_pipeline_notifications_init`
- `audio\ma_resource_manager_post_job`
- `audio\ma_resource_manager_post_job_quit`
- `audio\ma_resource_manager_process_job`
- `audio\ma_resource_manager_process_next_job`
- `audio\ma_resource_manager_register_file`
- `audio\ma_resource_manager_register_file_w`
- `audio\ma_resource_manager_uninit`
- `audio\ma_resource_manager_unregister_data`
- `audio\ma_resource_manager_unregister_data_w`
- `audio\ma_resource_manager_unregister_file`
- `audio\ma_resource_manager_unregister_file_w`


[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
