# Photo sets 3–5: from board match to editorial (Dec 2026)

| Set | What changed | Tin's response |
|---|---|---|
| 3 (`set3-sheet.jpg`, `set3.py`) | Matched to the bright-lifestyle board: one sunny light, one held object, people fill the frame, colour-blocked wardrobe, recurring stand-in from a hero reference; per-image `board` grade | "Needs to be more editorial" |
| 4 (`set4-sheet.jpg`, `set4.py`) | Editorial pass: graphic compositions with negative space, a different camera position each frame, hard sun with shadows as shapes, deadpan, 35–85mm | "Go further", then "lighting is too dark and harsh" |
| 5 (`set5-sheet.jpg`, `set5.py`) | Set 4 relit through the edits endpoint (composition kept, light changed to bright and soft), bottles removed, two new frames (n1 hand-off, n2 colour field); `board_bright` grade | Reviewed by Fable, below |

## Colour consistency (CIELAB, graded, mean and spread across frames)

| | Board tiles | Set 3 | Set 4 | Set 5 |
|---|---|---|---|---|
| Midtone L\* | 56.4 ± 5.6 | 61.1 ± 2.5 | 58.3 ± 3.0 | 60.9 ± 2.0 |
| Black point (L\* p5) | 11.7 | 11.3 | 12.1 | 22.2 |
| White b\* | 0.2 | −1.9 | 4.1 | 1.2 |
| Skin b\* | 22.2 | 22.7 | 25.2 | 24.5 |
| Sky b\* | −27.2 | −20.1 | −26.8 | −24.0 |

## Fable review of set 5 (summary)

- **Set level:** it reads as editorial now, but it has drifted from the board. Frames are distant, in profile or overhead, and about half of each frame is grey concrete or wall, which brings back the flat grey backdrop Tin rejected.
- **Light:** no longer dark, but milky. The black point of 22 veils the shadows while the shadow edges stay hard, so the set looks both harsh and hazy.
- **Unity:** the set splits into three families: crisp graphic, hazy soft, and n2 on its own.
- **Use:** s1, o5, o6, i10 (crop tighter).
- **Fix:** s2, s3, s4, o7, o8, n1, n2. The problems are shadow and physics errors, the zebra stripes running the wrong way, two shadow systems, and n2's teal cast.
- **Cut:** i9, which has three shadows for two people and is the most stock-like frame.
- **Stand-in:** his age and shirt colour drift across s1–s4. Lock both with a reference face and a fixed colour.
- **Top changes for the next round:**
  1. Black point back to about 12–14 with the midtones kept; one sky hue; denoise the skies.
  2. Swap grey concrete for colour walls or deep sky, and add two or three closer, lower frames with faces, like o6.
  3. One sun direction per frame, with every shadow matching its subject.
