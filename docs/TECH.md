# JuniorStock Tech Sheet

Protocol: goldend-osai-omega/1  
License: MIT  
Envelope: ~45 W, local-first

## Pair

JuniorStock is the research producer. JuniorHome is the gate and vault.

```
JuniorStock cycle / to_home()
        ↓
JuniorHome consume_research
        ↓
privilege-split gate + tritvec + Gaia receipt + FieldCore tick
```

JuniorStock never calls a broker. JuniorHome's live adapter stays behind an explicit toggle.

## Stack

| Layer | Owner | Tech |
|-------|--------|------|
| Protocol | both | `goldend-osai-omega/1`, rate 0.05 |
| Pack | JuniorStock | Winsor-P95 → trit → I2_S |
| Signal | JuniorStock | `PROPOSE_BUY` / `PROPOSE_SELL` / `HOLD` |
| Local mirror | JuniorStock | side, qty, price checks |
| Canonical gate | JuniorHome | wash, caps, rate, paper default |
| Vault | JuniorHome | tritvec, Gaia receipt, FieldCore |
| UI | JuniorHome | 127.0.0.1:8765, read-only |
| Optional hook | JuniorStock | paper only, no Trading MCP call |

## Checks

```bash
make check
```

Home-side: `python -m kernel.checks.stock_phase_check`

## Boundaries

- Equity never uses HID.
- No model pull.
- Live execution is not shipped enabled.
