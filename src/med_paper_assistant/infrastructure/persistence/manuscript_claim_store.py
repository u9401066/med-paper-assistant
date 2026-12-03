"""Versioned, project-local writing decisions and their uses in persisted prose."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class ManuscriptClaimStore:
    """Keep prior claim versions and serialize changes from cooperating hosts."""

    def __init__(self, project_dir: Path) -> None:
        self.path = project_dir / ".memory" / "manuscript-claims.sqlite3"
        if not self.path.resolve().is_relative_to(project_dir.resolve()):
            raise ValueError("The claim database must stay inside its project.")

    @contextmanager
    def _connection(self, *, write: bool = False) -> Iterator[sqlite3.Connection]:
        if write:
            self.path.parent.mkdir(parents=True, exist_ok=True)
        mode = "rwc" if write else "ro"
        db = sqlite3.connect(f"{self.path.resolve().as_uri()}?mode={mode}", uri=True, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            if write:
                db.execute("BEGIN IMMEDIATE")
                db.execute(
                    "CREATE TABLE IF NOT EXISTS claims (id TEXT, version INTEGER, payload TEXT, "
                    "PRIMARY KEY(id, version))"
                )
                db.execute(
                    "CREATE TABLE IF NOT EXISTS outcomes (id TEXT, version INTEGER, payload TEXT, "
                    "PRIMARY KEY(id, version))"
                )
                db.execute(
                    "CREATE TABLE IF NOT EXISTS passages (seq INTEGER PRIMARY KEY, id TEXT, version INTEGER, "
                    "filename TEXT, section TEXT, slot TEXT, quote TEXT, paragraph_sha256 TEXT)"
                )
            else:
                db.execute("BEGIN")
            yield db
            db.commit()
        finally:
            db.close()

    def snapshot(self) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        if not self.path.is_file():
            return [], []
        with self._connection() as db:
            claims = [
                {**json.loads(row["payload"]), "version": row["version"]}
                for row in db.execute(
                    "SELECT c.payload, c.version FROM claims c JOIN "
                    "(SELECT id, MAX(version) AS version FROM claims GROUP BY id) latest "
                    "USING (id, version) ORDER BY id"
                )
            ]
            links = [
                dict(row)
                for row in db.execute(
                    "SELECT * FROM passages WHERE seq IN "
                    "(SELECT MAX(seq) FROM passages GROUP BY id, filename, section, slot) "
                    "ORDER BY id, section, filename, slot"
                )
            ]
        return claims, links

    def record(self, card: dict[str, Any], expected_version: int | None) -> int:
        with self._connection(write=True) as db:
            plan = db.execute(
                "SELECT MAX(version) FROM outcomes WHERE id=?", (card["claim_id"],)
            ).fetchone()[0]
            if card.get("plan_version") != plan:
                raise ValueError(f"Read the current declaration and use plan_version={plan}.")
            return self._save_version(db, card, expected_version, outcome=False)

    @staticmethod
    def _save_version(
        db: sqlite3.Connection, data: dict[str, Any], expected_version: int | None, *, outcome: bool
    ) -> int:
        key = data["claim_id"]
        payload = json.dumps(data, ensure_ascii=False, sort_keys=True)
        select = (
            "SELECT version, payload FROM outcomes WHERE id=? ORDER BY version DESC LIMIT 1"
            if outcome
            else "SELECT version, payload FROM claims WHERE id=? ORDER BY version DESC LIMIT 1"
        )
        last = db.execute(select, (key,)).fetchone()
        if last and last["payload"] == payload:
            return int(last["version"])
        version = int(last["version"]) if last else 0
        if (expected_version or 0) != version:
            raise ValueError(
                f"Record changed. Re-read manuscript and supply expected_version={version}."
            )
        if outcome and version and not data.get("amendment_reason"):
            raise ValueError("Changing a declaration requires an amendment_reason.")
        insert = (
            "INSERT INTO outcomes VALUES (?, ?, ?)"
            if outcome
            else "INSERT INTO claims VALUES (?, ?, ?)"
        )
        db.execute(insert, (key, version + 1, payload))
        return version + 1

    def register(self, plan: dict[str, Any], expected_version: int | None) -> int:
        with self._connection(write=True) as db:
            return self._save_version(db, plan, expected_version, outcome=True)

    def outcomes(self) -> list[dict[str, Any]]:
        if not self.path.is_file():
            return []
        with self._connection() as db:
            if not db.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='outcomes'"
            ).fetchone():
                return []
            return [
                {**json.loads(row["payload"]), "version": row["version"]}
                for row in db.execute(
                    "SELECT payload, version FROM outcomes JOIN "
                    "(SELECT id, MAX(version) AS version FROM outcomes GROUP BY id) USING (id, version) ORDER BY id"
                )
            ]

    def link(
        self,
        claim_id: str,
        version: int,
        filename: str,
        section: str,
        slot: str,
        quote: str,
        paragraph_sha256: str,
        expected_seq: int | None = None,
    ) -> None:
        with self._connection(write=True) as db:
            last = db.execute("SELECT MAX(version) FROM claims WHERE id=?", (claim_id,)).fetchone()[
                0
            ]
            if last != version:
                raise ValueError(
                    "Claim version changed. Re-read manuscript before linking this passage."
                )
            previous = db.execute(
                "SELECT version, quote, paragraph_sha256, seq FROM passages WHERE "
                "id=? AND filename=? AND section=? AND slot=? ORDER BY seq DESC LIMIT 1",
                (claim_id, filename, section, slot),
            ).fetchone()
            if previous and tuple(previous)[:3] == (version, quote, paragraph_sha256):
                return
            if expected_seq is not None and (not previous or previous["seq"] != expected_seq):
                raise ValueError("This passage binding changed. Reread the current link first.")
            db.execute(
                "INSERT INTO passages (id, version, filename, section, slot, quote, paragraph_sha256) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (claim_id, version, filename, section, slot, quote, paragraph_sha256),
            )
