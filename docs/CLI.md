# Research CLI

Protocol: goldend-osai-omega/1

```bash
python -m juniorstock.cli SYN --close 100 --score 0.7
python -m juniorstock.cli SYN --hook robinhood-grok --class option --score 0.6
```

`--hook robinhood-grok` is paper only. It does not call the Trading MCP server and does not submit an order.
