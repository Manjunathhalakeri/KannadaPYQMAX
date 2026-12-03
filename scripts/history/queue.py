import glob, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
launched = set(open("launched.txt").read().split()) if os.path.exists("launched.txt") else {"H08_01","H08_02","H08_03","H08_04","H08_05","H08_06","H01_01","H01_02","H01_03"}
allc = []
for f in sorted(glob.glob("au/in_H*_*.txt")):
    m = re.match(r"au/in_(H\d+)_(\d+)\.txt", f.replace("\\", "/")); allc.append(m.group(1) + "_" + m.group(2))
todo = [c for c in allc if c not in launched][:n]
for c in todo: print(c)
open("launched.txt", "w").write("\n".join(sorted(launched | set(todo))))
print("remaining after this:", len([c for c in allc if c not in launched and c not in todo]))
