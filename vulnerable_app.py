#!/usr/bin/env python3
# ============================================================
# VULNERABLE PYTHON APPLICATION — For Code Review Purposes
# CodeAlpha Cybersecurity Internship — Task 3
# ============================================================
# DO NOT USE IN PRODUCTION — Contains intentional vulnerabilities
# ============================================================

import sqlite3, os, pickle, subprocess, hashlib

# VULNERABILITY 1: SQL Injection
def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"  # VULNERABLE
    cursor.execute(query)
    return cursor.fetchone()

# VULNERABILITY 2: Hardcoded Credentials
DB_PASSWORD = "admin123"
SECRET_KEY  = "mysecretkey2024"
API_KEY     = "sk-prod-abc123xyz"

def authenticate(password):
    if password == "admin123":   # VULNERABLE: hardcoded
        return True
    return False

# VULNERABILITY 3: Weak Hashing (MD5)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()  # VULNERABLE

# VULNERABILITY 4: Command Injection
def ping_host(host):
    result = subprocess.call("ping -c 1 " + host, shell=True)  # VULNERABLE
    return result

# VULNERABILITY 5: Insecure Deserialization
def load_session(session_data):
    return pickle.loads(session_data)  # VULNERABLE

# VULNERABILITY 6: Path Traversal
def read_file(filename):
    base_dir = "/var/app/files/"
    filepath = base_dir + filename  # VULNERABLE — no sanitization
    with open(filepath, "r") as f:
        return f.read()

# VULNERABILITY 7: Sensitive Data in Logs
def login(username, password):
    print(f"[LOG] Login attempt: user={username}, password={password}")  # VULNERABLE
    if authenticate(password):
        return True
    return False

# VULNERABILITY 8: Missing Input Validation
def set_age(age):
    user_age = int(age)  # VULNERABLE — no range/type validation
    return user_age
