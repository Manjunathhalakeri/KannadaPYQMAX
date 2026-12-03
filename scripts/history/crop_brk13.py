import os, sys, time, gc, pymupdf
d = r'C:\Users\SCL\Downloads'
f = [x for x in os.listdir(d) if x.endswith('.pdf') and x.startswith('ಬ್ರಹ್ಮ')][0]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
dpi = int(sys.argv[4])
boxes = {'L1': (0, 30, 300, 460), 'L2': (0, 420, 300, 842), 'R1': (280, 30, 595, 460), 'R2': (280, 420, 595, 842)}
doc = pymupdf.open(os.path.join(d, f))
for p in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
    for k, b in boxes.items():
        fn = os.path.join(out, f'p{p:03d}{k}.png')
        if os.path.exists(fn):
            continue
        for t in range(6):
            try:
                doc[p - 1].get_pixmap(dpi=dpi, clip=pymupdf.Rect(*b)).save(fn)
                break
            except Exception as e:
                print('retry', p, k, e); gc.collect(); time.sleep(3)
    print('done', p, flush=True)
