import pymupdf
d=pymupdf.open(r'C:\Users\SCL\Downloads\CSE Medieval History PYQs [1979 - 2024] A.pdf')
print(len(d))
tot=0
for i,p in enumerate(d):
    imgs=p.get_images(full=True)
    big=[im for im in imgs if im[2]>100 and im[3]>100]
    dr=len(p.get_drawings())
    if big: print(i+1,len(big),[ (im[2],im[3]) for im in big][:4], 'draw',dr)
