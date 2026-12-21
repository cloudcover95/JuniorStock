"""BitNet cognitive bridge — local only, no pull on import failure.
Protocol: goldend-osai-omega/1

Fixes global-before-use. Does not download models.
"""
from __future__ import annotations

import logging
import time
from pathlib import Path
from typing import Any, Optional

try:
    import mlx_lm
    HAS_MLX_LM = True
except ImportError:
    HAS_MLX_LM = False
    mlx_lm = None  # type: ignore

logging.basicConfig(level=logging.INFO, format="[*] %(asctime)s - %(message)s")


class BitNetCognitiveBridge:
    def __init__(self, model_path: str = "", vault_root: Optional[str] = None):
        global HAS_MLX_LM
        if vault_root:
            self.vault_path = Path(vault_root)
        else:
            self.vault_path = Path.home() / ".juniorhome" / "notes" / "quant_brain" / "swarm_logs"
        self.vault_path.mkdir(parents=True, exist_ok=True)
        self.model_path = model_path
        self.model = None
        self.tokenizer = None
        # No automatic load. Operator must pass a local path and call load_local().

    def load_local(self) -> bool:
        global HAS_MLX_LM
        if not HAS_MLX_LM or not self.model_path:
            return False
        try:
            self.model, self.tokenizer = mlx_lm.load(self.model_path)
            return True
        except Exception as e:
            logging.error("MLX load failed: %s", e)
            HAS_MLX_LM = False
            return False

    def generate_debate_log(self, ticker: str, consensus_data: dict[str, Any], context: dict[str, Any]) -> str:
        reasoning = "deterministic log only — no model pull"
        md = (
            f"---\ntags: [swarm, {ticker}]\n"
            f"action: {consensus_data.get('action_proposal', 'HOLD')}\n"
            f"date: {time.strftime('%Y-%m-%d %H:%M:%S')}\n---\n\n"
            f"# Swarm log: {ticker}\n\n{reasoning}\n"
        )
        path = self.vault_path / f"debate_{ticker}_{int(time.time())}.md"
        path.write_text(md, encoding="utf-8")
        return reasoning
