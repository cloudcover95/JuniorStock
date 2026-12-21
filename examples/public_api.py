"""Public API example. No network. No broker.
Protocol: goldend-osai-omega/1
"""
from juniorstock import CONTRACT, cycle, summarize

if __name__ == "__main__":
    row = cycle("SYN", 100.0, 1_000_000, score=0.75)
    print(CONTRACT)
    print(summarize([row]))
