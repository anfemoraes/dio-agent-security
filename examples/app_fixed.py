"""Versão corrigida do exemplo: valores SQL são passados como parâmetros."""

import sqlite3


def login(connection: sqlite3.Connection, username: str, password_hash: str) -> bool:
    query = "SELECT id FROM users WHERE username = ? AND password_hash = ?"
    return connection.execute(query, (username, password_hash)).fetchone() is not None
