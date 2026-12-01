#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
load_dotenv()
import os
from tqdm.auto import tqdm
import click


POSTGRES_HOST = os.environ["POSTGRES_HOST"]
POSTGRES_PORT = os.environ["POSTGRES_PORT"]
POSTGRES_DB = os.environ["POSTGRES_DB"]
POSTGRES_PASSWORD = os.environ["POSTGRES_PASSWORD"]
POSTGRES_USER = os.environ["POSTGRES_USER"]

data_path = os.environ["URL"]

ZONES_URL = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv'


def ingest_zones(engine, table_name='zones'):
    """Load the taxi zone lookup table into PostgreSQL (replaced on each run)."""
    df_zones = pd.read_csv(ZONES_URL)
    df_zones.to_sql(name=table_name, con=engine, if_exists='replace', index=False)
    print(f"Inserted {len(df_zones)} rows into {table_name}")


@click.command()
@click.option('--pg-user', default=POSTGRES_USER, help='PostgreSQL user')
@click.option('--pg-pass', default=POSTGRES_PASSWORD, help='PostgreSQL password')
@click.option('--pg-host', default=POSTGRES_HOST, help='PostgreSQL host')
@click.option('--pg-port', default=POSTGRES_PORT, type=int, help='PostgreSQL port')
@click.option('--pg-db', default=POSTGRES_DB, help='PostgreSQL database name')
@click.option('--target-table', default=os.environ["TARGET_TABLE"], help='Target table name')
@click.option('--year', default=2021, type=int, help='Year of the data')
@click.option('--month', default=1, type=int, help='Month of the data')
@click.option('--chunksize', default=100000, type=int, help='Chunk size for reading CSV')

def run(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, target_table, chunksize):
    """Ingest NYC taxi data into PostgreSQL database."""

    url = f'{data_path}yellow_tripdata_{year}-{month:02d}.csv.gz'
    engine = create_engine(f'postgresql+psycopg://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')
    ingest_zones(engine)
    # Read a sample of the data
    dtype = {
        "VendorID": "Int64",
        "passenger_count": "Int64",
        "trip_distance": "float64",
        "RatecodeID": "Int64",
        "store_and_fwd_flag": "string",
        "PULocationID": "Int64",
        "DOLocationID": "Int64",
        "payment_type": "Int64",
        "fare_amount": "float64",
        "extra": "float64",
        "mta_tax": "float64",
        "tip_amount": "float64",
        "tolls_amount": "float64",
        "improvement_surcharge": "float64",
        "total_amount": "float64",
        "congestion_surcharge": "float64"
    }

    parse_dates = [
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime"
    ]

    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunksize,
    )
    total_rows = 0
    for i, df_chunk in enumerate(tqdm(df_iter, desc="Ingestion progression")):

        mode = "replace" if i == 0 else "append"
        df_chunk.to_sql(name=target_table, con=engine, if_exists=mode, index=False)
        total_rows += len(df_chunk)
        print("Inserted:", total_rows)

   
if __name__ == '__main__':
    run()
