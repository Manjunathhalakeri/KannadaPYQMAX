import pymupdf, sys
sys.stdout.reconfigure(encoding="utf-8")
src = {"txt_1588.txt": r"C:\Users\SCL\Downloads\1588_ENVIRONMENT_&_ECOLOGY_General_Studies_Chapter_wise_Solved_Papers.pdf",
       "txt_pw.txt": r"C:\Users\SCL\Downloads\PW_Environment & Ecology Book_2026-Book.pdf"}
for out, p in src.items():
    d = pymupdf.open(p)
    with open(out, "w", encoding="utf-8") as f:
        for i, pg in enumerate(d):
            f.write("=====PAGE %d=====\n" % (i + 1)); f.write(pg.get_text()); f.write("\n")
    print(out, len(d), "pages")
