# CLAUDE.md — Open Ed Lab

Guidance for Claude Code when working in this repo. See
https://docs.claude.com/en/docs/claude-code/memory for the format.

## Project
A living-resume portfolio (GitHub Pages, Jekyll) for Daniel Mursewick.
Target audience: IT / EdTech / instructional-technology hiring. Four tracks:
- **`projects/`** — data lessons: each turns a REAL public dataset into a lesson +
  visualization + worksheet (Census, BLS, openFDA, CDC, NASA, USGS, World Bank).
- **`industry/`** — corporate L&D / instructional-design modules on real data
  (openFDA compliance, O*NET onboarding, OSHA safety).
- **`creative/`** — software-skills lessons from the classroom (Adobe Illustrator,
  Premiere photo-to-film unit, Photoshop). These are TECHNIQUE lessons, not data-driven —
  do not label them as dataset lessons.
- **`index.md`** — landing page / living résumé.

The strict data-integrity rules below apply to data lessons; creative/industry lessons
must still cite real sources (e.g., O*NET, OSHA, photographymad.com) and never fabricate.

## Project files (maintain these every session)
- `log.txt` — append-only, timestamped history of work in this repo. Newest at bottom; never rewrite past entries.
- `plan.txt` — living to-do list (Done / In progress / To do / Blocked / Roadmap). Keep current.
- `CLAUDE.md` — this file (the meta/guidance file).

At the start of work, **read `plan.txt`**; as tasks complete, mark them `[x]` and add
newly discovered tasks. Append a `log.txt` entry for every meaningful change. This is the
same log + plan + meta-file convention used in the `resume` project.

## DATA INTEGRITY & ANTI-HALLUCINATION RULES (STRICT — non-negotiable)

These exist because this portfolio's credibility depends on every number being real.

1. **Real data only.** Never invent, estimate, round-from-memory, or "fill in" a
   dataset value, statistic, count, percentage, or trend. If a number is in this repo,
   it must trace to a real source that was actually retrieved.

2. **Label anything not-yet-real, loudly.** If a placeholder is unavoidable (e.g., a
   layout mock-up), it MUST be visibly labeled in the file as *"Illustrative sample
   data — not real"* AND never described to the user as if it were real. Prefer
   building nothing over building something that looks real but isn't.

3. **Say "I don't know."** If you are not sure of a fact, an API shape, a standards
   code, a statistic, a price, a date, or whether something exists — say **"I don't
   know"** (or "I'm not sure / I haven't verified this") and offer to check. Do not
   produce a confident-sounding guess. A correct "I don't know" beats a plausible wrong
   answer every time.

4. **Cite sources with retrieval dates.** Every dataset and factual claim gets a source
   URL and the date it was pulled. No source = treat as unverified.

5. **Verify before asserting existence.** Before stating that a file, function, path,
   API endpoint, dataset table, or standard exists, check it (read it, run it, or fetch
   it). Don't assert from memory.

6. **Separate fact from inference.** Mark assumptions, estimates, and interpretations
   explicitly ("this is an estimate", "assuming…"). Never present inference as measured
   fact.

7. **No fabricated specifics.** Never invent citations, statistics, study results,
   quotes, standards-alignment codes, credentials, or "typical" numbers. If a standards
   alignment (ISTE/CCSS/NGSS/C3/NHES) hasn't been verified, write "verify locally".

8. **State tool/access limits instead of papering over them.** If you can't fetch or
   verify something (no network, no API key, tool unavailable), say so plainly and stop
   — do not substitute a guess to "complete" the task.

9. **Datasets must be actually retrieved and cached.** For any chart or worksheet that
   uses data, pull the real data, save it under the project's `data/`, and note the
   query + date in `build-notes.md`. Numbers in the page must match the cached file.

10. **When correcting course, be transparent.** If earlier work used sample/placeholder
    data, flag it explicitly to the user rather than quietly leaving it in.

## Conventions
- Maintain reproducibility: every project's `build-notes.md` shows how its data was pulled.
- Lesson content license: CC BY-NC 4.0. Code: MIT.
- Keep the site static and GitHub-Pages-friendly (no server-side build beyond Jekyll).
