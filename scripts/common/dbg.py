from PIL import Image
im=Image.open(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\images\1.jpg')
r=im.rotate(90, expand=True)
w,h=r.size
c=r.crop((0,int(h*0.0),w,int(h*0.5))); c=c.resize((c.size[0]*2,c.size[1]*2)); c.save(r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\ref_b.png'); print(c.size)
