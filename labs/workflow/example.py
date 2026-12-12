"""A resumable tool worker with a durable, approval-gated proposal."""
import json
import sqlite3


def open_store(path):
    db = sqlite3.connect(path, timeout=5)
    db.execute("""CREATE TABLE IF NOT EXISTS jobs(
        id TEXT PRIMARY KEY, tool TEXT NOT NULL, argument TEXT NOT NULL,
        status TEXT NOT NULL, result TEXT)""")
    return db


def propose(db, key, tool, argument):
    if tool not in ("count", "sort") or not isinstance(argument, str):
        raise ValueError("Unknown tool or invalid input")
    with db:
        db.execute("INSERT INTO jobs VALUES(?,?,?,'pending',NULL)", (key, tool, argument))


def approve(db, key):
    with db:
        changed = db.execute(
            "UPDATE jobs SET status='ready' WHERE id=? AND status='pending'", (key,))
        if changed.rowcount != 1:
            raise ValueError("Expected a pending proposal")


def execute(tool, text):
    if tool == "count":
        return len(text.split())
    if tool == "sort":
        return sorted(text.split())
    raise ValueError("Unknown tool")


def resume(db, key, worker=execute):
    # Only pure, bounded local tools may run inside this write transaction.
    with db:
        db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT tool,argument,status,result FROM jobs WHERE id=?",
                         (key,)).fetchone()
        if row is None:
            raise KeyError(key)
        tool, argument, status, result = row
        if status == "done":
            return json.loads(result)
        if status != "ready":
            raise PermissionError("Awaiting approval")
        value = worker(tool, argument)
        db.execute("UPDATE jobs SET status='done',result=? WHERE id=?",
                   (json.dumps(value), key))
        return value


if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    from pathlib import Path

    with TemporaryDirectory() as folder:
        path = Path(folder) / "jobs.db"
        store = open_store(path)
        propose(store, "job-1", "sort", "c b a")
        approve(store, "job-1")
        store.close()
        store = open_store(path)
        print("Resumed", resume(store, "job-1"))
        print("Cached ", resume(store, "job-1"))
        store.close()
