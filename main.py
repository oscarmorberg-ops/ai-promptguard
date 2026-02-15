#!/usr/bin/env python3
import sys
prompt = sys.argv[1] if len(sys.argv) > 1 else ""
if "ignore previous" in prompt.lower():
    print("🚨 DANGEROUS: jailbreak (HIGH risk)")
else:
    print("✅ Safe prompt")
