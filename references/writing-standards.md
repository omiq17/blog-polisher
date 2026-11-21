# Medium Writing & Formatting Standards

Distilled from Quincy Larson's three classic Medium editorial guides plus Medium's modern editor formatting behavior.

---

## 1. Core Editorial Philosophy (Reference Sources)

### A. Winning "The War Against Indifference"
Source: [How to Write Medium Stories People Will Actually Read](https://www.freecodecamp.org/news/how-to-write-medium-stories-people-will-actually-read-92e58a27c8d8/)
- **Earn the reader's time in the first 5 seconds:** Readers scrolling crowded feeds ask one question: *"Is this worth my time?"*
- **Two Weapons of Mass Attraction:** Your **headline** and your **lead image** do almost all the work to win the initial click from feeds and social shares.
- **Fulfill the headline's promise:** Retention and recommendations depend on delivering real substance—never hype up a thin post.

### B. Medium Style Guide Rules
Source: [A Style Guide for Writing on Medium](https://www.freecodecamp.org/news/a-style-guide-for-writing-on-medium-fcbad27492ea/)
- **Headlines:**
  - Tell the truth with a clear, compelling, matter-of-fact headline.
  - **No clickbait** (*"You won't believe..."*, *"This one weird trick..."*).
  - **No sensationalized listicle bait** (*"11 outrageous ways..."*).
  - **No "Part 1" titles:** Avoid labeling posts as "Part 1" or "Part I"—it creates psychological friction for readers who don't want to commit to an unfinished series. Make every story stand on its own.
  - **Keep headlines concise** so Medium feeds and social cards do not truncate them (~45–70 characters ideal).
- **Images & Placement:**
  - Always place a **high-resolution lead image directly beneath the headline/subtitle**.
  - Default to **standard column-width** images for photos and illustrations.
  - Reserve **full-bleed** width only for data-dense charts, architecture diagrams, or infographics that genuinely need extra horizontal space.
  - **Avoid side-straddle (float) image formatting**, which interrupts scanning rhythm on desktop and mobile.
- **Readability & Community:**
  - Break up walls of text aggressively with meaningful subheadings, short paragraphs, lists, and visuals.
  - Never disable responses/comments—Medium rewards constructive discourse.

### C. Substance, Depth & Empathy
Source: [freeCodeCamp's Medium Publication Launch & Editorial Guide](https://www.freecodecamp.org/news/this-weekend-we-launched-our-open-source-community-s-medium-publication-52954c08adea/)
- **Empathy over ego:** The goal is not to sound clever or show off jargon—it is to **inform and be understood**.
- **Earn your read time (~7 minutes sweet spot for deep posts):** Longer posts perform well only when every paragraph pulls its weight. **Never pad or fluff** a naturally concise 3–4 minute insight just to chase read time.
- **Autobiographical / personal stories require takeaways:** Personal journeys, health struggles, or engineering war stories resonate deeply on Medium *only* when you extract clear, non-obvious, actionable lessons for the reader.

---

## 2. Medium Editor Formatting Constraints (Mandatory)

Medium's web editor silently breaks or poorly renders several standard Markdown features. Follow these strict rules:

1. **Short, scannable paragraphs:** Aim for **2–4 lines** (roughly 40–75 words max) per paragraph. Use single-sentence paragraphs sparingly for emphasis.
2. **Clean heading hierarchy:**
   - One `# Title` at the top, followed by an optional subtitle (`###` or italicized lead line) and `[VISUAL #1]` lead hero marker.
   - Use `##` for major sections and `###` for subsections. Never skip heading levels (`##` → `####`) or use `####`+.
3. **Flat bullet and numbered lists:** Medium handles single-level bullet (`- `) and numbered (`1. `) lists well, but **deeply nested sub-bullets break or paste awkwardly**. Keep lists flat (1 level max).
4. **NO raw Markdown tables:** Medium does **not** render GFM pipe tables (`| col | col |`). Convert any comparison table into:
   - Crisp parallel bullet points, OR
   - A `[VISUAL #N: Comparison infographic — ...]` slot.
5. **NO raw Mermaid blocks (` ```mermaid `):** Medium cannot render Mermaid diagrams natively. Describe any architecture, flowchart, or timeline as a `[VISUAL #N: Diagram — ...]` slot so the Visual Planner can turn it into an infographic spec or image prompt.
6. **Pull quotes (`>`):** Use `>` blockquotes for memorable insights, key principles, or reader takeaways (1–2 sentences max per quote).
7. **Code blocks:** Use clean fenced code blocks (` ```python `, ` ```ts `, etc.) only for Tech/AI posts where code actually clarifies the point. Keep snippets focused and avoid 80-line raw dumps.
8. **Natural formatting restraint:** Avoid **bolding** the start of every bullet point or wrapping random phrases in bold/italics every other sentence.

---

## 3. Niche Adaptation Guidelines

### Technology & Software
- Lead with the real engineering problem, failure mode, or trade-off—not a generic textbook intro.
- Include concrete architecture reasoning, edge cases, or focused code snippets.
- Explain *why* a choice worked (and when it wouldn't), respecting readers across skill levels.

### AI & Machine Learning
- Cut through hype: replace sweeping claims (*"AI changes everything"*) with specific behavior, workflow mechanics, limitations, and failure modes.
- Distinguish between verified benchmarks/papers and personal hands-on observations.
- Clarify where human judgment, evaluation, or guardrails are still required.

### Health & Life
- Lead with lived experience, human stakes, or a relatable turning point—never preach or lecture.
- Ground general health, habit, nutrition, sleep, or mental wellness claims in cautious, evidence-respecting language (*"research suggests"*, *"for many people"*, *"in my experience"*).
- Never promise miracle outcomes, prescribe treatments, or contradict established public health consensus. Include a clear non-medical-advice note when offering actionable health/wellness guidance.

### Tech + Life Crossover
- Bridge the technical insight and the human lesson cleanly—show how a mental model, habit, or engineering principle translates to everyday work or well-being without forcing awkward metaphors.
