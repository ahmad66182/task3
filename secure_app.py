#!/usr/bin/env python3
# ============================================================
# REMEDIATED / SECURE PYTHON APPLICATION
# CodeAlpha Cybersecurity Internship — Task 3
# ============================================================

import sqlite3, os, json, subprocess, logging, re
import bcrypt

# FIX 1: Parameterized Query — Prevents SQL Injection
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"  # SECURE
    cursor.execute(query, (username,))
    return cursor.fetchone()

# FIX 2: Credentials from Environment Variables
DB_PASSWORD = os.environ.get("DB_PASSWORD")
SECRET_KEY  = os.environ.get("SECRET_KEY")
API_KEY     = os.environ.get("API_KEY")

def authenticate(password, stored_hash):
    return bcrypt.checkpw(password.encode(), stored_hash)  # SECURE

# FIX 3: Strong Hashing with bcrypt
def hash_password(password):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt)  # SECURE

# FIX 4: Safe Subprocess — No Command Injection
def ping_host(host):
    allowed = re.compile(r'^[a-zA-Z0-9.\-]+$')
    if not allowed.match(host):
        raise ValueError("Invalid hostname")
    result = subprocess.call(["ping", "-c", "1", host], shell=False)  # SECURE
    return result

# FIX 5: Safe Deserialization with JSON
def load_session(session_data):
    return json.loads(session_data)  # SECURE — JSON cannot execute code

# FIX 6: Path Traversal Prevention
def read_file(filename):
    base_dir = "/var/app/files/"
    filepath = os.path.realpath(os.path.join(base_dir, filename))
    if not filepath.startswith(base_dir):
        raise PermissionError("Path traversal detected")
    with open(filepath, "r") as f:
        return f.read()  # SECURE

# FIX 7: No Sensitive Data in Logs
def login(username, password, stored_hash):
    logging.info(f"Login attempt for user: {username}")  # SECURE — no password
    if authenticate(password, stored_hash):
        return True
    return False

# FIX 8: Input Validation
def set_age(age):
    try:
        user_age = int(age)
        if not (0 < user_age < 150):
            raise ValueError("Age out of valid range")
        return user_age  # SECURE
    except (ValueError, TypeError) as e:
        raise ValueError(f"Invalid age input: {e}")
