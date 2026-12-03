import json, io, re, os
# usage: mkcls.py -> pre_map.json (rly clear sub-subjects) and cls/in_NN.txt for everything else
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = {
 'Animal Kingdom': 'S12', 'Cell Structure': 'S10', 'Circulatory': 'S12', 'Digestive': 'S12', 'Genetics': 'S10', 'Heredity': 'S10',
 'Hormones': 'S12', 'Human Diseases': 'S13', 'Nervous': 'S12', 'Photosynthesis': 'S11', 'Plant Kingdom': 'S11', 'Skeletal': 'S12',
 'Excretion': 'S12', 'Respiration': 'S12',
 'Acids, Bases': 'S08', 'Atomic Structure': 'S07', 'Carbon & Its': 'S09', 'Chemical Bonding': 'S07', 'Chemical Reactions': 'S08',
 'Electrochemistry': 'S08', 'Fuels': 'S09', 'Matter & Its': 'S07', 'Metals & Non': 'S09', 'Periodic Table': 'S07', 'Solutions & Mixtures': 'S08',
 'Laboratory Chemistry': 'S08', 'Polymers': 'S09', 'Oxidation': 'S08', 'Corrosion': 'S09',
 'Waves': 'S03', 'Simple Machines': 'S02', 'Motion': 'S02', 'Work, Power': 'S02', 'Gravitation': 'S02', 'Magnetic Effects': 'S05',
 'Heat & Thermo': 'S03', 'Modern Physics': 'S06', 'Measurement & Units': 'S01', 'Sound': 'S03', 'Force & Laws': 'S02', 'Light & Optics': 'S04',
 'Electricity': 'S05', 'Dual Nature': 'S06', 'Pressure & Fluid': 'S02',
}
auto = json.load(io.open('dedup_auto.json', encoding='utf-8'))
removed = set(g for v in auto.values() for g in v[1:])
recs = [json.loads(l) for l in io.open('unified.jsonl', encoding='utf-8')]
pre = {}; need = []
for r in recs:
    if r['bad'] or r['gid'] in removed: continue
    if r['src'] == 'rly':
        sub = r['subj'].split(' - ', 1)[1]
        for k, v in M.items():
            if sub.startswith(k): pre[r['gid']] = v; break
        else: need.append(r)
    else: need.append(r)
json.dump(pre, open('pre_map.json', 'w'))
os.makedirs('cls', exist_ok=True)
per = 220; n = 0
for i in range(0, len(need), per):
    n += 1
    with io.open('cls/in_%02d.txt' % n, 'w', encoding='utf-8') as f:
        for r in need[i:i + per]:
            o = ' '.join('(%s) %s' % ('abcde'[j], t[:28]) for j, t in enumerate(r['opts'][:5]))
            f.write('%s | %s | %s\n' % (r['gid'], re.sub(r'\s+', ' ', r['stem'])[:170], o[:120]))
print('premapped', len(pre), 'to classify', len(need), 'files', n)
