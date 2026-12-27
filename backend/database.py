"""
Database Manager
RedhuS AI v2.0

Handles MySQL connection,
queries and transactions.
"""

import mysql.connector
from mysql.connector import Error
from contextlib import contextmanager

from config import (
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_PASSWORD,
    MYSQL_DATABASE
)


# ---------------------------------------------------------
# Connection Factory
# ---------------------------------------------------------

def create_connection():
    try:

        connection = mysql.connector.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE
        )


        if connection.is_connected():

            return connection


    except Error as error:

        print(
            f"Database connection error: {error}"
        )


    return None



# ---------------------------------------------------------
# Context Manager
# ---------------------------------------------------------

@contextmanager
def get_db():

    connection = None


    try:

        connection = create_connection()

        if connection is None:

            raise Exception(
                "Unable to connect database"
            )


        yield connection


    finally:

        if connection:

            connection.close()



# ---------------------------------------------------------
# Execute Query
# ---------------------------------------------------------

def execute_query(
        query,
        params=None
):

    with get_db() as connection:

        cursor = connection.cursor()


        cursor.execute(
            query,
            params
        )


        connection.commit()


        cursor.close()



# ---------------------------------------------------------
# Fetch One Record
# ---------------------------------------------------------

def fetch_one(
        query,
        params=None
):

    with get_db() as connection:

        cursor = connection.cursor(
            dictionary=True
        )


        cursor.execute(
            query,
            params
        )


        result = cursor.fetchone()


        cursor.close()


        return result



# ---------------------------------------------------------
# Fetch Multiple Records
# ---------------------------------------------------------

def fetch_all(
        query,
        params=None
):

    with get_db() as connection:

        cursor = connection.cursor(
            dictionary=True
        )


        cursor.execute(
            query,
            params
        )


        result = cursor.fetchall()


        cursor.close()


        return result



# ---------------------------------------------------------
# Initialize Database
# ---------------------------------------------------------

def test_connection():

    connection = create_connection()


    if connection:

        print(
            "✅ Database connected successfully"
        )

        connection.close()

        return True


    print(
        "❌ Database connection failed"
    )

    return False



if __name__ == "__main__":

    test_connection()