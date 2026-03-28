#!/usr/bin/env python3
"""autokey - Autokey cipher (plaintext extends the key)."""
import sys
def encrypt(text, key):
    key = key.upper(); result = []; full_key = list(key)
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            k = ord(full_key[len(result)] if len(result) < len(full_key) else "A") - ord("A")
            enc = chr((ord(c) - base + k) % 26 + base)
            result.append(enc)
            full_key.append(c.upper())
        else: result.append(c)
    return "".join(result)
def decrypt(text, key):
    key = key.upper(); result = []; full_key = list(key)
    ki = 0
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            k = ord(full_key[ki]) - ord("A")
            dec = chr((ord(c) - base - k) % 26 + base)
            result.append(dec)
            full_key.append(dec.upper())
            ki += 1
        else: result.append(c)
    return "".join(result)
if __name__ == "__main__":
    if len(sys.argv) < 4: print("Usage: autokey <encrypt|decrypt> <key> <text>"); sys.exit(1)
    cmd, key, text = sys.argv[1], sys.argv[2], " ".join(sys.argv[3:])
    print(encrypt(text, key) if cmd == "encrypt" else decrypt(text, key))
