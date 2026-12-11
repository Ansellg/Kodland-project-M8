import sqlite3
from datetime import datetime
from config import DB_NAME


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS specialist_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            username TEXT NOT NULL,
            department TEXT NOT NULL,
            question TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def save_question(user_id: str, username: str, department: str, question: str) -> int:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO specialist_tickets (user_id, username, department, question, status, created_at)
        VALUES (?, ?, ?, ?, 'Pending', ?)
    """, (str(user_id), username, department, question, created_at))
    ticket_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return ticket_id


def get_tickets_by_department(department: str) -> list:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, username, question, status, created_at
        FROM specialist_tickets
        WHERE department = ? AND status = 'Pending'
        ORDER BY id ASC
    """, (department,))
    rows = cursor.fetchall()
    conn.close()
    return rows


def resolve_ticket(ticket_id: int) -> bool:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE specialist_tickets
        SET status = 'Resolved'
        WHERE id = ?
    """, (ticket_id,))
    updated = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return updated