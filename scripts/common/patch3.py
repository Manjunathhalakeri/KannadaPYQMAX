s = open("build_book_mk2.py", encoding="utf-8").read()
a = s.index('FONTPATH = ')
b = s.index('CSS = f"""')
s = s[:a] + 'FDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts").replace("\\\\", "/")\n' + s[b:]
i = s.index('@font-face {{')
j = s.index('\n', i)
s = s[:i] + '@font-face {{ font-family:"BTK"; src:url("file:///{FDIR}/BalooTamma2-Medium.ttf"); font-weight:400; }}\n@font-face {{ font-family:"BTK"; src:url("file:///{FDIR}/BalooTamma2-Bold.ttf"); font-weight:700; }}' + s[j:]
open("build_book_mk2.py", "w", encoding="utf-8").write(s)
