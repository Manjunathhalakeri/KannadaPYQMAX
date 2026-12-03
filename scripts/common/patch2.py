s = open("build_book_mk2.py", encoding="utf-8").read()
ff = '@font-face {{ font-family:"BTK"; src:url("file:///{FONTPATH}"); font-weight:400 800; }}\n'
s = s.replace('CSS = f"""\n', 'FONTPATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "BalooTamma2.ttf").replace("\\\\", "/")\nCSS = f"""\n' + ff, 1)
s = s.replace("font-family: Arial, 'Nirmala UI', 'Tunga', sans-serif; font-size:7.6pt; line-height:1.3;", "font-family: 'BTK', 'Nirmala UI', Arial, sans-serif; font-weight:500; font-size:7.6pt; line-height:1.22;")
s = s.replace("b, strong", "b, strong")
s = s.replace("html, body {{ margin:0; padding:0; }}", "html, body {{ margin:0; padding:0; }}\nb, strong, th {{ font-weight:700; }}", 1)
open("build_book_mk2.py", "w", encoding="utf-8").write(s)
