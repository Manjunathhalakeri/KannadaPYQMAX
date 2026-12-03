import pymupdf, sys
sys.stdout.reconfigure(encoding="utf-8")
d = pymupdf.open(r"C:\Users\SCL\Downloads\1588_ENVIRONMENT_&_ECOLOGY_General_Studies_Chapter_wise_Solved_Papers.pdf")
p = d[9]
for b in p.get_text("blocks"):
    if "Carrying" in b[4] or "Pyramid" in b[4] or "(d)" in b[4]: print(round(b[1]), repr(b[4][:120]))
print(len(p.get_images()), len(p.get_drawings()))
