# 08 · Running the agents, and what went wrong (lessons learned)

## How the agent work was run
* A coordinator (Claude Code) launched **sub-agents** in the background, each with a one-paragraph prompt:
  *"Read <brief>. Your inputs: <files>. Write each to <output folder>."* The brief carries the rules; the prompt only
  names the files. Model used for the sub-agents: Claude Sonnet 5.5.
* **Concurrency limit: 20** agents at a time. When the limit is hit the launch is refused; remove the claim markers and
  relaunch later.
* **Schedulers** (`next_au.py`, `next_en.py`) print the next N jobs and create marker files in `au_launched/` or
  `au_en_launched/`. A job is "done" only when its output file exists; a claimed job without an output is stale.
* **Job size:** authoring = 2 input files (about 44 questions) per agent; translation = up to 3 files (about 60
  questions) per agent; classification = 220 lines per file; repeat judging = 130 pairs per file; numerical
  classification = 90 entries per file. Smaller chunks mean cheaper failures.
* The coordinator reacts to each agent's completion notice: re-run the independent checker, log any reported defects,
  claim the next job, launch the next agent.

## Resuming after a stop
1. Delete the markers that have no output:
   ```powershell
   Get-ChildItem au_en_launched | ForEach-Object { if (-not (Test-Path ("au_en_raw\out_" + $_.Name + ".txt"))) { Remove-Item $_.FullName } }
   ```
2. `python check_en.py` – lists problems and the number of missing files.
3. `python next_en.py 20` – claims the next 20 jobs; launch one agent per printed `JOB` line.
4. Repeat until `check_en.py` says `missing 0`; then `check_en.py merge`.

## Problems met and how they were fixed

| Problem | Cause | Fix |
|---|---|---|
| Agent launch refused | more than 20 agents running | remove the claim markers, relaunch later |
| Agents killed by an app restart | session restart | clear stale markers, relaunch |
| Agents killed mid-run by the 5-hour usage limit | usage cap | outputs written before the cut are kept; an incomplete file (header count ≠ answer count) is deleted and redone |
| Builds started hidden with `Start-Process` silently failed | no console for Chrome | run builds with `run_in_background` loops instead |
| Two build loops collided | shared Chrome profile `udp_t2` | one sequential loop only; delete partial outputs and rerun |
| Jobs marked "launched" that were never launched | scheduler claimed, launch skipped | before launching, re-check markers against outputs |
| `KeyError` for a dropped id in the answer renderer | `q_sequence` still held dropped ids | exclude `DROP` ids when parsing questions |
| BOM in agent-written files broke id checks | Windows editors/`Set-Content` | read with `utf-8-sig` everywhere |
| `UnicodeEncodeError` printing Kannada | cp1252 console | `sys.stdout.reconfigure(encoding='utf-8')` / `PYTHONIOENCODING=utf-8` |
| `python -I` could not import `postc` | `-I` ignores the script folder | do not use `-I` for scripts importing siblings |
| Text-stem verification unreliable (36 % control match) | generic prefixes collide | verify by question **number** and **id**, not by text |
| Agents reported clean checks that were not | case-insensitive `-match`, partial checks | one independent checker over every output |
| A truncated Kannada option was completed with a wrong formula | agent guessed | prompt rule: translate what is there, list the GID, never invent |
| Agents "fixed" capital brackets by rewording options | brief forbids lone capitals | accepted for options like "Both (A) and (B)", logged when content changed |
| Question-text mismatch between editions | reordering | keep ids as the only key; numbering computed once over the full list |

## Habits that paid off
* Write each stage's result to a file and make the next stage read the file, never the agent's chat reply.
* Keep every decision list (REMOVE/SEE/MOVE/drop) as plain text keyed by id – they can be diffed and replayed.
* Count at every boundary (entries in = entries out, ids in = ids out) and compare editions chapter by chapter.
* Log judgement calls as they are reported; a short ledger beats re-discovering them.
* Do not run two heavy processes that share a Chrome profile or a temp file name.
