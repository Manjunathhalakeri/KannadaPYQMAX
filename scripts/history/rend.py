import pymupdf,sys
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Medieval History PYQs [1979 - 2024] A.pdf')
for n in map(int,sys.argv[1:]):
    d[n-1].get_pixmap(dpi=90).save(rf'pngM\p{n}.png')
