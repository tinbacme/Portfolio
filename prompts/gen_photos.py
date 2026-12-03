"""Generate brand photography (PW / PL / PH) in the sun-washed film style, with Azure OpenAI image models.

Every prompt = the shot + SHOT_RULES (light and variety rules from review) + STYLE (Tin's photography brief). The reference photos in
prompts/refs/sunwashed/ are sent with every request through the image-edit endpoint, so
the model matches their light, color and film texture (not their subjects).

Run from the repo root:
    python3 prompts/gen_photos.py all            # every shot
    python3 prompts/gen_photos.py pw-03 pl-02    # specific IDs
Writes PNGs to OUT_DIR (default assets-kit/photos/png); SKIP_EXISTING=1 resumes a run.
Then grade the whole set together with:
    python3 prompts/grade_photos.py <files> --match-set prompts/refs/sunwashed --camera
The api-key header is a placeholder: the cloud session's proxy injects the real
credential. The resource allows one image request at a time, so 429s are retried after 35 s.
"""
import base64, glob, os, sys, time
import requests

OUT = os.environ.get("OUT_DIR", "assets-kit/photos/png")
os.makedirs(OUT, exist_ok=True)
HOST = "https://tinplayground-resource.openai.azure.com/openai/deployments/{}/images/{}?api-version=2025-04-01-preview"
MODEL = os.environ.get("MODEL", "gpt-image-2.5-sunburst")
HEADERS = {"api-key": "dummy"}
HERE = os.path.dirname(os.path.abspath(__file__))
REFS = sorted(glob.glob(os.path.join(HERE, "refs", "sunwashed", "*.webp")))

REF_NOTE = (
    "Use the attached reference photos only for their light, color treatment, film texture and mood. "
    "Do not copy their subjects, objects, people or places. "
)

# Tin's photography brief.
# Tin's original brief, kept for reference. The active STYLE below changes only its composition lines
# (Dec 2026 composition feedback); color, contrast and texture lines are word-for-word the same.
STYLE_ORIGINAL = """Visual construction: a minimal, candid moment with 1 subject maximum. The scene feels unforced and related to the subject, not overly constructed. No extra objects that compete with the subject, but the environment itself feels rich, intentional and designed.
Core principle: capture a moment, not a story. A real-life snapshot: immediate, effortless and observed rather than explained. Simplify to a single, simple, tasteful visual moment.
Lighting (most important): natural sunlight. Bright, warm, clean highlights with natural color warmth. Directional, realistic light like a bright summer day. Few shadows, sharp, crisp and intentional, creating depth and contrast. Light creates shape and dimension, never flat.
Color: sun-washed tones without a harsh warm tint. Slightly faded, matte, film-like color. Gentle desaturation that keeps warmth and life. Whites lean warm, not blue. Colors found in nature: charcoal instead of pure black, greens, browns, yellows, oranges, teals, blues. Layered, environmental color; never oversaturated or artificial.
Contrast and tone: low to moderate contrast with a soft tonal rolloff but real depth. Blacks are rich charcoal, not flat gray; shadows give structure. Highlights soft and slightly glowing, never blown out. Sun-faded but dimensional, never dull or flat.
Composition: minimal and uncluttered, 1 subject, no unnecessary props. Slightly imperfect, candid framing, off-center and mid-moment. Strong negative space balanced with environmental presence, inside a thoughtfully designed space.
Environment: a real-world place that feels lived-in, tactile and visually interesting: textured materials (tile, wood, concrete, plaster, fabric), regional character, design-forward spaces. The background supports the subject and feels alive, never plain or generic.
Texture: subtle film softness with a gentle glow, slight haze or bloom in highlights, clarity kept, a soft tactile finish. No artificial effects.
Mood: warm, relaxed and effortless; modern, youthful and editorial. Light and airy with depth.
Never: cluttered or busy scenes, multiple competing subjects, literal storytelling, stock-photo compositions, plain or generic environments, studio lighting, posed or artificial compositions, text, logos or watermarks."""

STYLE = "Visual construction: a candid, observed moment in a real creative person's world. The scene feels unforced, never set up for the camera. The environment is rich, dense and lived-in: the objects in it belong to the person and the work.\nCore principle: capture a moment, not a story. A real-life snapshot: immediate, effortless and observed rather than explained.\nLighting (most important): natural daylight, as the shot names it: direct sun with sharp, crisp, intentional shadows; bright even daylight; or daylight with on-camera flash. Bright, warm, clean highlights with natural color warmth. Light creates shape and dimension.\nColor: sun-washed tones without a harsh warm tint. Slightly faded, matte, film-like color. Gentle desaturation that keeps warmth and life. Whites lean warm, not blue. Colors found in nature: charcoal instead of pure black, greens, browns, yellows, oranges, teals, blues. Layered, environmental color; never oversaturated or artificial.\nContrast and tone: low to moderate contrast with a soft tonal rolloff but real depth. Blacks are rich charcoal, not flat gray; shadows give structure. Highlights soft and slightly glowing, never blown out. Sun-faded but dimensional, never dull or flat.\nComposition: a strong, deliberate camera position (overhead, from behind, low and centered, tilted, tight crop, far back). Slightly imperfect, candid framing. Either a rich, full frame or dense objects against one area of plain wall; never a lone object in an empty frame.\nEnvironment: a real-world place that feels lived-in, tactile and visually interesting: textured materials (tile, wood, concrete, plaster, fabric, plywood, foam), regional character, working studios and collected homes. The background is part of the subject and feels alive, never plain or generic.\nTexture: subtle film softness with a gentle glow, slight haze or bloom in highlights, clarity kept, a soft tactile finish. No artificial effects.\nMood: warm, relaxed and effortless; modern, youthful and editorial. Light and airy with depth.\nNever: tidy or sparse sets, lone objects in empty space, literal storytelling, stock-photo compositions and smiles, plain or generic environments, softbox studio lighting, text, logos or watermarks."

# Set-level rules from the Fable review: vary light and setting, avoid the repeated motifs.
SHOT_RULES = 'Light: use the light the shot names, one of three. Direct sun: hard, crisp shadows. Even daylight: bright and shadowless from big windows or open shade. Flash: on-camera flash mixed with daylight, a small hard shadow right behind the subject, frontal and flat. In all three the color stays the same as the reference photos: sun-washed, slightly faded, matte film color with warm whites and charcoal blacks. Never golden hour, no orange or amber cast, no haze, no slanted window-shadow stripes on walls, no leaf shadows. Lens follows the shot: wide for room and overhead views, normal for portraits, close for crops. 35mm film grain and softness, not digitally crisp. No readable words, brand names or logos on clothes, labels, books, screens or signs: screens show plain blocks, labels are blank tape. No travel photos or postcards pinned to walls unless the shot names them.'

# Composition direction (Dec 2026 feedback, from prompts/refs/composition/). Overrides the brief where they conflict.
DIRECTION = "Composition direction, which overrides anything below that conflicts with it: an editorial magazine photograph of a creative person's real world, shot by a photographer with a point of view. Take the camera position named in the shot literally (high overhead, from behind, low and centered, tilted, very tight, far back); never default to an eye-level medium shot. The space tells the story: fill it with real, used, colorful working clutter (tools, materials, models, books, cables, tape, mugs), dense and layered, never tidy, sparse or styled. People are specific individuals with ordinary, unretouched faces and their own clothes, not models. Unless the shot says they look at the lens, they are absorbed in what they are doing and ignore the camera; when they do look, it is deadpan or a real grin, never a polite catalog smile. Wide shots keep people small in a rich room. Tight shots crop hard, edge to edge. Nothing is centered on an empty wall or an empty table."

L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

# Composition rewrite by an editorial review against prompts/refs/composition; pattern noted per shot.
PHOTOS = {
    'pw-01': (P, 'Vertical wide shot from far back: an industrial design studio. Left: a wall of hooks hung with rolls of felt, mesh and foam in orange, coral, lilac and yellow. Right: tall plywood shelves crammed with foam models and crates. A Vietnamese man in a cream chore coat crouches pulling a roll; a Black woman in a navy sweatshirt leans on the shelf, looking up. Both small, ignoring us. Even daylight.'),  # environmental wide
    'pw-02': (L, 'High overhead view from behind a designer at a big plywood corner desk: a South Asian woman with a long black braid in a faded black tee, one hand raised holding a red marker. The desk is covered: paper phone screens drawn as plain boxes, laptop, cutting mat, red scissors, sticky notes, magazines, an orange mug, an orange extension cord snaking over the concrete floor. Face not visible. Even daylight.'),  # overhead from behind
    'pw-03': (L, 'Very tight crop, no background: dozens of hand-carved foam models of a handheld device, pale blue, pink and white, stacked and jammed together on a shelf, edge to edge. Pencil centerlines, sanding dust, knife marks and bits of masking tape on the surfaces. Frame filled with repeating rounded shapes. Direct sun from the side, crisp shadows between the forms.'),  # tight material crop
    'pw-04': (L, 'Flash still life, straight on: a long pale plywood workbench against a white wall. On the wall, a wide pegboard of hand tools, rolls of tape and a hanging orange respirator, with one stretch of bare wall. On the bench, a dense row: 3D-printed parts in white and grey, calipers, spray cans without labels, a jar of brushes, a half-sanded foam model. Nobody in frame. On-camera flash, small hard shadows.'),  # flash still life
    'pw-05': (L, 'Wide shot from the back of a university design studio, mid-critique. A long wall papered with marker sketches of chairs and lamps; tables piled with cardboard models and backpacks. A Vietnamese teacher in a grey sweatshirt sits on a table edge pointing; a student in a hijab and denim jacket pins up a sheet; another in a yellow beanie kneels by a model. Nobody looks at us. Even daylight.'),  # environmental wide
    'pw-06': (L, 'Tilted camera, very close, slightly above: a young Latino designer with a mullet, a thin mustache and clear safety glasses pushed up on his forehead, in a paint-flecked teal work jacket, leaning into the frame beside an open 3D printer, laughing at the lens with a real, uneven grin. Spools of orange and white filament crowd the shelf behind. On-camera flash.'),  # tilted close-up
    'pw-07': (P, 'Full-length, low, centered and frontal: a Black woman in her 30s with a short bleached afro and big clear-framed glasses, in a rust boiler suit and white clogs, sitting square on a shop stool, holding a tall pale-blue foam model of a chair upright in front of her like a sign. Deadpan look into the lens. Behind: a workshop wall of clamps, plywood offcuts and a bandsaw. Direct sun.'),  # centered deadpan portrait
    'pw-08': (P, 'Vertical flash still life: the top two thirds is plain white wall with a row of grey storage bins marked with blank masking tape at the top, and one small pencil sketch of a kettle hanging from an S-hook. Bottom third: a pale plywood desk with a perforated pen cup and a tool caddy packed with markers, brushes, scissors, a steel ruler and a glass dropper bottle. On-camera flash.'),  # flash still life
    'pw-09': (P, 'Vertical, straight down from high overhead: a white-haired East Asian woman in her 60s, in a cobalt sweater and wide grey trousers, kneeling on a concrete floor seen from behind, reaching to move one sheet among forty printed app screens laid out in rows, all plain grey blocks. Around her: rolls of tape, sticky notes, a mug, her kicked-off shoes, a sleeping dog. Even daylight.'),  # overhead from behind
    'pl-01': (L, 'Very tight portrait, face cropped at the forehead and off-center to the left, against a solid sun-faded teal painted wall in Hoi An: a Vietnamese woman in her 70s with cropped silver hair, jade earrings and a patterned silk blouse, chin slightly raised, deadpan look into the lens. Freckles and lines visible, no retouching. Direct sun, one hard shadow on the wall.'),  # tight color-wall portrait
    'pl-02': (L, 'Wide shot from the doorway of a small Portland kitchen. Open shelves stacked to the ceiling with mismatched ceramics, jars and cookbooks; hanging pans, dried chilies, a crowded fridge door. A tall white man with a red beard in an apron crouches at the open oven; a Filipina woman in a striped tee stands on a step stool reaching for a bowl. Both small, busy, ignoring us. Even daylight.'),  # environmental wide
    'pl-03': (L, 'A young Black man with short locs, in a white tee, white painter trousers and brown socks, lying upside down on a mustard sofa with his legs up over the backrest, an open magazine with a plain magenta cover lying over his whole face. Behind and around him: a bamboo shelf overloaded with records, plants and ceramics, a bike wheel, a rug. Shot from low, slightly off-square. On-camera flash.'),  # sprawled lounge
    'pl-04': (L, 'Very tight crop, no sky and no ground: towers of stacked plastic stools outside a Saigon street kitchen, red, blue and faded green, legs nesting into legs, edge to edge. Scuffs, sun-bleached patches, a wet rag hanging over one stool, a pair of chopsticks stuck in a gap. Frame filled with repeating shapes. Direct sun, crisp shadows.'),  # tight material crop
    'pl-05': (L, 'Tilted camera, close, from the next seat: a Japanese woman in her 50s with a grey bob and round wire glasses, in a quilted orange vest, on an old ferry bench, turning to the lens mid-laugh with a paper cup of noodles in one hand and chopsticks in the other. Windblown hair, life rings and a green railing crowding the frame behind her. On-camera flash in daylight.'),  # tilted close-up
    'ph-01': (L, "Straight down from high overhead: a Vietnamese man in his 40s in a faded green sweatshirt, seen from behind and above, sitting cross-legged on a patterned living-room rug with a laptop on a low stool, sketching in a notebook. Around him on the rug: a bowl of pho, open design books, marker pens, a foam model, a toddler's wooden blocks, a cat asleep. Face not visible. Even daylight."),  # overhead from behind
    'ph-02': (L, 'A Native American woman in her 30s with long dark hair, in a cream knit and butter-yellow trousers, sprawled sideways in a worn tan leather lounge chair, knees up, a laptop sliding off her lap, holding an open orange sketchbook over her face so one eye peeks past it at the camera. Behind: plywood shelves of books, prototypes, a record player and plants. On-camera flash.'),  # sprawled lounge
    'ph-03': (L, 'Centered and frontal from a low camera: an Iranian man in his 50s with a salt-and-pepper beard and round black glasses, in a navy cardigan and slippers, sitting upright on his sofa between a sleeping greyhound and a pile of laundry, holding a small plywood stool upright on his knees like a sign. Deadpan look into the lens. Framed prints and a bicycle on the wall. Direct sun.'),  # centered deadpan portrait
    'ph-04': (L, 'Seen through an open doorway from a dim hallway, the door frame cropping both edges: a Vietnamese-American woman in her 40s with a low ponytail and reading glasses, in a faded denim shirt with rolled sleeves, bent over the dining table turned workbench, sanding a small white 3D-printed part. Around her: a cutting mat, calipers, a laptop, a fruit bowl, a kid\u2019s drawings stuck on the fridge behind. She ignores us. Even daylight.'),  # framed through a doorway
}


def call(key):
    size, shot = PHOTOS[key]
    prompt = f"{REF_NOTE}Shot: {shot}\n{DIRECTION}\n{SHOT_RULES}\n\n{STYLE}"
    t = time.time()
    if REFS and not os.environ.get("NO_REFS"):
        files = [("image[]", (os.path.basename(p), open(p, "rb"), "image/webp")) for p in REFS]
        r = requests.post(HOST.format(MODEL, "edits"), headers=HEADERS, timeout=300, files=files,
                          data={"prompt": prompt, "size": size, "n": "1", "quality": "high"})
    else:
        r = requests.post(HOST.format(MODEL, "generations"), headers=HEADERS, timeout=300,
                          json={"prompt": prompt.replace(REF_NOTE, ""), "size": size, "n": 1, "quality": "high"})
    if r.status_code == 429:
        return "429"
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code} {r.text[:300]}")
    item = r.json()["data"][0]
    data = base64.b64decode(item["b64_json"]) if "b64_json" in item else requests.get(item["url"], timeout=120).content
    open(os.path.join(OUT, f"{key}.png"), "wb").write(data)
    print(key, MODEL, "refs:" + str(0 if os.environ.get("NO_REFS") else len(REFS)), "ok", round(time.time() - t), "s", flush=True)
    return "ok"


def run(keys):
    for k in keys:
        if os.environ.get("SKIP_EXISTING") and os.path.exists(os.path.join(OUT, f"{k}.png")):
            print(k, "exists, skipped", flush=True)
            continue
        for _ in range(8):
            try:
                if call(k) == "ok":
                    break
                print(k, "429, waiting", flush=True)
                time.sleep(35)
            except Exception as e:
                print(k, "ERR", e, flush=True)
                break


if __name__ == "__main__":
    args = sys.argv[1:]
    run(list(PHOTOS) if args == ["all"] else args)
