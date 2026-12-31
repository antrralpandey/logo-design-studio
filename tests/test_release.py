"""Keep the public examples, installer references and share images in sync."""
from pathlib import Path
import re
import struct
import sys
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "logo-design-studio"
EXAMPLES = ROOT / "examples"
DOCS = ROOT / "docs"
sys.path[:0] = [str(ROOT / "tools"), str(SKILL / "scripts")]
import build_standalone
import logo_proof


def png_size(path):
    with path.open("rb") as stream:
        header = stream.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError(f"Missing PNG header in {path}")
    return struct.unpack(">II", header[16:])


class ReleaseTests(unittest.TestCase):
    def test_single_file(self):
        self.assertEqual(build_standalone.OUTPUT.read_text(encoding="utf-8"), build_standalone.build())
        self.assertEqual((SKILL / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    def test_skill_manifest(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        fields = text.split("---\n", 2)[1].splitlines()
        self.assertIn("name: " + SKILL.name, fields)
        self.assertIn("license: MIT", fields)
        descriptions = [line.split(": ", 1)[-1] for line in fields if line.startswith("description: ")]
        self.assertEqual(len(descriptions), 1)
        self.assertTrue(0 < len(descriptions[0]) <= 1024)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        demo = (DOCS / "index.html").read_text(encoding="utf-8")
        command = "npx skills add antrralpandey/logo-design-studio --skill " + SKILL.name
        self.assertIn(command, readme)
        self.assertIn(command, demo)

    def test_markdown_paths(self):
        for root in (ROOT, SKILL, SKILL / "references", EXAMPLES):
            for md in root.glob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
                    parsed = urlsplit(link)
                    if parsed.scheme or not parsed.path:
                        continue
                    with self.subTest(document=md.name, link=link):
                        destination = (md.parent / unquote(parsed.path)).resolve()
                        self.assertIn(ROOT, destination.parents)
                        self.assertTrue(destination.exists(), destination)

    def test_artwork(self):
        sources = list(EXAMPLES.rglob("*.svg"))
        self.assertTrue(sources)
        for path in sources:
            with self.subTest(path=path.name):
                width, height, notes = logo_proof.inspect_svg(path.read_bytes())
                self.assertEqual((width, height), (388, 96) if path.name == "slot-horizontal.svg" else (96, 96))
                self.assertEqual(notes, [])

    def test_published_proofs(self):
        sets = (
            ("symbol", "symbol-proofs.html", ("slot-ink", "slot-reverse", "slot-clay")),
            ("lockup", "lockup-proof.html", ("slot-horizontal",)),
        )
        for mode, page, slugs in sets:
            with self.subTest(mode=mode):
                items = []
                for name in slugs:
                    file = EXAMPLES / (name + ".svg")
                    data = file.read_bytes()
                    items.append((file.name, data, *logo_proof.inspect_svg(data)))
                self.assertTrue(logo_proof.sheet(items, mode) == (EXAMPLES / page).read_text(encoding="utf-8"),
                                f"Regenerate {page} from its source SVGs")

    def test_github_image(self):
        file = DOCS / "social-preview.png"
        self.assertEqual(png_size(file), (1280, 640))
        self.assertLess(file.stat().st_size, 1_000_000)

    def test_demo_stages(self):
        page = (DOCS / "index.html").read_text(encoding="utf-8")
        sizes = [int(n) for n in re.findall(r'data-size="(\d+)"', page)]
        self.assertEqual(sizes, [16, 24, 32, 48])
        stages = re.findall(r'data-name="([a-z-]+)" data-gap="(\d+)"', page)
        self.assertEqual(stages, [("joint-first", "2"), ("slot-ink", "5"), ("slot-small", "6")])
        for name, units in stages:
            self.assertIn(f"{float(units)/6:.2f} px", page)
            for n in sizes:
                path = DOCS / "pixels" / f"{name}-{n}.png"
                with self.subTest(path=path.name):
                    self.assertEqual(png_size(path), (n, n))


if __name__ == "__main__":
    unittest.main()
