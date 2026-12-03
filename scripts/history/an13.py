import pymupdf
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Modern History PYQs.pdf')
for p,clip in ((213,(0,640,595,842)),(243,(0,250,595,470)),(366,(0,500,595,790)),(155,(0,640,595,842)),(167,(0,420,595,700))):
    d[p-1].get_pixmap(dpi=100,clip=pymupdf.Rect(*clip)).save(f'cx_{p}.png')
