"""Read group means and sample standard deviations."""
import csv
from math import isfinite


def parse(stream):
    groups = {}
    for row in csv.DictReader(stream):
        label = row['transport_mode'].strip()
        n = int(row['n'])
        mean, sd = float(row['mean']), float(row['sd'])
        if not label or label in groups or n < 2:
            raise ValueError('Each group needs a unique label and at least two records')
        if not all(isfinite(x) and x >= 0 for x in (mean, sd)):
            raise ValueError('Expected finite nonnegative means and standard deviations')
        groups[label] = (n, mean, sd)
    if len(groups) < 2:
        raise ValueError('At least two groups required')
    return [(k, *v) for k, v in groups.items()]
