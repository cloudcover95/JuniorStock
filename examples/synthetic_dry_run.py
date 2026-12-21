"""Synthetic research dry-run. No network. No broker.
Protocol: goldend-osai-omega/1
"""
from juniorstock.engines.swarm.research_runner import run_research
from juniorstock.core.trit_pack import pack_telemetry

if __name__ == "__main__":
    raw = {"close": 123.45, "volume": 2_500_000}
    payload = run_research("SYN", raw, asset_type="EQUITY", consensus_score=0.75, qty=1.0)
    pack = pack_telemetry(raw["close"], raw["volume"])
    print("action", payload["action"])
    print("hardware_allowed", payload["hardware_allowed"])
    print("i2s_bytes", len(pack["i2s_hex"]) // 2)
    print("handoff", payload["handoff"])
