# Hardware Layers

Protocol: goldend-osai-omega/1

| Layer | What | Required |
|-------|------|----------|
| L0 | stdlib I2_S pack | yes |
| L1 | numpy | optional |
| L2 | MLX | optional |
| L3 | C / NEON kernel | optional, operator |

None of these place an order. None enable HID on equity. Crispy-mouse is not a stock layer.

```python
from juniorstock.layers import probe, select
probe()
select("L1")
```
