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

Candid, warm and a little imperfect: real work and real life rather than staged scenes.

- **Light:** natural light first. When there isn't any, use soft, diffused light that still looks natural.
- **Color:** bright, airy and high-key, with clean neutral daylight white balance and crisp true whites. Vivid but natural color, realistic skin, open shadows. No golden or amber cast, no haze. Measured target (CIELAB): midtone L\* around 64, mean L\* around 59, mean chroma around 18, highlights close to neutral (b\* around 5).
- **Finish:** clean. Not heavy grain, not hyper-glossy.
- **Framing:** mix wide, people-focused scenes with close-ups of hands, tools and objects. Use unexpected angles and crops that bring the viewer closer.
- **Props and surroundings:** real, everyday and unplanned. Let color come from what is actually there; don't color-match props to the palette (it makes scenes look staged).
- **People:** ordinary people of every age, ethnicity, gender, body type and ability, not models. Vary wardrobe from shot to shot.
- **Keep:** small imperfections such as a messy desk, a half-finished sketch or a coffee ring.

### Things to avoid

- Glossy corporate set-ups: glass meeting rooms, suits, handshakes.
- Staged excitement: people cheering at laptops, exaggerated emotion.
- Stock clichés: lightbulb props, pointing at screens, holograms, "futuristic tech" blue.
- Heavy filters, vignettes, HDR, fake film grain.
- Visible AI tells: warped hands, garbled text on screens and signs, plastic skin, too-perfect symmetry. Generated people shots should only stand in until you have real photos; generated objects, still lifes and textures are safer to use as final art.

### Shared photo prompt block

Paste this after every photography subject prompt:

```
Unretouched candid snapshot taken by a friend with a Fujifilm X100V, not a stock photo or an ad. Bright available daylight, neutral white balance, crisp true whites, natural everyday color. Ordinary-looking real people, not models: natural skin texture with pores, blemishes and wrinkles, flyaway hair, creased clothes. Caught mid-moment, not looking at the camera, slightly off-center or awkward crop, a little motion blur on moving hands. Real mundane clutter: cables, chargers, receipts, half-empty glasses, crumbs. Screens show ordinary blurred software (email, documents, spreadsheets, a design tool), never colorful abstract art. Unplanned, varied colors; no color-coordinated props, no decorative abstract shapes, no wall of plants, no perfectly styled interior. Deep focus, no creamy bokeh, no cinematic grading, no glow, no HDR, no film grain. Posters, mugs, packaging and signs are blank or unreadable. No text, no slogans, no logos, no watermarks. Hands look natural with five fingers.
```

Use 3:2 landscape (1536x1024) unless the placeholder is portrait; then use 2:3 (1024x1536).

**Model per shot:** `gpt-image-2.5-sunburst` for close-ups of people, hands and objects (best skin and detail); `gpt-image-2.5-flare` for wide room and street scenes, because sunburst invents slogans on walls, mugs and signs. Wide scenes are marked *(flare)* below.

### Making it look real, not AI

What tends to give generated photos away, and what to do instead:

- **Describe the texture you want:** pores, blemishes, wrinkles, flyaway hair, creased clothes. Don't ask for "perfect", "flawless" or "editorial", and don't mix "candid" with polished retouching.
- **Make people specific and ordinary:** age, build, hair, clothes and what they're doing, not "a designer". Vary them across a set.
- **Add real clutter:** cables, receipts, half-empty glasses. Put ordinary software on screens, not decorative art.
- **Frame it like a real camera:** one believable setup, such as a 35mm snapshot or a slightly awkward crop, with people caught mid-moment and not looking at the lens.
- **Watch for tells:** hands holding objects, readable or garbled text, waxy skin, perfect symmetry, glowing bokeh. Check every shot at 100% and regenerate the ones that fail.
- **Post-process:** run `grade_photos.py --camera` to add fine grain, a light vignette and slight lens fringing, which generated images lack. Grading can't fix plastic skin or bad anatomy, so regenerate those instead.
- **Real people for final work:** generated people still risk looking AI on close inspection, and the brandbook asks for no AI imagery. Use these as placeholders until you have real photos; generated objects and scenes without people hold up better.

### Work moments (`PW`): making, thinking and collaborating

Moments of focus, ideas taking shape, people working things out together. Think messy desks, conversations, hands at work, tools, screens, sticky notes, studios and workshops.

| ID | Where it's used | Subject prompt |
|---|---|---|
| PW-01 | Art direction overview, Article (portrait) | A South Asian man in his 50s with greying stubble and reading glasses, in a faded navy t-shirt, sketching interface ideas in a notebook at a cluttered desk with a laptop, a coffee mug and tangled charger cables, seen over his shoulder. |
| PW-02 | Art direction detail (hero) | Two coworkers at a wall of printed screens held up with masking tape: a tall Black woman in her 40s with short natural hair and a denim shirt points at a sketch while a stocky white man in his 30s with a beard and a grey hoodie laughs, wide shot of an ordinary office. *(flare)* |
| PW-03 | Moodboard | Close-up of an older person's hands with visible veins and a wedding ring holding a paper phone prototype over a cutting mat with a steel ruler, scraps of paper and pencil shavings. |
| PW-04 | Moodboard | Overhead shot of a messy desk: an open sketchbook with pencil product sketches, a few markers with caps off, a phone, a crumpled receipt and a half-drunk glass of water, a tattooed forearm resting on the page. |
| PW-05 | Moodboard (wide) | A small team meeting around a long table in a plain office: an East Asian woman in her 50s with a grey bob, a young Latino man in a flannel shirt and a white woman in a wheelchair, laptops and printouts, one person writing on a whiteboard behind them. *(flare)* |
| PW-06 | Moodboard | The hands of a young Black man in a rolled-up work shirt pinning a 3D-printed part to a corkboard covered in printouts and reference photos. |
| PW-07 | Moodboard (portrait) | A woman in her 30s wearing a headscarf and a mustard cardigan, focused on a large monitor showing a design tool with frames and layers panels, side profile, office desk with a water bottle and notebooks. |
| PW-08 | Moodboard (portrait) | Detail of a workshop shelf with dusty white foam models, rolls of paper, a glue gun and cardboard boxes with blank labels. |
| PW-09 | Moodboard | A usability test on a sofa: a white woman in her 60s in a cardigan holds a phone while a young East Asian researcher takes notes on a clipboard beside her, a laptop on the sofa arm. |

### Life moments (`PL`): everyday life, big and small

Shared meals, familiar routines, new places, an ordinary Monday. Think friends, family, culture, the outdoors, travel, hobbies and small discoveries.

| ID | Where it's used | Subject prompt |
|---|---|---|
| PL-01 | Art direction overview | A heavyset man in his 50s in a rain jacket and beanie crouching on a muddy, mossy trail photographing a small flower with a film camera, Pacific Northwest forest, overcast. |
| PL-02 | Spare | A Vietnamese family of three generations sharing bowls of pho at a plastic street-side table on low stools, the grandmother laughing, steam rising, early evening street with scooters. *(flare)* |
| PL-03 | Spare | Close-up of a teenager's hands with chipped nail polish whisking matcha in a ceramic bowl on a kitchen counter, dishes in the sink behind. |
| PL-04 | Spare | A scuffed carry-on suitcase with a luggage tag by a big airport window, a plane taking off outside, early morning, a paper coffee cup on the floor. *(flare)* |
| PL-05 | Spare | A Vietnamese iced coffee with a metal phin filter on a worn cafe table, rainy street with scooters blurred behind the window. |

### Hybrid moments (`PH`): where work and life meet

A kitchen table becomes a workspace, a side project takes shape, someone finds focus in an unexpected place. Think working from home or on the move, personal projects, creative hobbies, and technology woven into daily routines.

| ID | Where it's used | Subject prompt |
|---|---|---|
| PH-01 | Art direction overview, Image + features | A young Black person with locs in an oversized striped shirt working on a laptop cross-legged on a sofa, a mug and a phone charger nearby, a slightly messy living room. *(flare)* |
| PH-02 | Spare | A man in his 40s with a receding hairline working on a laptop at a kitchen table cluttered with breakfast plates and a plain cereal box, his partner refilling a coffee mug in the background. *(flare)* |
| PH-03 | Spare | An older Japanese man with white hair in a beige jacket sketching in a small notebook on a commuter train by the window. |
| PH-04 | Spare | A balcony desk in the afternoon: a curvy Latina woman in her 30s with headphones around her neck turning a small 3D-printed prototype in her hands next to her laptop. |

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

**Photography:** `python3 prompts/gen_photos.py all` (or specific IDs such as `pw-03 pl-02`) generates each photo at its placeholder's aspect ratio. Set `OUT_DIR` to choose where the PNGs go and `SKIP_EXISTING=1` to resume a run. The first set (`pw-01` to `pw-09`, `pl-01` to `pl-05`, `ph-01` to `ph-04`) is in `assets-kit/photos/` (WebP). It was generated with the realism prompt and per-shot models above, then graded with `grade_photos.py --camera`. The grade also nudges white balance toward the reference, while keeping skies and coloured objects true. PW-01 to 09, PL-01 and PH-01 fill the deck's placeholders; PL-02 to 05 and PH-02 to 04 are spares. Watch for sameness across a set: the first run put a green sweater on almost everyone, so vary wardrobe in the subject line (for example "wearing a cream linen shirt") when you regenerate.

The older scripts in this folder (`objects_3d_prompts.sh`, `style10.sh` and others) call `tools/gen_new.py` (text to image) and `tools/gen_edit.py` (image plus reference). Those helpers lived in an earlier session's scratchpad and aren't in this repo. To use the prompts above:

1. Build the full prompt: subject prompt + shared block (+ background and mode for illustrations).
2. Generate at the placeholder's aspect ratio. Name the file after the ID, e.g. `assets-kit/pw-02.webp`.
3. Grade every photo with `python3 prompts/grade_photos.py <files> --out <folder> --camera`. It maps tones and color toward the measured reference look: brighter midtones, more vivid color, neutral highlights.
4. In the deck, select the placeholder frame named `Image placeholder · … PW-02`, set the image as its fill, and delete the label text inside it.
5. Once a generated image is approved, keep it as the reference for later image-to-image prompts in the same series, so the series stays consistent.
