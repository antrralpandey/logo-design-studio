"""Exercise the proof generator using the Python standard library."""
import base64
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "logo-design-studio"
SCRIPT = SKILL / "scripts" / "logo_proof.py"
sys.path.insert(0, str(SCRIPT.parent))
import logo_proof as proof


class Pictures(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.images.append(dict(attrs))


def svg(content, box="0 0 20 20"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{content}</svg>'.encode()


def cli(*args):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], capture_output=True, text=True)


class ProofTests(unittest.TestCase):
    def test_box(self):
        self.assertEqual(proof.view_box(" -1.5, -2 5e1 12.5"), [50, 12.5])
        for value in ("", "10 20 30", "0 0 -8 13", "0 0 9 0", "0 0 3.2 Inf", "1 0 1e999 20", "4 3 1,,1"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                proof.view_box(value)

    def test_local_reference(self):
        value = svg('<defs><path id="a" d="M0 2L2 0Z"/></defs><use href="#a"/>')
        self.assertEqual(proof.inspect_svg(value), (20, 20, []))

    def test_live_type(self):
        self.assertTrue(any("Live text" in n for n in proof.inspect_svg(svg('<text>AA</text>'))[2]))

    def test_reject_unsupported_artwork(self):
        examples = [
            '<script/>', '<image href="data:image/png;base64,AA"/>', '<rect onload="alert(1)"/>',
            '<use href="external.svg#x"/>', '<use href="#missing"/>',
            '<rect fill="url(https://example.invalid/paint)"/>',
            '<rect id="a"/><rect id="a"/>', '<title>Blank</title>', '<foreignObject/>',
            '<style>rect{fill:red}</style><rect/>'
        ]
        for example in examples:
            with self.subTest(example=example), self.assertRaises(ValueError):
                proof.inspect_svg(svg(example))

    def test_reject_bad_container(self):
        for value in (b"<!DOCTYPE svg>" + svg("<path/>"), b"<svg/>", b" "*(proof.LIMIT+1), b"no XML"):
            with self.assertRaises((ET.ParseError, ValueError)):
                proof.inspect_svg(value)

    def test_filename(self):
        sheet = proof.sheet([('file<&.svg', svg('<rect/>'), 20, 20, [])], 'symbol')
        self.assertIn('file&lt;&amp;.svg', sheet)
        self.assertNotIn('file<&.svg', sheet)

    def test_examples_and_reports(self):
        names = ["slot-ink", "slot-clay", "slot-reverse", "slot-horizontal"]
        examples = [ROOT / "examples" / (name + ".svg") for name in names]
        with tempfile.TemporaryDirectory() as tmp:
            for mode, paths, count, widths in (
                ("symbol", examples[:3], 12, [16, 24, 32, 48]*2),
                ("lockup", examples[3:], 8, [96, 96, 144, 144, 216, 216])
            ):
                target = Path(tmp) / (mode + ".html")
                result = cli(*paths, "--mode", mode, "--out", target)
                self.assertEqual(result.returncode, 0, result.stderr)
                doc = Pictures()
                doc.feed(target.read_text(encoding="utf-8"))
                self.assertEqual(len(doc.images), len(paths) * count)
                for i, path in enumerate(paths):
                    group = doc.images[i*count:(i+1)*count]
                    self.assertEqual([int(im['width']) for im in group if 'width' in im], widths)
                    for im in group:
                        self.assertEqual(im["alt"], path.name)
                        prefix, data = im['src'].split(',', 1)
                        self.assertEqual(prefix, 'data:image/svg+xml;base64')
                        self.assertEqual(base64.b64decode(data, validate=True), path.read_bytes())

    def test_preserve_existing(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "existing.html"
            target.write_text("preserve", encoding="utf-8")
            self.assertNotEqual(cli(ROOT / "examples/slot-ink.svg", "--out", target).returncode, 0)
            self.assertEqual(target.read_text(encoding="utf-8"), "preserve")

    def test_mixed_failure_has_no_partial_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "missing.html"
            missing = Path(tmp) / "missing.svg"
            self.assertEqual(cli(ROOT / "examples/slot-ink.svg", missing, "--out", target).returncode, 1)
            self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
