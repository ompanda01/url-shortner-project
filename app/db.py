import os 
from dotenv import load_dotenv 
from mysql.connector.constants import ClientFlag
from collections import namedtuple 
import mysql.connector


load_dotenv()


Result = namedtuple("Result","rows rowcount lastrowid")


def run_query(sql , params=()):

    conn = mysql.connector.connect(
        host = os.getenv("DB_HOST"),
        port = os.getenv("DB_PORT"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        database=os.getenv("DATABASE"),
        autocommit=True,
        client_flags= [ClientFlag.FOUND_ROWS]
    )

    cursor = conn.cursor(dictionary=True)


    cursor.execute(sql , params)

    if cursor.with_rows:
        rows = cursor.fetchall()
    else:
        rows = []

    result = Result(rows , cursor.rowcount , cursor.lastrowid)


    conn.close()

    return result 





