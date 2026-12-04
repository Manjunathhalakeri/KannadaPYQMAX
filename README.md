# KannadaPYQMAX

A production pipeline that turns scanned and extracted **previous-year exam questions (PYQs)** into
chapter-wise study books for competitive exams (KPSC, KAS, PSI, KSP, KEA, UPSC, SSC, RRB, TGT/PGT and others).
Every question comes with the correct answer, a short explanation, a memory aid (mnemonic) and, for
statement or matching questions, an elimination trick. The books are produced in **Kannada** and in **English**.

This repository holds the **code, the instructions given to the AI authoring agents (the "briefs"), the rules,
and the documentation** of how the books were made. It deliberately does **not** hold the question text,
the finished PDFs, or the raw source scans (see [What is not in this repo](#what-is-not-in-this-repo)).

## Subjects built with this pipeline

| Subject | Chapters | Kannada book | English book |
|---|---|---|---|
| Indian Polity | 26 chapters (plus parts) | yes | yes |
| History | up to 36 chapters | yes | yes |
| Geography | 25 | yes | yes |
| Economy | 15 | yes | yes |
| General Science | 16 | yes, plus a version with formula-based numerical problems removed | yes (numericals removed) |
| Environment and Ecology | 9 | yes | yes |
| Computer | 15 | yes | yes |

The most recent and most completely documented run is **General Science**. It is the reference implementation
for everything described in `docs/`.

## Where to start

| If you want to... | Read |
|---|---|
| understand the whole system in ten minutes | [docs/01-overview.md](docs/01-overview.md) |
| see every stage, its script and its files | [docs/02-pipeline-stages.md](docs/02-pipeline-stages.md) |
| know the rules the authoring agents follow | [docs/03-rules-and-conventions.md](docs/03-rules-and-conventions.md) |
| see the file formats (entry grammar, ids, intermediate files) | [docs/04-file-formats.md](docs/04-file-formats.md) |
| understand how formula-based numericals were removed | [docs/05-numerical-removal.md](docs/05-numerical-removal.md) |
| understand how the English edition is produced | [docs/06-english-edition.md](docs/06-english-edition.md) |
| build the PDFs and the whole book | [docs/07-build-and-publish.md](docs/07-build-and-publish.md) |
| run or resume the agent work and avoid known traps | [docs/08-operations-and-lessons.md](docs/08-operations-and-lessons.md) |
| redo a new subject | [docs/09-new-subject-runbook.md](docs/09-new-subject-runbook.md) |
| see a ledger of known source defects | [docs/10-known-issues.md](docs/10-known-issues.md) |
| see how the last book (Computer) was produced | [docs/12-computer-run.md](docs/12-computer-run.md) (previous: [11](docs/11-environment-run.md)) |

## Repository layout

```
briefs/<subject>/      The instructions given to AI agents, one file per task type
                       (brief_au = author, brief_cls = classify, brief_dd = repeats,
                        brief_st = structure, brief_en = translate to English, ...)
scripts/common/        Shared code: parsers, converters, HTML/PDF builders, finishing, stamping
scripts/<subject>/     Subject-specific code (schedulers, chunk makers, assemblers, checks)
data/science/          Small, reusable result lists for the Science run
                       (removed-question ids and numbers, classification labels, issue ledger)
docs/                  The documentation
```

## What is not in this repo

* **Question text and answers** (authored entry files, `src_*.txt`, `q_/a_/points_*.md`).
  They are exam questions collected from other publishers' books and scans; republishing them is a
  copyright decision for the owner, not something a code repository should do by default.
* **Finished PDFs**, intermediate HTML/PDF files, raw extracted text of the source books.
* **Personal images** used for the author photo page and watermark (`work/images/`).
* **Browser profiles and temporary build folders** (`chrome_*`, `udp_*`, `prof_*`).

The scripts expect the original working layout (`E:\History_Kannada_Book\work\...`). Paths are
hard-coded in several scripts; see [docs/07-build-and-publish.md](docs/07-build-and-publish.md).

## Requirements

* Windows 10/11, PowerShell 5.1
* Python 3.12 with `pymupdf` and `Pillow`
* Google Chrome (headless, used to print HTML to PDF)
* An AI agent runner that can launch parallel sub-agents with file access. The work was done with
  Claude Code and Claude Sonnet 5.5 sub-agents (see [docs/08-operations-and-lessons.md](docs/08-operations-and-lessons.md))
