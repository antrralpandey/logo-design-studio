"""Publish the skill and its reference notes as one document for chat attachments."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "logo-design-studio"
OUTPUT = ROOT / "logo-design-studio.md"


def build():
    main = (SKILL / "SKILL.md").read_text(encoding="utf-8").strip()
    sections = []
    for label, title, path in (
        ("A", "the research sheet", "research.md"),
        ("B", "concept exercises", "concepts.md"),
        ("C", "the production checklist", "production.md"),
    ):
        link = f"[{title}](references/{path})"
        if main.count(link) != 1:
            raise ValueError(f"Check the link to {path} in SKILL.md")
        main = main.replace(link, f"{title} in Appendix {label}")
        note = (SKILL / "references" / path).read_text(encoding="utf-8").strip()
        heading, body = note.split("\n", 1)
        if not heading.startswith("# "):
            raise ValueError(f"Missing title in {path}")
        body = "\n".join("#" + s if s.startswith("#") else s for s in body.strip().splitlines())
        sections.append(f"## Appendix {label} · {heading[2:]}\n\n{body}")
    first = main.index("Use the production checklist in Appendix C")
    end = main.index("\n\n", first)
    main = (main[:first] + "Use the production checklist in Appendix C. "
            "Run the checks with the preview and export tools available in this chat." + main[end:])
    sections[-1] = sections[-1].split("If the optional proof helper is available,")[0].rstrip()
    sections[-1] += ("\n\nFor a manual proof, render the artwork on white and dark backgrounds at 100% zoom. "
                     "Use 16, 24, 32 and 48 px boxes for icons and try 96 × 24 and 144 × 36 px slots "
                     "for wide artwork. Preserve the aspect ratio. Compare a separate reverse export. "
                     "Inspect the original and revised files side by side.")
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8").strip()
    return "\n\n".join([main, *sections, "## License", license_text]) + "\n"


if __name__ == "__main__":
    OUTPUT.write_text(build(), encoding="utf-8")
    (SKILL / "LICENSE").write_bytes((ROOT / "LICENSE").read_bytes())
    print("Updated the standalone document and the bundled license.")
