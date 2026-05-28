import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="job_agent",
        user="postgres",
        password=os.getenv("DB_PASSWORD"),
        port="5432"
    )

if __name__ == "__main__":
    get_connection()