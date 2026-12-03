# Brief: classify Science PYQ questions (Physics/Chemistry) for removal

You get a review file (E:\History_Kannada_Book\work\sci\fx\rv_NNN.txt). Each entry starts with "### <ID> <chapter> ans=<letter>" followed by the English question, options, and a short solution (SOL).

Decide for EACH entry one label:
- CALC  = solving it REQUIRES a numerical calculation using a formula, i.e. you must compute a value from given numbers (e.g. v=u+at, s=ut+½at², F=ma, W=Fd, P=W/t, KE/PE, Ohm's law/V=IR, series/parallel resistance, power/energy in electricity, pressure/density/specific-heat/latent-heat numericals, lens/mirror formula, wave speed v=fλ, unit-conversion calculations that need arithmetic, mole concept, molarity/normality/molality, molecular/formula mass computed from atomic masses, percentage composition, number of moles/atoms/molecules, pH from concentration, stoichiometry, gas-law numericals, concentration/dilution problems, half-life/decay numericals, average speed numericals, ratio/proportion problems that need arithmetic, "if X is doubled/halved, how does Y change" that needs a formula to compute a number).
- KEEP  = everything else. Conceptual, theoretical, factual, direct-recall questions; statement-based; assertion-reason; matching; "which formula/equation is correct"; units, dimensions, SI units; definitions; "value of g / speed of light / atomic number / number of valence electrons / number of protons of X / which has the highest..."; any question that merely CONTAINS numbers, units, equations or chemical formulas but is answered by knowledge, not by calculating. A question whose answer is a well-known memorised value (e.g. 'speed of light', 'boiling point of water in K', 'atomic number of Na') is KEEP.
- BORDER = genuinely unsure (a very light one-step mental conversion, or recall-vs-calculation unclear). Prefer KEEP over BORDER when it is really recall; use BORDER only for real doubt.

Rules:
- Judge by what is needed to answer, not by whether numbers appear. Use the ans and SOL as evidence: if SOL shows substituting numbers into a formula to get the answer, it is CALC.
- Never decide from the chapter alone. Do not rewrite or alter questions. Do not skip any entry.
- Accuracy matters most: when in doubt between CALC and KEEP, think about whether a student must do arithmetic with a formula.

Output file: E:\History_Kannada_Book\work\sci\fx\lab_NNN.txt (same NNN as input). One line per entry, in input order, exactly:
<ID> | CALC
<ID> | KEEP
<ID> | BORDER | <few words why>
Write ALL entries (every ### line must have exactly one output line). Then verify the count of lines in your output equals the count of ### lines in the input (use a quick PowerShell/Select-String count), and fix any mismatch.
Final reply: one line: file number, counts of CALC / KEEP / BORDER.
