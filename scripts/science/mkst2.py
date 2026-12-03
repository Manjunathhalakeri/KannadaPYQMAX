import io, os, re, sys, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# usage: mkst2.py Sxx -> st/in_Sxx.txt (via mkst.py), st/in_Sxx_NN.txt chunks (~330 lines), st/sample_Sxx.txt
ch = sys.argv[1]
subprocess.run(['python', 'mkst.py', ch], check=True)
L = [l for l in io.open('st/in_%s.txt' % ch, encoding='utf-8').read().split('\n') if l.strip()]
per = 330
for f in os.listdir('st'):
    if re.fullmatch(r'in_%s_\d\d\.txt' % ch, f): os.remove('st/' + f)
n = 0
for i in range(0, len(L), per):
    n += 1
    io.open('st/in_%s_%02d.txt' % (ch, n), 'w', encoding='utf-8').write('\n'.join(L[i:i + per]) + '\n')
step = max(1, len(L) // 240)
io.open('st/sample_%s.txt' % ch, 'w', encoding='utf-8').write('\n'.join(L[::step]) + '\n')
print(ch, 'lines', len(L), 'chunks', n, 'sample', len(L[::step]))
