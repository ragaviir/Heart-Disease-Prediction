import sqlite3
import hashlib
from pathlib import Path
from datetime import datetime

# ==========================================
# Database Path
# ==========================================

DB_PATH = Path(__file__).parent / "users.db"

# ==========================================
# Connection
# ==========================================

def get_connection():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    return conn

# ==========================================
# Password Hash
# ==========================================

def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()
# ==========================================
# Create Tables
# ==========================================

def create_tables():

    conn = get_connection()

    cur = conn.cursor()

    # --------------------------------------
    # Users
    # --------------------------------------

    cur.execute("""

    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        fullname TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        phone TEXT,

        password TEXT NOT NULL,

        role TEXT DEFAULT 'User',

        created_at TEXT

    )

    """)

    # --------------------------------------
    # Predictions
    # --------------------------------------

    cur.execute("""

    CREATE TABLE IF NOT EXISTS predictions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        patient_name TEXT,

        age INTEGER,

        gender TEXT,

        chest_pain TEXT,

        blood_pressure INTEGER,

        cholesterol INTEGER,

        blood_sugar TEXT,

        heart_rate INTEGER,

        exercise_pain TEXT,

        prediction TEXT,

        probability REAL,

        heart_score INTEGER,

        recommendation TEXT,

        created_at TEXT,

        FOREIGN KEY(user_id)

        REFERENCES users(id)

    )

    """)

    # --------------------------------------
    # Appointments
    # --------------------------------------

    cur.execute("""

    CREATE TABLE IF NOT EXISTS appointments(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        patient_name TEXT,

        area TEXT,

        hospital TEXT,

        doctor TEXT,

        specialization TEXT,

        appointment_date TEXT,

        appointment_time TEXT,

        status TEXT,

        created_at TEXT,

        FOREIGN KEY(user_id)
    REFERENCES users(id)

)

""")
    # --------------------------------------
    # Doctor Notes
    # --------------------------------------

    cur.execute("""

    CREATE TABLE IF NOT EXISTS doctor_notes(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        prediction_id INTEGER,

        doctor_name TEXT,

        diagnosis TEXT,

        prescription TEXT,

        notes TEXT,

        created_at TEXT,

        FOREIGN KEY(prediction_id)

        REFERENCES predictions(id)

    )

    """)

    conn.commit()

    conn.close()
# ==========================================
# Register User
# ==========================================

def register_user(fullname, email, phone, password):

    conn = get_connection()

    cur = conn.cursor()

    try:

        cur.execute("""

        INSERT INTO users(

            fullname,

            email,

            phone,

            password,

            role,

            created_at

        )

        VALUES(?,?,?,?,?,?)

        """,

        (

            fullname,

            email,

            phone,

            hash_password(password),

            "User",

            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


# ==========================================
# Login User
# ==========================================

def login_user(email, password):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    SELECT *

    FROM users

    WHERE email=?

    AND password=?

    """,

    (

        email,

        hash_password(password)

    ))

    user = cur.fetchone()

    conn.close()

    return user


# ==========================================
# Get User By Email
# ==========================================

def get_user_by_email(email):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        "SELECT * FROM users WHERE email=?",

        (email,)

    )

    user = cur.fetchone()

    conn.close()

    return user


# ==========================================
# Get User By ID
# ==========================================

def get_user(user_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        "SELECT * FROM users WHERE id=?",

        (user_id,)

    )

    user = cur.fetchone()

    conn.close()

    return user


# ==========================================
# Update Password
# ==========================================

def update_password(email, new_password):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        """

        UPDATE users

        SET password=?

        WHERE email=?

        """,

        (

            hash_password(new_password),

            email

        )

    )

    conn.commit()

    conn.close()


# ==========================================
# Update Profile
# ==========================================

def update_profile(user_id, fullname, phone):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        """

        UPDATE users

        SET

            fullname=?,

            phone=?

        WHERE id=?

        """,

        (

            fullname,

            phone,

            user_id

        )

    )

    conn.commit()

    conn.close()
# ==========================================
# Save Prediction
# ==========================================

def save_prediction(

    user_id,
    patient_name,
    age,
    gender,
    chest_pain,
    bp,
    chol,
    sugar,
    heart_rate,
    exercise,
    prediction,
    probability,
    score,
    recommendation

):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    INSERT INTO predictions(

        user_id,

        patient_name,

        age,

        gender,

        chest_pain,

        blood_pressure,

        cholesterol,

        blood_sugar,

        heart_rate,

        exercise_pain,

        prediction,

        probability,

        heart_score,

        recommendation,

        created_at

    )

    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)

    """,

    (

        user_id,

        patient_name,

        age,

        gender,

        chest_pain,

        bp,

        chol,

        sugar,

        heart_rate,

        exercise,

        prediction,

        probability,

        score,

        recommendation,

        datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ))

    conn.commit()

    conn.close()


# ==========================================
# Get Prediction History
# ==========================================

def get_history(user_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    SELECT *

    FROM predictions

    WHERE user_id=?

    ORDER BY created_at DESC

    """,

    (user_id,))

    history = cur.fetchall()

    conn.close()

    return history


# ==========================================
# Delete Prediction
# ==========================================

def delete_prediction(prediction_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        "DELETE FROM predictions WHERE id=?",

        (prediction_id,)

    )

    conn.commit()

    conn.close()


# ==========================================
# Dashboard Statistics
# ==========================================

def dashboard_stats(user_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        "SELECT COUNT(*) FROM predictions WHERE user_id=?",

        (user_id,)

    )

    total = cur.fetchone()[0]

    cur.execute(

        """

        SELECT COUNT(*)

        FROM predictions

        WHERE prediction='High Risk'

        AND user_id=?

        """,

        (user_id,)

    )

    high = cur.fetchone()[0]

    cur.execute(

        """

        SELECT COUNT(*)

        FROM predictions

        WHERE prediction='Low Risk'

        AND user_id=?

        """,

        (user_id,)

    )

    low = cur.fetchone()[0]

    conn.close()

    return total, high, low


# ==========================================
# Recent Predictions
# ==========================================

def get_recent_predictions(user_id, limit=5):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        """

        SELECT *

        FROM predictions

        WHERE user_id=?

        ORDER BY created_at DESC

        LIMIT ?

        """,

        (

            user_id,

            limit

        )

    )

    rows = cur.fetchall()

    conn.close()

    return rows
# ==========================================
# Book Appointment
# ==========================================

def book_appointment(
    user_id,
    patient_name,
    area,
    hospital,
    doctor,
    specialization,
    appointment_date,
    appointment_time
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""

    INSERT INTO appointments(

        user_id,
        patient_name,
        area,
        hospital,
        doctor,
        specialization,
        appointment_date,
        appointment_time,
        status,
        created_at

    )

    VALUES(?,?,?,?,?,?,?,?,?,?)

    """,

    (

        user_id,
        patient_name,
        area,
        hospital,
        doctor,
        specialization,
        appointment_date,
        appointment_time,
        "Booked",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ))

    conn.commit()
    conn.close()

# ==========================================
# Get Appointments
# ==========================================

def get_appointments(user_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    SELECT
    patient_name,
    area,
    hospital,
    doctor,
    specialization,
    appointment_date,
    appointment_time,
    status
    FROM appointments
    WHERE user_id=?
    ORDER BY appointment_date
    """,

    (user_id,))

    rows = cur.fetchall()

    conn.close()

    return rows


# ==========================================
# Cancel Appointment
# ==========================================

def cancel_appointment(appointment_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        """

        UPDATE appointments

        SET status='Cancelled'

        WHERE id=?

        """,

        (appointment_id,)

    )

    conn.commit()

    conn.close()


# ==========================================
# Save Doctor Notes
# ==========================================

def save_doctor_note(

    prediction_id,
    doctor_name,
    diagnosis,
    prescription,
    notes

):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    INSERT INTO doctor_notes(

        prediction_id,

        doctor_name,

        diagnosis,

        prescription,

        notes,

        created_at

    )

    VALUES(?,?,?,?,?,?)

    """,

    (

        prediction_id,

        doctor_name,

        diagnosis,

        prescription,

        notes,

        datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    ))

    conn.commit()

    conn.close()


# ==========================================
# Get Doctor Notes
# ==========================================

def get_doctor_notes(prediction_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(

        """

        SELECT *

        FROM doctor_notes

        WHERE prediction_id=?

        """,

        (prediction_id,)

    )

    rows = cur.fetchall()

    conn.close()

    return rows


# ==========================================
# Admin Functions
# ==========================================

def get_all_users():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("SELECT * FROM users")

    rows = cur.fetchall()

    conn.close()

    return rows


def get_all_predictions():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    SELECT *

    FROM predictions

    ORDER BY created_at DESC

    """)

    rows = cur.fetchall()

    conn.close()

    return rows


def get_all_appointments():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    SELECT *

    FROM appointments

    ORDER BY appointment_date

    """)

    rows = cur.fetchall()

    conn.close()

    return rows


# ==========================================
# Analytics
# ==========================================

def analytics_data(user_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""

    SELECT

        created_at,

        heart_score,

        prediction,

        gender,

        cholesterol,

        blood_pressure

    FROM predictions

    WHERE user_id=?

    ORDER BY created_at

    """,

    (user_id,))

    rows = cur.fetchall()

    conn.close()

    return rows


# ==========================================
# Initialize Database
# ==========================================

if __name__ == "__main__":

    create_tables()

    print("❤️ HeartCare AI Database Created Successfully!")