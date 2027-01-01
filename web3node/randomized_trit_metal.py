# SPDX-License-Identifier: MIT
# JUNIOR_SVD=0 renamed from rsvd_metal.py stage148: trit/Betti, descriptive only.
try:
    from engine.trit_manifold import trit_manifold, trit_reconstruct
except ImportError:
    from trit_manifold import trit_manifold, trit_reconstruct  # type: ignore
def compute_trit_projection(A, target_rank=None, **_kw):
    """Deterministic trit projection replacing randomized SVD."""
    return trit_reconstruct(A), trit_manifold(A)
compute_hardware_rsvd=compute_trit_projection  # legacy name, no SVD compute
