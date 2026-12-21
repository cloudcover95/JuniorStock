# JuniorStock Tech Sheet

Protocol: goldend-osai-omega/1  
License: MIT  
Standalone: yes

## Self-contained

A clone of this repo can:

1. Pack telemetry to I2_S
2. Emit a research action (`PROPOSE_*` / `HOLD`)
3. Run the local paper gate
4. Validate the schema
5. Write a local receipt

No JuniorHome install is required for that path.

## Optional

JuniorHome may consume `handoff.to_home()` later for a shared vault and viewport. Skip it if you only want this SDK.

## Stack

| Layer | Tech |
|-------|------|
| Protocol | `goldend-osai-omega/1` |
| Pack | Winsor-P95 → trit → I2_S |
| Signal | research cycle |
| Gate | local paper mirror |
| Record | local JSONL ledger |
| Hook | paper only, no Trading MCP call |

## Checks

```bash
make check
```

## Boundaries

- Not a broker. Not advice.
- No model pull. No execute.
- Equity path does not use HID.
