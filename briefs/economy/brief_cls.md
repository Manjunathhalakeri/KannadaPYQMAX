# Brief CLS: assign Economy MCQs to book chapters

E = E:\History_Kannada_Book\work\eco

Read E\chapters.txt first: it lists the 15 chapters of an Economy book (code | Kannada and English title | scope). Your task names an input file E\cls\in_<nn>.txt with lines `gid | text` (a question stem with its options in short form, English). For EVERY line decide the single best chapter code (G01 ... G15) from your knowledge of economics.
Rules
- Judge by the fact tested. Scheme / mission / programme questions (what it is, launch year, ministry, benefit) go to G13 unless the scheme is purely a banking product (then G08) or purely an agriculture programme (G05) - when unsure choose G13. Karnataka-specific economy questions (state schemes, KSRTC, KMF, Karnataka industries or policies) go to G14. Company, brand, slogan, CEO, headquarters, business-abbreviation questions go to G15.
- Monetary and banking questions (RBI, repo, CRR, banks, NBFC, UPI, currency) G08; stock market, SEBI, insurance, pension G09; inflation and price indices G10; budget, tax, GST, deficits, Finance Commission G11; trade, BoP, exchange rate, FDI, WTO, IMF, World Bank, international economic bodies G12.
- National income / GDP concepts and growth data G02; planning, NITI Aayog and 1991 reforms G03; poverty, unemployment, population, education and health economics G04; agriculture, land reforms, food security, cooperatives G05; industry, MSME, PSUs G06; energy, transport, communication, services G07; pure theory, definitions and economists G01.
- If a question truly fits two chapters choose the one where a student would look first.
- If a line is clearly not an economics question (pure history, polity, geography, science, arithmetic ...) still pick the nearest economics chapter, or G15 for general knowledge; write X only when it is not even loosely economic or general business.
- Output file E\cls\out_<nn>.txt (same nn as the input), one line per input line, same order, exactly: `gid | Gxx` (or `gid | X`), nothing else.
- Check at the end (use PowerShell or python -I; python may fail if memory is low, then count lines with PowerShell) that the number of output lines equals the number of input lines. Final reply: one line with the count of lines and how many were X.
