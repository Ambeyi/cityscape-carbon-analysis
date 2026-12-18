"""Check the decomposition using pairwise distances and second moments."""
import csv
import sys
from decimal import Decimal as D
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'results'


def read(path):
    with open(path, encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def check(actual, expected):
    if abs(D(actual) - expected) > D('1e-9'):
        raise ValueError((actual, expected))


data = [(D(r['n']), D(r['mean']), D(r['sd'])) for r in read(sys.argv[1])]
n = sum(k for k, _, _ in data)
total = sum((k-1)*s*s + k*m*m for k, m, s in data) - sum(k*m for k, m, _ in data)**2/n
between = sum(a*b*(x-y)**2 for (a, x, _), (b, y, _) in combinations(data, 2))/n
parts = {r['component']: r for r in read(ROOT/'components.csv')}
for key, value in [('between_ss', between), ('within_ss', total-between)]:
    check(parts[key]['sum_squares'], value)
    if total:
        check(parts[key]['share'], value/total)
    elif parts[key]['share']:
        raise ValueError('Expected blank share')
print(f'Confirmed both components across {n} observations')
