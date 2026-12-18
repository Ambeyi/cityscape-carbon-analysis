WITH centred AS (
    SELECT mode, n, average, sd,
           SUM(n * average) OVER () / SUM(n) OVER () AS grand_mean
    FROM groups_data
)
SELECT mode, n, average, grand_mean,
       (n - 1) * sd * sd AS within_ss,
       n * (average - grand_mean) * (average - grand_mean) AS between_ss
FROM centred
ORDER BY mode;
