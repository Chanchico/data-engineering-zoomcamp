# ex-007 — Run your ingestion script in Docker

**Time budget: 30 min** (stop at ~1 h and submit what you have)
**Module:** 01 — Docker & Terraform · **Sections:** 07 pgAdmin, 08 Dockerizing the ingestion script
**Common thread:** step 3 of the mini pipeline: *script → container*

## Objective

Run your own `practice/ingestion.py` as a container on `pg-network`, and check the result in pgAdmin.

## Context

You already have `practice/dockerfile`, written by following section 08, plus `pgdatabase` and `pgadmin` running on `pg-network`.
Your project's `pyproject.toml`, `.python-version` and `uv.lock` are at the **repo root**, not in `practice/`.
Do section 08 first. Don't use docker-compose yet (that's section 09).

## Task

1. **Hands-on.** Build an image `taxi_ingest:v001` from your own Dockerfile and script. Run it on `pg-network` so that it loads yellow taxi 2021-01 into a **new** table `yellow_taxi_trips`. Then in pgAdmin's Query Tool, check the row count of that table.
   Save these in `practice/answers/ex-007.md`: the final `docker build` and `docker run` commands, the count you expect (written **before** the run), and the count you got.
   Your current files will fail somewhere. For each error you hit, write one line: the error, its cause, and your fix.
2. **Why.** From your laptop, pgcli connects with host `localhost`. Inside the ingestion container, the host has to be `pgdatabase`. Explain the mechanism: what `localhost` refers to inside a container, and what makes the name `pgdatabase` resolvable. Also say what happens if you leave out `--network=pg-network`.

## Acceptance criteria

- [ ] The image builds and the container finishes without error.
- [ ] `yellow_taxi_trips` exists, checked in **pgAdmin** (not pgcli), and its count matches the expected count you wrote before running. The old `yellow_taxi_data` table is unchanged.
- [ ] Every error you hit is listed with its cause (what the tool actually did), not just the fix.
- [ ] Q2 names a mechanism for each of its three parts (`localhost`, name resolution, missing network).
- [ ] *(weak point: read the code before predicting)* Before running, read `ingestion.py` and write down which table the final `COUNT(*)` check queries. Say whether its `True`/`False` result can be trusted for `yellow_taxi_trips`.

<details>
<summary>Hint 1: the image doesn't build</summary>

The build context is the folder whose files `COPY` can see. Your dependency files are at the root, so build from the root and point to the Dockerfile with `-f practice/dockerfile`.
If `uv sync` tries to build the `practice` package itself, look at `uv sync --help` for an option that installs only the dependencies.

</details>

<details>
<summary>Hint 2: it builds, but crashes on start</summary>

Compare the file you `COPY` with the file the `ENTRYPOINT` runs.
Then ask yourself: is `.env` inside the image? What does `os.environ["DB_HOST"]` do when the variable is missing, and when does that line run (before or after `click` parses your arguments)?
Also check that every package the script imports is listed in `pyproject.toml`.

</details>
