from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Dict, Iterator, Optional


@contextmanager
def _connect(db_path: Path) -> Iterator[sqlite3.Connection]:
	conn = sqlite3.connect(str(db_path))
	try:
		yield conn
	finally:
		conn.commit()
		conn.close()


class RunStore:
	"""A minimal SQLite store for simulation runs and metadata."""

	def __init__(self, db_path: str | Path = "space_explorer.db") -> None:
		self.db_path = Path(db_path)
		self._ensure_schema()

	def _ensure_schema(self) -> None:
		with _connect(self.db_path) as conn:
			conn.execute(
				"""
				CREATE TABLE IF NOT EXISTS runs (
					id INTEGER PRIMARY KEY AUTOINCREMENT,
					name TEXT NOT NULL,
					config_json TEXT NOT NULL,
					results_json TEXT NOT NULL,
					created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
				);
				"""
			)

	def save_run(self, name: str, config: Dict, results: Dict) -> int:
		payload_cfg = json.dumps(config)
		payload_res = json.dumps(results)
		with _connect(self.db_path) as conn:
			cur = conn.execute(
				"INSERT INTO runs (name, config_json, results_json) VALUES (?, ?, ?)",
				(name, payload_cfg, payload_res),
			)
			return int(cur.lastrowid)

	def load_run(self, run_id: int) -> Optional[Dict]:
		with _connect(self.db_path) as conn:
			cur = conn.execute("SELECT id, name, config_json, results_json, created_at FROM runs WHERE id = ?", (run_id,))
			row = cur.fetchone()
			if not row:
				return None
			return {
				"id": int(row[0]),
				"name": str(row[1]),
				"config": json.loads(row[2]),
				"results": json.loads(row[3]),
				"created_at": row[4],
			}



