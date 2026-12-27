
#define mixa_op_offset(t,i) ((t)[i].offset)
#define mixa_op_size(t,i) ((t)[i].length)
#define mixa_count(s) ((s)->selected_count)
#define mixa_path(s,i) ((s)->selected[i])
#define mixa_exc_count(s) ((s)->exc_count)
#define mixa_exc_path(s,i) ((s)->exc_paths[i])
#define mixa_exc_from(s,i) ((s)->exc_from[i])
