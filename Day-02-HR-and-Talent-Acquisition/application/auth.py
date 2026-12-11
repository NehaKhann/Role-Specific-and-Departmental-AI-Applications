"""Loopback authentication for synthetic accounts."""
import hashlib
import hmac
import secrets
import time

from storage import database, initialise
from fastapi import HTTPException


def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 600_000)
    return salt + ":" + key.hex()


def provision(role, email, password, employee_id=None):
    initialise()
    if not email.endswith("@example.test") or len(password) < 12 or role not in ROLES:
        raise ValueError("Use a synthetic @example.test account and a password with at least 12 characters.")
    with database() as db:
        if employee_id is not None and (role != "Employee" or not db.execute(
                "SELECT 1 FROM employees WHERE id=? AND status='Active'", (employee_id,)).fetchone()):
            raise ValueError("Link only an Employee account to an active employee record.")
        user_id = db.execute("INSERT INTO users(email,password,role) VALUES(?,?,?)",
                             (email, hash_password(password), role)).lastrowid
        if employee_id is not None:
            db.execute("INSERT INTO employee_accounts(user_id,employee) VALUES(?,?)", (user_id,employee_id))


ROLES = {
    "Administrator": None,
    "Recruiter": {"dashboard","jobs","applications","skills","interviews","offers","assistant"},
    "Hiring manager": {"dashboard","planning","applications","interviews","offers","employees","onboarding","leave","performance","learning","analytics","assistant"},
    "Employee": {"dashboard","leave","assistant"},
    "Applicant": {"portal"},
}


def digest(token):
    return hashlib.sha256(token.encode()).hexdigest()


def login(email, password):
    with database() as db:
        row = db.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if not row or len(password) > 256 or not hmac.compare_digest(row["password"], hash_password(password, row["password"].split(":")[0])):
            raise HTTPException(401, "Invalid sign-in.")
        token = secrets.token_urlsafe(32)
        db.execute("DELETE FROM sessions WHERE expires <= ?", (int(time.time()),))
        db.execute("INSERT INTO sessions VALUES(?,?,?)", (digest(token), row["id"], int(time.time())+8*3600))
        return token


def require_user(request):
    token = request.cookies.get("talent_session", "")
    with database() as db:
        user = db.execute("SELECT users.id,email,role FROM users JOIN sessions ON users.id=sessions.user_id "
                          "WHERE sessions.token=? AND expires>?", (digest(token), int(time.time()))).fetchone()
    if not user:
        raise HTTPException(401, "Sign in to continue.")
    return user, token


def can_view(user, module):
    allowed = ROLES[user["role"]]
    return allowed is None or module in allowed
