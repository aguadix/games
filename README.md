# aguadix/games

Mobile-friendly HTML5 Canvas puzzles and probability simulations hosted on GitHub Pages.

Live hub: https://aguadix.github.io/games/

## Structure

- `index.html` — Hub grid linking to each game
- `assignment/index.html` — 5x5 Assignment (minimum-sum selection)
- `coupon/index.html` — Coupon Collector (d6 fair-die simulation, expected 14.7 rolls)
- `memory/index.html` — 5x4 Memory (10 pairs across 20 tiles)
- `flytrap/index.html` — Pentagon Flytrap Walk (5-cycle coin walk to vertex 0)
- `lightsout/index.html` — 3x3 Lights Out (orthogonal cross toggles)
- `nosquares/index.html` — 5x5 No Squares (OEIS A227133, max 17 tokens)
- `no3inline/index.html` — 6x6 No Three in a Line (target 12 tokens)
- `slide15/index.html` — 15-Puzzle (solvable shuffles, row/column slides)

## Notes

- Each game is a standalone `index.html` file with no external runtime dependencies.
- Canvases scale with `devicePixelRatio` and adapt via `resize` and `visualViewport` on `100svh` layouts.
