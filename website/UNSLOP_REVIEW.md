# Unslop review

Sign list: unslop by Damir Sokolovsky, references/signs.md at commit 620163e (CC BY 4.0). Screenshots looked at: qa/screenshots/desktop-home.png, then the top of phone-text-250.png and tablet-text-200.png in one cropped image (3 images in total).

## Signs found and fixed

- Charts, "one main chart": the first build plotted both regimes on one log-log plot, which squeezed the 6 log-regime cells into the lower left corner, so the measured trend was unreadable. The chart now shows the regime of the selected cell on its own axes, with the comparison cell ringed when it shares the regime.
- Type, hierarchy: at 250% text on a phone the h1 rendered smaller than body text, because its size was capped by viewport width only. Headings now take the larger of the viewport cap and a multiple of the body size.
- Spacing: at 250% text the panel padding and the long option labels in the comparison select pushed the page sideways. Padding is capped by viewport width, selects and buttons are capped at the column width, and the legend keys wrap.
- Copy: the monospace kicker hyphenated mid-word at 200% text; hyphenation is off for it.

## Signs checked and absent

Gradients, glows, blobs, glass cards: none. One accent (#105858), used for GramErgoPMI and the primary link only. Headings at weight 500, no uppercase tracked labels, no italic emphasis, no emoji or icons, no badges or pills, no exclamation marks or hype words, no trailing periods on buttons. Motion is one user-started, finite step-through; nothing animates on load or scroll. Numbers use one format (one decimal for 1D-SNR and degree, three for elasticities) in a tabular monospace face.

## Template look

The sheet is a cool grey-green tied to the oscilloscope direction in UI-SPEC.md, not a default grey, and the headline names the paper's own question.

## Not checked

No screen reader session (VoiceOver or NVDA) and no usability test with people.
