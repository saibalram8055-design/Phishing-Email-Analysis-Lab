#!/usr/bin/env python3
"""Basic offline phishing-indicator checker for the included training sample.

This is a learning aid, not a verdict engine. It does not visit URLs,
resolve domains, or verify sender identity.
"""
from pathlib import Path
import re

SAMPLE = Path(__file__).with_name("sample_email.txt")
URL_RE = re.compile(r"https?://[^\s)>]+", re.IGNORECASE)
EMAIL_RE = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.IGNORECASE)

URGENT_TERMS = (
    "urgent", "expires today", "disabled", "immediately",
    "verify your account", "confirm your account"
)

def main():
    if not SAMPLE.exists():
        raise SystemExit("sample_email.txt was not found.")

    text = SAMPLE.read_text(encoding="utf-8")
    lowered = text.lower()

    print("=== Offline Email Review ===")
    for field in ("From:", "Reply-To:", "Subject:"):
        values = [line[len(field):].strip() for line in text.splitlines()
                  if line.lower().startswith(field.lower())]
        print(f"{field} {values[0] if values else '(not present)'}")

    urls = URL_RE.findall(text)
    addresses = sorted(set(EMAIL_RE.findall(text)))
    terms = [term for term in URGENT_TERMS if term in lowered]

    print("\nURLs found (not opened):")
    for url in urls:
        print(f" - {url}")
    if not urls:
        print(" - None")

    print("\nEmail addresses found:")
    for address in addresses:
        print(f" - {address}")
    if not addresses:
        print(" - None")

    print("\nPotential social-engineering language:")
    for term in terms:
        print(f" - {term}")
    if not terms:
        print(" - None")

    print("\nAnalyst reminder: compare From and Reply-To domains, inspect full")
    print("headers and authentication results, and verify requests via a")
    print("known-good channel. Findings require human review.")

if __name__ == "__main__":
    main()
