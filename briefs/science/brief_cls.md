# Brief CLS: assign General Science MCQs to book chapters

E = E:\History_Kannada_Book\work\sci

Read E\chapters.txt first: it lists the 16 chapters of a General Science book (code | Kannada and English title | scope). Your task names input files E\cls\in_<nn>.txt with lines `gid | question stem | options in short form` (English). For EVERY line decide the single best chapter code (S01 ... S16) from your knowledge of science.
Rules
- Judge by the fact tested. Physics: units/instruments S01; mechanics, gravitation, work-energy, pressure and fluids S02; heat, waves, sound S03; light S04; electricity, magnetism, electronics S05; modern/nuclear physics S06. Chemistry: matter, atom, periodic table, bonding S07; reactions, acids-bases, solutions, electrochemistry S08; metals, carbon, fuels, polymers, everyday chemicals S09. Biology: cell, genetics, evolution S10; plants S11; animals and human body systems S12; diseases, nutrition, vitamins S13; ecology, environment, biodiversity S14. Space/ISRO/defence/missiles/nuclear programme S15; computers, IT, biotechnology, nanotechnology, emerging tech, scientists, inventions, Nobel, science days, general science miscellany S16.
- Pure computer / internet / telecom / AI / cyber questions S16. Questions about an invention or the scientist who discovered something S16 unless the question is clearly about the underlying science concept (then use the concept chapter).
- If a question truly fits two chapters choose the one where a student would look first.
- If a line is not science at all (history, polity, geography, economy, arithmetic) pick the nearest science chapter, or S16; write X only when it is clearly non-science.
- Output file E\cls\out_<nn>.txt (same nn as the input), one line per input line, same order, exactly: `gid | Sxx` (or `gid | X`), nothing else.
- Check at the end (python -I, or PowerShell if python fails) that the number of output lines equals the number of input lines. Final reply: one line with the count of lines and how many were X.
