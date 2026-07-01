import sqlite3

DB_NAME = "heartcare.db"


def connect_db():

    return sqlite3.connect(
        DB_NAME,
        check_same_thread=False
    )


def create_tables():

    conn = connect_db()

    cursor = conn.cursor()

    # --------------------
    # USERS TABLE
    # --------------------

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password BLOB NOT NULL
        )
        """
    )

    # --------------------
    # PREDICTIONS TABLE
    # --------------------

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS predictions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            prediction TEXT NOT NULL,
            probability REAL NOT NULL,
            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(user_id)
            REFERENCES users(id)
        )
        """
    )

    conn.commit()

    conn.close()


if __name__ == "__main__":

    create_tables()

    print(
        "✅ Database Created Successfully"
    )