import sys
from PIL import Image
ims=[Image.open(sys.argv[1]+f'\\p{p}.png') for p in range(378,388)]
w,h=ims[0].size
c=Image.new('RGB',(w*5,h*2),'white')
for i,im in enumerate(ims): c.paste(im,((i%5)*w,(i//5)*h))
c.save(sys.argv[1]+'\\grid.png')
