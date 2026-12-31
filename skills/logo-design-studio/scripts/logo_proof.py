#!/usr/bin/env python3
"""Check local SVG exports and optionally make a static, offline proof sheet.

Python 3.9+ with no dependencies. Use on your own exported artwork.
This performs limited portability checks. It cannot validate or sanitize arbitrary SVGs.
"""
import argparse
import base64
import html
import math
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

NS = "{http://www.w3.org/2000/svg}"
SHAPES = {"path", "rect", "circle", "ellipse", "polygon", "line", "polyline", "use", "text"}
ALLOWED = SHAPES | {"svg", "title", "desc", "g", "defs", "symbol", "clipPath", "mask",
                    "linearGradient", "radialGradient", "stop", "pattern", "marker",
                    "tspan", "textPath", "metadata"}
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
LIMIT = 1024 * 1024


def view_box(value):
    parts = re.split(r"\s*,\s*|\s+", value.strip())
    if len(parts) != 4 or not all(NUMBER.fullmatch(p) for p in parts):
        raise ValueError("Use a viewBox with four numbers.")
    nums = [float(p) for p in parts]
    if not all(math.isfinite(n) for n in nums) or min(nums[2:]) <= 0:
        raise ValueError("Use finite coordinates and positive viewBox dimensions.")
    return nums[2:]


def inspect_svg(data):
    if len(data) > LIMIT:
        raise ValueError("Export a smaller SVG for this proof (1 MiB maximum).")
    source = data.decode("utf-8-sig")
    if "\x00" in source or re.search(r"<!DOCTYPE|<!ENTITY|<\?(?!xml\s)", source, re.I):
        raise ValueError("Use a plain UTF-8 SVG without a DTD or processing instructions.")
    root = ET.fromstring(source)
    if root.tag != NS + "svg":
        raise ValueError("Expected an SVG root with xmlns=\"http://www.w3.org/2000/svg\".")
    width, height = view_box(root.get("viewBox", ""))
    ids, refs, tags, notes = set(), set(), set(), set()
    for el in root.iter():
        tag = el.tag.removeprefix(NS)
        if tag not in ALLOWED or not el.tag.startswith(NS):
            if tag in {"image", "feImage"}:
                raise ValueError("Embedded or linked images require a separate raster check.")
            raise ValueError(f"Unsupported element <{tag}>. Use a plain presentation SVG.")
        tags.add(tag)
        if "id" in el.attrib:
            key = el.get("id")
            if not key.strip() or key in ids:
                raise ValueError("Remove duplicate or empty IDs.")
            ids.add(key)
        if tag == "path" and not el.get("d", "").strip():
            notes.add("Remove empty paths.")
        for attr, val in el.attrib.items():
            name = attr.rsplit("}", 1)[-1].lower()
            val = val.strip()
            if name.startswith("on") or name in {"src", "base"}:
                raise ValueError(f"Remove {name} from the distribution copy.")
            if name == "href":
                if not val.startswith("#"):
                    raise ValueError("Keep href references local to the same SVG.")
                refs.add(val[1:])
            if name == "style" and any(s in val.lower() for s in ("@import", "/*", "\\")):
                raise ValueError("Use simple inline presentation attributes.")
            if re.search(r"url\s*\(", val, re.I):
                urls = re.findall(r"url\s*\(([^)]*)\)", val, re.I)
                if len(urls) != len(re.findall(r"url\s*\(", val, re.I)):
                    raise ValueError("Malformed paint reference.")
                for url in urls:
                    url = url.strip().strip("\"'")
                    if not url.startswith("#"):
                        raise ValueError("External paint references are unsupported.")
                    refs.add(url[1:])
            if "currentcolor" in val.lower() or "var(" in val.lower():
                notes.add("Check inherited colours outside the source document.")
    if refs - ids:
        raise ValueError("Unresolved reference: " + ", ".join(sorted(refs - ids)))
    if not tags & SHAPES:
        raise ValueError("No supported graphic elements found.")
    if tags & {"text", "tspan", "textPath"}:
        notes.add("Live text may change when fonts are missing.")
    if tags & {"clipPath", "mask", "pattern", "linearGradient", "radialGradient"}:
        notes.add("Check the one-ink export and compare a second renderer.")
    if root.get("preserveAspectRatio", "").strip() == "none":
        notes.add("Check for stretched artwork.")
    if any(root.get(key, "").strip() in {"0", "0px", "0%"} for key in ("width", "height")):
        raise ValueError("A zero viewport dimension can hide the artwork.")
    return width, height, sorted(notes)


CSS = """
*{box-sizing:border-box}
:root{--ink:#172521;--muted:#4f5d57;--edge:#c7ccc3;--accent:#a6381c;--dark:#16231f}
body{margin:0;color:var(--ink);background:#f2f1ea;font:15px/1.45 Arial,sans-serif}
main{max-width:1440px;margin:auto;padding:clamp(16px,3.5vw,54px)}
header,footer,.meta,.row{display:flex;justify-content:space-between;align-items:center;gap:12px}
header{border-top:2px solid;padding:18px 0 25px;align-items:flex-end;flex-wrap:wrap}
small,.counter,.size,.meta{font:12px/1.4 ui-monospace,'Courier New',monospace}
small,.counter{color:var(--accent);letter-spacing:.105em;text-transform:uppercase;font-weight:bold}
h1{font:normal clamp(38px,5vw,68px)/1.05 Georgia,serif;letter-spacing:-.045em;margin:9px 0 0}
p{margin:0;color:var(--muted)}header p{max-width:41ch}
.sheet{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,335px),1fr));gap:22px}
article{min-width:0;break-inside:avoid;border-top:1px solid var(--ink);padding-bottom:12px}
h2{margin:0;font-size:17px;letter-spacing:-.02em;overflow-wrap:anywhere}
.meta{color:var(--muted);padding:14px 0;flex-wrap:wrap;gap:5px}
.counter{margin-right:9px}
.pair{display:grid;grid-template-columns:1fr 1fr}
.tile,.study{display:grid;grid-template:100% / 100%;place-items:center;min-width:0;background:white}
.tile{height:188px}
img{display:block;object-fit:contain;max-width:100%;min-width:0;min-height:0}
.tile img{width:80%;height:71%}
.dark{background:var(--dark)}
.detail{margin-top:18px;font-weight:bold;font-size:14px}
.row{margin-top:8px}
.scale{display:grid;align-items:end;flex:1;grid-template-columns:repeat(4,minmax(48px,1fr));text-align:center}
.study{height:70px}.size{padding:6px 0;color:var(--muted)}
.avatar{border-radius:50%;width:58px;height:58px;margin:6px auto;overflow:hidden}
.avatar img{width:100%;height:100%}
.crops{background:#d7ddd4}
.wide .scale{grid-template-columns:minmax(216px,1fr)}.wide .study{height:56px}
.note{font-size:13px;line-height:1.5;padding-top:10px}
.note b{color:var(--accent)}
footer{border-top:1px solid var(--edge);margin-top:22px;padding:17px 0;font-size:13px;flex-wrap:wrap}
@media(max-width:350px){.wide .row{flex-direction:column;gap:2px;align-items:stretch}.row{gap:4px}}
@media(max-width:440px){.tile{height:145px}.meta span:last-child{font-size:11px}}
@media print{body{background:white;print-color-adjust:exact;-webkit-print-color-adjust:exact}
main{padding:0}.sheet{grid-template-columns:repeat(2,1fr);gap:18px}.tile{height:120px}h1{font-size:36px}}
"""


def card(index, item, mode):
    name, data, w, h, notes = item
    url = "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")
    safe = html.escape(name, quote=True)

    def picture(dims=""):
        return f'<img alt="{safe}" src="{url}" {dims}>'

    def pair():
        return (f'<div class="pair"><div class="tile">{picture()}</div>'
                f'<div class="tile dark">{picture()}</div></div>')

    result = [f'<article><div class="meta"><h2><span class="counter">{index:02}</span>'
              f'{safe}</h2><span>{w:g} × {h:g} units</span></div>', pair()]
    if mode == "symbol":
        result.append('<div class="detail">Small sizes &amp; circle crop</div><div class="row"><div class="scale">')
        sizes = [16, 24, 32, 48]
        for bg in ("", " dark"):
            for size in sizes:
                result.append(f'<div class="study{bg}">' + picture(f'width="{size}" height="{size}"') + '</div>')
        result += [f'<div class="size">{size} px</div>' for size in sizes]
        result.append('</div><div><div class="crops">')
        for bg in ("", " dark"):
            result.append(f'<div class="avatar study{bg}">{picture()}</div>')
        result.append('</div><div class="size" style="text-align:center">58 px</div></div></div>')
    else:
        result.append('<div class="detail">Header slots</div><div class="wide">')
        for width, height in [(96, 24), (144, 36), (216, 48)]:
            result.append(f'<div class="row"><span class="size">{width} × {height}</span>'
                          '<div class="scale">')
            for bg in ("", " dark"):
                result.append(f'<div class="study{bg}">' + picture(f'width="{width}" height="{height}"') + '</div>')
            result.append('</div></div>')
        result.append('</div>')
    message = ' '.join(notes) or 'Inspect the rendered art for gaps, clipping and unintended shapes.'
    result.append(f'<p class="note"><b>Review</b> &nbsp;{html.escape(message)}</p></article>')
    return ''.join(result)


def sheet(items, mode):
    title = "Symbol proofs" if mode == "symbol" else "Lockup proofs"
    pieces = ''.join(card(n, item, mode) for n, item in enumerate(items, 1))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{title} | Logo Design Studio</title><style>{CSS}</style></head>
<body><main><header><div><small>Logo Design Studio &nbsp; / &nbsp; {len(items):02} {"file" if len(items) == 1 else "files"}</small>
<h1>{title}</h1></div><p>View at 100% zoom. Each pair shows the same artwork on white and dark green. Supply a separate reverse file to test it.</p></header>
<div class="sheet">{pieces}</div>
<footer><p>Sizes indicate the available box in CSS pixels. Aspect ratios are preserved.</p>
<p>Check the smallest usable size in the intended placement.</p></footer></main></body></html>"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="One to six self-contained SVG exports")
    parser.add_argument("--mode", choices=("symbol", "lockup"), default="symbol")
    parser.add_argument("--out", type=Path, help="New offline HTML proof. Omit for checks only.")
    args = parser.parse_args(argv)
    if len(args.files) > 6:
        parser.error("Use at most six files per sheet.")
    if args.out and args.out.suffix.lower() != ".html":
        parser.error("Select a new .html output path.")
    items = []
    for path in args.files:
        try:
            with path.open("rb") as f:
                data = f.read(LIMIT + 1)
            w, h, notes = inspect_svg(data)
            items.append((path.name, data, w, h, notes))
            print(f"{path.name} | viewBox {w:g} x {h:g} | " + (" ".join(notes) or "Basic checks passed. Inspect visually."))
        except (ValueError, OSError, ET.ParseError, LookupError) as exc:
            print(f"{path.name} | {exc}", file=sys.stderr)
    if len(items) != len(args.files):
        return 1
    if args.out:
        try:
            report = sheet(items, args.mode)
            with args.out.open("x", encoding="utf-8") as output:
                output.write(report)
        except OSError as exc:
            print(f"Cannot create proof: {exc}", file=sys.stderr)
            return 1
        print(f"Open {args.out} at 100% zoom.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
