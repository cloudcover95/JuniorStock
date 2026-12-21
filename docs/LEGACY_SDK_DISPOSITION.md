# Legacy JuniorStock_SDK Disposition

Protocol: goldend-osai-omega/1

## Updated into ecosystem

| Legacy file | Now |
|-------------|-----|
| `universal_asset.py` | `src/juniorstock/core/universal_asset.py` |
| `tensor_engine.py` (KPZ) | already at `src/juniorstock/core/tensor_engine.py` |
| `atml_engine.py` (MLX TernaryLinear) | optional; use `apple_silicon` extra. Prefer I2_S pack path for new work. |

## Archived / not on hot path

| Legacy file | Disposition |
|-------------|-------------|
| `server.py`, `index.html`, `agent.py` | UI moves to JuniorHome module. Agent used `mlx_lm` model pull — refused. Use `kernel/harness/local_infer.py`. |
| `mlx_manifold.py` (SVD) | Research only. New default pack path is Winsor-P95 → I2_S (see JuniorDrive trit core). |
| Old `pyproject.toml` (setuptools, mlx required) | Superseded by current hatch `pyproject.toml`. |

## Vault

Operator may copy original SDK trees into `vault/` locally. Do not commit secrets or model weights.
