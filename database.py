import sqlite3


def init_db():

    conn = sqlite3.connect("passwords.db")

    cursor = conn.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS history(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            password TEXT,

            strength TEXT,

            score INTEGER,

            entropy REAL

        )

    """)

    conn.commit()

    conn.close()


def save_history(
    password,
    strength,
    score,
    entropy
):

    conn = sqlite3.connect("passwords.db")

    cursor = conn.cursor()

    cursor.execute(

        """

        INSERT INTO history

        (password,strength,score,entropy)

        VALUES(?,?,?,?)

        """,

        (

            password,
            strength,
            score,
            entropy

        )

    )

    conn.commit()

    conn.close()