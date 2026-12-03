import re, glob
n = 0
for f in glob.glob("parts17k/src_*.txt"):
    t = open(f, encoding="utf-8-sig").read()
    t2 = re.sub(r"(?m)^List-II:", "ಪಟ್ಟಿ-II:", t)
    t2 = re.sub(r"(?m)^List-I:", "ಪಟ್ಟಿ-I:", t2)
    t2 = re.sub(r"(?m)^Codes( \(A B C D\))?:", lambda m: "ಸಂಕೇತಗಳು" + (m.group(1) or "") + ":", t2)
    t2 = t2.replace("—", "-").replace("–", "-")
    if t2 != t:
        open(f, "w", encoding="utf-8").write(t2); n += 1
print("files changed", n)
meta = """title=ಅಧ್ಯಾಯ 17: ಸಂಸತ್ತು (ಭಾಗ 1 / 2: ಸಂಸತ್ತು, ಸದನಗಳು, ಸದಸ್ಯರು ಮತ್ತು ಪೀಠಾಸೀನ ಅಧಿಕಾರಿಗಳು)
sub=UPSC CSE, CDS, NDA, CAPF, SSC, RRB, ರಾಜ್ಯ ಲೋಕಸೇವಾ ಆಯೋಗಗಳು ಮತ್ತು KPSC/KSP/KEA (ಕರ್ನಾಟಕ) ಪರೀಕ್ಷೆಗಳ ಹಿಂದಿನ ವರ್ಷಗಳ ಪ್ರಶ್ನೆಗಳನ್ನು ಅಧ್ಯಾಯವಾರು ಸಂಗ್ರಹಿಸಲಾಗಿದೆ. ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳನ್ನು [ಮಾದರಿ] ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ. ಎಲ್ಲ ಪ್ರಶ್ನೆಗಳ ಉತ್ತರಗಳು ಮತ್ತು ವಿವರಣೆಗಳನ್ನು ಪ್ರಶ್ನೆಗಳ ವಿಭಾಗದ ನಂತರ ನೀಡಲಾಗಿದೆ.
doctitle=Polity Chapter 17 Part 1 (Kannada)
"""
open("parts17k/meta.txt", "w", encoding="utf-8").write(meta)
