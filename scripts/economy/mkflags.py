import io, re, glob, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
names = {}
for l in io.open('chapters.txt', encoding='utf-8'):
    m = re.match(r'\s*(G\d\d)\s*[|:\-\s]+(.*)', l)
    if m: names[m.group(1)] = m.group(2).strip()
corr, drop, note = {}, {}, {}
for f in sorted(glob.glob('au/flags_G*_*.txt')):
    ch = re.search(r'flags_(G\d\d)_', f).group(1)
    for l in io.open(f, encoding='utf-8-sig'):
        p = [x.strip() for x in l.strip().split('|')]
        if len(p) < 3 or not re.match(r'G\d{5}$', p[0]): continue
        if p[1] == 'DROP': drop.setdefault(ch, []).append((p[0], ' | '.join(p[2:])))
        elif p[1] == 'NOTE': note.setdefault(ch, []).append((p[0], ' | '.join(p[2:])))
        elif p[1].startswith('printed'): corr.setdefault(ch, []).append((p[0], p[1], p[2] if len(p) > 2 else '', ' | '.join(p[3:])))
nc = sum(len(v) for v in corr.values()); nd = sum(len(v) for v in drop.values()); nn = sum(len(v) for v in note.values())
o = ['# Economy (Kannada colour book): answers to check', '',
     'Written by an AI from the printed answer keys. Where the key looked wrong, the answer in the book was changed; where a question could not be answered reliably, it was left out. Please check these against a trusted source.', '',
     '- Corrected answers: %d' % nc, '- Questions left out: %d' % nd, '- Notes (key kept, but doubtful): %d' % nn, '',
     'Also left out: 151 questions that were not economics (moved off during sorting), and a few questions cut at page boundaries in the scanned sources. Question ids (G01234) are internal ids from the pool.', '']
for ch in sorted(set(corr) | set(drop) | set(note)):
    o += ['## %s %s' % (ch, names.get(ch, '')), '']
    if ch in corr:
        o += ['### Corrected answers (%d)' % len(corr[ch]), '']
        o += ['- %s: %s, now %s. %s' % (g, a, b, r) for g, a, b, r in corr[ch]]; o.append('')
    if ch in drop:
        o += ['### Left out (%d)' % len(drop[ch]), '']
        o += ['- %s: %s' % x for x in drop[ch]]; o.append('')
    if ch in note:
        o += ['### Notes (%d)' % len(note[ch]), '']
        o += ['- %s: %s' % x for x in note[ch]]; o.append('')
io.open(r'E:\History_Kannada_Book\Economy_Answers_To_Check.md', 'w', encoding='utf-8').write('\n'.join(o))
print('corrected', nc, 'dropped', nd, 'notes', nn)
