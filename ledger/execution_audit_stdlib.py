# SPDX-License-Identifier: MIT
"""Stdlib execution ledger (supersedes the parquet/pandas ledger).

Legacy ledger/execution_audit.py persists via pyarrow.parquet +
pandas, which violates the JuniorHome JSONL-only storage rule and
the pylibs->stdlibs migration directive (Cloud 2026-12-30). This
module keeps the same record schema and sha256 state hashing, but
appends JSONL rows with a full close-chain: each row carries
prev_close and close = sha256(prev_close + canonical row), so the
quant brain ledger data is preserved and verifiable with stdlib
only. Candidate: wiring it as the default ExecutionLedger is a
separate adoption step, not a silent swap.
"""
from __future__ import annotations
import hashlib, json, pathlib, time

class StdlibExecutionLedger:
    def __init__(self, ledger_path="juniorstock/ledger/audit_trail.jsonl"):
        self.ledger_path = pathlib.Path(ledger_path)
        self._prev = self._tip()

    def _tip(self):
        if not self.ledger_path.exists():
            return ""
        last = ""
        for line in self.ledger_path.read_text().splitlines():
            if line.strip():
                last = json.loads(line)["close"]
        return last

    @staticmethod
    def _state_hash(payload):
        canon = json.dumps(payload, sort_keys=True, default=str)
        return hashlib.sha256(canon.encode()).hexdigest()

    def record_action(self, action_type, target, payload, status):
        record = {"timestamp_ns": time.time_ns(),
                  "action_type": action_type, "target_node": target,
                  "status": status,
                  "state_hash": self._state_hash(payload),
                  "prev_close": self._prev}
        record["close"] = hashlib.sha256(
            (self._prev + json.dumps(record, sort_keys=True)).encode()
        ).hexdigest()
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        with self.ledger_path.open("a") as f:
            f.write(json.dumps(record, sort_keys=True) + "\n")
        self._prev = record["close"]
        return record

    def verify_chain(self):
        prev, n = "", 0
        if not self.ledger_path.exists():
            return {"rows": 0, "ok": True}
        for line in self.ledger_path.read_text().splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if row["prev_close"] != prev:
                return {"rows": n, "ok": False}
            body = {k: v for k, v in row.items() if k != "close"}
            expect = hashlib.sha256(
                (prev + json.dumps(body, sort_keys=True)).encode()).hexdigest()
            if expect != row["close"]:
                return {"rows": n, "ok": False}
            prev, n = row["close"], n + 1
        return {"rows": n, "ok": True}
