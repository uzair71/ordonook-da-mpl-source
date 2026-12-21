#!/usr/bin/env python3
"""Step 2: apply Ordonook's documented removals to the expanded list (see CHANGES.md).
Usage: python3 make_da_list.py 1-expanded-fullforms.txt removed-RU-3.txt removed-RU-9.txt > 2-ordonook-da-wordlist.txt"""
import sys
words = set(open(sys.argv[1], encoding="utf-8").read().split())
for f in sys.argv[2:]:
    words -= set(open(f, encoding="utf-8").read().split())
sys.stdout.write("".join(w + "\n" for w in sorted(words)))
