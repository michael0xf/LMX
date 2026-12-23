#!/usr/bin/env python3
"""normalize_product.py (helper, 22 December 2026): the product C of an acceptance case without the declarations of the two
records that the places add to the layout (PlaceEntry, PlaceList): their typedefs, their struct blocks, and the lines that
mention them. Two products of the same program that differ only by those declarations are equal after this.

usage: normalize_product.py PRODUCT_C > normalized.c
"""
import sys


def main():
    with open(sys.argv[1], 'rb') as f:
        lines = f.read().decode('utf-8', 'replace').split('\n')
    out = []
    skipping = False
    for line in lines:
        if line.startswith('struct PlaceEntry {') or line.startswith('struct PlaceList {'):
            skipping = True
            continue
        if skipping:
            if line.startswith('};'):
                skipping = False
            continue
        if 'PlaceEntry' in line or 'PlaceList' in line:
            continue
        out.append(line)
    sys.stdout.write('\n'.join(out))


if __name__ == '__main__':
    main()
