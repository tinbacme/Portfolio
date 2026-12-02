# Brand art direction and asset prompts

Art direction for photography and illustration in the Tin Le slide template, with ready-to-use prompts for generating assets. Every image placeholder in the deck is labelled with an ID (for example `PW-02`). Look up that ID below to find the prompt that fills it.

- Slide template (Figma Slides): https://www.figma.com/slides/K1FoTqQcKAwDKeHii1wuoV/Slide-Deck-Template. The **Brand layouts** section (last row) holds the art-direction, moodboard and illustration slides.
- Layout reference: the AIX brandbook in Figma (https://www.figma.com/design/zQmEkLR2FoNpSs715YKRrb/Untitled). It is a Microsoft internal document marked "do not use externally without approval from the Microsoft AIX brand team". Use it only as a structural reference. Don't copy its photos, illustrations, logos or text into this brand, and don't use its photos as image-to-image references.

## Brand basics

| Token | Value | Use |
|---|---|---|
| Cream | `#FEFDFA` | Default background |
| Ink | `#1E1B1B` | Text, dark slides, illustration backgrounds |
| Orange | `#FF712E` | Accent, panels |
| Pink | `#FF89C3` | Accent |
| Green | `#0BB44F` | Accent, contents slide |
| Yellow | `#F5B936` | Secondary accent |
| Cyan | `#72B3C6` | Secondary accent |
| Typeface | Reddit Sans (Light to ExtraBold, with italics) | Everything |
| Motif | Square dot grid in the five accent colors | Backgrounds, illustration base |

## Photography

### Overall direction

Sun-washed, film-like snapshots: one subject, warm directional summer sunlight, matte natural color, in design-forward real places. Capture a moment, not a story.

- **Subject:** one subject per photo. Objects, tools, architecture and animals first; people only when the shot needs them, and then a diverse cast.
- **Light (most important):** natural sunlight, bright and warm, directional like a summer day. Few shadows, but sharp and intentional, giving shape and depth. No studio light.
- **Color:** sun-washed and slightly faded, matte like film, gently desaturated but still warm. Whites lean warm, never blue. Colors from nature: charcoal instead of black, greens, browns, yellows, oranges, teals, blues.
- **Contrast:** low to moderate with a soft rolloff, but with depth: rich charcoal blacks, soft glowing highlights that never blow out.
- **Composition:** minimal and uncluttered, off-center and mid-moment, strong negative space inside a rich environment.
- **Environment:** real, tactile, design-forward places with regional character: tile, wood, concrete, plaster, linen, terracotta. Never plain or generic.
- **Texture and mood:** subtle film softness and a gentle highlight glow; warm, relaxed, effortless, modern and editorial.

Measured from the references (CIELAB): L\* percentiles 5/50/95 about 19 / 71 / 88 (lifted blacks, soft highlights), mean chroma about 17, warm whites (b\* about +8). `grade_photos.py --profile film` grades toward these numbers.

### References

The reference photos live in `prompts/refs/sunwashed/` (`ref-01` to `ref-05`: an aperitivo table, two friends at a street café, a skier, a dog catching a ball on a terracotta patio, poppies in a glass on green tile). Another example, not saved as a file: a ginger-and-white cat asleep in a sunlit planter of daisies. `gen_photos.py` sends every reference with every request through the image-edit endpoint, and the prompt says to use them only for light, color, film texture and mood, never their subjects. To change the look, add or swap files in that folder.

### Things to avoid

- Cluttered or busy scenes, several competing subjects, literal storytelling.
- Stock-photo compositions, posed or artificial set-ups, studio lighting.
- Plain or generic backgrounds.
- Oversaturated or artificial color, blown-out highlights, flat gray blacks.
- Visible AI tells: warped hands, garbled text, plastic skin. Check every shot at 100%. Generated people stay placeholders until you have real photos.

### The prompt

Every request is the shot plus this style brief (the `STYLE` block in `gen_photos.py`):

```
Visual construction: a minimal, candid moment with 1 subject maximum. The scene feels unforced and related to the subject, not overly constructed. No extra objects that compete with the subject, but the environment itself feels rich, intentional and designed.
Core principle: capture a moment, not a story. A real-life snapshot: immediate, effortless and observed rather than explained. Simplify to a single, simple, tasteful visual moment.
Lighting (most important): natural sunlight. Bright, warm, clean highlights with natural color warmth. Directional, realistic light like a bright summer day. Few shadows, sharp, crisp and intentional, creating depth and contrast. Light creates shape and dimension, never flat.
Color: sun-washed tones without a harsh warm tint. Slightly faded, matte, film-like color. Gentle desaturation that keeps warmth and life. Whites lean warm, not blue. Colors found in nature: charcoal instead of pure black, greens, browns, yellows, oranges, teals, blues. Layered, environmental color; never oversaturated or artificial.
Contrast and tone: low to moderate contrast with a soft tonal rolloff but real depth. Blacks are rich charcoal, not flat gray; shadows give structure. Highlights soft and slightly glowing, never blown out. Sun-faded but dimensional, never dull or flat.
Composition: minimal and uncluttered, 1 subject, no unnecessary props. Slightly imperfect, candid framing, off-center and mid-moment. Strong negative space balanced with environmental presence, inside a thoughtfully designed space.
Environment: a real-world place that feels lived-in, tactile and visually interesting: textured materials (tile, wood, concrete, plaster, fabric), regional character, design-forward spaces. The background supports the subject and feels alive, never plain or generic.
Texture: subtle film softness with a gentle glow, slight haze or bloom in highlights, clarity kept, a soft tactile finish. No artificial effects.
Mood: warm, relaxed and effortless; modern, youthful and editorial. Light and airy with depth.
Never: cluttered or busy scenes, multiple competing subjects, literal storytelling, stock-photo compositions, plain or generic environments, studio lighting, posed or artificial compositions, text, logos or watermarks.
```

Use 3:2 landscape (1536x1024) unless the placeholder is portrait; then 2:3 (1024x1536). Model: `gpt-image-2.5-sunburst` through the edit endpoint with the references attached.

### Work moments (`PW`): making, thinking and collaborating

| ID | Where it's used | Shot |
|---|---|---|
| PW-01 | Art direction overview, Article (portrait) | An open sketchbook with pencil product sketches on a sunlit oak desk, a mechanical pencil resting across the page, a crisp window shadow falling over it, a plaster wall behind. |
| PW-02 | Work moments detail | A young South Asian woman in a cream linen shirt pinning a single print to a sunlit white plaster wall in a design studio, mid-motion, seen from the side, sharp window light across the wall. |
| PW-03 | Work moodboard | Close-up of hands holding a paper phone prototype above a green cutting mat on a wooden table in bright sun, crisp shadows of the hands on the mat. |
| PW-04 | Work moodboard | Overhead view of three markers and a steel ruler lying on a pale green tiled table in strong sunlight, long crisp shadows. |
| PW-05 | Work moodboard | An empty sunlit design studio: a long wooden work table with two simple chairs, tall steel-framed windows, sun patterns on a concrete floor, a few plants. |
| PW-06 | Work moodboard | A small white 3D-printed prototype part standing on a sunlit concrete windowsill, a sharp shadow beside it, soft city view beyond. |
| PW-07 | Work moodboard (portrait) | A desk lamp casting a crisp shadow on a warm plaster wall beside the corner of a monitor, afternoon sun streaming across a wooden desk. |
| PW-08 | Work moodboard (portrait) | A pale wooden shelf holding a few white foam models, stripes of sunlight and shadow across them, a terracotta wall behind. |
| PW-09 | Work moodboard (portrait) | An older Black man in a linen shirt testing a phone prototype on a sunny terrace bench, looking down at the screen, relaxed, tiled floor and plants around. |

### Life moments (`PL`): everyday life, big and small

| ID | Where it's used | Shot |
|---|---|---|
| PL-01 | Art direction overview, Life moodboard | A bicycle leaning against a sun-washed teal wall on a quiet street in Hoi An, crisp shadow of the bike on the wall, bougainvillea at the edge of the frame. |
| PL-02 | Life moments detail | A single bowl of pho with chopsticks resting on top on a small blue plastic street-side table in bright sun, steam rising, a blurred tiled shopfront behind. |
| PL-03 | Life moodboard | A ceramic matcha bowl with a bamboo whisk on a pale stone counter in hard morning sun, a sharp curved shadow, a tiled backsplash behind. |
| PL-04 | Life moodboard | A carry-on suitcase standing alone on a sunlit airport floor, long window shadows stretching across it, a plane visible through tall glass. |
| PL-05 | Life moodboard | A Vietnamese iced coffee with a metal phin filter on a mosaic-tiled cafe table in sun, condensation on the glass, a crisp shadow. |

### Hybrid moments (`PH`): where work and life meet

| ID | Where it's used | Shot |
|---|---|---|
| PH-01 | Art direction overview, Image + features, Hybrid moodboard | An open laptop on a sunlit wooden balcony table beside a glass of iced coffee, a terracotta pot with a plant, rooftops softly behind. |
| PH-02 | Hybrid moments detail, Hybrid moodboard | An East Asian woman in her 60s with silver hair reading printed notes on a linen sofa in a sunbeam, glasses pushed up, a plaster wall behind. |
| PH-03 | Hybrid moodboard | A sketchbook and pen resting on a train window ledge in bright sun, green countryside softly blurred outside. |
| PH-04 | Hybrid moodboard | A pair of headphones and a small white 3D-printed prototype on a sunlit tiled windowsill, crisp shadows, plants outside. |

## Illustration

### Overall direction

Illustrations are built from the template's square dot grid. They are structured and flexible, with a little play.

- **Construction:** symbols are drawn as continuous lines of small, evenly spaced square dots that sit on a grid. Keep every dot the same size; never stretch or distort the grid.
- **Palette:** only orange `#FF712E`, pink `#FF89C3`, green `#0BB44F`, yellow `#F5B936`, cyan `#72B3C6` and cream `#FEFDFA`. No new colors.
- **Backgrounds:** ink `#1E1B1B` (default), a single brand color, or cream.
- **Finish:** flat. No gradients, shadows, glows or textures; the grid alone creates depth.
- **Motion:** don't animate illustrations on top of photos or video.

### Modes

| Mode | Description | Deck ID |
|---|---|---|
| Color | Full-color dot-line drawing of a single object on ink or a brand-color background. For everyday communication. | IL-01 |
| State | The same object shown flat and then dimensional, side by side, to explain change. | IL-02 |
| Depth | The dot grid extends back in isometric space to build a 3D scene. For hero and brand moments. | IL-03 |

### Shared illustration prompt block

```
Flat vector illustration made only of small, evenly spaced square dots aligned to a strict square grid, like a dot-matrix or LED display; the subject is drawn as continuous lines of dots, each line segment a single color from this palette only: orange #FF712E, pink #FF89C3, green #0BB44F, yellow #F5B936, cyan #72B3C6, cream #FEFDFA. Solid flat background. No gradients, no shadows, no glow, no outlines, no texture, no text, no letters, no logos. Centered with generous empty margin, square 1:1.
```

Add the background (`on a solid near-black #1E1B1B background`, `on a solid orange #FF712E background` or `on a solid cream #FEFDFA background`) and the mode (`flat front view`, `shown flat on the left and in isometric 3D on the right`, or `isometric 3D scene with the dot grid extending into depth`).

### Theme library

| Theme | Motifs | Example ID | Example prompt (add the shared block) |
|---|---|---|---|
| Craft | Pencil · ruler · cutting mat | IL-01 | A mechanical pencil crossing a steel ruler, color mode, on near-black. |
| Prototyping | Phone frame · cursor · sticky note | IL-02 | A smartphone wireframe with a cursor arrow, flat on the left and isometric on the right, on near-black. |
| Systems | Stacked blocks · grid · connected nodes | IL-03 | A stack of nine cubes in isometric 3D, the grid extending into depth, on near-black. |
| Ideas to reality | Sketch → object · blueprint → model | IL-04 | A lightbulb whose dots rearrange into a cube, on a solid orange background, dots in ink and cream. |
| Research | Magnifying glass · speech bubble · chart | IL-05 | A magnifying glass over a small bar chart, color mode, on near-black. |
| Travel | Plane · suitcase · postcard | IL-06 | A small passenger plane above a suitcase, on cream, dots in orange, pink and green. |
| Teaching | Open book · lightbulb · steps | (spare) | An open book with three steps rising from its pages, color mode, on near-black. |
| Making time | Clock · calendar · coffee cup | (spare) | A coffee cup next to a calendar page, color mode, on near-black. |

## Generating assets

**Illustrations:** `python3 prompts/gen_illustrations.py il-01 il-02 …` (run from the repo root) generates them with Azure OpenAI `gpt-image-2.5-flare` and writes PNGs to `assets-kit/illustrations/`. Add new IDs to the `P` dictionary in the script. The first set, `il-01` to `il-06`, is in `assets-kit/illustrations/` (WebP) and already fills the placeholders on the Modes and Illustration themes slides. Upload PNG or JPG to Figma Slides: WebP uploads came through blank.

**Photography:** `python3 prompts/gen_photos.py all` generates every shot with the reference photos attached; pass IDs (for example `pw-03 pl-02`) to redo single shots. Set `OUT_DIR` for the output folder, `SKIP_EXISTING=1` to resume, and `NO_REFS=1` to try text-only. The current set is in `assets-kit/photos/` (WebP), graded with `grade_photos.py --profile film --strength 0.75 --camera`.

The older scripts in this folder (`objects_3d_prompts.sh`, `style10.sh` and others) call `tools/gen_new.py` (text to image) and `tools/gen_edit.py` (image plus reference). Those helpers lived in an earlier session's scratchpad and aren't in this repo. To use the prompts above:

1. Build the full prompt: subject prompt + shared block (+ background and mode for illustrations).
2. Generate at the placeholder's aspect ratio. Name the file after the ID, e.g. `assets-kit/pw-02.webp`.
3. Grade every photo with `python3 prompts/grade_photos.py <files> --out <folder> --profile film --strength 0.75 --camera`. It maps tone and color toward the measured references: lifted charcoal blacks, soft glowing highlights, warm whites, natural chroma.
4. In the deck, select the placeholder frame named `Image placeholder · … PW-02`, set the image as its fill, and delete the label text inside it.
5. Once a generated image is approved, keep it as the reference for later image-to-image prompts in the same series, so the series stays consistent.
