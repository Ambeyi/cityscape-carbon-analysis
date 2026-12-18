# Carbon footprint variation within and between transport groups

People in the same transport group had different recorded footprints. How much of the overall variation remains when each record is compared with its own group average?

Across **100 records in five groups**, 82.02% of the total squared variation falls within groups. Differences between the five group means account for the remaining 17.98%.

![Within groups 82.02%, between groups 17.98%](results/variation.svg)

The public transport group contributes 9,369.06 of the 18,347.91 within-group sum of squares. It contains 36 records. Walking has the largest sample standard deviation but only eight records, so it contributes less to the total. Both group size and spread matter.

## Reproduce the analysis

Run from this folder with Python 3.10+ and SQLite window functions. The scripts use only the standard library.

    python run.py ../../results/transport_summary.csv
    python chart.py
    python -m unittest -v
    python verify.py ../../results/transport_summary.csv

The [source table](../../results/transport_summary.csv) supplies counts, means and sample standard deviations. The [SQL query](variation.sql) calculates the overall mean weighted by group size. For each group, the within-group sum of squares is its sample variance times its count minus one, meaning (n − 1) × sd². The between-group contribution is n × (group mean − overall mean)².

The [group breakdown](results/groups.csv) shows both contributions. The [summary](results/components.csv) divides each component by their combined total. Shares are blank if all values are identical. An independent check uses pairwise differences between means and reconstructs the total from second moments.

The percentages describe variation in this sample. They do not measure the emissions savings from switching transport modes.
