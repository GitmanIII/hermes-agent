"""Document contracts for the optional herdr skill.

The full manuals ship with the Herdr binaries (``hc --skill`` and
``herdr-app --skill``); this skill is the operating doctrine and recipes, so
these checks pin the boundaries a future edit must not lose: the hc/herdr-app
split, the legacy-TUI warning, the Hermes gateway env fix, and the worker
template.
"""

from pathlib import Path

from agent.skill_utils import parse_frontmatter

SKILL_DIR = Path(__file__).resolve().parents[2] / "optional-skills" / "autonomous-ai-agents" / "herdr"
SKILL = SKILL_DIR / "SKILL.md"
TEMPLATE = SKILL_DIR / "templates" / "hermes-worker.md"


def _body() -> str:
    return parse_frontmatter(SKILL.read_text(encoding="utf-8"))[1]


def test_frontmatter_and_template_exist():
    fm, body = parse_frontmatter(SKILL.read_text(encoding="utf-8"))
    assert fm["name"] == "herdr"
    assert fm["description"].endswith(".")
    assert len(fm["description"]) <= 60
    assert "hermes-agent" in fm["metadata"]["hermes"]["related_skills"]
    assert body.strip()
    assert TEMPLATE.is_file()


def test_skill_routes_to_release_matched_manuals_and_keeps_the_split():
    body = _body()
    assert "`hc --skill`" in body or 'terminal(command="hc --skill")' in body
    assert "`herdr-app --skill`" in body or 'terminal(command="herdr-app --skill")' in body
    assert "hc` is the default" in body or "Use `hc` for all work" in body
    assert "herdr-app" in body and "`hc`" in body


def test_legacy_tui_is_warned_against():
    body = _body()
    assert "HERDR_ENV" in body
    assert "separate stack" in body or "separate product" in body


def test_hermes_gateway_passthrough_is_documented():
    body = _body()
    for name in ("HC_TERMINAL_ID", "HC_TERMINAL_SOCKET", "HC_SCOPE"):
        assert name in body, name
    assert "terminal.client_env_passthrough" in body


def test_hidden_worker_visibility_and_safety_rules_are_present():
    body = _body()
    assert "herdr.space=" in body
    assert "--focus false" in body
    assert "hc server stop" in body
    assert "blocked" in body and "--force" in body


def test_worker_template_is_runnable_by_hc():
    fm, body = parse_frontmatter(TEMPLATE.read_text(encoding="utf-8"))
    assert fm["name"] == "hermes-worker"
    assert fm["command"].strip() == "hermes chat"
    assert "reach hint" in body
    assert "hc send" in body


def test_desktop_app_reference_is_complete():
    body = _body()
    for phrase in (
        "### hc — herdr-core",
        "### herdr-app — the window",
        "Desktop app model",
        "App home files",
        "keys.json",
        "settings.json",
        "worktrees.directory",
        "layout.clone",
        "mod.clone",
        "herdr-app feedback",
    ):
        assert phrase in body, phrase
