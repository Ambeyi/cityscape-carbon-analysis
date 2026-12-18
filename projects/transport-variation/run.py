import csv
import sqlite3
import sys
from math import fsum
from pathlib import Path
from groups import parse

ROOT = Path(__file__).resolve().parent


def split(groups):
    with sqlite3.connect(':memory:') as db:
        db.row_factory = sqlite3.Row
        db.execute('CREATE TABLE groups_data(mode TEXT, n INTEGER, average REAL, sd REAL)')
        db.executemany('INSERT INTO groups_data VALUES (?,?,?,?)', groups)
        detail = [dict(r) for r in db.execute((ROOT/'variation.sql').read_text())]
    parts = {k: fsum(r[k] for r in detail) for k in ('within_ss', 'between_ss')}
    total = sum(parts.values())
    summary = [dict(component=k, sum_squares=v, share=v/total if total else None)
               for k, v in parts.items()]
    return detail, summary


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8-sig', newline='') as stream:
        reports = split(parse(stream))
    (ROOT/'results').mkdir(exist_ok=True)
    for name, rows in zip(('groups', 'components'), reports):
        with (ROOT/'results'/f'{name}.csv').open('w', encoding='utf-8', newline='') as out:
            writer = csv.DictWriter(out, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
