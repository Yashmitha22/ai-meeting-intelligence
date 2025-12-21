import psycopg2
from psycopg2.extras import RealDictCursor
from app.config import POSTGRES_URL

conn = psycopg2.connect(POSTGRES_URL)
conn.autocommit = True

def upsert(table, data, conflict_key="id"):
    keys = data.keys()
    values = [data[k] for k in keys]

    update_clause = ", ".join(
        [f"{k}=EXCLUDED.{k}" for k in keys if k != conflict_key]
    )

    query = f"""
        INSERT INTO {table} ({",".join(keys)})
        VALUES ({",".join(["%s"]*len(values))})
        ON CONFLICT ({conflict_key}) DO UPDATE SET
        {update_clause}
    """

    with conn.cursor() as cur:
        cur.execute(query, values)
