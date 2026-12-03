# 10 · Known issues ledger (Science English edition)

While translating, agents found defects in the **Kannada source**. The policy was: correct an obvious misspelling to
the standard term; keep an unreconstructable garble as printed; never change an answer key; record the case here.
This is a *review list for a human*, not a list of errors in the English text. The first three entries below could
change a printed option or fact and should be reviewed first.

| Priority | Id | Issue |
|---|---|---|
| high | G11061 | option (A) truncated in the Kannada ("P ="); an early agent completed it as P = V/I, which is wrong; fix by hand |
| high | G10826 | option (A) read as "20", probably "2 ohm"; the agent wrote "2 Ω" |
| high | G01377 | a clause ("mica blocks heat") that contradicted the key was left out of the English explanation |
| medium | G13394, G00661, G03244, G03879, G00519, G03277 | answer keys that look doubtful; kept exactly as in the source |
| medium | G02885, G10623, G14482 | stem and explanation disagree; kept as in the source |
| low | many | misspelt names and terms in options (listed below); lost superscripts such as 10-19, 210 byte |

## Full ledger (verbatim from data/science/english-translation-issues.txt)

```text
G11061 option (A) truncated in Kannada source; agent wrote 'P = V/I' - verify/fix
G10826 option (A) '20' read as '2 Ohm' - verify
G01377 clause 'blocks heat' dropped from English explanation - verify
G15393 exponents written 10-19 style in Kannada source; kept (source defect, also in Kannada book)
G15402 options '6.022 x 1023' superscripts stripped in source
G15404 options 'N 2','N +' superscripts stripped in source
G15471 Kannada mnemonic gave Lavoisier 1774 vs 1789 elsewhere; English omits date
G07845 Kannada elimination letters wrong; English corrected
G06112 Kannada elimination muddled; English rewritten
G05992 'Ge not last' -> 'not the lowest' (judgement)
G15924 stem 'inner capsules' (garbled Kannada) translated as 'space capsules' - verify
G05364 option 'Carbon - dioxide gas' normalised
G16247 option (D) 'How many' odd in Kannada source, kept
G16288 NOT-combination-reaction question; explanation treats natural gas burning as combination - source oddity, kept
G16766 option (D) 'HBr and NaOH3' odd in source, kept
G16725 exam-key oddity kept
G06768 option (B) 'With' garbled in Kannada source, kept
G14820 option B 'H2SO2' (Kannada E calls it a misprint for H2SO3), kept as in source
G03547 formula 'CaOC12' misprint in List-II, kept; explanation notes it
G06656 option (A) 'Ca(OH)' incomplete in source, kept
G05859 option (C) 'Superintendent' in source (probably Superconductor), kept
G16459 garbled option names in Kannada (Rosenmund/Ikylon/Etard); agent guessed - verify
G15686 options 'Pyren/Anomam/Trio' garbled in source (real term pyran/pyranose), translated as printed
G01374 options (C),(D) garbled in Kannada source ('2- isoproproxiphinyal', 'Benzene hexachlorophene'), kept
G16862 garbled phrase rendered as 'heat transfer across a finite temperature difference'
G05057 NGM/NGL unified to NGL
G05921 distractors 'Hydroxyarides','Policecare' odd; G15570 'Theosautone' odd
G11798 option (A) English bracket 'Endocrine Reticulum' typo in source; English uses Endoplasmic Reticulum
G12309 stem generic line '(A)/(R)' labels removed
G12453 options 'Epical Meristem','Interactive Maristem' typos in source, kept
G14359 options 'Sclarenicema','Paranecima','Coloncima' typos in source, kept
G14380 'Ironchyma' typo in source, kept
G14489 options 'logical', 'cut-shaped' translated literally from garbled Kannada - verify
G14482 option (D) 'cellular, fibreless' contradicts explanation 'non-cellular, fibrous' - source inconsistency
G10623 explanation computes 125 but answer 'About 110' (source inconsistency, kept)
G12273 'Rule of effectiveness' literal; G12275 stem word 'pair' noted as mistake in explanation
G12488 option 'Bank Cross' in source corrected to 'Back Cross'
G13749 option (C) 'Phefisi' garbled in source (probably Phaeophyceae), kept in option; explanation uses Phaeophyceae
G02630 option (C) 'Legume parent gland' reconstructed as 'Root nodule of a leguminous plant' from explanation - verify
G01419, G02566, G02695, G02545 misspelled options in source corrected to standard English
G02537 option D 'Parnang', G01286 option B 'Semaxin' left as in source
G10719 option (A) 'thing' from garbled Kannada word
G13753 stem garbled blank rendered as '____'
G13142 question 'which part of body do vertebrae belong to' keyed 'Spinal cord' (source answer odd, kept)
G11598 'Cattle fish'->'Cuttlefish'; G11650 'Saheehwal'->'Sahiwal','Hallakkar'->'Hallikar' (spelling normalised)
G11602 option (B) 'Cilentretta' garbled (Coelenterata), translated per explanation
G11669 'Psychon'->'Sycon'; G12127 'Mesophil'->'Mesophyll'; G11661 'Beast'->'animals'
G12127 'Answers', G11634 'Antidone', G11712 'Epiculture', G11715 'Alaska fish' odd options kept
G01672 option (B) 'Laris'->'Loris'
G14314 stem 'Dentin (tooth enamel)' kept as in source (enamel/dentin confusion)
G02403 stem items relabelled (A)(B)(C)->(i)(ii)(iii) to satisfy bracket rule; options reworded accordingly
G12120 option (B) 'from the blood cell to the lungs' odd in source, kept
G03074 option (B) '210 byte' (probably 2^10 byte, superscript lost in source), kept
G03236 '.MOV4' printing-error note kept
G03046 header truncated in source ('Jharkhand P'); G03010 option (B) 'Purity'->'Accuracy' per explanation
G13394 answer (A) dubious, kept as source key
G00661, G03244, G03879 doubtful keys kept as in source
G03442 explanation 'first three options wrongly say expansion' (source oddity); G02885 stem 5500 sq km vs explanation 1500 km; G02849 INRSS vs IRNSS - all kept as source
G02882 stem lists only statements 1,2 but options refer to statement 3 (source flaw, kept); G00667 option D 'Both (B) and (C)' kept
G13031 'Willie'->'Villi'; G13043 'Plini'->'Pliny'; G02930 Bietlemuse->Betelgeuse, '70 virgins'->'70 Virginis'; G02884 Doraemon; G12886 Hasenclever-Walker
G13423 and G10596 stems refer to a food-chain figure not in the input; G04571 exponents flattened (10-10 m) as in source
G00519 Raman effect -> sun glasses, G03277 bibliometry -> library service: questionable keys kept
G03347, G01057, G01292 questionable facts kept per exam key
G03350 Kannada mnemonic inaccurate (idli batter) - English mnemonic rewritten

```
