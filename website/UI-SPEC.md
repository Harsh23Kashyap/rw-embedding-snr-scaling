# UI spec

## Audience and job

A reader who knows spectral methods and stochastic block models, most likely the paper's authors or a student in the group. In under a minute they should see the question, what the paper showed, how close our reimplementation came, and then be able to open any of the 11 measured cells, compare two of them and save the comparison as a file a checker accepts.

## Visual direction

The research object is a separation measurement: two communities, embedded, projected onto the line between their centroids, scored by a signal-to-noise ratio. The page borrows from a bench oscilloscope's calibrated graticule: a pale cool sheet with a fine grid only inside the chart, one phosphor-teal trace for GramErgoPMI, a grey dashed trace for spectral clustering, and readouts set in a monospace face like a scope's measurement panel. No decoration outside the chart.

## Type pairing

- Headings: Palatino (system), weight 400 and 500, sizes 1.25rem to 2.25rem.
- Text: Charter (system) at 1.0625rem, line height 1.55.
- Figures, readouts, axis labels and controls: Menlo (system), tabular by default.

## Palette and contrast

Declared in palette.json and checked by `prt contrast`.

- Light: sheet #f3f5f4, ink #1b2423, muted ink #45514f, accent #105858 (claimed in the registry), spectral clustering trace #5f6467, hairline #c9d1cf.
- Dark: sheet #101616, ink #e3eae8, muted ink #a9b6b3, accent #6cc3ba, spectral clustering trace #a3a8ab.
- The accent marks GramErgoPMI and the selected cell only; it never fills a background.

## Spacing

4px base; steps 4, 8, 12, 16, 24, 32, 48. Measure 68ch for prose. Sections separated by 48px and a hairline.

## Layout archetype

Bench split: on wide screens the left column carries the question, the paper and our study as text; the right column holds the instrument (cell inspector, readout panel, the one chart). Below 60rem everything stacks into one column in reading order. Disclosures hold methods, limits, evidence and sources.

## Signature visualisation

Log-log plot of mean 1D-SNR against observed mean degree for all 11 cells (6 log-regime, 5 linear-regime), two methods. On log axes a slope is the elasticity, which is exactly what the study measured. The selected cell gets a ring; the comparison cell gets a dashed ring.

## Control states

- Regime radio group and size select: default, hover (hairline darkens), focus (3px outline in ink), checked (accent dot), disabled none.
- Buttons: Export comparison, Step through sizes, Pause. Minimum 44px, focus ring, pressed state by surface step.
- Loading: status line with aria-busy. Error: plain sentence and a Retry button.

## Motion

One user-started playback steps the selected cell through the sizes of the chosen regime, 900 ms per step, stops at the last size, pauses on a hidden tab. Under reduced motion the play button is hidden and the final state is shown. No other motion.

## Copy tone

Plain, specific, numbers with denominators. Every heading names its own setting (regime, size range, degree measure). The differing log-regime result sits in the study section, framed as a difference in setup.

## References used

1. Tektronix-style graticule and measurement readouts: decided the grid-only-in-chart rule and the monospace readout panel.
2. The paper's Fig. 8 (1D-SNR against n, two regimes): decided to keep the same two methods and two regimes, but put degree on a log x axis so the slope reads as elasticity.
3. Edward Tufte, data-ink ratio: decided one accent, grey for the comparison method, no fills.
4. WCAG 2.2 reflow and target size: decided the single-column fallback and 44px controls.
