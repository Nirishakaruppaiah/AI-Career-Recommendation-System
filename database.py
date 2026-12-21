
import sqlite3
from datetime import datetime


DB_NAME = "career_recommendations.db"


# ==========================================
# 1. CREATE DATABASE TABLES
# ==========================================

def initialize_database():

    with sqlite3.connect(DB_NAME) as connection:

        cursor = connection.cursor()

        # User profile table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_profiles (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                name TEXT NOT NULL,

                skills TEXT NOT NULL,

                interest TEXT NOT NULL,

                created_at TEXT NOT NULL
            )
        """)

        # Career recommendation table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recommendations (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                profile_id INTEGER NOT NULL,

                career TEXT NOT NULL,

                skill_similarity REAL,

                match_score REAL,

                existing_skills TEXT,

                missing_skills TEXT,

                FOREIGN KEY (profile_id)
                REFERENCES user_profiles(id)
            )
        """)

        connection.commit()


# ==========================================
# 2. SAVE USER AND RECOMMENDATIONS
# ==========================================

def save_recommendations(name, skills, interest, results):

    with sqlite3.connect(DB_NAME) as connection:

        cursor = connection.cursor()

        # Save user profile
        cursor.execute("""
            INSERT INTO user_profiles
            (name, skills, interest, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            name,
            skills,
            interest,
            datetime.now().isoformat(timespec="seconds")
        ))

        profile_id = cursor.lastrowid

        # Save career recommendations
        for _, career in results.iterrows():

            cursor.execute("""
                INSERT INTO recommendations
                (
                    profile_id,
                    career,
                    skill_similarity,
                    match_score,
                    existing_skills,
                    missing_skills
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                profile_id,
                career["Career"],
                float(career["Skill Similarity"]),
                float(career["Match Score"]),
                ", ".join(career["Existing Skills"]),
                ", ".join(career["Missing Skills"])
            ))

        connection.commit()

        return profile_id


# ==========================================
# 3. RETRIEVE SAVED HISTORY
# ==========================================

def get_saved_history():

    with sqlite3.connect(DB_NAME) as connection:

        query = """
            SELECT
                p.id AS Profile_ID,
                p.name AS Name,
                p.skills AS Skills,
                p.interest AS Interest,
                p.created_at AS Created_At,
                r.career AS Recommended_Career,
                r.match_score AS Match_Score,
                r.missing_skills AS Missing_Skills

            FROM user_profiles p

            JOIN recommendations r
            ON p.id = r.profile_id

            ORDER BY p.id DESC, r.match_score DESC
        """

        history = pd_read_sql(query, connection)

    return history


# Helper to read database records
def pd_read_sql(query, connection):

    import pandas as pd

    return pd.read_sql_query(query, connection)
