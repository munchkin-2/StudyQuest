import sqlite3
from werkzeug.security import generate_password_hash #scarmble and flask 

DB_NAME = "studyquest.db"
MIN_PASSWORD_LENGHT = 8

#create user table if dont have 
def innit_users_table():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL
    )""")  #cannot share same account
    conn.commit()
    conn.close()

#checking input 
def validate_registration(name,email,password,confirm):
    """Return an error message, or None if everything is fine."""
    if not name or not email or not password or not confirm:
        return "Please fill in every field."
    if "@" not in email or "." not in email:
        return "Please enter a valid email address."
    if len(password) < MIN_PASSWORD_LENGHT:
        return f"Password must be at least {MIN_PASSWORD_LENGHT} characters."
    if password != confirm:
        return "The two passwords do not match."
    return None 

#creating the account mentioned the syarat 
def register_user(name,email,password,confirm):
    """Try to create an account. Returns (success,message)."""
    name = name.strip() #removes spaces
    email = email.strip().lower() #lowercase
    error = validate_registration(name,email,password,confirm)
    if error:
        return False, error

    conn = sqlite3.connect(DB_NAME)
    try:
        conn.execute(
            "Insert INTO users (name,email,password_hash) VALUES (?,?,?)", #tuple
            (name,email,generate_password_hash(password)),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return False, "That email is already registered."
    finally: #always closes 
        conn.close()
    return True, "Account created."




   