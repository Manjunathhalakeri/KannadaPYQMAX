import io, re, os, sys
# usage: mk_en_subject.py <subdir> <Subject> <chapter-count>   e.g. geo Geography 25
sub, subj, nch = sys.argv[1], sys.argv[2], int(sys.argv[3])
work = r'E:\History_Kannada_Book\work'; d = os.path.join(work, sub)
t = io.open(os.path.join(d, 'assemble_ch.py'), encoding='utf-8').read()
t = t.replace("'au/out_%s_%02d.txt'", "'au_en/out_%s_%02d.txt'")
t = t.replace("'book/%s'", "'book_en/%s'").replace("'book/%s/", "'book_en/%s/")
t = t.replace("kn, en = topics.get(s, ('', ''))\n        out.append('### %d.%d %s (%s)' % (num, s, kn, en))", "kn, en = topics.get(s, ('', ''))\n        out.append('### %d.%d %s' % (num, s, en))")
# chapter title + meta: replace everything from the 'title =' line to the extras_tb write
i = t.index("title = "); j = t.index("io.open('book_en/%s/extras_tb.md'")
new = ("_cn = chap.get(ch, ch); _m = re.search(r'\\(([^()]*)\\)\\s*$', _cn); _cn = _m.group(1) if _m else _cn\n"
       "title = 'Chapter %d: %s' % (num, _cn)\n"
       "io.open('book_en/%s/meta.txt' % ch, 'w', encoding='utf-8').write(\n"
       "    'title=%s\\nsub=Previous-year questions from UPSC CSE, SSC, RRB, TGT/PGT, KPSC/KSP/KEA and other state exams, each followed by its answer and explanation.\\ndoctitle=" + subj + " Chapter %d (English)\\n' % (title, num))\n")
t = t[:i] + new + t[j:]
assert 'au_en/out_' in t and 'book_en/' in t and 'Chapter %d: %s' in t
io.open(os.path.join(d, 'assemble_en.py'), 'w', encoding='utf-8').write(t)
# job scheduler
s = io.open(os.path.join(work, 'eco', 'next_en.py'), encoding='utf-8').read()
s = s.replace("for c in range(2, 16):", "for c in range(1, %d):" % (nch + 1))
s = s.replace("len(grp) < 3", "len(grp) < 4")
io.open(os.path.join(d, 'next_en.py'), 'w', encoding='utf-8').write(s)
os.makedirs(os.path.join(d, 'au_en'), exist_ok=True)
print('ok', sub)
