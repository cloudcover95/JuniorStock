# SPDX-License-Identifier: MIT
# JUNIOR_SVD=0 legacy SVD surface modernized stage148: trit/Betti, descriptive only.
import math
try:
    from engine.trit_manifold import trit_manifold, trit_reconstruct
except ImportError:
    from trit_manifold import trit_manifold, trit_reconstruct  # type: ignore
class ThermodynamicManifold:
    """Entropy of row-norm distribution + Betti (was singular values)."""
    def __init__(self, target_rank: int = 64): self.target_rank=target_rank
    def calculate_state_entropy(self, norms):
        vals=[float(x) for x in (norms.tolist() if hasattr(norms,"tolist") else norms)]
        s=sum(vals)
        return -sum((v/s)*math.log(v/s+1e-9) for v in vals) if s else 0.0
    def collapse_and_measure(self, state_tensor):
        m=trit_manifold(state_tensor)
        return trit_reconstruct(state_tensor), self.calculate_state_entropy(m["row_norms"])
