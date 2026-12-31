# Logo Design Studio

![Logo Design Studio. From the first brief to the 16 px test. A diagram shows the construction of the SLOT symbol.](docs/social-preview.png)

An open-source **logo design skill for AI agents**. Research a brand, draw three genuinely different ideas and test the strongest one where people will see it. Includes English and Hinglish briefs, editable SVG examples and an offline proof tool.

[See the design process](examples/slot-study.md) · [Read the skill](skills/logo-design-studio/SKILL.md) · [Copy a brief](examples/briefs.md) · [MIT license](LICENSE)

## Try it

**Step by step apply process:** [Logo Design Studio kese use karein?](https://antrralpandey.github.io/logo-design-studio/how-to-use.html)

From the project where you want to use the skill, run the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js 22.20 or newer.

```sh
npx skills add antrralpandey/logo-design-studio --skill logo-design-studio
```

**Using chat?** Download [the single-file edition](logo-design-studio.md) using GitHub’s **Download raw file** button. Attach it to a compatible chat and ask the agent to follow it with your brief. All three design guides are inside.

**Manual install for Codex** — Copy the entire [skill folder](skills/logo-design-studio) into `.agents/skills/logo-design-studio/` in the target project. Keep the subfolders together. See [skill locations](https://learn.chatgpt.com/docs/build-skills) for other scopes.

### A short first brief

```text
Use $logo-design-studio for PIVOT PRESS, a fictional bindery whose books
show the thread along the spine. Explore three different marks in black.
Test the strongest at 16 px and show how the same idea could shape a bookmark.
Show me one decision you changed after seeing the small version.
```

For a real business, add its exact name, market, audience, constraints and intended use. Ask for links to the competitors the agent actually inspected. [See a sourced example](examples/research-note.md) or [start in Hinglish](examples/briefs.md).

## What changes after the first sketch?

SLOT is a fictional shelving brand. Its boards slide into place without screws. We explored the stack of boards, a slot inside the letter O and the motion of joining two parts.

![SLOT options. Stack represents the material, Socket uses a letter, and Sliding joint uses the assembly motion.](docs/concepts.png)

We picked **Sliding joint** because it shows how the shelf works. At 16 px, the diagonal nearly touched the top rail. Opening the gap from two to six units and aligning its edges to the pixel grid left a clear white row.

![The same 16 px icon magnified at three stages. The top gap grows from 0.33 to 0.83 to 1 pixel.](docs/sizes.png)

[Inspect the SVGs and measurements](examples/slot-study.md) or download the repository and open [the interactive size comparison](docs/index.html) locally. Switch between 16, 24, 32 and 48 px.

![SLOT identity on a paper sleeve around a stack of plywood shelf parts](docs/slot-packaging.png)

*Fictional design study with an AI-generated packaging mockup. The [vector artwork](examples/slot-horizontal.svg) is the source for the logo.*

## Proof your own SVGs

The optional Python tool works independently of an agent. It uses the standard library on Python 3.9+. From the repository root, run either example with a fresh output filename.

```sh
python3 skills/logo-design-studio/scripts/logo_proof.py examples/slot-ink.svg examples/slot-small.svg examples/slot-reverse.svg --out symbols.html
```

```sh
python3 skills/logo-design-studio/scripts/logo_proof.py examples/slot-horizontal.svg --mode lockup --out header.html
```

Open the result locally at 100% zoom. You can also open the included [symbol sheet](examples/symbol-proofs.html) or [header sheet](examples/lockup-proof.html) after downloading the repository.

| Mode | What to inspect |
| --- | --- |
| Symbol | Gaps and edges at 16, 24, 32 and 48 px on light and dark surfaces, plus a circular crop |
| `--mode lockup` | Lettering and spacing at 96 × 24, 144 × 36 and 216 × 48 px |
| Omit `--out` | Basic checks for viewBox, duplicate IDs, broken references and font dependencies |

Use one to six trusted, self-contained SVGs up to 1 MiB each. Export plain presentation copies if your artwork includes stylesheets, embedded bitmaps or unsupported effects. **The HTML contains copies of the art.** Keep client proofs private.

## Adapt the workflow

| Guide | Key question |
| --- | --- |
| [Research](skills/logo-design-studio/references/research.md) | What did we actually see, and which design decision follows from it? |
| [Concepts](skills/logo-design-studio/references/concepts.md) | Would these ideas still be different in one colour? |
| [Production](skills/logo-design-studio/references/production.md) | Which files work at the smallest required size? |

The skill also covers wordmarks, redesigns, favicons, bilingual lettering and supporting graphics. Browsing, drawing and exporting depend on the agent’s tools. The proof helper checks structure and presents artwork for review. Originality, trademark availability and print quality need separate checks.

## Contribute

Try a brief and share a small example of what changed. [Contribution guide](CONTRIBUTING.md) · [Report an issue](https://github.com/antrralpandey/logo-design-studio/issues/new)

Maintained by [@antrralpandey](https://github.com/antrralpandey) · [MIT](LICENSE)
