# SLOT · The joint that almost disappeared

**Brief** — A fictional shelving brand sells flat packs. Its shelves slide into place without screws. The same idea needs to work on a carton and in a 16 px browser tab.

**Constraint** — Allow two colours on the paper sleeve and one ink on the carton stamp. Keep the symbol recognisable when the word SLOT comes off the icon. The starting point is a product action from a fictional brief. This exercise makes no claim about real competitors or customer preferences.

## Three routes

![A stack of plates, a circular socket and a pair of opposing corners with a sliding piece](../docs/concepts.png)

| Sketch | What it picks up | Reason to keep or drop it |
| --- | --- | --- |
| [Stack](routes/stack.svg) | The boards arrive in layers. | Clear silhouette, but easy to read as a generic layers control. |
| [Socket](routes/socket.svg) | A slot cuts through the O in the name. | A useful letter idea. Its central cross could suggest first aid. |
| [Sliding joint](routes/joint-first.svg) | The loose diagonal fits between two corners. | Best expression of how the shelf goes together. The gaps are vulnerable at small sizes. |

## One pixel changes the reading

The first sketch leaves two drawing units above the diagonal. In a 96-unit square reduced to 16 pixels, that gives the gap only one third of a pixel. The master opens it to five units. The small icon puts the underside of the top rail at y = 24 and the tip at y = 30. At 16 px those edges land exactly on rows 4 and 5, leaving one white row.

![Three magnified 16 px exports with the same three pixels outlined. Only the small icon shows a white gap.](../docs/sizes.png)

The orange box marks three samples on the fifth row, counting from the top. In these Inkscape exports the middle sample progresses from `#7F938E` to `#B2BEBB` to `#FFFFFF`. The labels show the geometric gap at 16 px, rounded to two decimals. Every source uses a 96 × 96 viewBox.

| Source | 16 px | 24 px | 32 px | 48 px |
| --- | --- | --- | --- | --- |
| [First sketch](routes/joint-first.svg) | ![First 16](../docs/pixels/joint-first-16.png) | ![First 24](../docs/pixels/joint-first-24.png) | ![First 32](../docs/pixels/joint-first-32.png) | ![First 48](../docs/pixels/joint-first-48.png) |
| [Master](slot-ink.svg) | ![Master 16](../docs/pixels/slot-ink-16.png) | ![Master 24](../docs/pixels/slot-ink-24.png) | ![Master 32](../docs/pixels/slot-ink-32.png) | ![Master 48](../docs/pixels/slot-ink-48.png) |
| [Small icon](slot-small.svg) | ![Small 16](../docs/pixels/slot-small-16.png) | ![Small 24](../docs/pixels/slot-small-24.png) | ![Small 32](../docs/pixels/slot-small-32.png) | ![Small 48](../docs/pixels/slot-small-48.png) |

**Decision** — Use the small icon at 16 px. Keep the master for the larger lockup. Its finer diagonal and more generous outer margin give the letters breathing room. Test intermediate sizes in the actual interface. Rasterisers and display scaling can change how partial pixels look.

## Lettering and application

![Orange sliding joint with dark green SLOT lettering](slot-horizontal.svg)

The [horizontal lockup](slot-horizontal.svg) uses individually drawn letter shapes. Use [ink](slot-ink.svg) on paper, [cream](slot-reverse.svg) on dark fields and [clay](slot-clay.svg) as an accent. For this screen example the colours are `#193D32`, `#FFFAF1` and `#D75D39`. The logo and lettering in the SVG files are paths and require no font files.

![Illustrative shelf packaging for the fictional SLOT identity](../docs/slot-packaging.png)

The packaging is an AI-generated visualisation of an imagined product. Use the SVG files as the geometry reference. Print behaviour, mark availability and customer recognition remain untested.

[Back to the project](../README.md) · [Try your own brief](briefs.md) · [Study a sourced research example](research-note.md)
