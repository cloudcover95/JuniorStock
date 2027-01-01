import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "engine"))
from trit_manifold import JUNIOR_SVD, pack_i2s, trit_manifold, trit_reconstruct
def test_no_svd(): assert JUNIOR_SVD == 0
def test_pack(): assert pack_i2s([0,1,-1,0]) == 0x24
def test_betti():
    r = trit_manifold([[1,2,3],[2,3,4],[-1,-2,-3]])
    assert r["betti"]["nodes"] == 3 and r["advice"] is False
def test_reconstruct_signs():
    assert trit_reconstruct([[2,-4,0]]) == [[2.0,-2.0,0.0]]
