import os

import psycopg2


def get_account_balance(account_id):
    connection = psycopg2.connect(
        host="localhost",
        port=5432,
        user="symfony",
        database="symfony_db",
        password=os.environ["BANK_DB_PASSWORD"],
    )
    cursor = connection.cursor()
    cursor.execute("SELECT balance FROM account WHERE id = %s", (account_id,))
    result = cursor.fetchone()
    balance = result[0]
    cursor.close()
    connection.close()
    return balance
