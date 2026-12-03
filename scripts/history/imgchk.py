import pymupdf,re,sys
sys.stdout.reconfigure(encoding='utf-8')
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Medieval History PYQs [1979 - 2024] A.pdf')
for i,p in enumerate(d):
    if i<3: continue
    imgs=[im for im in p.get_image_info() if im['bbox'][2]-im['bbox'][0]>60 and im['bbox'][3]-im['bbox'][1]>40]
    if not imgs: continue
    blocks=[b for b in p.get_text('blocks') if b[6]==0]
    for im in imgs:
        y0,y1=im['bbox'][1],im['bbox'][3]
        before=[b for b in blocks if b[3]<=y0+2]; after=[b for b in blocks if b[1]>=y1-2]
        pb=before[-1][4].strip()[:60].replace('\n',' ') if before else ''
        na=after[0][4].strip()[:60].replace('\n',' ') if after else ''
        # flag if before text looks like question and after like option or 'codes'
        flag = bool(re.match(r'^\d+\.',pb)) or bool(re.match(r'^(A\.|\(a\)|Codes|Select|Which|The )',na)) or 'map' in pb.lower() or 'List' in pb
        print(i+1,'FLAG' if flag else '    ','|',pb,'||',na)
