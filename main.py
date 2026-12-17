#!/usr/bin/env python3
"""Cron Job Confessions: monthly, read as minutely.

The excuse grows out of the mistake itself: a letter-swap in machine
logic, the exact 43,200 runs in a 30-day month, punchline dead last.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 140
LINE = (
    "I mistook 'monthly' for 'minutely' - same letters, more "
    "enthusiasm - so enjoy your 43,200th reminder this month."
)

def build_entry_text() -> str:
    return LINE + "\n"

def check_gate(payload: str) -> None:
    assert payload.isascii()
    assert len(payload.strip().splitlines()) == 1
    assert "monthly" in payload and "43,200" in payload
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)

def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target

if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
