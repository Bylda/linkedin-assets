# Bylda visual system for LinkedIn

Source of truth: the Bylda website repo (anshpatel102104-ai/Bylda-aiwebsite): web/src/tokens.css, DESIGN-SPEC.md, brand/.
Start every visual from brand/brand.css and one of the example files (example_pearl_data_chart.html, example_pearl_route_map.html). Never hand roll fonts, colors or logos.

## Canvas
1080 x 1350 PNG. ALWAYS body class "pearl" (Dravin's chosen colorway: pearl ground, pastel washes, white hairline cards, ink accents). Do not use the black ground for post visuals.
.frame gives 84px margins. Top row: .eyebrow ("PILLAR / NN") left, .pill right (e.g. SURVEY DATA, ILLUSTRATIVE SIGNALS, SAMPLE DATA).

## Logo (official files only, never typed text)
Lockup = mark + traced wordmark, bottom left, using the .lockup markup from the examples.
- Pearl ground: logo/bylda-mark-pearl.png + logo/bylda-wordmark-gunmetal.svg
- (Black ground lockup exists in logo/ but is not used for post visuals.)
The wordmark is uppercase BYLDA with custom letterforms. Never write "bylda" or "Bylda" in a font as a logo.

## Type
- Lexend (var(--font-brand)): headlines (500, 70 to 80px, -0.03em), body (300 to 400).
- Inter (var(--font-data)): big numbers and data values, tabular figures.
- Fira Code (var(--font-mono)): eyebrows, labels, axis text, sources. Uppercase with letter spacing for labels.
Headline is two lines; second line in .muted.

## Color (tokens in brand.css)
Pearl #f8f7f5 ground with soft pastel washes, ink #0b0b0c, silver #9b9892 / #6e6c68, black #101012, chrome ramp for marks and ribbons.
Ink is the only accent on pearl. Data bars: ink for the focus value, silver-300 for comparison.
Signal colors (improve #2f7d5b, regress #c2413b, attention #c27a1a, info #6a5ad0) only for data states, never decoration.
White hairline cards (.card), ink cards (.card.ink) for a pull quote, black pill style tags.

## Content rules
Cite the source on the image for every stat. Label hypothetical or illustrative data with a pill.
Rotate styles: route map, data chart card, editorial handbook, product UI card (like the site's behavior profile), signal timeline.
Never: robots, AI brains, glowing orbs, extra ghost drawings, stock photos, emojis, em dashes, clutter.
