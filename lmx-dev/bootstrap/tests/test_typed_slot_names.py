"""Source checks and a C graph-inspection probe; C execution is separate."""

from pathlib import Path
import re
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from runtime import STRUCTURAL_NAME_CORE_PRELUDE as CORE_PRELUDE, thread_local_declarations


DRIVER = r'''
#define REQUIRE(test) do { if (!(test)) { fprintf(stderr, "typed names invariant at %d\n", __LINE__); return 1; } } while (0)

/* Test-only inspection of a graph held by its owner, not execution lookup. */
static Lmx *inspect_name(LmContext *e, Lmx *owner, size_t index) {
    Lmx *row;
    for (row = e->structure_names; row; row = (Lmx *)row->storage[3]) {
        if (*(Lmx **)row->storage[0] == owner && *(size_t *)row->storage[1] == index)
            return (Lmx *)row->storage[2];
    }
    return NULL;
}

int main(void) {
    LmContext e;
    Lmx *root, *head, *square, *head2, *square2, *bad, *row, *before;
    LmNameSlot slot;
    LmNameHead completed;
    char *open, *tail;
    lm_context_init(&e);
    root = lm_structure(&e, e.structure_type, NULL, 2);
    head = lm_structure(&e, e.structure_type, NULL, 1);
    square = lm_structure(&e, e.structure_type, head, 1);
    head->storage[0] = square;
    square->storage[0] = lm_record(&e, e.name_type, 0, 1, NULL);
    open = lm_intern(&e, "[");
    tail = lm_intern(&e, "]@char");
    lm_name_at(&e, &head->storage[0], open);
    lm_name_at(&e, &square->storage[0], tail);
    slot = (LmNameSlot){root, 0, root->storage};
    completed = (LmNameHead){head, head->storage, 1};
    REQUIRE(inspect_name(&e, root, 0) == NULL);
    REQUIRE(lm_name_record_at(&e, slot, completed) == 0);
    REQUIRE(inspect_name(&e, root, 0) == head);
    REQUIRE(head->parent == NULL && head->length == 1 && head->storage[0] == square);
    REQUIRE(square->parent == head && square->length == 1);
    REQUIRE(e.names->length == 2);
    row = (Lmx *)e.names->storage[0];
    REQUIRE(*(void ***)row->storage[0] == &head->storage[0] && row->storage[1] == open);
    row = (Lmx *)e.names->storage[1];
    REQUIRE(*(void ***)row->storage[0] == &square->storage[0] && row->storage[1] == tail);
    head2 = lm_structure(&e, e.structure_type, NULL, 1);
    square2 = lm_structure(&e, e.structure_type, head2, 1);
    head2->storage[0] = square2;
    square2->storage[0] = lm_record(&e, e.name_type, 0, 1, NULL);
    lm_name_at(&e, &head2->storage[0], open);
    lm_name_at(&e, &square2->storage[0], tail);
    slot = (LmNameSlot){root, 1, root->storage};
    completed = (LmNameHead){head2, head2->storage, 1};
    REQUIRE(lm_name_record_at(&e, slot, completed) == 0);
    REQUIRE(inspect_name(&e, root, 1) == head2 && head != head2);
    before = e.structure_names;
    slot.index = 2;
    REQUIRE(lm_name_record_at(&e, slot, completed) != 0);
    slot.index = 1;
    slot.owner = NULL;
    REQUIRE(lm_name_record_at(&e, slot, completed) != 0);
    slot.owner = root;
    completed.ready = 0;
    REQUIRE(lm_name_record_at(&e, slot, completed) != 0);
    completed.ready = 1;
    completed.storage = NULL;
    REQUIRE(lm_name_record_at(&e, slot, completed) != 0);
    bad = lm_structure(&e, e.name_type, NULL, 0);
    completed = (LmNameHead){bad, bad->storage, 1};
    REQUIRE(lm_name_record_at(&e, slot, completed) != 0);
    REQUIRE(e.structure_names == before && inspect_name(&e, root, 0) == head);
    lm_context_destroy(&e);
    puts("typed graph NAME: PASS");
    return 0;
}
'''


def native_source():
    return CORE_PRELUDE + thread_local_declarations([]) + "\n" + DRIVER


# TODO(kernel-3): the historical native driver below needs the current address API.
@unittest.skip('PENDING_KERNEL3: replace removed structure_names/slot-name C drivers with the single value-address-to-name API and exact written heads; old results are not an oracle')
class TypedSlotNameSource(unittest.TestCase):
    def test_bind_is_explicit_and_publishes_complete_row(self):
        body = CORE_PRELUDE.split("static int lm_name_record_at(", 1)[1].split("\n}", 1)[0]
        self.assertIn("row->storage[2] = head.value;", body)
        self.assertLess(body.index("row->storage[2] = head.value;"), body.index("context->structure_names = row"))
        self.assertLess(body.index("row->storage[3] = context->structure_names;"), body.index("context->structure_names = row"))
        self.assertNotIn("for (", body)
        self.assertNotIn("(char *)name", body)

    def test_no_execution_name_reader_or_fork_capability(self):
        for identifier in ("lm_name_lookup", "LmNameProof", "root_owner", "name_generation"):
            self.assertNotIn(identifier, CORE_PRELUDE)
        self.assertIn("static Lmx *inspect_name(", DRIVER)
        self.assertNotIn("static Lmx *inspect_name(", CORE_PRELUDE)

    def test_rewind_clears_local_associations(self):
        body = CORE_PRELUDE.split("static void lm_context_rewind(", 1)[1].split("\n}", 1)[0]
        self.assertIn("context->structure_names = NULL;", body)
        self.assertIn("lm_name_at(&e, &head->storage[0], open);", DRIVER)
        self.assertIn("lm_name_at(&e, &square->storage[0], tail);", DRIVER)


if __name__ == "__main__":
    unittest.main()
