# coder: put the verified S3 rows into the tree: new pairs are copied, the pairs of adopted rows replace the old ones;
# then the input listing is extended by the new files and re-hashed for the changed ones. Nothing is deleted.
#   python -I s3_rows_to_tree.py
import hashlib
import io
import os
import shutil

REPO = 'C:/Nyasha_Planet/LMX/selfbuild'
K = 'C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/k2s3-01'
GRAPH = REPO + '/tests/graph'

NEW = {
    'rows-final': ['call_computed_single_ambiguity'],
    'rows-e': ['construction_path_choice', 'construction_redirect_current', 'construction_index_changed', 'call_code_statement',
               'call_chosen_target_held', 'call_code_from_call', 'call_args_from_call', 'construction_word_vs_named_path',
               'construction_path_ambiguity', 'call_in_fn'],
    'rows-e-main': ['call_args_positional', 'call_args_named', 'call_args_value', 'call_old_named_form_refused',
                    'call_old_triple_form_refused'],
    'rows-m1-final': ['call_point_own_and_parent', 'call_own_place_not_published', 'call_computed_line_parent_place',
                      'call_literal_line_parent_place', 'call_parent_place_missing_refused'],
}
REPLACED = {
    'rows-final': ['given_data_structure', 'var_copy_nesting', 'marks_const_supplied', 'marks_immutable_supplied',
                   'marks_independent_supplied', 'marks_private_supplied', 'marks_required_supplied',
                   'declaration_site_projection', 'declaration_site_missing', 'declsel_c09', 'declsel_c10',
                   'declsel_launch_calls'],
}


def check(path):
    blob = io.open(path, 'rb').read()
    assert b'\r' not in blob, path
    assert blob.endswith(b'\n'), path
    assert not [c for c in blob if c < 32 and c not in (9, 10)], path
    return blob


def main():
    listing = io.open(REPO + '/inputs.list', 'r', encoding='utf-8', newline='').read()
    hashes = io.open(REPO + '/inputs.sha256', 'r', encoding='utf-8', newline='').read()
    assert '\r' not in listing and '\r' not in hashes
    listed = [l for l in listing.split('\n') if l]
    lines = hashes.split('\n')
    added, replaced, rehashed = [], [], []
    for folder, names in list(NEW.items()) + list(REPLACED.items()):
        for name in names:
            for ext in ('.lm3', '.expected'):
                src = '%s/%s/%s%s' % (K, folder, name, ext)
                dst = '%s/%s%s' % (GRAPH, name, ext)
                check(src)
                exists = os.path.isfile(dst)
                if exists:
                    check(dst)
                    same = io.open(src, 'rb').read() == io.open(dst, 'rb').read()
                shutil.copyfile(src, dst)
                rel = 'tests/graph/%s%s' % (name, ext)
                digest = hashlib.sha256(io.open(dst, 'rb').read()).hexdigest()
                if exists:
                    hits = [i for i, l in enumerate(lines) if l.endswith('  ' + rel)]
                    assert len(hits) == 1, (rel, len(hits))
                    if not same:
                        lines[hits[0]] = '%s  %s' % (digest, rel)
                        rehashed.append(rel)
                else:
                    assert rel not in listed, rel
                    listing += rel + '\n'
                    lines.append('%s  %s' % (digest, rel))
                    added.append(rel)
                if ext == '.lm3':
                    (replaced if exists else added).append(name + ' (row)') if False else None
    assert len([l for l in lines if l]) == len([l for l in listing.split('\n') if l]), 'the listings differ in length'
    io.open(REPO + '/inputs.list', 'w', encoding='utf-8', newline='').write(listing)
    io.open(REPO + '/inputs.sha256', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    print('new files added to the listing: %d; replaced files re-hashed: %d; the listing holds %d names' % (
        len(added), len(rehashed), len([l for l in listing.split('\n') if l])))
    for rel in added:
        print('  + ' + rel)
    for rel in rehashed:
        print('  ~ ' + rel)


main()
