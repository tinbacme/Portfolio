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

Composition test (Dec 2026): templates T2, T7 and T8, each with measured wording, a layout sketch as the input image, or a blurred composition reference, three variants each, without the sun references and graded afterwards. Sheets and the harness are in `test-dec-2026/`.

### Test results (first read)

- **All three methods worked.** Composition now follows the template in 26 of 27 images, which never happened in earlier rounds. The biggest change wasn't the method but the pipeline: no sun-washed references attached, one concrete picture per prompt with measured layout words, and grading afterwards.
- **T7 overhead desk:** high-from-behind view, the back as the biggest dark shape and a graphic at centre in all nine. The blurred reference gives the most diagonal desk and floor wedges; the sketch is close; measured wording is slightly flatter. Still tidier than comp-07.
- **T8 three bands:** bins, wall and desk bands with a hanging sketch on the centre line in all nine. The sketch and blurred reference fill the desk band and crop at the edges like comp-08; measured wording pushes the objects right and leaves the left empty. Flash was asked for but they read as soft daylight. Sparser than comp-08.
- **T2 material:** edge-to-edge in all nine; measured wording gives the most oblique diagonals (closest to comp-02); the sketch and reference arms are more frontal. The pink foam with drilled holes reads as cheese, which is a material choice, not a composition problem.
- **Recommendation:** layout sketch plus measured wording as the default (rights-safe and reusable per template); blurred reference only for structure-only guidance where the sketch falls short.

## Adapting the templates to new scenes (Dec 2026)

Two new scenes, a man presenting and two people at a whiteboard, each on two compositions (T1 centred figure, a new layered view from behind the audience, T6 gap between systems, T4 tilted with a blank slab). First round: layouts held in 12 of 12, but only the T6 whiteboard shot read as editorial; the rest read as well-composed stock (performed gestures, actor faces, subjects too large, warm grade on indoor scenes, flash not delivered, three near-identical variants).

Second round applied three fixes: one specific idea per frame from product-design work with absorbed or hidden faces; neutral light and a neutral grade (`prompts/refs/neutral`) with flash described by its evidence; sketches redrawn at template scale with irregular, real-looking detail, one deliberate version each. See `scenes-dec-2026/before_after.jpg`, the sketches and `scenes.py`.

### Why the scenes looked old, and the contemporary fix

The film wording in every prompt ("35mm film, slightly faded matte colour, soft fine grain") made the model render vintage film, and the dated styling (chore jackets, wool trousers, folding chairs, aluminium ladder) added to it; our grain and glow added a little more. Your neutral references are crisp contemporary digital and flash photos.

| | Crispness | Grain | Colour | Whites (yellow +) |
|---|---|---|---|---|
| Neutral references | 56 | 0.14 | 13 | +3 |
| Film wording + grain | 41 | 1.00 | 16 | −2 |
| Contemporary wording + `--clean` grade | 53 | 0.00 | 15 | −4 |

Indoor scenes now use contemporary digital wording, current styling and technology, and `grade_photos.py --match-set prompts/refs/neutral --clean` (no grain, vignette or glow). The sun-washed film look stays for sunlit outdoor scenes. Results and prompts are in `scenes-dec-2026/contemporary/`.
