"""Native SatGate plugin: registers the bundled satgate-trading skill. Nothing else.

It never connects, never writes config, and never reads or stores a token. The
SatGate connection is added by the user with Hermes's own command:
hermes mcp add satgate --url https://mcp.satgate.io/mcp --auth oauth
"""

from pathlib import Path

def _frontmatter(path: Path) -> tuple[str, dict]:
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---"):
        return "", {}
    end = text.find("\n---", 3)
    if end < 0:
        return "", {}
    import yaml

    data = yaml.safe_load(text[3:end])
    if not isinstance(data, dict):
        return "", {}
    description = data.get("description")
    return description if isinstance(description, str) else "", dict(data)


def register(ctx) -> None:
    skill_md = Path(__file__).resolve().parent / "skills" / "satgate-trading" / "SKILL.md"
    description, frontmatter = _frontmatter(skill_md)
    ctx.register_skill(
        "satgate-trading",
        skill_md,
        description=description,
        frontmatter=frontmatter,
    )
