# Lighting test (Dec 2026)

Three shots, each lit with recipes from `../photo-lighting.md`. Every prompt names one light source and describes its evidence: which side is lit, where shadows fall, how dark the shadow side is, and where the room falls off. Three of the eight also had the light drawn into the layout sketch (`sketches/`). Results are in `sheet.jpg`, prompts in `lighttest.py`.

## Findings

1. **Describing light by its evidence works.** Every frame has one clear, consistent, motivated light: the north window falls off across the wall, direct flash leaves the classic hard edge and a darker background, and the desk lamp makes a warm pool fading to dark. Shadows are consistent within each frame, which was our most frequent error before.
2. **Describe light in words; don't paint it into the sketch.** The model took the sketch's light too literally:
   - **Raking sun:** the painted cast shadows came back as solid blue blocks attached to the objects.
   - **North window:** the sketched version lost its drama (the wall came back brighter and softer).
   - **Desk lamp:** words alone did as well as the sketch.

   Keep the sketch for layout and the words for light.
3. **Best recipes:**
   - **North-window side light** for deadpan portraits.
   - **Direct flash** for both the sculpture and the documentary.
   - **Single warm lamp** for night scenes.
   - **Overhead soft light:** correct, but it lost the rough-to-finished progression and looks plain; raking light suits the grid better if the shadows are described as shadows.
4. **Grading must respect the light.** Matching the whole set to the neutral references lifted the shadows and neutralised the warm lamp, which flattened the night shots (`grade_flattened_lamp_shots.jpg`, raw on top). `grade_photos.py --light-touch` now adds fine grain only and leaves tone and colour as generated; use it for low-key, lamp-lit or strongly directional images.

| Image | Falloff | Shadow area | Local contrast |
|---|---|---|---|
| Composition references (mean) | 35.3 | 19% | 4.46 |
| North window, words | 59.4 | 33% | 1.90 |
| Direct flash, sculpture | 38.0 | 16% | 2.09 |
| Direct flash, documentary | 46.0 | 44% | 7.12 |
| Desk lamp, words (light touch) | 35.6 | 82% | 4.29 |

Local contrast is low on the plain-wall portraits because large areas are smooth wall; it isn't a good measure for minimal frames. Judge those by eye and by how consistent the shadows are.
