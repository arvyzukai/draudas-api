from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .snowflake_client import test_connection, insert_sample, fetch_all

app = FastAPI(title="Draudas API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # lock this to your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Draudas.lt backend is running!"}

@app.get("/test_snowflake")
def test_snowflake():
    ok, info = test_connection()
    return {"ok": ok, "info": info}

@app.post("/insert_sample")
def insert():
    insert_sample()
    return {"inserted": True}

@app.get("/list")
def list_items():
    rows = fetch_all()
    return {"rows": rows}
