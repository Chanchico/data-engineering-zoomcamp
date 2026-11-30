# sql-001 — Aggregates and filters

**Time budget: 30–45 min** · Run the queries in **pgAdmin** (Query Tool) on `yellow_taxi_data` (2021-01, 1,369,765 rows).
Answers go in `practice/answers/sql-001.md`: each query, its result, and one line of interpretation.

## Q1 — Daily activity

For each pickup **day** of January 2021 (only dates inside the month), return the number of trips, the average `total_amount` (rounded to 2 decimals) and the total `passenger_count`. Sort by day.
Which day has the most trips, and which has the fewest? Give one plausible reason for the lowest one.

## Q2 — Payment types

For each `payment_type` (keep the NULLs as their own group), return the number of trips, the share of all trips in % (1 decimal), and the average `tip_amount`.
Check that the shares add up to ~100% and that the NULL group has 98,352 trips.
Look up the codes in the [data dictionary](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf). Then answer: why is the average tip for cash close to 0?

## Q3 — Filter after aggregation

Among trips with `trip_distance` between 0 (excluded) and 100 miles, list the `PULocationID`s with **more than 20,000** trips. For each one, give the count and the average distance. Sort by count, descending.
Explain in one sentence why this filter goes in `HAVING` and not in `WHERE`.

## Acceptance criteria

- [ ] Q1 returns exactly 31 rows. Write the expected number before you run it.
- [ ] Q2 shares add up to 100% (±0.1).
- [ ] Q3 uses both `WHERE` and `HAVING`, each for the right filter.
- [ ] Each interpretation takes a position (no "it depends").

<details>
<summary>Hints</summary>

- Day: `CAST(tpep_pickup_datetime AS DATE)` or `DATE_TRUNC('day', ...)`.
- Share: `COUNT(*) * 100.0 / (SELECT COUNT(*) FROM yellow_taxi_data)`. The `100.0` keeps the division from being an integer division.
- `GROUP BY` puts the NULLs together in one group automatically.

</details>
