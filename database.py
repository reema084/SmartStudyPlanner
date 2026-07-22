import sqlite3

def create_database():

    conn = sqlite3.connect("study.db")

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS study_plan(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        subject TEXT,

        hours TEXT,

        exam TEXT,

        plan TEXT

    )
    """)

    conn.commit()

    conn.close()
def save_plan(subject, hours, exam, plan):

    conn = sqlite3.connect("study.db")

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO study_plan(subject,hours,exam,plan)

    VALUES(?,?,?,?)

    """,(subject,hours,exam,plan))

    conn.commit()

    conn.close()
def get_plans():

    conn = sqlite3.connect("study.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM study_plan")

    plans = cursor.fetchall()

    conn.close()

    return plans    