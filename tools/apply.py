"""Aplica traducerea romaneasca peste american.gxt original din GTA IV Complete Edition.

    python apply.py <american.gxt original> <american.gxt de iesire>

Textele din translation/ro.tsv (tabel, hash, text) inlocuiesc textele cu aceeasi cheie; restul raman ca in original.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gxt  # noqa: E402


def load(path):
    ro = {}
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            table, h, text = line.rstrip('\n').split('\t', 2)
            ro[(table, int(h, 16))] = text
    return ro


def main(argv):
    args = argv
    if len(args) != 2:
        sys.exit(__doc__)
    src, dst = args
    ro = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'translation', 'ro.tsv'))
    tables, used = [], 0
    for name, entries in gxt.read(src):
        rows = []
        for h, text in entries:
            new = ro.get((name, h))
            if new is not None:
                used += 1
                text = new
            rows.append((h, text))
        tables.append((name, rows))
    gxt.write(dst, tables)
    print(f'{used} din {len(ro)} texte aplicate -> {dst}')
    if used < len(ro):
        print('Atentie: unele chei nu exista in fisierul original (alta versiune a jocului?).')


if __name__ == '__main__':
    main(sys.argv[1:])
