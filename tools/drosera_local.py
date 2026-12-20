#!/usr/bin/env python3
"""Own-endpoint comprehension breadcrumb, disclosed logging, bounded. No poison/endless trap."""
def classify(headers): return "agent" if headers.get("X-Agent-Purpose") else "unknown"
