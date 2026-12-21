"""Dry-run: research payload only. No broker.
Protocol: goldend-osai-omega/1
"""
from juniorstock.engines.swarm.research_runner import run_research

if __name__ == "__main__":
    raw = {"close": 100.0, "volume": 1_000_000}
    payload = run_research("EXAMPLE", raw, asset_type="EQUITY", consensus_score=0.8, qty=1.0)
    print(payload)
