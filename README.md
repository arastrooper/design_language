# Shodh AI Deck Design Language

A shared visual system for Shodh AI sales decks, technical reviews, company updates and investor presentations. Based on the blue-and-white Industrial World Models deck, with neutral example content.

[View the design language PDF](examples/Shodh-Deck-Design-Language.pdf)

![Example slide showing the three-scale model layout](examples/preview.png)

## Start here

| Resource | Use it for |
| --- | --- |
| [Design guide](docs/design-guide.md) | Layout, colours, typography and image treatment |
| [Slide patterns](docs/slide-patterns.md) | Choosing layouts for different decks |
| [Design tokens](tokens/deck.json) | Exact values for design tools and PDF generation |
| [Slide primitives](templates/deck.py) | Shared headers, cards, media, arrows and callouts |
| [Example deck source](templates/build_example.py) | A working starter to copy for a new deck |
| [Agent instructions](AGENTS.md) | Applying the system from Codex or another coding agent |

## Build a new deck

Use Python 3.10 or later. From the repository root run:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python templates/build_example.py --output build/example.pdf
```

Copy `templates/build_example.py` to a new file in `templates/`, replace the sample content and select the slides you need. Import the shared primitives from `deck.py`. Keep working sales and investor decks in their project workspaces.

For a manual deck, use a 16:9 canvas and reproduce the type, colours and layout from the guide and tokens. Render the final PDF once at presentation size and again at high zoom.

## Maintain the system

When a layout change should apply to future decks, update the tokens or primitives, document the change, and rebuild the reference PDF and preview. Keep audience-specific changes in the individual deck.

Syne is bundled under the [SIL Open Font License](assets/fonts/OFL.txt). The four sample illustrations were generated for the reference deck and are included as reusable art. For published case studies, use approved customer assets and credit third-party imagery as appropriate.
