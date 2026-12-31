# Contributing to Logo Design Studio

Good contributions make a design decision easier to see or reproduce. A small example with a clear constraint is especially useful.

## Share an observation

[Open an issue](https://github.com/antrralpandey/logo-design-studio/issues/new) with a short title, the brief or command, what you expected and what happened. Include the agent or renderer, operating system and size when relevant. For a design critique, show both versions at the same scale.

Use fictional examples or artwork you have permission to share. Remove private client details, credentials and unpublished designs. Proof sheets contain copies of their inputs.

## Suggest a change

1. Edit the source in `skills/logo-design-studio/`. Keep optional guidance in `references/`.
2. Regenerate the chat edition if the instructions or license changed.
3. Run the tests from the repository root with Python 3.9 or later.

```sh
python3 tools/build_standalone.py
python3 -B -m unittest discover -s tests -v
```

For artwork changes, include a native-size rendering. If you update the SLOT examples, refresh the matching HTML proofs and pixel samples. The comparison uses PNG exports on white from Inkscape at 16, 24, 32 and 48 px. Keep each SVG viewBox square except for the horizontal lockup. Check all three stages and four sizes in `docs/index.html`.

For workflow changes, try the same brief before and after the change. State which step improved and any trade-off. Keep any release claims limited to checks you ran.

In your pull request, explain the problem, the change and how you tested it. Submit original material that can be distributed under the [project license](LICENSE).
