# db/database.py
import sqlite3
import os

class Database:
    def __init__(self, db_name="logistech.db"):
        # ensure db file is created in project dir
        self.db_path = os.path.abspath(db_name)
        # allow multithread friendly connect; fine for this project
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._in_transaction = False

    def execute(self, query, params=()):
        """
        Execute a statement. If in an explicit transaction (self._in_transaction),
        do NOT auto-commit here. Otherwise commit immediately.
        """
        self.cursor.execute(query, params)
        if not self._in_transaction:
            self.conn.commit()

    def fetch(self, query, params=()):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def begin(self):
        if self._in_transaction:
            return
        # start a transaction without committing
        self.conn.execute("BEGIN;")
        self._in_transaction = True

    def commit(self):
        if not self._in_transaction:
            # nothing to commit
            return
        self.conn.commit()
        self._in_transaction = False

    def rollback(self):
        if not self._in_transaction:
            return
        self.conn.rollback()
        self._in_transaction = False

    def close(self):
        # if still in transaction, rollback to avoid dangling state
        if self._in_transaction:
            try:
                self.rollback()
            except Exception:
                pass
        self.conn.close()
