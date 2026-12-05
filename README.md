# Blog Polisher (`blog-polisher`)

An open-source, multi-agent Antigravity plugin that transforms rough **Bengali, Banglish, or English** notes and drafts into publish-ready blog posts across **Technology & Software**, **AI & Machine Learning**, and **Health & Life**.

> **Current Focus:** This release is tuned for **Medium** (`references/platforms/medium/`), while structuring universal writing checks and platform rules separately so additional blogging platforms can be plugged in over time.

Built with tiered model routing, deterministic preflight checks, parallel QA auditing, bounded web fact-checking, editorial compliance checks, and real-source-first visual planning.

---

## Features

- **Deterministic Language Detection (0 LLM tokens):** Detects Bengali Unicode characters (`\u0980–\u09FF`) before invoking translation, and catches romanized Banglish during initial analysis.
- **Voice-Preserving Translation:** Uses your selected model (`inherit`) only when Bengali or Banglish is detected, preserving idioms, emotion, personal anecdotes, and technical terms.
- **Single-Pass English Polish & Platform Restructuring:** Upgrades clarity, pacing, narrative arc, and Medium-safe formatting (no raw Markdown tables or Mermaid syntax that break on Medium) without fabricating statistics.
- **Parallel Independent QA Fan-Out:**
  - **Fact, Concept & Rules Auditor:** Bounded to **up to 10 web searches max** on the initial pass (targeting 3–6 on standard posts, batched in parallel; capped at 2–3 on revision passes), prioritizing Health/Life claims, hard statistics, and non-obvious technical claims.
  - **Voice, Anti-AI & Draft-Sync Reviewer:** Enforces a universal Anti-AI cliché rubric and cross-checks every original draft point (`INCLUDED`, `EXPANDED`, `DROPPED`, `DISTORTED`) so your ideas stay synced.
- **Bounded Revision Loop (max 2 iterations):** Applies targeted fixes when `CRITICAL` or `MAJOR` findings occur and re-audits before packaging.
- **Two Separate Publish-Ready Artifacts:**
  1. `<slug>-final.md` — Clean, copy-paste-ready article with `[VISUAL #N]` placement markers.
  2. `<slug>-companion-report.md` — 5 title options, 3 subtitles, platform tags, SEO metadata, read time, AI disclosure & health disclaimer notes, **Visual & Media Plan** (Unsplash & Pexels photo queries, renderable Mermaid diagram code, and Chart/Graph/Infographic specs), Fact-Check log, and Draft-Sync Matrix.

---

## Pipeline Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/pipeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/pipeline-light.svg">
  <img alt="blog-polisher multi-agent pipeline architecture" src="./assets/pipeline-light.svg">
</picture>

| Phase | Role | Model Tier | What Happens |
| :--- | :--- | :--- | :--- |
| **0** | Deterministic Prep | `0 tokens` | Unicode Bengali check (`\u0980–\u09FF`) + load universal & platform guides |
| **1** | Translator *(conditional)* | `inherit` | Translates Bengali or Banglish to natural English while preserving voice |
| **2** | Topic & Source Extractor | `flash_lite` | Extracts thesis, topic, numbers in draft, and `source_points` list |
| **3** | Draft-to-Blog Writer | `inherit` | Polishes English, organizes structure, adds `[VISUAL #N]` slots (zero fake stats) |
| **4A** | Fact & Rules Auditor *(parallel)* | `flash` + search | Verifies claims (max 10 searches Pass 1; max 2–3 Pass 2+) & platform policy |
| **4B** | Voice & Sync Reviewer *(parallel)* | `flash` | Runs Anti-AI rubric, formatting check, and draft-to-final coverage matrix |
| **5** | Targeted Revision *(if needed)* | `inherit` | Fixes flagged `CRITICAL` / `MAJOR` issues (capped at 2 loops) |
| **6A** | Visual & Media Planner *(parallel)* | `flash` | Outputs Unsplash/Pexels queries, Mermaid diagrams, and Chart/Graph specs |
| **6B** | Metadata Packager *(parallel)* | `flash_lite` | Generates 5 titles, subtitles, tags, SEO title/description, and read time |
| **7** | Output Assembly | `0 tokens` | Saves `<slug>-final.md` and `<slug>-companion-report.md` |

---

## Installation

### From Local Clone (Development & Testing)
```bash
agy plugin validate . --strict
agy plugin install .
```

### From GitHub
```bash
agy plugin install https://github.com/omiq17/blog-polisher
```

Verify installation:
```bash
agy plugin list
```

---

## Usage

Run `/polish-blog` in Antigravity and either paste your draft or point to a file:

```text
/polish-blog Polish my draft at ./drafts/my-post.md
```

### Two-Way Intake Preferences
You can specify preferences inline or in YAML frontmatter on your draft:

```yaml
---
niche: AI & Machine Learning
audience: Intermediate practitioners / devs
tone: Conversational & storytelling
---
```

If any preference is missing, `/polish-blog` asks once with quick multiple-choice options before starting the pipeline:
- **Niche:** `Technology & Software` | `AI & Machine Learning` | `Health & Life` | `Tech + Life Crossover`
- **Audience:** `General readers` | `Intermediate practitioners / devs` | `Senior / technical deep-dive`
- **Tone:** `Conversational & storytelling` | `Practical tutorial / how-to` | `Opinionated essay` | `Reflective & personal`

---

## Generalization Plan

`blog-polisher` separates universal editorial rules (`references/anti-ai-checklist.md`) from platform-specific profiles (`references/platforms/<platform>/`):

- **Additional Platform Profiles:** Add modular profiles under `references/platforms/` (such as general Markdown blogs, Substack, Dev.to, and Hashnode) with an optional platform selector during intake.
- **Cross-Harness Portability:** Support native subagent orchestration and multi-harness manifests so the same workflow can run smoothly in Claude Code and Codex alongside Antigravity.

---

## References

Editorial guidelines, policy checks, and writing principles in this plugin are inspired by:
- Quincy Larson — [How to Write Medium Stories People Will Actually Read](https://www.freecodecamp.org/news/how-to-write-medium-stories-people-will-actually-read-92e58a27c8d8/)
- Quincy Larson — [A Style Guide for Writing on Medium](https://www.freecodecamp.org/news/a-style-guide-for-writing-on-medium-fcbad27492ea/)
- Quincy Larson — [freeCodeCamp's Medium Publication Standards](https://www.freecodecamp.org/news/this-weekend-we-launched-our-open-source-community-s-medium-publication-52954c08adea/)
- Medium — [Medium Rules](https://policy.medium.com/medium-rules-30e5502c4eb4)
- Wikipedia — [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
- Siqi Chen — [blader/humanizer](https://github.com/blader/humanizer)

> *`blog-polisher` is an independent open-source project and is not affiliated with or endorsed by Medium.*

---

## License

[MIT](./LICENSE)
