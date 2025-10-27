import os
from dotenv import load_dotenv
import snowflake.connector

load_dotenv()  # local only; in prod set env vars in Render/Vercel

SNOW_USER = os.environ.get("SNOW_USER")
SNOW_PWD = os.environ.get("SNOW_PWD")
SNOW_ACCOUNT = os.environ.get("SNOW_ACCOUNT")  # e.g. xy12345.eu-central-1
SNOW_WAREHOUSE = os.environ.get("SNOW_WAREHOUSE", "COMPUTE_WH")
SNOW_DATABASE = os.environ.get("SNOW_DATABASE", "DRAUDAS_DB")
SNOW_SCHEMA = os.environ.get("SNOW_SCHEMA", "PUBLIC")

def get_conn():
    return snowflake.connector.connect(
        user=SNOW_USER,
        password=SNOW_PWD,
        account=SNOW_ACCOUNT,
        warehouse=SNOW_WAREHOUSE,
        database=SNOW_DATABASE,
        schema=SNOW_SCHEMA,
        client_session_keep_alive=True
    )

def test_connection():
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT CURRENT_VERSION()")
        version = cur.fetchone()
        cur.close()
        conn.close()
        return True, {"snowflake_version": version[0]}
    except Exception as e:
        return False, str(e)

def insert_sample():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO INSURANCE_INFO (title, description, source)
        VALUES ('TPVCA', 'Compulsory vehicle insurance in Lithuania', 'draudas-demo');
    """)
    conn.commit()
    cur.close()
    conn.close()

def fetch_all():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, description, source, created_at FROM INSURANCE_INFO ORDER BY id DESC;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    # convert to simple dict list
    return [
        {"id": r[0], "title": r[1], "description": r[2], "source": r[3], "created_at": str(r[4])}
        for r in rows
    ]
