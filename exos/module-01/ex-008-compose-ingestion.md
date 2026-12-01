# ex-008 — Run the pipeline on Docker Compose

**Time budget: 30 min** (stop at ~1 h and submit what you have)
**Module:** 01 — Docker & Terraform · **Section:** 09 Docker Compose
**Common thread:** step 4 of the mini pipeline: *containers started by hand → one Compose file*

## Objective

Replace the hand-started `postgres` and `pgadmin` containers with your `practice/docker-compose.yaml`, load the data into it with your `perso_ingestion` image, and understand what survives `down` and `down -v`.

## Context

- Your `practice/docker-compose.yaml` is the tutorial's file, as is. Its passwords are written in clear text.
- Your Postgres and pgAdmin still run as standalone containers (`docker ps`: `gallant_dirac` on 5432, `clever_jepsen` on 8085), attached to `pg-network` and using the volume `ny_taxi_postgres_data`.
- Your `perso_ingestion` image (ex-007) reads its settings from `--env-file` and from its `click` arguments.

## Task

1. **Hands-on.**
   1. Take the Postgres and pgAdmin passwords out of `docker-compose.yaml`: the file must read them from the repo's `.env`, and no password may stay written in clear text in the YAML.
   2. Stop the standalone containers, then start the stack with `docker compose up -d` from `practice/`.
   3. **Before** connecting, write down whether the table `yellow_taxi_data` will exist in this Postgres, and why.
   4. Find the network Compose created, and run `perso_ingestion` on it so that it loads yellow taxi 2021-01 into `yellow_taxi_trips`. Write down the expected count **before** the run.
   5. Check the count in pgAdmin.

   Save the following in `practice/answers/ex-008.md`:
   - the final YAML (passwords excluded);
   - the prediction from step 3 and what you actually observed;
   - the network name and the exact `docker run` command;
   - the expected count and the count you got.
2. **Why.** You run `docker compose down`, then `docker compose up -d`. Is `yellow_taxi_trips` still there? Same question after `docker compose down -v`. For each case, name what Docker deletes and what it keeps (containers, network, volume), and why the data follows the volume.

## Acceptance criteria

- [ ] `docker compose ps` shows `pgdatabase` and `pgadmin` running, and `docker-compose.yaml` contains no password in clear text.
- [ ] `yellow_taxi_trips` contains the count you wrote before the run, checked in **pgAdmin**.
- [ ] *(weak point: check, don't assume)* The prediction about `yellow_taxi_data` is written **before** step 4. If it turns out wrong, explain the cause using `docker volume ls`.
- [ ] *(weak point: check, don't assume)* The `docker run` command fits on one line or every line ends with `\`. You prove the arguments were applied by showing that the table has the name you passed (ex-007: the arguments were silently dropped).
- [ ] Q2 names, for `down` and for `down -v`, what is deleted and what is kept.

<details>
<summary>Hint 1: passwords out of the YAML</summary>

Compose replaces `${VARIABLE}` in the file with the variable's value, which it reads from a `.env` file located in the project folder, or from the file passed with `--env-file`. Your `.env` is one level up, so think about the command you use to start the stack.

</details>

<details>
<summary>Hint 2: <code>yellow_taxi_data</code> is missing</summary>

Compare the volume name in the YAML with the names in `docker volume ls` after `up`. Compose prefixes the names it creates with the project name, which defaults to the folder name.

</details>

<details>
<summary>Hint 3: <code>port is already allocated</code></summary>

A standalone container still holds the port. `docker ps` shows it.

</details>
