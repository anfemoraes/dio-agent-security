"""Exemplo local e intencionalmente vulnerável para revisão estática.

Este módulo não abre portas nem cria uma aplicação web. Use apenas como fixture
educacional; não conecte a banco de dados ou dados de produção.
"""

import sqlite3


def login(connection: sqlite3.Connection, username: str, password_hash: str) -> bool:
    query = (
        "SELECT id FROM users "
        f"WHERE username = '{username}' AND password_hash = '{password_hash}'"
    )
    return connection.execute(query).fetchone() is not None
