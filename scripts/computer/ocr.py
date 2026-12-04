import asyncio, winocr, pymupdf, sys, io
from PIL import Image
name, pdf = sys.argv[1], sys.argv[2]
d = pymupdf.open(pdf)
out = io.open("txt_%s.txt" % name, "w", encoding="utf-8")
async def main():
    for i in range(len(d)):
        pm = d[i].get_pixmap(dpi=200)
        img = Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
        w, h = img.size
        top, bot = int(h * 0.055), int(h * 0.93)
        out.write("=====PAGE %d=====\n" % (i + 1))
        for box in ((0, top, w // 2, bot), (w // 2, top, w, bot)):
            r = await winocr.recognize_pil(img.crop(box), 'en')
            for ln in r.lines: out.write(ln.text + "\n")
            out.write("=====COL=====\n")
        out.flush()
        if i % 20 == 0: print(name, i, flush=True)
asyncio.run(main())
out.close()
