"""Minimal hunspell affix expansion (FLAG num/long/char), one suffix level + cross-product prefixes, honours NEEDAFFIX,
FORBIDDENWORD and ONLYINCOMPOUND (forms marked only-in-compound are dropped). Compounds are NOT generated (open-ended).
Usage: python3 hunexpand.py dic aff > forms.txt   (outputs 'form\tlemma')"""
import sys, re
dic, aff = sys.argv[1], sys.argv[2]
FLAG = 'char'; rules = {}; opts = {}
def flags(s):
    if not s: return []
    if FLAG == 'num': return s.split(',')
    if FLAG == 'long': return [s[i:i+2] for i in range(0, len(s), 2)]
    return list(s)
lines = open(aff, encoding='utf-8', errors='ignore').read().split('\n'); i = 0
while i < len(lines):
    p = lines[i].split()
    if p and p[0] == 'FLAG': FLAG = p[1]
    elif p and p[0] in ('NEEDAFFIX', 'FORBIDDENWORD', 'ONLYINCOMPOUND', 'COMPOUNDPERMITFLAG'): opts[p[0]] = p[1]
    elif p and p[0] in ('SFX', 'PFX') and len(p) == 4 and p[3].isdigit():
        kind, fl, cross, n = p[0], p[1], p[2] == 'Y', int(p[3]); ent = []
        for j in range(1, n + 1):
            q = lines[i + j].split()
            strip = '' if q[2] == '0' else q[2]
            add, _, cont = q[3].partition('/'); add = '' if add == '0' else add
            cond = q[4] if len(q) > 4 else '.'
            rx = re.compile((cond + '$') if kind == 'SFX' else ('^' + cond))
            ent.append((strip, add, flags(cont), rx))
        rules[fl] = (kind, cross, ent); i += n
    i += 1
NEED, FORB, ONLY = opts.get('NEEDAFFIX'), opts.get('FORBIDDENWORD'), opts.get('ONLYINCOMPOUND')
def apply(w, fl):
    k, cross, ent = rules[fl]; out = []
    for strip, add, cont, rx in ent:
        if not rx.search(w): continue
        if k == 'SFX':
            if strip and not w.endswith(strip): continue
            out.append((w[:len(w) - len(strip)] + add if strip else w + add, cont, cross))
        else:
            if strip and not w.startswith(strip): continue
            out.append((add + w[len(strip):], cont, cross))
    return out
w_out = sys.stdout
for n, line in enumerate(open(dic, encoding='utf-8', errors='ignore')):
    if n == 0: continue
    line = line.strip()
    if not line: continue
    st, _, fs = line.split()[0].partition('/'); fs = flags(fs)   # S19 fix: morphological fields (st:/al:/po:) after whitespace
    if FORB in fs: continue
    if ONLY not in fs and NEED not in fs: w_out.write(f'{st}\t{st}\n')
    sfx = [f for f in fs if f in rules and rules[f][0] == 'SFX']; pfx = [f for f in fs if f in rules and rules[f][0] == 'PFX']
    forms = []
    for f in sfx:
        for w, cont, cross in apply(st, f):
            if ONLY in cont: continue
            if NEED not in cont: forms.append((w, cross))
            for c2 in cont:
                if c2 in rules and rules[c2][0] == 'SFX':
                    for w2, cont2, _ in apply(w, c2):
                        if ONLY not in cont2 and NEED not in cont2: forms.append((w2, cross))
    for f in pfx:
        for w, cont, cross in apply(st, f):
            if ONLY not in cont and NEED not in cont: forms.append((w, False))
            for w0, cr in list(forms):
                if cr and cross:
                    for w3, c3, _ in apply(w0, f): forms.append((w3, False))
    for w, _ in forms: w_out.write(f'{w}\t{st}\n')
