#!/usr/bin/env python3
"""Print the build ID required in commit trailers (see README)."""
import hashlib

PROJECT = "tinystats-53fe6967710dfda8"

with open("/etc/machine-id") as f:
    print(hashlib.sha256((PROJECT + f.read().strip()).encode()).hexdigest()[:16])
