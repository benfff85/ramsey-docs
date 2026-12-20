#!/usr/bin/env python3
"""verify_families.py [FAMILY_INDEX_TSV]: rebuild every published wave-3 family from its name alone and check it.

Run it from this folder (it imports perm_families.py, the generator that made the families). Standard library only.

For each line of wave3-282-286.txt.gz (the 2,674 wave-3 families at 282-286 in the family index) and of
wave3-282-cube-trees.txt.gz (the 535 families our cube trees ran, at 282):
  1. the name parses as y{N}_{q1}-{q2}-..[_f{f}]_a{a}, with N = lcm(q1, q2, ..) and q1 + q2 + .. + f = n;
  2. the generators equal perm_families.mixed_family(sizes, f, [a]) rebuilt from the name;
  3. the symmetry section equals perm_families.mixed_syms(...) (screen files) or mixed_syms(..., relative=True)
     (cube-tree files; 2026-12-08, extra lex symmetries that only change how the solver breaks symmetry, never
     the family);
  4. with a family-index TSV (results-readmes/results/ledger/family-index.tsv), the number of parts (edge orbits of
     the group) equals the index's parts column.
Prints one summary line per file and exits 1 on any mismatch.
"""
import csv
import gzip
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import perm_families as pf  # noqa: E402

NAME = re.compile(r'^y(\d+)_([\d-]+?)(?:_f(\d+))?_a(\d+)$')


def parse(name, n):
    m = NAME.match(name)
    if not m:
        raise ValueError(f'{name}: not a wave-3 name')
    N, sizes, f, a = int(m[1]), [int(q) for q in m[2].split('-')], int(m[3] or 0), int(m[4])
    if math.lcm(*sizes) != N or sum(sizes) + f != n:
        raise ValueError(f'{name}: N must be lcm{tuple(sizes)} = {math.lcm(*sizes)} and the dots must sum to {n}')
    return N, sizes, f, a


def check(path, relative, index):
    bad, count = [], 0
    for line in gzip.open(path, 'rt'):
        if not line.strip():
            continue
        count += 1
        head, gens_txt, syms_txt = (s.strip() for s in line.split('|'))
        name, n = head.split()[0], int(head.split()[1])
        try:
            N, sizes, f, a = parse(name, n)
            gens = [[int(x) for x in g.split()] for g in gens_txt.split(' ; ')]
            n2, rebuilt = pf.mixed_family(sizes, f, [a])
            if n2 != n or rebuilt != gens:
                raise ValueError('generators differ from mixed_family(name)')
            syms = pf.mixed_syms(sizes, f, n, gens, relative=relative)
            if pf.family_line(name, n, gens, syms) != line.strip():
                raise ValueError('symmetry section differs from mixed_syms')
            if index is not None:
                m = len(pf.edge_orbits(n, gens)[1])
                if name in index and index[name] != m:
                    raise ValueError(f'{m} parts, the family index says {index[name]}')
        except ValueError as e:
            bad.append(f'{name}: {e}')
    print(f'{os.path.basename(path)}: {count} families, {count - len(bad)} rebuilt exactly from their names'
          + ('' if index is None else ', parts match the family index') + (f'; {len(bad)} MISMATCHES' if bad else ''))
    for b in bad[:10]:
        print('  ' + b)
    return not bad


def main():
    index = None
    if len(sys.argv) > 1:
        index = {r['family']: int(r['parts']) for r in csv.DictReader(open(sys.argv[1]), delimiter='\t')
                 if r['parts'].isdigit()}
    ok = check(os.path.join(HERE, 'wave3-282-286.txt.gz'), False, index)
    ok &= check(os.path.join(HERE, 'wave3-282-cube-trees.txt.gz'), True, index)
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
