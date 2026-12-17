import sqlite3
import unittest

from app import login as vulnerable_login
from app_fixed import login as fixed_login


class LoginExamplesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.connection = sqlite3.connect(":memory:")
        self.connection.execute(
            "CREATE TABLE users "
            "(id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT)"
        )
        self.connection.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            ("aluna-demo", "hash-de-teste-nao-utilizavel"),
        )

    def tearDown(self) -> None:
        self.connection.close()

    def test_vulnerable_example_accepts_demo_credentials(self) -> None:
        self.assertTrue(
            vulnerable_login(self.connection, "aluna-demo", "hash-de-teste-nao-utilizavel")
        )

    def test_fixed_example_accepts_demo_credentials(self) -> None:
        self.assertTrue(
            fixed_login(self.connection, "aluna-demo", "hash-de-teste-nao-utilizavel")
        )

    def test_fixed_example_rejects_unknown_credentials(self) -> None:
        self.assertFalse(fixed_login(self.connection, "desconhecido", "sem-correspondencia"))


if __name__ == "__main__":
    unittest.main()
