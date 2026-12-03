# 07 · Building PDFs and the whole book

## Environment
* Windows, PowerShell 5.1, Python 3.12 (`pymupdf`, `Pillow`), Google Chrome at
  `C:\Program Files\Google\Chrome\Application\chrome.exe`.
* Working folder `E:\History_Kannada_Book\work` (the scripts `chdir` to their own folder; several paths are absolute,
  for example `postc.py` reads the author photo from `work\images\4.jpg`, which is **not** in this repository).
* Python note: run builders and finishers with plain `python script.py` (not `python -I`), because they import sibling
  modules (`postc`). Use `python -I` only for scripts that do not import siblings. Set
  `PYTHONIOENCODING=utf-8` when printing Kannada.

## One chapter (Science, English example)
```powershell
cd E:\History_Kannada_Book\work
# 1. assemble (from work\sci)
cd sci ; python -I assemble_en.py S06 ; cd ..
# 2. build the chapter PDF  (HTML -> Chrome print -> pymupdf)
python -I build3se.py S06          # writes chS06_se_3.html, chS06_se_3.pdf, chS06_se_raw3.pdf, chS06_se_meta.json
```
Variants: `build3sc.py` (Kannada), `build3sf.py` (Kannada, numericals removed). `build3se.py` and `build3sf.py` set
`NUMDROP=work\sci\fx\drop_Sxx.txt` automatically; the file may be missing for chapters with nothing to drop.

## All chapters, sequentially
Never run two build loops at once: they both use the same temporary Chrome profile and collide ("File exists",
"Permission denied"). Run one loop, one chapter at a time, in the background:
```powershell
powershell -NoProfile -File build_se_loop.ps1     # skips chapters whose chSxx_se_raw3.pdf already exists
```
`printretry.ps1` kills any running Chrome before each attempt (it will close the user's browser windows – warn the
owner), retries up to three times, and waits for the PDF to appear.

## The whole book
```powershell
$env:KEYSUF = "se"          # suffix of the chapter PDFs to join
$env:PYTHONIOENCODING = "utf-8"
python finish_se.py book E:\History_Kannada_Book\Science_Whole_Book_Colour_English_NoNumericals.pdf
```
`finish_sc.py` is the Kannada twin (`KEYSUF=sf` for the numericals-removed edition, `KEYSUF=sc` for the original).
Steps inside: read each chapter's `_meta.json` → compute the exam table → print the front page (iterating until the
page count it assumed for the front matter is right) → for each chapter overlay watermark, header and footer, add the
full-page photo, bookmark → continuous page numbers → save with garbage collection and deflate.

## Adapting a finisher
`finish_en.py` (Economy) was generated from the Kannada finisher by `mk_finish_en.py`, which replaces every Kannada
string with its English version. The Science English finisher `finish_se.py` was produced by `mkse.py` from
`finish_en_geo.py` by replacing the chapter-name pattern, the title, the default suffix and chapter count. Any new
subject needs: chapter pattern, title, default suffix, default chapter count, and the exam-family regex table if the
exam names differ.

## Quick checks after a build
* `python -c "import pymupdf; d=pymupdf.open('x.pdf'); print(len(d), len(d.get_toc()))"` – page and bookmark count.
* Render a page: `d[i].get_pixmap(dpi=70).save('p.png')` and look at it (the index page and a mid-book page are enough).
* Total questions on the index page must equal the sum of the chapters' `n` and the expected count (13,068 for Science).
* Every chapter's printed question count must match the Kannada chapter's count (compare the `q_*.md` files).
