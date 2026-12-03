src = open("build_book.py", encoding="utf-8").read()
a = """        h += f'<p><b>Elimination logic:</b> {inline(a["elim"])}</p>'"""
b = """        for part in a["elim"].split(" || "):
            if part.strip(): h += f'<p>{inline(part.strip())}</p>'"""
if a not in src: raise SystemExit("pattern not found")
open("build_book_m.py", "w", encoding="utf-8").write(src.replace(a, b))
print("ok")
