import pymupdf, re
d=pymupdf.open(r'C:\Users\SCL\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\scratch-workspaces\ab0b13e3-21cb-4fa0-a4f2-193a93b6d3f4\d9855c3c-795d-42ff-857d-f625aeb5d4ea\scratch-2026-11-04-6f85f7\Polity_Whole_Book_Kannada.pdf')
toc=d.get_toc(); bad=0
for lvl,title,pg in toc[1:]:
    first=d[pg-1].get_text().strip().split('\n')[0]
    num=d[pg-1].get_text()
    foot=re.findall(r'\n(\d+)\s*$', num)
    ok = foot and int(foot[-1])==pg
    if not ok: bad+=1
    print(pg, 'footer', foot[-1:] , first[:40])
print('bad',bad, 'wm', sum('Mahesh' in p.get_text() for p in d))
# answers start page for ch25
for i in range(1026-1, 1055-1):
    if 'ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Answers' in d[i].get_text(): print('ch25 answers start page', i+1); d[i].get_pixmap(dpi=90).save('ans_prev.png'); break
