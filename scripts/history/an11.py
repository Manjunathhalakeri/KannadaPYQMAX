import pymupdf,sys
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Modern History PYQs.pdf')
for i in (12,17,46,65,155,159,167,213,243,366,489):
    p=d[i-1]
    print(i,[ (tuple(round(v) for v in im['bbox']),im['width'],im['height']) for im in p.get_image_info()])
