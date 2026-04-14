"""Jeux model — queries for the `jeux` table."""
from database.db import get_connection


def get_all_actifs():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, description FROM jeux WHERE actif = 1")
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_by_id(jeu_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nom, description FROM jeux WHERE id = ?", (jeu_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None
