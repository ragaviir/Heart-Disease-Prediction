import sqlite3
import bcrypt


def register_user(
    username,
    email,
    password
):

    conn = sqlite3.connect(
        "heartcare.db"
    )

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (email,)
        )

        existing = cursor.fetchone()

        if existing:

            return False

        hashed = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        cursor.execute(
            """
            INSERT INTO users
            (
                username,
                email,
                password
            )
            VALUES
            (
                ?, ?, ?
            )
            """,
            (
                username,
                email,
                hashed
            )
        )

        conn.commit()

        return True

    except Exception as e:

        print(
            f"Registration Error: {e}"
        )

        return False

    finally:

        conn.close()


def login_user(
    email,
    password
):

    conn = sqlite3.connect(
        "heartcare.db"
    )

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT *
            FROM users
            WHERE email = ?
            """,
            (email,)
        )

        user = cursor.fetchone()

        if not user:

            return None

        stored_password = user[3]

        if isinstance(
            stored_password,
            str
        ):

            stored_password = (
                stored_password.encode(
                    "utf-8"
                )
            )

        if bcrypt.checkpw(
            password.encode(
                "utf-8"
            ),
            stored_password
        ):

            return user

        return None

    except Exception as e:

        print(
            f"Login Error: {e}"
        )

        return None

    finally:

        conn.close()