import io, re, os, shutil
S = "sci"; D = "env"
def rd(p): return io.open(p, encoding="utf-8-sig").read()
def wr(p, t): io.open(p, "w", encoding="utf-8", newline="\n").write(t)
# 1. generic scripts copied with edits
for fn in ["unify.py","mkcls.py","prep_ch.py","mkst.py","merge_st.py","mkau.py","assemble_ch.py","assemble_en.py","next_au.py","next_en.py","mk_enin.py","check_en.py","dbg_k21.py"]:
    p = os.path.join(S, fn)
    if not os.path.exists(p) or fn == "dbg_k21.py": continue
    t = rd(p)
    if fn == "unify.py":
        t = t.replace('order = ["raw_pyq", "raw_pw", "raw_k21", "raw_dish", "raw_rly"]', 'order = ["raw_yct", "raw_pw"]')
    if fn == "mkcls.py":
        t = re.sub(r"M = \{.*?\n\}\n", "M = {}\n", t, flags=re.S)
    if fn in ("next_au.py", "next_en.py", "check_en.py", "mk_enin.py"):
        t = t.replace("in_S*", "in_V*").replace("out_S*", "out_V*")
    if fn == "assemble_ch.py":
        t = t.replace("ವಿಜ್ಞಾನ ವಿಭಾಗದ ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳು", "ಪರಿಸರ ಮತ್ತು ಪರಿಸರ ವಿಜ್ಞಾನ ವಿಷಯದ ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳು").replace("Science Chapter", "Environment Chapter")
    if fn == "assemble_en.py":
        t = t.replace("Science Chapter", "Environment Chapter")
    wr(os.path.join(D, fn), t)
# mk_enin: no numerical drops for the environment book
t = rd(os.path.join(D, "mk_enin.py"))
t = re.sub(r"    drop = set\(\)\n    dp = .*?\n    if os.path.exists\(dp\): drop = .*?\n", "    drop = set()\n", t, flags=re.S)
wr(os.path.join(D, "mk_enin.py"), t)
# 2. briefs
g = ("Standard terms: ecology = ಪರಿಸರ ವಿಜ್ಞಾನ; environment = ಪರಿಸರ; ecosystem = ಪರಿಸರ ವ್ಯವಸ್ಥೆ; habitat = ಆವಾಸ; niche = ಪರಿಸರ ಸ್ಥಾನ; community = ಸಮುದಾಯ; population = ಜನಸಂಖ್ಯೆ; species = ಪ್ರಭೇದ; biodiversity = ಜೀವವೈವಿಧ್ಯ; food chain = ಆಹಾರ ಸರಪಳಿ; food web = ಆಹಾರ ಜಾಲ; producer = ಉತ್ಪಾದಕ; consumer = ಉಪಭೋಗಿ; decomposer = ವಿಘಟಕ; energy = ಶಕ್ತಿ; "
     "pollution = ಮಾಲಿನ್ಯ; waste = ತ್ಯಾಜ್ಯ; soil = ಮಣ್ಣು; water = ನೀರು; air = ವಾಯು; noise = ಶಬ್ದ; climate change = ಹವಾಮಾನ ಬದಲಾವಣೆ; global warming = ಜಾಗತಿಕ ತಾಪಮಾನ ಏರಿಕೆ; greenhouse gas = ಹಸಿರುಮನೆ ಅನಿಲ; ozone layer = ಓಝೋನ್ ಪದರ; carbon = ಇಂಗಾಲ; forest = ಅರಣ್ಯ; wildlife = ವನ್ಯಜೀವಿ; "
     "national park = ರಾಷ್ಟ್ರೀಯ ಉದ್ಯಾನವನ; sanctuary = ವನ್ಯಜೀವಿ ಅಭಯಾರಣ್ಯ; biosphere reserve = ಜೀವಗೋಳ ಮೀಸಲು ಪ್ರದೇಶ; tiger reserve = ಹುಲಿ ಸಂರಕ್ಷಿತ ಪ್ರದೇಶ; wetland = ಜೌಗುಭೂಮಿ (ಒದ್ದೆನೆಲ); coral reef = ಹವಳದ ದಿಬ್ಬ; mangrove = ಮ್ಯಾಂಗ್ರೋವ್ (ಕಾಂಡ್ಲಾ) ಕಾಡು; endangered = ಅಳಿವಿನಂಚಿನ; extinct = ನಿರ್ನಾಮವಾದ; "
     "conservation = ಸಂರಕ್ಷಣೆ; sustainable development = ಸುಸ್ಥಿರ ಅಭಿವೃದ್ಧಿ; renewable energy = ನವೀಕರಿಸಬಹುದಾದ ಶಕ್ತಿ; act = ಕಾಯ್ದೆ; rule = ನಿಯಮ; convention = ಸಮಾವೇಶ (ಅಂತರರಾಷ್ಟ್ರೀಯ ಒಪ್ಪಂದ); protocol = ಶಿಷ್ಟಾಚಾರ; treaty = ಒಪ್ಪಂದ; tribunal = ನ್ಯಾಯಮಂಡಳಿ; scientist = ವಿಜ್ಞಾನಿ; organisation = ಸಂಸ್ಥೆ.")
for fn in ["brief_au.md","brief_dd.md","brief_st.md","brief_en.md"]:
    t = rd(os.path.join(S, fn))
    t = t.replace("E:\\History_Kannada_Book\\work\\sci", "E:\\History_Kannada_Book\\work\\env")
    t = t.replace("General Science MCQs (Physics, Chemistry, Biology, Science and Technology)", "Environment and Ecology MCQs")
    t = t.replace("General Science", "Environment and Ecology")
    t = t.replace("a General Science", "an Environment and Ecology").replace("an Environment and Ecology book", "an Environment and Ecology book")
    t = t.replace("KPSC / KAS / PSI / KSP / KEA / UPSC / SSC / RRB / TGT", "UPSC / UPPCS / BPSC / MPPSC / RAS / state PSCs and other exams")
    t = re.sub(r"Standard terms: physics = .*?computer = [^\n]*?\.", g, t, flags=re.S)
    t = t.replace("S01 ... S16", "V01 ... V09").replace("S<cc>", "V<cc>")
    t = re.sub(r"\(for example for nuclear science:[^)]*\)", "(for example for Pollution: air pollution, water pollution, soil and noise pollution, waste management, pollution control)", t)
    t = t.replace("science question", "environment or ecology question").replace("not science", "not environment")
    t = t.replace("physics, chemistry, biology, space, defence and technology", "ecology, biodiversity, pollution, climate change, protected areas and environmental law")
    wr(os.path.join(D, fn), t)
print("done")
