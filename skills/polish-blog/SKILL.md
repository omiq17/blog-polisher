---
name: polish-blog
description: >-
  Transform rough Bengali, Banglish, or English blog drafts into publish-ready
  posts across Technology, AI, and Health & Life. Currently tuned for Medium
  with a modular platform architecture — runs language detection, voice-preserving
  translation, English polish, platform formatting, bounded web fact-checking,
  policy compliance, Anti-AI auditing, draft-sync verification, and visual planning.
---

# Polish Blog (`/polish-blog`)

Use this skill when the user wants to organize, translate, polish, fact-check, or prepare a blog draft for publishing (whether pasted inline or stored in a `.md` / `.txt` file).

> **Active Platform Profile:** This version defaults to **`medium`** (`references/platforms/medium/`) and is structured to support additional blogging platforms over time.

---

## Step 1: Load Draft & Two-Way Intake

1. **Read the raw draft:**
   - If the user passed a file path, read it with `read_file` and record `source_filename` (the file's absolute path).
   - If the user pasted text inline in chat, capture it as `draft_text` and set `source_filename` to `""`.
   - If no draft was provided yet, ask the user to paste their draft or share the file path, then stop.

2. **Check for existing preferences:**
   Inspect the user's message and any YAML frontmatter at the top of the draft (`niche`, `audience`, `tone`, `platform`).
   - `platform` defaults to `"medium"`.

3. **Ask once if any preference is missing:**
   If one or more of `niche`, `audience`, or `tone` are missing, call `ask_question` **once** (asking only for the missing fields) with these options:
   - **Niche:**
     - `Technology & Software`
     - `AI & Machine Learning`
     - `Health & Life`
     - `Tech + Life Crossover`
   - **Audience:**
     - `General readers`
     - `Intermediate practitioners / devs`
     - `Senior / technical deep-dive`
   - **Tone:**
     - `Conversational & storytelling (Recommended)`
     - `Practical tutorial / how-to`
     - `Opinionated essay`
     - `Reflective & personal`

   Strip any `" (Recommended)"` suffix before passing `tone` downstream.

---

## Step 2: Resolve `plugin_root` & Run the Multi-Agent Workflow

Resolve `<plugin_root>` from the installed location of this skill (`<plugin_root>/skills/polish-blog/SKILL.md`).

Call `run_workflow` with:
- `ScriptPath`: `<plugin_root>/skills/polish-blog/scripts/polish_workflow.py`
- `Description`: `"Polish blog draft through multi-agent QA and packaging pipeline"`
- `Args`:
  ```json
  {
    "draft_text": "<full raw draft text>",
    "platform": "medium",
    "niche": "<chosen niche>",
    "audience": "<chosen audience>",
    "tone": "<chosen tone>",
    "plugin_root": "<absolute path to blog-polisher root>",
    "source_filename": "<source file path or empty string>"
  }
  ```

Wait for the `run_workflow` tool notification when it finishes (do not poll).

---

## Step 3: Save Two Separate Artifacts & Hand Back

1. **Parse the workflow output:**
   Extract the JSON object printed in the workflow's `Output:` block (`slug`, `title`, `final_markdown`, `companion_report_markdown`).

2. **Write two Artifacts** into `<Artifact Directory Path>` using `write_file` with `ArtifactMetadata` (`UserFacing: true`, `RequestFeedback: false`):
   - **Artifact 1:** `<Artifact Directory Path>/<slug>-final.md`
     - Summary: `"Publish-ready blog article: <title>"`
     - Content: `final_markdown`
   - **Artifact 2:** `<Artifact Directory Path>/<slug>-companion-report.md`
     - Summary: `"Publishing companion report: titles, tags, SEO, visual plan (Unsplash, Pexels, Mermaid, charts), fact-check audit, and draft-sync matrix."`
     - Content: `companion_report_markdown`

3. **Respond concisely:**
   - Link both Artifacts clearly (without re-summarizing their entire contents).
   - Call out any `[STAT NEEDED: ...]` placeholders, unresolved QA warnings, AI-assistance disclosure notes, or health disclaimer reminders the author should review before hitting Publish.
   - If `source_filename` is non-empty, ask if they would also like copies exported alongside the original draft file.
