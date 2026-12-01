# ex-009 — Zones table & JOINs: what does a JOIN silently drop?

**Module:** 01 — Docker & Terraform · **Section:** 10 — SQL Refresher (`10-sql-refresher.md`)
**Time budget:** **30 min** (if you pass ~1 h, stop and submit what you have)
**Type:** Hands-on · **Difficulty:** ★★☆
**Common thread:** the `zones` table loaded by `ingest_zones(engine)` in `practice/ingestion.py`

## Objective

Check that the zones table is loaded correctly, then measure what an `INNER JOIN` loses compared to a `LEFT JOIN` when a lookup row is missing.

## Context

- Postgres is running (docker compose), `yellow_taxi_data` holds January 2021 (1,369,765 rows) and `zones` was created by `ingest_zones`. Use your own trip table name.
- Zones CSV: 265 rows, key column `"LocationID"` (quoted, case-sensitive in Postgres).
- Work in pgAdmin or pgcli. Save your answers in `practice/answers/ex-009.md` (queries + results + 1 short paragraph).

## Task

### Q1 — Verify the load, then check referential integrity (hands-on)

1. Check that `zones` has the expected number of rows and that `"LocationID"` is unique (one query).
2. Count the trips whose `"PULocationID"` **or** `"DOLocationID"` is `NULL`, and the trips whose IDs are **not in** `zones` (`NOT IN (SELECT ...)`).
3. **Before running** query 2, write your predicted values in the answer file.

### Q2 — INNER vs LEFT JOIN (hands-on + one "why")

1. Count the trips with the implicit/explicit `INNER JOIN` on both zones (pickup and dropoff). Call it `n_inner`.
2. `DELETE FROM zones WHERE "LocationID" = 142;` then recount with the same `INNER JOIN` (`n_inner_after`) and with a `LEFT JOIN` on both zones (`n_left_after`).
3. Restore the table **by rerunning the script's zones step only** (not by hand), and show that `zones` is back to its initial row count and `n_inner` is back.
4. **Why:** in 2–3 sentences, explain what the `INNER JOIN` did with the trips of zone 142 and why that is dangerous in a report. Name the mechanism (what the join condition does to rows without a match), not just "it can cause errors".

## Acceptance criteria

- [ ] Q1: zones row count and uniqueness shown with a query result.
- [ ] Q1: predictions written **before** the results (and a comment if they differ).
- [ ] Q2: `n_inner`, `n_inner_after`, `n_left_after` given, with `n_left_after` equal to the total trips count (1,369,765), or an explanation if not.
- [ ] Q2: the lost trips are `n_inner - n_inner_after`, stated as a number.
- [ ] Q2: restore done by rerunning code, with proof (counts). Say in one sentence why this is idempotent (same operation, same target, same final state).
- [ ] **Weak point (check, don't assume):** one sanity check on a result (e.g. "count equals the whole table, so the filter filters nothing").

<details>
<summary>Hints</summary>

- `SELECT COUNT(*), COUNT(DISTINCT "LocationID") FROM zones;`
- `NOT IN` with a subquery that contains a `NULL` returns nothing. Check that `zones."LocationID"` has no `NULL`.
- To call only the zones step, import the function in a Python shell or temporary snippet instead of running the whole ingestion.
- `LEFT JOIN` keeps every row of the left table, with `NULL` columns when there is no match.

</details>
