import pymupdf, os
for key, f, dpi, out in (("gd", r"E:\New folder (7)\Economy _RRB_GROUP_D__CHAPTERWISE.pdf", 110, "hi_png"), ("br", r"E:\New folder (7)\ಬ್ರಹ್ಮಾಸ್ತ್ರ ಅರ್ಥಶಾಸ್ತ್ರ.pdf", 120, "kn_png")):
    d = pymupdf.open(f)
    for i, p in enumerate(d):
        fn = r"E:\History_Kannada_Book\work\eco\%s\%s_%03d.jpg" % (out, key, i + 1)
        if os.path.exists(fn): continue
        p.get_pixmap(dpi=dpi).save(fn, jpg_quality=72)
    print(key, len(d))
