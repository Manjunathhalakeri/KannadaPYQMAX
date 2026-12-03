import io, re
t = io.open(r'E:\History_Kannada_Book\work\finish_ec.py', encoding='utf-8').read()
rep = [
 ('<h1>ಅರ್ಥಶಾಸ್ತ್ರ (Economics)</h1>', '<h1>Economics</h1>'),
 ('ಅಧ್ಯಾಯವಾರು ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳು, ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳು (Chapter-wise Previous Year Questions with Answers and Explanations)', 'Chapter-wise Previous Year Questions with Answers and Explanations'),
 ('<h2>ವಿಷಯ ಸೂಚಿ (Index)</h2>', '<h2>Index</h2>'),
 ('ಅಧ್ಯಾಯ<br>(Ch.)', 'Ch.'),
 ('ಅಧ್ಯಾಯದ ಹೆಸರು (Chapter name)', 'Chapter name'),
 ('ಪ್ರಶ್ನೆಗಳು<br>(Qs)', 'Qs'),
 ('ಪುಟ<br>(Page)', 'Page'),
 ('ಒಟ್ಟು ಪ್ರಶ್ನೆಗಳು (Total questions)', 'Total questions'),
 ('ಈ ಪುಸ್ತಕದಲ್ಲಿ ಒಳಗೊಂಡಿರುವ ಪರೀಕ್ಷೆಗಳ ಹಿಂದಿನ ವರ್ಷದ ಪ್ರಶ್ನೆಗಳು (Exams whose PYQs are covered in this book)', 'Exams whose previous-year questions are covered in this book'),
 ('ಪರೀಕ್ಷೆ (Exam)', 'Exam'),
 ('ವರ್ಷಗಳು<br>(Years)', 'Years'),
 ('ಪ್ರಶ್ನೆ<br>(Qs)', 'Qs'),
 ('ಒಂದೇ ಪ್ರಶ್ನೆ ಹಲವು ಪರೀಕ್ಷೆಗಳಲ್ಲಿ ಬಂದಿದ್ದರೆ ಪ್ರತಿ ಪರೀಕ್ಷೆಗೂ ಎಣಿಸಲಾಗಿದೆ. (A question asked in several exams is counted once under each exam.)', 'A question asked in several exams is counted once under each exam.'),
 ('MODEL = "ಮಾದರಿ ಪ್ರಶ್ನೆಗಳು (Model questions)"', 'MODEL = "Model questions"'),
 ('KAR = "KPSC / KEA / ಕರ್ನಾಟಕದ ಪರೀಕ್ಷೆಗಳು (KAS, FDA, SDA, RFO, PDO, K-SET, TET ಇತ್ಯಾದಿ)"', 'KAR = "KPSC / KEA / Karnataka exams (KAS, FDA, SDA, RFO, PDO, K-SET, TET etc.)"'),
 ('OTHER = "ಇತರ ರಾಜ್ಯ PSC ಮತ್ತು ಇತರ ಪರೀಕ್ಷೆಗಳು (Other state PSCs and exams)"', 'OTHER = "Other state PSCs and other exams"'),
 ('if "ಮಾದರಿ" in t: return MODEL', 'if t == "Model": return MODEL'),
 ('r"^ಅಧ್ಯಾಯ\\s*\\d+\\s*[:：]\\s*"', 'r"^Chapter\\s*\\d+\\s*[:：]\\s*"'),
 ('"Economy - chapter-wise PYQ, Kannada (colour edition)"', '"Economy - chapter-wise PYQ, English (colour edition)"'),
 ('"Economy - chapter-wise PYQ, Kannada', '"Economy - chapter-wise PYQ, English'),
 ('"chE%02d_%s" % (n, KS), "Economy_Chapter_%02d.pdf"', '"chE%02d_%s" % (n, KS), "Economy_Chapter_%02d.pdf"'),
 ('KS = os.environ.get("KEYSUF", "ec")', 'KS = os.environ.get("KEYSUF", "en")'),
]
for a, b in rep:
    if a not in t: print('MISSING:', a[:60])
    t = t.replace(a, b)
t = re.sub(r' \([^()\n"]*[\u0c80-\u0cff][^()\n"]*\)', '', t)
left = [l for l in t.split('\n') if re.search(r'[\u0c80-\u0cff]', l)]
print('lines with Kannada left:', len(left))
for l in left[:12]: print('  ', l[:140])
io.open(r'E:\History_Kannada_Book\work\finish_en.py', 'w', encoding='utf-8').write(t)
