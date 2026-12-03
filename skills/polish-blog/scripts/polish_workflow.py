"""Self-contained multi-agent workflow for blog-polisher.

Executed by Antigravity's `run_workflow` tool, which injects `args`, `log`,
`phase`, `agent`, and `parallel` into the global namespace and supports
top-level `await`.
"""

import json
import re
from pathlib import Path

BENGALI_UNICODE_START = "\u0980"
BENGALI_UNICODE_END = "\u09ff"
MAX_REVISION_LOOPS = 2


def detect_bengali_script(text: str) -> dict:
    """Detect Bengali Unicode script presence and character ratio."""
    bengali_count = sum(
        1 for ch in text if BENGALI_UNICODE_START <= ch <= BENGALI_UNICODE_END
    )
    alpha_count = sum(1 for ch in text if ch.isalpha())
    ratio = (bengali_count / alpha_count) if alpha_count > 0 else 0.0
    has_bengali = bengali_count >= 3 or (bengali_count > 0 and ratio >= 0.05)
    return {
        "has_bengali_script": has_bengali,
        "bengali_char_count": bengali_count,
        "alpha_char_count": alpha_count,
        "bengali_ratio": round(ratio, 4),
    }


def strip_frontmatter(text: str) -> str:
    """Remove leading YAML frontmatter block if a valid closing fence exists."""
    cleaned = text.lstrip("\ufeff")
    lines = cleaned.splitlines()
    if not lines or lines[0].strip() != "---":
        return text

    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            remaining = "\n".join(lines[idx + 1 :]).lstrip("\r\n")
            return remaining
    return text


def slugify(title: str, max_length: int = 60) -> str:
    """Convert a blog title into a clean URL/filename slug."""
    normalized = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    if len(normalized) > max_length:
        normalized = normalized[:max_length].rstrip("-")
    return normalized or "untitled-blog-post"


def load_plugin_assets(plugin_root: Path, platform: str = "medium") -> dict:
    """Load universal references, platform-specific guides, and agent personas."""
    references_dir = plugin_root / "references"
    platform_dir = references_dir / "platforms" / platform
    agents_dir = plugin_root / "agents"

    ref_paths = {
        "anti-ai-checklist": references_dir / "anti-ai-checklist.md",
        "writing-standards": platform_dir / "writing-standards.md",
        "rules-checklist": platform_dir / "rules-checklist.md",
    }
    agent_names = [
        "blog-translator",
        "blog-writer",
        "blog-fact-auditor",
        "blog-voice-reviewer",
        "blog-visual-planner",
    ]

    references = {}
    for name, path in ref_paths.items():
        if not path.exists():
            raise FileNotFoundError(f"Missing reference guide: {path}")
        references[name] = path.read_text(encoding="utf-8")

    agents = {}
    for name in agent_names:
        path = agents_dir / f"{name}.md"
        if not path.exists():
            raise FileNotFoundError(f"Missing agent definition: {path}")
        agents[name] = strip_frontmatter(path.read_text(encoding="utf-8"))

    return {"references": references, "agents": agents}


def format_companion_report(
    *,
    title: str,
    subtitle: str,
    platform: str = "medium",
    niche: str,
    audience: str,
    tone: str,
    lang_info: dict,
    detected_language: str,
    translation_performed: bool,
    analysis: dict,
    fact_out: dict,
    voice_out: dict,
    visuals_out: dict,
    meta_out: dict,
    revision_loops_run: int,
    total_searches_used: int,
    stat_placeholders: list,
) -> str:
    """Render the structured companion report Markdown document."""
    lines = [
        f"# Companion Report: {title}",
        "",
        "## Overview",
        f"- **Platform Profile:** `{platform}`",
        f"- **Niche:** {niche}",
        f"- **Audience:** {audience}",
        f"- **Tone:** {tone}",
        f"- **Detected Input Language:** {detected_language} "
        f"(Bengali Unicode chars: {lang_info.get('bengali_char_count', 0)}, "
        f"Translation run: {'Yes' if translation_performed else 'No'})",
        f"- **Primary Topic:** {analysis.get('primary_topic', '')}",
        f"- **Core Thesis:** {analysis.get('core_thesis', '')}",
        f"- **Estimated Read Time:** {meta_out.get('estimated_read_time_minutes', 0)} min "
        f"({meta_out.get('word_count', 0)} words)",
        f"- **QA Revision Loops Run:** {revision_loops_run} / {MAX_REVISION_LOOPS}",
        f"- **Total Fact-Check Web Searches Used:** {total_searches_used}",
        "",
        "---",
        "",
        "## Medium Packaging & SEO",
        "",
        "### Title Options (No Clickbait / No 'Part 1')",
    ]

    for idx, opt in enumerate(meta_out.get("title_options", []), start=1):
        t = opt.get("title", "")
        angle = opt.get("angle", "")
        lines.append(f"{idx}. **{t}** — *{angle}*")

    lines.extend(["", "### Subtitle Options"])
    for idx, sub in enumerate(meta_out.get("subtitle_options", []), start=1):
        lines.append(f"{idx}. {sub}")

    tags = meta_out.get("medium_tags", [])
    lines.extend([
        "",
        "### Medium Tags (Up to 5)",
        ", ".join(f"`{tag}`" for tag in tags) if tags else "_None generated_",
        "",
        "### SEO Settings",
        f"- **SEO Title:** {meta_out.get('seo_title', title)}",
        f"- **SEO Meta Description:** {meta_out.get('seo_description', subtitle)}",
        "",
        "---",
        "",
        "## Medium Rules, Disclosures & Open Author Tasks",
        f"- **AI Disclosure Recommended:** "
        f"{'Yes' if fact_out.get('ai_disclosure_recommended') else 'Optional / Light Editing'}",
    ])
    if meta_out.get("ai_disclosure_note"):
        lines.append(f"  - Suggested note: _{meta_out['ai_disclosure_note']}_")

    lines.append(
        f"- **Health Disclaimer Needed:** "
        f"{'Yes' if fact_out.get('health_disclaimer_needed') else 'No'}"
    )
    if meta_out.get("health_disclaimer_text"):
        lines.append(f"  - Suggested disclaimer: _{meta_out['health_disclaimer_text']}_")

    if stat_placeholders:
        lines.extend(["", "### `[STAT NEEDED]` Placeholders to Fill Before Publishing"])
        for item in stat_placeholders:
            lines.append(f"- {item}")

    lines.extend([
        "",
        "---",
        "",
        "## Visual & Media Plan",
        "",
        "Real-source-first visual recommendations: Unsplash and Pexels stock photo queries, "
        "renderable Mermaid diagrams (export via mermaid.live for Medium), and structured "
        "Chart/Graph/Infographic specs.",
        "",
    ])

    for slot in visuals_out.get("visual_slots", []):
        vid = slot.get("id", "VISUAL")
        vtype = slot.get("visual_type", "Stock Photo")
        lines.extend([
            f"### {vid} — {vtype}",
            f"- **Placement:** {slot.get('placement', '')}",
            f"- **Purpose:** {slot.get('purpose', '')}",
            f"- **Medium Width:** `{slot.get('medium_width', 'column-width')}`",
            f"- **Alt Text:** {slot.get('alt_text', '')}",
            f"- **Attribution / Caption:** {slot.get('attribution_or_caption', '')}",
        ])

        unsplash_kws = slot.get("unsplash_keywords", [])
        pexels_kws = slot.get("pexels_keywords", [])
        if unsplash_kws:
            lines.append(
                "- **Unsplash Search Queries:** "
                + ", ".join(f"`{kw}`" for kw in unsplash_kws)
            )
        if pexels_kws:
            lines.append(
                "- **Pexels Search Queries:** "
                + ", ".join(f"`{kw}`" for kw in pexels_kws)
            )

        mermaid_code = (slot.get("mermaid_code") or "").strip()
        if mermaid_code:
            if mermaid_code.startswith("```"):
                m_lines = mermaid_code.splitlines()
                if len(m_lines) >= 2 and m_lines[-1].strip() == "```":
                    mermaid_code = "\n".join(m_lines[1:-1]).strip()
            lines.extend([
                "",
                "#### Mermaid Diagram Code (Export via `mermaid.live` for Medium)",
                "```mermaid",
                mermaid_code,
                "```",
            ])

        chart_spec = (slot.get("chart_or_graph_spec") or "").strip()
        if chart_spec:
            lines.extend([
                "",
                "#### Chart / Graph / Infographic Spec",
                chart_spec,
            ])

        lines.append("")

    lines.extend([
        "---",
        "",
        f"## Fact, Concept & Medium Rules Audit (`{fact_out.get('status', 'UNKNOWN')}`)",
        "",
        f"- **Searches Used (Final Pass):** {fact_out.get('searches_used', 0)}",
        "",
        "### Checked Claims",
    ])
    checked = fact_out.get("checked_claims", [])
    if checked:
        lines.extend([
            "| Claim | Verdict | Source | Note |",
            "| :--- | :--- | :--- | :--- |",
        ])
        for c in checked:
            claim_txt = c.get("claim", "").replace("|", "\\|")
            verdict = c.get("verdict", "")
            src = c.get("source_url", "") or "—"
            note = c.get("note", "").replace("|", "\\|")
            lines.append(f"| {claim_txt} | `{verdict}` | {src} | {note} |")
    else:
        lines.append("_No external factual claims required web verification._")

    lines.extend(["", "### Fact & Policy Findings"])
    fact_findings = fact_out.get("findings", [])
    if fact_findings:
        for f in fact_findings:
            lines.append(
                f"- **[{f.get('severity', 'MINOR')}] ({f.get('category', 'General')}):** "
                f"{f.get('issue', '')} — *Fix:* {f.get('recommended_fix', '')}"
            )
    else:
        lines.append("_No fact or Medium policy issues flagged._")

    lines.extend([
        "",
        "---",
        "",
        f"## Voice, Anti-AI & Draft-Sync Review (`{voice_out.get('status', 'UNKNOWN')}`)",
        "",
        "### Draft-to-Final Coverage Matrix",
        "| ID | Original Draft Point | Status | Note |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for row in voice_out.get("source_sync_matrix", []):
        sid = row.get("id", "")
        sp = row.get("source_point", "").replace("|", "\\|")
        st = row.get("sync_status", "")
        note = row.get("note", "").replace("|", "\\|")
        lines.append(f"| {sid} | {sp} | `{st}` | {note} |")

    cliches = voice_out.get("ai_cliches_found", [])
    fmt_issues = voice_out.get("formatting_violations", [])
    lines.extend([
        "",
        f"- **Remaining AI Clichés Flagged:** {', '.join(cliches) if cliches else 'None'}",
        f"- **Medium Formatting Violations:** {', '.join(fmt_issues) if fmt_issues else 'None'}",
        "",
        "### Voice & Formatting Findings",
    ])
    voice_findings = voice_out.get("findings", [])
    if voice_findings:
        for f in voice_findings:
            lines.append(
                f"- **[{f.get('severity', 'MINOR')}] ({f.get('category', 'Voice')}):** "
                f"{f.get('issue', '')} — *Fix:* {f.get('recommended_fix', '')}"
            )
    else:
        lines.append("_No voice or Medium formatting issues flagged._")

    return "\n".join(lines).strip() + "\n"


# ---------------------------------------------------------------------------
# Schemas for structured agent outputs
# ---------------------------------------------------------------------------

EXTRACTION_SCHEMA = {
    "type": "object",
    "properties": {
        "detected_language": {
            "type": "string",
            "enum": ["English", "Banglish", "Translated from Bengali"],
        },
        "is_romanized_bengali": {"type": "boolean"},
        "primary_topic": {"type": "string"},
        "subtopics": {"type": "array", "items": {"type": "string"}},
        "core_thesis": {"type": "string"},
        "source_points": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "point": {"type": "string"},
                    "category": {"type": "string"},
                },
                "required": ["id", "point", "category"],
            },
        },
        "existing_draft_numbers": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": [
        "detected_language",
        "is_romanized_bengali",
        "primary_topic",
        "subtopics",
        "core_thesis",
        "source_points",
        "existing_draft_numbers",
    ],
}

WRITER_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "subtitle": {"type": "string"},
        "article_markdown": {"type": "string"},
        "visual_markers_summary": {"type": "array", "items": {"type": "string"}},
        "stat_placeholders": {"type": "array", "items": {"type": "string"}},
        "editorial_notes": {"type": "string"},
    },
    "required": [
        "title",
        "subtitle",
        "article_markdown",
        "visual_markers_summary",
        "stat_placeholders",
        "editorial_notes",
    ],
}

FACT_AUDIT_SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"type": "string", "enum": ["PASS", "NEEDS_REVISION"]},
        "searches_used": {"type": "integer"},
        "health_disclaimer_needed": {"type": "boolean"},
        "ai_disclosure_recommended": {"type": "boolean"},
        "checked_claims": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "claim": {"type": "string"},
                    "verdict": {
                        "type": "string",
                        "enum": [
                            "VERIFIED",
                            "INACCURATE",
                            "OUTDATED",
                            "UNVERIFIABLE",
                            "NOT_SEARCHED",
                        ],
                    },
                    "source_url": {"type": "string"},
                    "note": {"type": "string"},
                },
                "required": ["claim", "verdict", "source_url", "note"],
            },
        },
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "severity": {
                        "type": "string",
                        "enum": ["CRITICAL", "MAJOR", "MINOR"],
                    },
                    "category": {"type": "string"},
                    "excerpt": {"type": "string"},
                    "issue": {"type": "string"},
                    "recommended_fix": {"type": "string"},
                },
                "required": [
                    "severity",
                    "category",
                    "excerpt",
                    "issue",
                    "recommended_fix",
                ],
            },
        },
    },
    "required": [
        "status",
        "searches_used",
        "health_disclaimer_needed",
        "ai_disclosure_recommended",
        "checked_claims",
        "findings",
    ],
}

VOICE_REVIEW_SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"type": "string", "enum": ["PASS", "NEEDS_REVISION"]},
        "ai_cliches_found": {"type": "array", "items": {"type": "string"}},
        "formatting_violations": {"type": "array", "items": {"type": "string"}},
        "source_sync_matrix": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "source_point": {"type": "string"},
                    "sync_status": {
                        "type": "string",
                        "enum": ["INCLUDED", "EXPANDED", "DROPPED", "DISTORTED"],
                    },
                    "note": {"type": "string"},
                },
                "required": ["id", "source_point", "sync_status", "note"],
            },
        },
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "severity": {
                        "type": "string",
                        "enum": ["CRITICAL", "MAJOR", "MINOR"],
                    },
                    "category": {"type": "string"},
                    "excerpt": {"type": "string"},
                    "issue": {"type": "string"},
                    "recommended_fix": {"type": "string"},
                },
                "required": [
                    "severity",
                    "category",
                    "excerpt",
                    "issue",
                    "recommended_fix",
                ],
            },
        },
    },
    "required": [
        "status",
        "ai_cliches_found",
        "formatting_violations",
        "source_sync_matrix",
        "findings",
    ],
}

VISUAL_PLAN_SCHEMA = {
    "type": "object",
    "properties": {
        "visual_slots": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "placement": {"type": "string"},
                    "purpose": {"type": "string"},
                    "visual_type": {
                        "type": "string",
                        "enum": [
                            "Stock Photo",
                            "Mermaid Diagram",
                            "Chart / Graph / Infographic",
                        ],
                    },
                    "medium_width": {
                        "type": "string",
                        "enum": ["column-width", "full-bleed"],
                    },
                    "unsplash_keywords": {"type": "array", "items": {"type": "string"}},
                    "pexels_keywords": {"type": "array", "items": {"type": "string"}},
                    "alt_text": {"type": "string"},
                    "attribution_or_caption": {"type": "string"},
                    "mermaid_code": {"type": "string"},
                    "chart_or_graph_spec": {"type": "string"},
                },
                "required": [
                    "id",
                    "placement",
                    "purpose",
                    "visual_type",
                    "medium_width",
                    "unsplash_keywords",
                    "pexels_keywords",
                    "alt_text",
                    "attribution_or_caption",
                    "mermaid_code",
                    "chart_or_graph_spec",
                ],
            },
        }
    },
    "required": ["visual_slots"],
}

METADATA_SCHEMA = {
    "type": "object",
    "properties": {
        "title_options": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "angle": {"type": "string"},
                },
                "required": ["title", "angle"],
            },
        },
        "subtitle_options": {"type": "array", "items": {"type": "string"}},
        "medium_tags": {"type": "array", "items": {"type": "string"}},
        "seo_title": {"type": "string"},
        "seo_description": {"type": "string"},
        "estimated_read_time_minutes": {"type": "integer"},
        "word_count": {"type": "integer"},
        "ai_disclosure_note": {"type": "string"},
        "health_disclaimer_text": {"type": "string"},
    },
    "required": [
        "title_options",
        "subtitle_options",
        "medium_tags",
        "seo_title",
        "seo_description",
        "estimated_read_time_minutes",
        "word_count",
        "ai_disclosure_note",
        "health_disclaimer_text",
    ],
}


# ---------------------------------------------------------------------------
# Pipeline execution
# ---------------------------------------------------------------------------


def _resolve_plugin_root() -> Path:
    if args.get("plugin_root"):
        return Path(args["plugin_root"]).expanduser().resolve()
    if "__file__" in globals():
        return Path(__file__).resolve().parents[3]
    return Path.home() / ".gemini/config/plugins/blog-polisher"


def _has_blocking_findings(fact_out: dict, voice_out: dict) -> bool:
    if fact_out.get("status") == "NEEDS_REVISION":
        return True
    if voice_out.get("status") == "NEEDS_REVISION":
        return True
    combined = fact_out.get("findings", []) + voice_out.get("findings", [])
    return any(item.get("severity") in ("CRITICAL", "MAJOR") for item in combined)


async def run_pipeline() -> None:
    raw_draft = (args.get("draft_text") or "").strip()
    if not raw_draft:
        raise ValueError("args['draft_text'] must be non-empty.")

    platform = (args.get("platform") or "medium").strip().lower()
    niche = args.get("niche") or "Technology & Software"
    audience = args.get("audience") or "Intermediate practitioners / devs"
    tone = args.get("tone") or "Conversational & storytelling"

    # Phase 0: Deterministic Prep (0 LLM tokens)
    phase("Phase 0: Deterministic Prep")
    plugin_root = _resolve_plugin_root()
    assets = load_plugin_assets(plugin_root, platform=platform)
    refs = assets["references"]
    personas = assets["agents"]

    clean_draft = strip_frontmatter(raw_draft)
    lang_info = detect_bengali_script(clean_draft)
    log(
        f"Loaded plugin assets from {plugin_root} (platform={platform}). "
        f"Bengali script={lang_info['has_bengali_script']} "
        f"(chars={lang_info['bengali_char_count']}, ratio={lang_info['bengali_ratio']})."
    )

    # Phase 1: Conditional Voice-Preserving Translation (Bengali Unicode script)
    translation_performed = False
    working_draft = clean_draft
    detected_language = "English"

    if lang_info["has_bengali_script"]:
        phase("Phase 1: Voice-Preserving Translation")
        translator_prompt = (
            f"{personas['blog-translator']}\n\n"
            f"## Context\n- Niche: {niche}\n- Audience: {audience}\n- Tone: {tone}\n\n"
            f"## Raw Draft to Translate\n{clean_draft}\n\n"
            "Return ONLY the translated English draft in your finish output."
        )
        working_draft = await agent(
            translator_prompt,
            schema={"type": "string"},
            role="Voice-Preserving Translator",
            type_name="self",
            model="inherit",
        )
        translation_performed = True
        detected_language = "Bengali (translated to English)"
        log("Completed Phase 1 Bengali-to-English translation.")

    # Phase 2: Topic, Thesis & Source-Points Extraction (+ Banglish check)
    phase("Phase 2: Topic & Source-Points Extraction")
    extract_prompt = (
        "Analyze this blog draft for downstream Medium editing and draft-sync QA.\n\n"
        "Tasks:\n"
        "1. Determine whether the text is English or romanized Bengali ('Banglish'). "
        f"{'Note: it was already translated from Bengali script.' if translation_performed else ''}\n"
        "2. Extract the primary topic, subtopics, and core thesis.\n"
        "3. Extract a numbered list of EVERY substantive point, personal anecdote, "
        "argument, technical detail, or example in the draft as `source_points` "
        "(ids: P1, P2, ...).\n"
        "4. List any numbers, percentages, dates, or statistics explicitly present "
        "in the draft as `existing_draft_numbers`.\n\n"
        f"## Working Draft\n{working_draft}"
    )
    analysis = await agent(
        extract_prompt,
        schema=EXTRACTION_SCHEMA,
        role="Topic & Source Extractor",
        type_name="self",
        model="flash_lite",
    )

    if analysis.get("is_romanized_bengali") and not translation_performed:
        phase("Phase 2B: Banglish-to-English Translation")
        banglish_prompt = (
            f"{personas['blog-translator']}\n\n"
            "The draft is written in romanized Bengali ('Banglish'). Translate it into "
            "natural, voice-preserving English without adding or dropping any points.\n\n"
            f"## Context\n- Niche: {niche}\n- Audience: {audience}\n- Tone: {tone}\n\n"
            f"## Raw Draft\n{clean_draft}"
        )
        working_draft = await agent(
            banglish_prompt,
            schema={"type": "string"},
            role="Banglish-to-English Translator",
            type_name="self",
            model="inherit",
        )
        translation_performed = True
        detected_language = "Banglish (translated to English)"
        log("Completed Banglish-to-English translation.")
    elif not translation_performed:
        detected_language = analysis.get("detected_language", "English")

    # Phase 3: Draft-to-Blog Writer (English polish + Medium structure + zero fake stats)
    phase("Phase 3: Draft-to-Blog Writer")
    source_points_json = json.dumps(analysis.get("source_points", []), indent=2)
    writer_prompt = (
        f"{personas['blog-writer']}\n\n"
        f"## Medium Writing & Formatting Standards\n{refs['writing-standards']}\n\n"
        f"## Anti-AI Cliché Checklist (STRICTLY AVOID)\n{refs['anti-ai-checklist']}\n\n"
        f"## Intake Settings\n"
        f"- Niche: {niche}\n"
        f"- Audience: {audience}\n"
        f"- Tone: {tone}\n"
        f"- Primary Topic: {analysis.get('primary_topic', '')}\n"
        f"- Core Thesis: {analysis.get('core_thesis', '')}\n\n"
        f"## Source Points (ALL must remain faithfully represented)\n{source_points_json}\n\n"
        f"## Numbers Already Present in Raw Draft\n"
        f"{json.dumps(analysis.get('existing_draft_numbers', []))}\n\n"
        f"## Working Draft\n{working_draft}"
    )
    writer_out = await agent(
        writer_prompt,
        schema=WRITER_SCHEMA,
        role="Medium Draft-to-Blog Writer",
        type_name="self",
        model="inherit",
    )

    current_title = writer_out["title"]
    current_subtitle = writer_out["subtitle"]
    current_draft_md = writer_out["article_markdown"]
    stat_placeholders = writer_out.get("stat_placeholders", [])

    # Phase 4 + Phase 5: Parallel QA Fan-Out & Bounded Revision Loop
    revision_loops_run = 0
    total_searches_used = 0
    current_attempt = 0
    fact_out = {}
    voice_out = {}

    async def run_qa_task(task_name: str) -> dict:
        if task_name == "fact":
            if current_attempt == 0:
                search_budget_note = (
                    "Pass 1 search budget: Hard cap of 10 search_web calls max "
                    "(target 3-6 on typical posts). Batch independent search_web calls "
                    "in parallel in a single turn to minimize repeated input tokens."
                )
            else:
                search_budget_note = (
                    f"Revision Pass {current_attempt + 1} search budget: Hard cap of "
                    "2 to 3 search_web calls max. Check ONLY newly edited sentences or "
                    "previously flagged claims; do not re-search already-verified facts."
                )
            fact_prompt = (
                f"{personas['blog-fact-auditor']}\n\n"
                f"## Medium Rules & Compliance Checklist\n{refs['rules-checklist']}\n\n"
                f"## Context\n"
                f"- Niche: {niche}\n"
                f"- Translation performed: {translation_performed}\n"
                f"- Numbers explicitly in raw draft: "
                f"{json.dumps(analysis.get('existing_draft_numbers', []))}\n\n"
                f"## Search Budget\n{search_budget_note}\n\n"
                f"## Polished Draft to Audit\n{current_draft_md}"
            )
            return await agent(
                fact_prompt,
                schema=FACT_AUDIT_SCHEMA,
                role="Fact & Medium Rules Auditor",
                type_name="self",
                model="flash",
            )

        voice_prompt = (
            f"{personas['blog-voice-reviewer']}\n\n"
            f"## Anti-AI Checklist\n{refs['anti-ai-checklist']}\n\n"
            f"## Medium Writing & Formatting Standards\n{refs['writing-standards']}\n\n"
            f"## Context\n"
            f"- Niche: {niche}\n- Audience: {audience}\n- Tone: {tone}\n\n"
            f"## Source Points to Verify Sync\n{source_points_json}\n\n"
            f"## Original Working Draft (English)\n{working_draft}\n\n"
            f"## Polished Draft to Review\n{current_draft_md}"
        )
        return await agent(
            voice_prompt,
            schema=VOICE_REVIEW_SCHEMA,
            role="Voice, Anti-AI & Draft-Sync Reviewer",
            type_name="self",
            model="flash",
        )

    for attempt in range(MAX_REVISION_LOOPS + 1):
        current_attempt = attempt
        phase(f"Phase 4: Parallel QA Audit (Pass {attempt + 1})")
        fact_out, voice_out = await parallel(["fact", "voice"], run_qa_task)
        total_searches_used += int(fact_out.get("searches_used", 0))
        log(
            f"QA Pass {attempt + 1}: fact={fact_out['status']} "
            f"(searches={fact_out.get('searches_used', 0)}), "
            f"voice={voice_out['status']}."
        )

        if not _has_blocking_findings(fact_out, voice_out):
            break

        if attempt >= MAX_REVISION_LOOPS:
            log("Max revision loops reached; documenting remaining items in report.")
            break

        revision_loops_run += 1
        phase(f"Phase 5: Targeted Revision Pass {revision_loops_run}")
        revision_prompt = (
            f"{personas['blog-writer']}\n\n"
            "## REVISION MODE\n"
            "Apply ONLY the fixes required to resolve the CRITICAL and MAJOR issues below "
            "(plus quick obvious MINOR fixes if effortless). Do not alter sections that passed, "
            "do not invent statistics, and keep all source points synced.\n\n"
            f"## Writing Standards\n{refs['writing-standards']}\n\n"
            f"## Anti-AI Checklist\n{refs['anti-ai-checklist']}\n\n"
            f"## Fact Auditor Feedback\n{json.dumps(fact_out, indent=2)}\n\n"
            f"## Voice & Draft-Sync Reviewer Feedback\n{json.dumps(voice_out, indent=2)}\n\n"
            f"## Source Points\n{source_points_json}\n\n"
            f"## Current Polished Draft\n{current_draft_md}"
        )
        rev_out = await agent(
            revision_prompt,
            schema=WRITER_SCHEMA,
            role=f"Targeted Revision Pass {revision_loops_run}",
            type_name="self",
            model="inherit",
        )
        current_title = rev_out["title"]
        current_subtitle = rev_out["subtitle"]
        current_draft_md = rev_out["article_markdown"]
        stat_placeholders = rev_out.get("stat_placeholders", [])

    # Phase 6: Parallel Publish Packaging (Visual Planner + Medium Metadata)
    phase("Phase 6: Parallel Publish Packaging")

    async def run_packaging_task(task_name: str) -> dict:
        if task_name == "visuals":
            visual_prompt = (
                f"{personas['blog-visual-planner']}\n\n"
                f"## Medium Writing & Visual Layout Rules\n{refs['writing-standards']}\n\n"
                f"## Context\n- Niche: {niche}\n- Tone: {tone}\n\n"
                f"## Final Locked Draft\n{current_draft_md}"
            )
            return await agent(
                visual_prompt,
                schema=VISUAL_PLAN_SCHEMA,
                role="Visual & Media Planner",
                type_name="self",
                model="flash",
            )

        meta_prompt = (
            "Generate Medium publishing metadata for this locked blog post.\n\n"
            "Requirements:\n"
            "- 5 truthful, compelling `title_options` (~45-70 chars each; NO clickbait, NO 'Part 1').\n"
            "- 3 crisp `subtitle_options`.\n"
            "- 5 relevant `medium_tags` (each <= 25 chars).\n"
            "- `seo_title` (<= 60 chars) and `seo_description` (140-156 chars).\n"
            "- Accurate `word_count` and `estimated_read_time_minutes` (~225 words/min).\n"
            f"- `ai_disclosure_note`: concise Medium-compliant note "
            f"(ai_disclosure_recommended={fact_out.get('ai_disclosure_recommended', False)}).\n"
            f"- `health_disclaimer_text`: "
            f"{'Generate a clear non-medical-advice disclaimer.' if fact_out.get('health_disclaimer_needed') else 'Return empty string.'}\n\n"
            f"## Context\n- Niche: {niche}\n- Audience: {audience}\n- Tone: {tone}\n\n"
            f"## Writing Standards Summary\n{refs['writing-standards']}\n\n"
            f"## Medium Rules\n{refs['rules-checklist']}\n\n"
            f"## Locked Draft\n{current_draft_md}"
        )
        return await agent(
            meta_prompt,
            schema=METADATA_SCHEMA,
            role="Medium Metadata Packager",
            type_name="self",
            model="flash_lite",
        )

    visuals_out, meta_out = await parallel(["visuals", "metadata"], run_packaging_task)

    # Phase 7: Assemble outputs
    phase("Phase 7: Output Assembly")
    slug = slugify(current_title or analysis.get("primary_topic", "blog-post"))
    companion_report = format_companion_report(
        title=current_title,
        subtitle=current_subtitle,
        platform=platform,
        niche=niche,
        audience=audience,
        tone=tone,
        lang_info=lang_info,
        detected_language=detected_language,
        translation_performed=translation_performed,
        analysis=analysis,
        fact_out=fact_out,
        voice_out=voice_out,
        visuals_out=visuals_out,
        meta_out=meta_out,
        revision_loops_run=revision_loops_run,
        total_searches_used=total_searches_used,
        stat_placeholders=stat_placeholders,
    )

    result_payload = {
        "slug": slug,
        "title": current_title,
        "final_markdown": current_draft_md,
        "companion_report_markdown": companion_report,
    }
    print(json.dumps(result_payload, ensure_ascii=False))


await run_pipeline()
