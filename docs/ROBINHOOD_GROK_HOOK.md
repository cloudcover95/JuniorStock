# Robinhood Grok Bot Hook

Protocol: goldend-osai-omega/1

On 2026-12-17 Robinhood launched a Grok Bot plugin connected to its Trading MCP server (equities, options, crypto).

JuniorStock exposes an **optional research hook** only:

- `juniorstock.hooks.robinhood_grok.hook(...)`
- Paper default
- Local gate first
- `submitted: false`
- Does not call the Trading MCP server
- Live wiring, if ever, stays in JuniorHome behind the privilege-split gate and an explicit operator toggle

Not advice. Not a broker. Own-capital / paper. NFA.
