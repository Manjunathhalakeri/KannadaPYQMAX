s = open("build_book_mk2.py", encoding="utf-8").read()
s = s.replace(".mm {{ font-size:6.8pt; line-height:1.32; }}", ".mm {{ font-size:6.8pt; line-height:1.45; }}")
open("build_book_mk2.py", "w", encoding="utf-8").write(s)
