import io, re, os
S = r"E:\History_Kannada_Book\work\env"; D = r"E:\History_Kannada_Book\work\comp"
def rd(p): return io.open(p, encoding="utf-8-sig").read()
def wr(p, t): io.open(p, "w", encoding="utf-8", newline="\n").write(t)
for fn in ["unify.py","mkcls.py","prep_ch.py","mkst.py","merge_st.py","mkau.py","assemble_ch.py","assemble_en.py","next_au.py","next_en.py","mk_enin.py","check_en.py","mkmap.py"]:
    t = rd(os.path.join(S, fn))
    if fn == "unify.py": t = t.replace('order = ["raw_yct", "raw_pw"]', 'order = ["raw_comp"]')
    t = t.replace("in_V*", "in_C*").replace("out_V*", "out_C*").replace(r"work\\env", r"work\\comp")
    t = t.replace("ಪರಿಸರ ಮತ್ತು ಪರಿಸರ ವಿಜ್ಞಾನ ವಿಷಯದ", "ಕಂಪ್ಯೂಟರ್ ವಿಷಯದ").replace("Environment Chapter", "Computer Chapter")
    wr(os.path.join(D, fn), t)
g = ("Standard terms: computer = ಕಂಪ್ಯೂಟರ್; hardware = ಹಾರ್ಡ್‌ವೇರ್; software = ಸಾಫ್ಟ್‌ವೇರ್; operating system = ಕಾರ್ಯಾಚರಣಾ ವ್ಯವಸ್ಥೆ (ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್); memory = ಮೆಮೊರಿ (ಸ್ಮರಣಶಕ್ತಿ); storage = ಸಂಗ್ರಹಣೆ; input = ಇನ್‌ಪುಟ್ (ಒಳಹರಿವು); output = ಔಟ್‌ಪುಟ್ (ಹೊರಹರಿವು); data = ದತ್ತಾಂಶ; information = ಮಾಹಿತಿ; program = ಪ್ರೋಗ್ರಾಂ (ಕ್ರಮವಿಧಿ); "
     "language = ಭಾಷೆ; network = ಜಾಲ (ನೆಟ್‌ವರ್ಕ್); internet = ಅಂತರ್ಜಾಲ (ಇಂಟರ್ನೆಟ್); website = ವೆಬ್‌ಸೈಟ್; browser = ಬ್ರೌಸರ್; file = ಕಡತ (ಫೈಲ್); folder = ಫೋಲ್ಡರ್; key = ಕೀ; keyboard = ಕೀಲಿಮಣೆ; mouse = ಮೌಸ್; printer = ಮುದ್ರಕ (ಪ್ರಿಂಟರ್); monitor = ಮಾನಿಟರ್; "
     "binary = ದ್ವಿಆಧಾರ (ಬೈನರಿ); decimal = ದಶಮಾಂಶ; logic gate = ತಾರ್ಕಿಕ ಗೇಟ್; protocol = ಶಿಷ್ಟಾಚಾರ (ಪ್ರೋಟೋಕಾಲ್); security = ಭದ್ರತೆ; virus = ವೈರಸ್; database = ದತ್ತಾಂಶ ಸಂಗ್ರಹ (ಡೇಟಾಬೇಸ್); table = ಕೋಷ್ಟಕ; row = ಸಾಲು; column = ಕಾಲಮ್ (ಕಾಲಂ); cell = ಕೋಶ (ಸೆಲ್); formula = ಸೂತ್ರ; function = ಕಾರ್ಯ (ಫಂಕ್ಷನ್); "
     "shortcut key = ಶಾರ್ಟ್‌ಕಟ್ ಕೀ; extension = ವಿಸ್ತರಣೆ; inventor = ಸಂಶೋಧಕ; generation = ತಲೆಮಾರು; scientist = ವಿಜ್ಞಾನಿ; organisation = ಸಂಸ್ಥೆ. Product and technology names (Windows, Excel, Linux, Python, Wi-Fi, RAM, ROM, CPU) stay in English letters, with a Kannada reading in brackets only where helpful.")
for fn in ["brief_au.md","brief_dd.md","brief_st.md","brief_en.md","brief_cls.md"]:
    t = rd(os.path.join(S, fn))
    t = t.replace("work\\env", "work\\comp")
    t = t.replace("an Environment and Ecology", "a Computer Knowledge").replace("Environment and Ecology", "Computer Knowledge")
    t = t.replace("UPSC / UPPCS / BPSC / MPPSC / RAS / state PSCs and other exams", "UPPCL / UPSSSC / SSC / RRB / state PSCs and other exams")
    t = re.sub(r"Standard terms: ecology = .*?organisation = ಸಂಸ್ಥೆ\.", g, t, flags=re.S)
    t = t.replace("V01 ... V09", "C01 ... C15").replace("V<cc>", "C<cc>").replace("Syy", "Cyy").replace("(V01", "(C01")
    t = re.sub(r"\(for example for Pollution:[^)]*\)", "(for example for Computer Memory: primary memory, RAM types, ROM types, cache and registers, secondary storage, memory units)", t)
    t = t.replace("a environment or ecology", "a computer-knowledge").replace("environment or ecology", "computer-knowledge").replace("not environment", "not computer-knowledge")
    t = t.replace("Use your own knowledge of ecology, biodiversity, pollution, climate change, protected areas and environmental law", "Use your own knowledge of computer fundamentals, hardware, software, networking, internet, number systems, MS Office and emerging technology")
    t = t.replace("ecology, biodiversity, pollution, climate change, protected areas and environmental law", "computer fundamentals, hardware, software, networking, internet, number systems and MS Office")
    wr(os.path.join(D, fn), t)
print("done")
