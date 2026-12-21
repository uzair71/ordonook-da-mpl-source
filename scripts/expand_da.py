#!/usr/bin/env python3
"""Step 1: expand Stavekontrolden da_DK.dic + da_DK.aff into the Danish full-form list used by Ordonook.
Rules: every stem expanded with its affix rules (hunexpand.py, unmunch); keep single tokens of letters only; drop
capitalised entries (proper names); Unicode NFC; lower-case.
Usage: python3 expand_da.py da_DK.dic da_DK.aff > 1-expanded-fullforms.txt"""
import os, subprocess, sys, unicodedata
dic, aff = sys.argv[1:3]
here = os.path.dirname(os.path.abspath(__file__))
out = subprocess.run([sys.executable, os.path.join(here, "hunexpand.py"), dic, aff], capture_output=True).stdout.decode("utf-8", "ignore")
full = set()
for w in out.split("\n"):
    w = unicodedata.normalize("NFC", w.split("\t")[0].strip())
    if w and all(ch.isalpha() for ch in w) and not w[0].isupper():
        full.add(w.lower())
sys.stdout.write("".join(w + "\n" for w in sorted(full)))
