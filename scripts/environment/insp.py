import pymupdf, sys
sys.stdout.reconfigure(encoding="utf-8")
for p in [r"C:\Users\SCL\Downloads\1588_ENVIRONMENT_&_ECOLOGY_General_Studies_Chapter_wise_Solved_Papers.pdf", r"C:\Users\SCL\Downloads\PW_Environment & Ecology Book_2026-Book.pdf"]:
    d = pymupdf.open(p)
    n = len(d); chars = sum(len(d[i].get_text()) for i in range(0, n, max(1, n // 20)))
    print(p.split("\\")[-1], "pages", n, "sampled chars", chars, "images p5", len(d[min(5, n-1)].get_images()))
