# SPDX-License-Identifier: MIT
# JUNIOR_SVD=0 renamed from svd_metal.py stage148: trit/Betti, descriptive only.
try:
    from engine.trit_manifold import trit_manifold
except ImportError:
    from trit_manifold import trit_manifold  # type: ignore
def compute_trit_manifold(tensor_state): return trit_manifold(tensor_state)
compute_hardware_svd=compute_trit_manifold  # legacy name, no SVD compute
