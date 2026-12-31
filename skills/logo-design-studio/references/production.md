# Artwork and production checklist

## Type and geometry

- Set the actual name in two suitable type families or build custom lettering. Compare troublesome pairs such as AV, TA and repeated stems using the real word. Adjust individual gaps before globally changing spacing.
- Check local script shaping with the actual software and fonts used in the output. Protect marks above and below the line. Review Hindi and Gujarati text with a competent reader if spelling, meaning or cultural use remains uncertain.
- Keep text editable in the master. Record the exact family, style, vendor, source and licence. Check the licence for the specific font and use. For OFL fonts consult the [OFL FAQ](https://openfontlicense.org/ofl-faq/). Provide acquisition links when redistribution is unclear.
- Inspect the path in outline view. Remove accidental overlaps, stray nodes, doubled edges and unused objects. Keep enough points to control curves. Use true holes for transparent counters and check fill rules. Compare optical and geometric centres.
- Give the distribution SVG a [viewBox](https://www.w3.org/TR/SVG2/coords.html#ViewBoxAttribute) that includes visible strokes. Avoid linked images, dependent fonts, scripts and unnecessary effects. Check it in a second renderer when possible.

## Prove performance

| Asset | Screen proof | What to look for |
|---|---|---|
| Standalone mark | 16, 24, 32, 48 px plus large preview | Open spaces, clear contour, no disappearing parts |
| Horizontal logo | Actual target width and a narrower stress case | Letter recognition, balanced symbol and name, no clipping |
| Avatar | Square and circle with a small margin | No critical corner cut, adequate separation from the rim |
| Supporting graphic | Display at phone width and final ratio | First read, clear hierarchy, placement and spelling |
| Printed mark | Actual specified size and medium | Confirm minimum line and gap with the supplier, then request a proof where needed |

Compare dark ink on light paper and an independently prepared light version on dark paper. Check one ink without relying on gradients or overlaps. Redraw gaps lost to merging. Use a dark-on-dark comparison only to identify visibility problems.

For web text around a mark, measure [WCAG contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). Target 4.5 to 1 for normal text and 3 to 1 for qualifying large text at AA. Logo lettering has an exception under this criterion. Still check its practical visibility. For a linked logo, describe the [link's function](https://www.w3.org/WAI/tutorials/images/functional/) in its accessible name. Avoid repeated announcements when equivalent adjacent text already names it.

## Reproducible handoff

Use client-appropriate names such as `studio-symbol-ink.svg`, `studio-horizontal-reverse.svg` and `studio-symbol-512.png`. Keep the original aspect ratio. Verify dimensions, alpha, background, spelling and live dependencies by reopening exported files.

For a mark with an internal gap of width g, first try clear space of 2g on all sides. Test against real neighbours, revise and document the chosen measurement. Adjust the starting ratio to suit the mark.

Record a short test log with asset, exact dimensions, context, observation, action and retest result. A useful entry might read “At 16 px the inner joint filled in. Opened the gap in the small variant. The joint stays visible at 16 and 24 px.” Only report tests that took place.

If the optional proof helper is available, run it on self-contained SVG exports. It checks basic structure and places the supplied files on contrasting surfaces without altering their colours. It cannot verify path fidelity, real ink behaviour, artistic quality or distinctiveness. For unsupported features inspect a clean export manually. Use a fresh output filename after revisions.
