"""Unit tests for medium-blog-polisher workflow helpers and plugin metadata."""

import ast
import json
import unittest
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = PLUGIN_ROOT / "skills" / "polish-medium" / "scripts" / "polish_workflow.py"


def _load_workflow_namespace() -> dict:
    """Parse polish_workflow.py (with top-level await stripped) into a dict."""
    source = WORKFLOW_PATH.read_text(encoding="utf-8")
    # First validate full file syntax including top-level await.
    compile(source, str(WORKFLOW_PATH), "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)

    tree = compile(
        source,
        str(WORKFLOW_PATH),
        "exec",
        flags=ast.PyCF_ONLY_AST | ast.PyCF_ALLOW_TOP_LEVEL_AWAIT,
    )
    tree.body = [
        node
        for node in tree.body
        if not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Await))
    ]
    namespace = {}
    exec(compile(tree, str(WORKFLOW_PATH), "exec"), namespace)
    return namespace


def _parse_frontmatter(md_text: str) -> dict:
    """Parse simple key/value YAML frontmatter fields for test validation."""
    lines = md_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}

    fields = {}
    current_key = None
    for raw_line in lines[1:end_idx]:
        if ":" in raw_line and not raw_line.startswith((" ", "\t")):
            key, val = raw_line.split(":", 1)
            current_key = key.strip()
            fields[current_key] = val.strip()
        elif current_key and raw_line.startswith((" ", "\t")):
            fields[current_key] = (fields[current_key] + " " + raw_line.strip()).strip()
    return fields


class TestWorkflowHelpers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wf = _load_workflow_namespace()

    def test_workflow_syntax_with_top_level_await(self):
        source = WORKFLOW_PATH.read_text(encoding="utf-8")
        code_obj = compile(
            source, str(WORKFLOW_PATH), "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT
        )
        self.assertIsNotNone(code_obj)

    def test_detect_bengali_script_pure_english(self):
        res = self.wf["detect_bengali_script"](
            "Writing clean Python services requires careful observability."
        )
        self.assertFalse(res["has_bengali_script"])
        self.assertEqual(res["bengali_char_count"], 0)
        self.assertEqual(res["bengali_ratio"], 0.0)

    def test_detect_bengali_script_pure_bengali(self):
        res = self.wf["detect_bengali_script"](
            "আজকে আমরা এআই এজেন্ট দিয়ে কিভাবে সুন্দর ব্লগ লেখা যায় তা নিয়ে কথা বলব।"
        )
        self.assertTrue(res["has_bengali_script"])
        self.assertGreater(res["bengali_char_count"], 20)
        self.assertGreater(res["bengali_ratio"], 0.9)

    def test_detect_bengali_script_mixed(self):
        res = self.wf["detect_bengali_script"](
            "আমার Python API আজকে production-এ অনেক latency দিচ্ছে, তাই cache বসাতে হবে।"
        )
        self.assertTrue(res["has_bengali_script"])
        self.assertGreaterEqual(res["bengali_char_count"], 3)
        self.assertGreater(res["bengali_ratio"], 0.05)
        self.assertLess(res["bengali_ratio"], 0.9)

    def test_detect_bengali_script_empty(self):
        res = self.wf["detect_bengali_script"]("")
        self.assertFalse(res["has_bengali_script"])
        self.assertEqual(res["bengali_char_count"], 0)
        self.assertEqual(res["alpha_char_count"], 0)
        self.assertEqual(res["bengali_ratio"], 0.0)

    def test_detect_bengali_script_romanized_banglish(self):
        res = self.wf["detect_bengali_script"](
            "Ajke ami amar morning walk niye ekta choto blog likhbo."
        )
        self.assertFalse(res["has_bengali_script"])
        self.assertEqual(res["bengali_char_count"], 0)
        self.assertEqual(res["bengali_ratio"], 0.0)

    def test_strip_frontmatter_removes_yaml_header(self):
        sample = "---\nniche: AI & Machine Learning\ntone: Practical\n---\n\n# Draft\nBody line."
        stripped = self.wf["strip_frontmatter"](sample)
        self.assertEqual(stripped, "# Draft\nBody line.")

    def test_strip_frontmatter_preserves_plain_text_and_unclosed_fence(self):
        plain = "# Hello World\nJust a draft."
        self.assertEqual(self.wf["strip_frontmatter"](plain), plain)

        unclosed = "---\nThis is a horizontal rule or incomplete note."
        self.assertEqual(self.wf["strip_frontmatter"](unclosed), unclosed)

    def test_slugify(self):
        self.assertEqual(
            self.wf["slugify"]("Why Your RAG Pipeline Fails in Production!"),
            "why-your-rag-pipeline-fails-in-production",
        )
        self.assertEqual(self.wf["slugify"]("   ---   "), "untitled-medium-post")
        long_slug = self.wf["slugify"]("a " * 50, max_length=20)
        self.assertLessEqual(len(long_slug), 20)
        self.assertFalse(long_slug.endswith("-"))

    def test_load_plugin_assets_and_format_companion_report(self):
        assets = self.wf["load_plugin_assets"](PLUGIN_ROOT)
        self.assertEqual(len(assets["references"]), 3)
        self.assertEqual(len(assets["agents"]), 5)

        report = self.wf["format_companion_report"](
            title="Why Sleep Matters for Engineers",
            subtitle="Practical recovery habits that stuck.",
            niche="Tech + Life Crossover",
            audience="Intermediate practitioners / devs",
            tone="Conversational & storytelling",
            lang_info={"bengali_char_count": 0},
            detected_language="English",
            translation_performed=False,
            analysis={"primary_topic": "Sleep & burnout", "core_thesis": "Rest fuels clarity."},
            fact_out={
                "status": "PASS",
                "searches_used": 2,
                "health_disclaimer_needed": True,
                "ai_disclosure_recommended": False,
                "checked_claims": [
                    {
                        "claim": "Adults need 7+ hours of sleep",
                        "verdict": "VERIFIED",
                        "source_url": "https://www.cdc.gov/sleep",
                        "note": "Matches CDC guidance",
                    }
                ],
                "findings": [],
            },
            voice_out={
                "status": "PASS",
                "ai_cliches_found": [],
                "formatting_violations": [],
                "source_sync_matrix": [
                    {
                        "id": "P1",
                        "source_point": "Late night debugging hurt focus",
                        "sync_status": "INCLUDED",
                        "note": "In opening hook",
                    }
                ],
                "findings": [],
            },
            visuals_out={
                "visual_slots": [
                    {
                        "id": "VISUAL #1",
                        "placement": "Directly under subtitle",
                        "purpose": "Lead hero image",
                        "visual_type": "Stock Photo",
                        "medium_width": "column-width",
                        "unsplash_keywords": ["developer desk morning coffee sunlight"],
                        "alt_text": "Warm morning sunlight across a quiet wooden desk with coffee.",
                        "caption_note": "Photo by [Photographer] on Unsplash",
                        "aspect_ratio": "16:9",
                        "image_prompt": "Editorial photo of warm morning sunlight on desk, 35mm, natural light",
                        "infographic_spec": "",
                    }
                ]
            },
            meta_out={
                "title_options": [{"title": "Why Sleep Matters for Engineers", "angle": "Direct"}],
                "subtitle_options": ["Practical recovery habits that stuck."],
                "medium_tags": ["Software Engineering", "Productivity", "Health", "Sleep", "Tech"],
                "seo_title": "Why Sleep Matters for Engineers",
                "seo_description": "Practical recovery habits that improve engineering focus.",
                "estimated_read_time_minutes": 5,
                "word_count": 1100,
                "ai_disclosure_note": "Edited with AI writing assistance.",
                "health_disclaimer_text": "Educational only, not medical advice.",
            },
            revision_loops_run=0,
            total_searches_used=2,
            stat_placeholders=[],
        )
        self.assertIn("# Companion Report: Why Sleep Matters for Engineers", report)
        self.assertIn("VISUAL #1", report)
        self.assertIn("https://www.cdc.gov/sleep", report)
        self.assertIn("INCLUDED", report)


class TestPluginMetadata(unittest.TestCase):
    def test_plugin_json_valid(self):
        plugin_data = json.loads((PLUGIN_ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin_data["name"], "medium-blog-polisher")
        self.assertEqual(plugin_data["version"], "0.1.0")
        self.assertTrue(plugin_data["description"])
        self.assertEqual(len(plugin_data["suggestedPrompts"]), 3)

    def test_agents_and_skill_frontmatter(self):
        expected_agents = [
            "blog-translator",
            "blog-writer",
            "blog-fact-auditor",
            "blog-voice-reviewer",
            "blog-visual-planner",
        ]
        for name in expected_agents:
            path = PLUGIN_ROOT / "agents" / f"{name}.md"
            self.assertTrue(path.exists(), f"Missing agent file: {path}")
            fm = _parse_frontmatter(path.read_text(encoding="utf-8"))
            self.assertEqual(fm.get("name"), name)
            self.assertTrue(fm.get("description"), f"Missing description in {name}.md")

        skill_path = PLUGIN_ROOT / "skills" / "polish-medium" / "SKILL.md"
        self.assertTrue(skill_path.exists())
        skill_fm = _parse_frontmatter(skill_path.read_text(encoding="utf-8"))
        self.assertEqual(skill_fm.get("name"), "polish-medium")
        self.assertTrue(skill_fm.get("description"))


if __name__ == "__main__":
    unittest.main()
