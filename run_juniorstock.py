"""Research runner. 127.0.0.1 only. Paper. No execute.
Protocol: goldend-osai-omega/1
"""
from __future__ import annotations

import logging
import time

logging.basicConfig(level=logging.INFO, format="[*] %(message)s")

try:
    import yfinance as yf
except ImportError:
    yf = None

from juniorstock.feeds.safe_yf import as_scalar, closes_from_download
from juniorstock.core.trit_pack import pack_telemetry
from juniorstock.engines.swarm.research_runner import run_research

ACTIVE = ["SPY"]


def one_pulse(ticker: str) -> dict | None:
    if yf is None:
        logging.info("yfinance not installed — skip")
        return None
    raw = yf.download(ticker, period="5d", interval="1d", progress=False)
    df = closes_from_download(raw, ticker)
    if df is None:
        return None
    close = as_scalar(df["Close"].values[-1])
    volume = as_scalar(df["Volume"].values[-1]) if "Volume" in df.columns else 0.0
    payload = run_research(ticker, {"close": close, "volume": volume}, asset_type="EQUITY", consensus_score=0.5, qty=0.0)
    pack = pack_telemetry(close, volume)
    logging.info("[paper] %s close=%.2f pack_bytes=%s", ticker, close, len(pack.get("i2s_hex", "")) // 2)
    return payload


def main() -> None:
    logging.info("Research runner. 127.0.0.1 mindset. No bind. No execute.")
    for t in ACTIVE:
        try:
            one_pulse(t)
        except Exception as e:
            logging.error("%s: %s", t, e)
        time.sleep(1)


if __name__ == "__main__":
    main()
