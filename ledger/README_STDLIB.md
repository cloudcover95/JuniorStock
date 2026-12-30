# Ledger stdlib migration

execution_audit.py (pyarrow.parquet + pandas) violates JSONL-only
storage. execution_audit_stdlib.py preserves the record schema and
sha256 state hashing as append-only JSONL with a full close-chain,
stdlib only, candidate pending adoption as the default ledger.
2026-12-30, Cloud directive pylibs -> stdlibs.
