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

Candid and real, but art-directed like one professional shoot: the same few places, the same light and the same styling across every photo, so the set looks good together rather than just messy.

- **Light:** soft late-morning daylight from large windows on one side (camera-left), gentle side light and soft shadows. The same light in every shot.
- **Places:** three recurring sets: a bright design studio (white brick, black steel-framed windows, pale oak tables, concrete floor), a light-filled apartment (white walls, oak floors, oatmeal linen sofa, round oak table) and the outdoors in the same light.
- **Color:** bright, airy and high-key, with clean neutral daylight white balance and crisp true whites. Vivid but natural color, realistic skin, open shadows. No golden or amber cast, no haze. Measured target (CIELAB): midtone L\* around 64, mean L\* around 59, mean chroma around 18, highlights close to neutral (b\* around 5).
- **Finish:** clean. Not heavy grain, not hyper-glossy.
- **Framing:** 35mm at eye level, calm compositions with breathing room and one clear subject. Mix wide, people-focused scenes with close-ups of hands, tools and objects.
- **Props and surroundings:** lived-in but tidy: a few purposeful objects (a mug, a sketchbook, a laptop), never piles of clutter.
- **Wardrobe:** a neutral base of white, oatmeal, cream, denim, navy and grey, with at most one accent piece per shot in orange, pink or green. Rotate the accent color across a set.
- **People:** ordinary people of every age, ethnicity, gender, body type and ability, not models. Vary wardrobe from shot to shot.
- **Keep:** small imperfections such as a messy desk, a half-finished sketch or a coffee ring.

### Things to avoid

- Glossy corporate set-ups: glass meeting rooms, suits, handshakes.
- Staged excitement: people cheering at laptops, exaggerated emotion.
- Stock clichés: lightbulb props, pointing at screens, holograms, "futuristic tech" blue.
- Heavy filters, vignettes, HDR, fake film grain.
- Visible AI tells: warped hands, garbled text on screens and signs, plastic skin, too-perfect symmetry. Generated people shots should only stand in until you have real photos; generated objects, still lifes and textures are safer to use as final art.

### Shared look and sets

Every prompt is **shot + set + look**. The look keeps the shoot consistent:

```
Documentary-style lifestyle photograph from a single professional photo shoot for a design studio's brand, candid and unposed. Soft late-morning daylight from large windows on the left, gentle side light with soft shadows, bright and airy, neutral white balance, clean whites, natural true-to-life color. 35mm lens at f/2.8, eye level, calm considered composition with breathing room and a clear subject. Lived-in but tidy: only a few purposeful objects, no piles of clutter. Wardrobe in a neutral base of white, oatmeal, cream, denim, navy and grey, with at most one accent piece. Real people, not models: natural skin texture, pores and wrinkles, relaxed expressions, caught mid-moment, not looking at the camera. Screens show softly blurred ordinary software. Posters, mugs, packaging and signs are blank or unreadable. No text, no slogans, no logos, no watermarks. No glossy stock look, no cinematic grading, no heavy bokeh, no film grain.
```

Sets:

- **studio:** the same bright Portland design studio in a converted warehouse: white-painted brick walls, tall black steel-framed windows, pale oak work tables, a polished concrete floor, a few large green plants, neat rows of printouts and sketches pinned to a wall.
- **home:** the same light-filled Portland apartment: white walls, pale oak floors, an oatmeal linen sofa, a round oak dining table, a few plants and framed prints, tall windows.
- **out:** outdoors or on the move, in the same soft natural daylight and calm, uncluttered framing.

Use 3:2 landscape (1536x1024) unless the placeholder is portrait; then use 2:3 (1024x1536).

**Hero references:** generate each set's hero first (studio `PW-02`, home `PH-01`). Every other shot in that set is generated through the image-edit endpoint with the hero as a reference image ("same place and shoot, different moment"), which keeps the room, windows and light the same. People from the hero can reappear, like a recurring cast; if a shot needs no people, say so explicitly (see PL-03).

**Model per shot:** `gpt-image-2.5-sunburst` for close-ups of people, hands and objects (best skin and detail); `gpt-image-2.5-flare` for wide room and street scenes, because sunburst invents slogans on walls, mugs and signs.

### Making it look real, not AI

What tends to give generated photos away, and what to do instead:

- **Describe the texture you want:** pores, blemishes, wrinkles, flyaway hair, creased clothes. Don't ask for "perfect", "flawless" or "editorial", and don't mix "candid" with polished retouching.
- **Make people specific and ordinary:** age, build, hair, clothes and what they're doing, not "a designer". Vary them across a set.
- **Keep it lived-in, not messy:** a few real, purposeful objects (a mug, a sketchbook, a charger) read as real; piles of clutter read as random. Put ordinary software on screens, not decorative art.
- **Frame it like one real shoot:** the same camera setup (35mm, eye level, window light) in every shot, with people caught mid-moment and not looking at the lens.
- **Watch for tells:** hands holding objects, readable or garbled text, waxy skin, perfect symmetry, glowing bokeh. Check every shot at 100% and regenerate the ones that fail.
- **Post-process:** run `grade_photos.py --camera` to add fine grain, a light vignette and slight lens fringing, which generated images lack. Grading can't fix plastic skin or bad anatomy, so regenerate those instead.
- **Real people for final work:** generated people still risk looking AI on close inspection, and the brandbook asks for no AI imagery. Use these as placeholders until you have real photos; generated objects and scenes without people hold up better.

### Work moments (`PW`): making, thinking and collaborating

Moments of focus, ideas taking shape, people working things out together. Think messy desks, conversations, hands at work, tools, screens, sticky notes, studios and workshops.

| ID | Where it's used | Subject prompt |
|---|---|---|
| PW-01 | Art direction overview, Article (portrait) | Over the shoulder of a South Asian man in his 50s with greying stubble and reading glasses, in a navy sweater, sketching interface ideas in a notebook at an oak table, a laptop and a ceramic mug beside him. *studio, sunburst* |
| PW-02 | Art direction detail (hero) | Wide shot: a tall Black woman in her 40s with short natural hair, in a denim shirt and a burnt-orange scarf, points at a sketch pinned to the wall while a stocky white man in his 30s with a beard and a grey sweater laughs. *studio, hero, flare* |
| PW-03 | Moodboard | Close-up of an older person's hands with a wedding ring holding a paper phone prototype over a green cutting mat with a steel ruler and a few neat paper scraps. *studio, sunburst* |
| PW-04 | Moodboard | Overhead shot of an oak table: an open sketchbook with pencil product sketches, three markers, a phone and a glass of water, a tattooed forearm in a white t-shirt resting on the page. *studio, sunburst* |
| PW-05 | Moodboard (wide) | Wide shot of a small team meeting at a long oak table: an East Asian woman in her 50s with a grey bob, a young Latino man in an oatmeal knit, and a white woman in a wheelchair wearing a soft pink cardigan, laptops and a few printouts, one person writing on a whiteboard behind them. *studio, flare* |
| PW-06 | Moodboard | A young Black man in a chambray work shirt pinning a small 3D-printed part to the corkboard wall among neat printouts and reference photos. *studio, sunburst* |
| PW-07 | Moodboard (portrait) | Side profile of a woman in her 30s in a sage-green headscarf and a cream sweater, focused on a large monitor showing a design tool, by the tall windows. *studio, sunburst* |
| PW-08 | Moodboard (portrait) | Detail of a pale oak shelf in the studio: white foam models, rolls of paper, a few plain cardboard boxes, arranged neatly, soft window light. *studio, sunburst* |
| PW-09 | Moodboard | A usability test in the studio's lounge corner: a white woman in her 60s in a cream cardigan holds a phone while a young East Asian researcher in navy takes notes on a clipboard beside her. *studio, sunburst* |

### Life moments (`PL`): everyday life, big and small

Shared meals, familiar routines, new places, an ordinary Monday. Think friends, family, culture, the outdoors, travel, hobbies and small discoveries.

| ID | Where it's used | Subject prompt |
|---|---|---|
| PL-01 | Art direction overview | A heavyset man in his 50s in a navy rain jacket and an orange beanie crouching on a mossy Pacific Northwest trail, photographing a small flower with a film camera, soft overcast light. *out, sunburst* |
| PL-02 | Spare | A Vietnamese family of three generations sharing bowls of pho at a small street-side table on low stools, the grandmother laughing, steam rising, a calm street behind in soft daylight. *out, flare* |
| PL-03 | Spare | Tight close-up, framed on the hands only with no face in frame: hands in a white linen sleeve whisking matcha with a bamboo whisk in a speckled ceramic bowl on the pale oak dining table, a linen towel beside it. Do not include the person from the reference photo. *home, sunburst* |
| PL-04 | Spare | A carry-on suitcase with a green luggage tag by a big airport window, a plane taking off outside, a paper coffee cup on the sill, soft morning light. *out, flare* |
| PL-05 | Spare | A Vietnamese iced coffee with a metal phin filter on a pale wooden cafe table by the window, a softly blurred rainy street with scooters outside. *out, sunburst* |

### Hybrid moments (`PH`): where work and life meet

A kitchen table becomes a workspace, a side project takes shape, someone finds focus in an unexpected place. Think working from home or on the move, personal projects, creative hobbies, and technology woven into daily routines.

| ID | Where it's used | Subject prompt |
|---|---|---|
| PH-01 | Art direction overview, Image + features | A young Black person with locs in a white oversized shirt and green socks, working on a laptop cross-legged on the linen sofa, a mug on a side table. *home, hero, flare* |
| PH-02 | Spare | A man in his 40s with a receding hairline, in a grey t-shirt, working on a laptop at the round oak dining table with a simple breakfast, his partner in a pink sweater refilling a coffee mug in the background. *home, flare* |
| PH-03 | Spare | An older Japanese man with white hair in a beige jacket sketching in a small notebook on a quiet commuter train by the window. *out, sunburst* |
| PH-04 | Spare | A curvy Latina woman in her 30s in a white linen shirt, headphones around her neck, turning a small 3D-printed prototype in her hands at a desk by the tall windows, laptop open. *home, sunburst* |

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

**Photography:** `python3 prompts/gen_photos.py all` generates the heroes first, then every other shot against its set's hero; pass IDs (for example `pw-03 pl-02`) to redo single shots. Set `OUT_DIR` for the output folder and `SKIP_EXISTING=1` to resume a run. The current set (`pw-01` to `pw-09`, `pl-01` to `pl-05`, `ph-01` to `ph-04`) is in `assets-kit/photos/` (WebP), graded with `grade_photos.py --camera --strength 0.55`. PW-01 to 09, PL-01 and PH-01 fill the deck's placeholders; PL-02 to 05 and PH-02 to 04 are spares.

The older scripts in this folder (`objects_3d_prompts.sh`, `style10.sh` and others) call `tools/gen_new.py` (text to image) and `tools/gen_edit.py` (image plus reference). Those helpers lived in an earlier session's scratchpad and aren't in this repo. To use the prompts above:

1. Build the full prompt: subject prompt + shared block (+ background and mode for illustrations).
2. Generate at the placeholder's aspect ratio. Name the file after the ID, e.g. `assets-kit/pw-02.webp`.
3. Grade every photo with `python3 prompts/grade_photos.py <files> --out <folder> --camera --strength 0.55`. It maps tones and color toward the measured reference look: brighter midtones, more vivid color, neutral highlights. Shoot-brief generations already come out bright, so 0.55 is enough; the default 0.8 is for darker sources and oversaturates these.
4. In the deck, select the placeholder frame named `Image placeholder · … PW-02`, set the image as its fill, and delete the label text inside it.
5. Once a generated image is approved, keep it as the reference for later image-to-image prompts in the same series, so the series stays consistent.
