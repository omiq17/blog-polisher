# Medium Blog Polisher (`medium-blog-polisher`)

An open-source, multi-agent Antigravity plugin that transforms rough **Bengali, Banglish, or English** notes and drafts into publish-ready **Medium** stories across **Technology & Software**, **AI & Machine Learning**, and **Health & Life**.

Built with tiered model routing, deterministic preflight checks, parallel QA auditing, bounded web fact-checking, Medium Rules compliance checks, and structured visual planning.

---

## Features

- **Deterministic Language Detection (0 LLM tokens):** Detects Bengali Unicode characters (`\u0980–\u09FF`) before invoking translation, and catches romanized Banglish during initial analysis.
- **Voice-Preserving Translation:** Uses a high-capability model only when Bengali or Banglish is detected, preserving idioms, emotion, personal anecdotes, and technical terms.
- **Single-Pass English Polish & Medium Restructuring:** Upgrades clarity, pacing, narrative arc, and Medium-safe formatting (no raw Markdown tables or Mermaid syntax that break on Medium) without fabricating statistics.
- **Parallel Independent QA Fan-Out:**
  - **Fact, Concept & Medium Rules Auditor:** Bounded to **3–5 web searches max** per post, prioritizing Health/Life claims, hard statistics, and non-obvious technical claims.
  - **Voice, Anti-AI & Draft-Sync Reviewer:** Enforces an explicit Anti-AI cliché blocklist and cross-checks every original draft point (`INCLUDED`, `EXPANDED`, `DROPPED`, `DISTORTED`) so your ideas stay synced.
- **Bounded Revision Loop (max 2 iterations):** Applies targeted fixes when `CRITICAL` or `MAJOR` findings occur and re-audits before packaging.
- **Two Separate Publish-Ready Artifacts:**
  1. `<slug>-final.md` — Clean, copy-paste-ready Medium article with `[VISUAL #N]` placement markers.
  2. `<slug>-companion-report.md` — 5 title options, 3 subtitles, 5 Medium tags, SEO metadata, read time, AI disclosure & health disclaimer notes, structured Visual & Media Plan (Unsplash queries + AI image prompts), Fact-Check log, and Draft-Sync Matrix.

---

## Pipeline Architecture

```mermaid
flowchart TD
    In["Raw Draft (Bengali / Banglish / English) + Intake Config"] --> P0["Phase 0: Deterministic Prep (0 tokens)<br/>Unicode Bengali check + load local references/*.md"]
    P0 -->|"Bengali script detected"| P1["Phase 1: Voice-Preserving Translator<br/>(Complex / pro)"]
    P0 -->|"Latin script"| P2["Phase 2: Topic, Thesis & Source-Points Extractor<br/>(Basic / flash_lite) + Banglish check"]
    P1 --> P2
    P2 -->|"If Banglish detected"| P1B["Translate Banglish to English (pro)"] --> P3
    P2 -->|"English ready"| P3

    P3["Phase 3: Draft-to-Blog Writer<br/>(Complex / pro — Thinking)<br/>English polish, Medium structure, [VISUAL #N], zero fake stats"]

    P3 --> Fan1

    subgraph Fan1 ["Phase 4: Parallel QA Fan-Out"]
        A4["4A: Fact & Concept Auditor<br/>(Medium / flash + search_web)<br/>Hard cap: 3–5 searches + Medium Rules"]
        B4["4B: Voice, Anti-AI & Draft-Sync Reviewer<br/>(Medium / flash)<br/>Anti-AI checklist + Draft Coverage Matrix"]
    end

    Fan1 --> Gate{"CRITICAL or MAJOR<br/>issues found?"}
    Gate -->|"Yes (max 2 loops)"| Rev["Phase 5: Targeted Revision Pass<br/>(Complex / pro)"]
    Rev --> Fan1
    Gate -->|"Pass (or loop cap reached)"| Fan2

    subgraph Fan2 ["Phase 6: Parallel Publish Packaging"]
        A6["6A: Visual & Media Planner<br/>(Medium / flash)<br/>Unsplash queries, AI prompts, infographic specs"]
        B6["6B: Medium Metadata Packager<br/>(Basic / flash_lite)<br/>Titles, Subtitles, 5 Tags, SEO desc, Read time"]
    end

    Fan2 --> Out["Phase 7: Save 2 Artifacts<br/>final.md + companion-report.md"]
```

---

## Installation

### From Local Clone (Development & Testing)
```bash
agy plugin validate /Users/rakib/code/medium-blog-polisher --strict
agy plugin install /Users/rakib/code/medium-blog-polisher
```

### From GitHub
```bash
agy plugin install https://github.com/<your-username>/medium-blog-polisher
```

Verify installation:
```bash
agy plugin list
```

---

## Usage

Run `/polish-medium` in Antigravity and either paste your draft or point to a file:

```text
/polish-medium Polish my draft at ./drafts/my-post.md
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

If any preference is missing, `/polish-medium` asks once with quick multiple-choice options before starting the pipeline:
- **Niche:** `Technology & Software` | `AI & Machine Learning` | `Health & Life` | `Tech + Life Crossover`
- **Audience:** `General readers` | `Intermediate practitioners / devs` | `Senior / technical deep-dive`
- **Tone:** `Conversational & storytelling` | `Practical tutorial / how-to` | `Opinionated essay` | `Reflective & personal`

---

## Editorial & Policy References

This plugin's guidelines are distilled from:
1. Quincy Larson — [How to Write Medium Stories People Will Actually Read](https://www.freecodecamp.org/news/how-to-write-medium-stories-people-will-actually-read-92e58a27c8d8/)
2. Quincy Larson — [A Style Guide for Writing on Medium](https://www.freecodecamp.org/news/a-style-guide-for-writing-on-medium-fcbad27492ea/)
3. Quincy Larson — [freeCodeCamp's Medium Publication Standards](https://www.freecodecamp.org/news/this-weekend-we-launched-our-open-source-community-s-medium-publication-52954c08adea/)
4. Medium — [Medium Rules & AI Content / Health Misinformation Policies](https://policy.medium.com/medium-rules-30e5502c4eb4)

---

## Roadmap

- **`v0.1.0`** *(Current)* — Core Bengali/English Medium blog polishing pipeline, bounded web fact-checking, Medium Rules audit, Anti-AI reviewer, draft-sync verification, and structured visual plan (`final.md` + `companion-report.md`).
- **`v0.2.0`** — Add `/medium-images` slash command powered by Nano Banana / Antigravity `image-generator` to generate visuals directly from the companion report's visual blocks with automatic Medium AI-image captions.
- **`v0.3.0`** — Add customizable author voice samples, plugin icon (`assets/logo.svg`), and prepare for the Antigravity Marketplace.

---

## License

[MIT](./LICENSE)
