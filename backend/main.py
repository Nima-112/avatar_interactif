from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2
from typing import List

app = FastAPI()

# Autorise le frontend à accéder à l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connexion à la base PostgreSQL
def get_db():
    return psycopg2.connect(
        dbname="testavatar",
        user="postgres",      # adapte selon ton utilisateur
        password="naima",  # adapte selon ton mot de passe
        host="localhost",
        port="5432"
    )

@app.get("/questions", response_model=List[str])
def get_questions():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT questions FROM avatar ORDER BY id LIMIT 1;")
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row and row[0]:
        return row[0]  # row[0] est déjà un tableau (type text[])
    return []