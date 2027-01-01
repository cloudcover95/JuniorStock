# SPDX-License-Identifier: MIT
# JUNIOR_SVD=0 legacy SVD surface modernized stage148: trit/Betti, descriptive only.
try:
    from engine.trit_manifold import trit_manifold, trit_reconstruct
except ImportError:
    from trit_manifold import trit_manifold, trit_reconstruct  # type: ignore
class KoopmanOperatorDMD:
    """Regime readout via trit/Betti transition (was DMD/SVD)."""
    def __init__(self, target_rank: int = 16): self.target_rank=target_rank
    def extract_dynamics(self, X_current, X_next):
        return {"current": trit_manifold(X_current), "next": trit_manifold(X_next),
                "transition_trits": trit_reconstruct(X_next)}, trit_manifold(X_current)["betti"]
