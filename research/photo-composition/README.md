# Photo composition analysis

Why the composition references in `prompts/refs/composition/` work and our AI photo rounds didn't, measured rather than eyeballed. Written up from two editorial reviews (Dec 2026).

## Templates from the references

| Template | Reference | Rule |
|---|---|---|
| T1 Centred full-figure portrait | comp-01 | Vertical frame; whole figure on the centre line at about 35% of the frame; camera at seat height, level; one held object breaks the symmetry |
| T2 Edge-to-edge material | comp-02 | One material seen obliquely; every block cut by the frame; one dark anchor near centre; no ground, no props |
| T3 Diagonal sprawl | comp-03, comp-09 | Body zig-zags across 85–100% of the width; hidden face on the left third; camera looking down; calm wall opposite a dense corner |
| T4 Tilted close-up with a blank block | comp-04 | Camera rolled 25–30°; face on the upper-left third at about 45% of frame height; blank block in the opposite corner |
| T5 Head on a colour wall | comp-05 | Centred head at about 55%, crown cropped, one flat colour behind |
| T6 Gap between two systems | comp-06 | Two cropped storage systems fill about 75%; people small (12–15%) in the gap |
| T7 High from behind, diagonal desk | comp-07 | The back is the biggest dark shape; nothing parallel to the frame; objects cut on every side |
| T8 Three bands and a centre line | comp-08 | Bins, empty wall and desk in three bands; one tiny object on the centre line |

`sheet_A_templates_T1-T4.jpg` and `sheet_B_templates_T5-T8.jpg` show each template's layout sketch, reference and our closest attempt, annotated (magenta subject box, cyan lines, yellow blocks, blue calm area, orange numbered eye path, white thirds). Grey-block layout sketches are in `layout_sketches/`; raw numbers in `measurements.json`.

## Where our rounds went wrong

1. **Frame shape:** 6 of 9 references are vertical or near-square; 14 of our 18 shots were wide landscape.
2. **Subject size:** about half the reference size (for example 22% vs 55% for the overhead desk).
3. **Camera height and distance:** "low" became floor level looking up; "far back" became about 8 m of empty floor.
4. **Flat and frontal:** shelves and rows parallel to the frame on one plane; the references use diagonals in 6 of 9.
5. **Nothing cropped:** whole objects with even margins (catalogue look); the references cut through things at the edges.
6. **No hierarchy:** calm area about 32% in the references, 5% (messy rounds) or about 50% (sparse round) in ours.

Other findings from the first review: the prompts were about 90% shared rules and 10% picture; rule blocks contradicted each other; listing objects as examples or negatives planted them; we restaged the references instead of drawing on Tin's own life; and the five sun-washed colour references attached to every request overrode the requested light.

## Talking composition to the model

- **Followed:** literal camera positions, left/right halves, counts, "face cropped at the forehead, off-centre left".
- **Over-literalised:** "low", "far back", "empty floor filling the foreground", "spaced row".
- **Ignored:** "slightly off-square", flash, "one calm area about a quarter".
- **Never stated before:** subject size, camera height, which edges cut what, a foreground layer.

Composition test (Dec 2026): templates T2, T7 and T8, each with measured wording, a layout sketch as the input image, or a blurred composition reference, three variants each, without the sun references and graded afterwards. Results are added below when reviewed.
