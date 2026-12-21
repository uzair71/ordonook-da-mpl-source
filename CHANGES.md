# CHANGES (MPL 1.1 §3.3)

These files are Modifications derived, directly or indirectly, from Original Code provided by the Initial Developer,
Foreningen for frit tilgængelige sprogværktøjer (Stavekontrolden, http://www.stavekontrolden.dk), da_DK.dic and
da_DK.aff version 2.9.101 (2026-06-07), which are based on data from Det Danske Sprog- og Litteraturselskab.

| Date | Change | Files |
|---|---|---|
| 2026-12-13 | Expanded every stem with its affix rules (unmunch); kept single tokens of letters only; dropped capitalised entries (proper names); Unicode NFC; lower-case | scripts/expand_da.py, scripts/hunexpand.py, modified/1-expanded-fullforms.txt |
| 2026-12-13 | RU-3: removed 58 entries (see the removed-RU-3 files for the words and reasons) | modified/removed-RU-3*.* |
| 2026-12-14 | RU-9: removed 140 entries (see the removed-RU-9 files for the words and reasons) | modified/removed-RU-9*.* |
| 2026-12-14 | The final list is sorted by word frequency and packed into Ordonook's browser data files; frequency data (CC BY-SA 4.0, separate licence) is not part of this package | - |

Reproduce: python3 scripts/expand_da.py original/da_DK.dic original/da_DK.aff > 1.txt; python3 scripts/make_da_list.py 1.txt modified/removed-RU-3.txt modified/removed-RU-9.txt > 2.txt (byte-identical to modified/).
Result: modified/2-ordonook-da-wordlist.txt (695851 words) is the Danish word list Ordonook ships.