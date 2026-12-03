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
SHOT_RULES = 'Light: use the light the shot names, one of three. Direct sun: hard, crisp shadows. Even daylight: bright and shadowless from big windows or open shade. Flash: on-camera flash mixed with daylight, a small hard shadow right behind the subject, frontal and flat. In all three the color stays the same as the reference photos: sun-washed, slightly faded, matte film color with warm whites and charcoal blacks. Never golden hour, no orange or amber cast, no haze, no slanted window-shadow stripes on walls, no leaf shadows. Lens follows the shot: wide for room and overhead views, normal for portraits, close for crops. 35mm film grain and softness, not digitally crisp. No readable words, brand names or logos on clothes, labels, books, screens or signs: screens show plain blocks, labels are blank tape. Render each person exactly as described: the stated skin tone, hair texture, hair color, age and build. Do not add people the shot does not name.'

# Composition direction (Dec 2026 feedback, from prompts/refs/composition/). Overrides the brief where they conflict.
DIRECTION = "Composition direction, overriding anything below that conflicts: an editorial magazine photograph of a creative person's real world. Take the camera position named in the shot literally; never default to an eye-level medium shot. Few objects, organized: show only the objects the shot names and add no extra props. Prefer one kind of object repeated over many different objects. Things are kept in systems (hung on hooks, filed in grid shelves, sorted in bins, lined up in rows or neat stacks), with clear edges and gaps between groups. The base is white walls, pale plywood and bare floor, plus two or three accent colors that repeat. At least a third of every room or desk frame is calm: plain wall, clear floor or bare surface. Never add houseplants, rugs, throws, framed prints, stacks of books, mugs, pinned photos, scattered papers or blurred foreground objects. People are specific individuals with ordinary, unretouched faces, not models. Unless the shot says they look at the lens, they are absorbed and ignore the camera; when they look, it is deadpan or a real grin."

L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

# v3 (editorial review): balanced cast (Asian, white, Black and others; even men and women; varied hair),
# organised sets with a calm area, and a small object budget per shot. Cast noted per shot.
PHOTOS = {
    'pw-01': (P, 'Vertical wide shot from far back: an industrial design studio with white walls and a clear, empty pale floor filling the foreground. Left: a wall of hooks hung with rolls of felt and foam, one per hook, in orange, coral, lilac and yellow. Right: one tall plywood grid shelf, each cubby holding white foam models or plain boxes. Nothing else in the room. A Korean American man in his 30s with short straight black hair, in a cream chore coat, crouches pulling a roll; a Black woman in her 50s with short greying coily hair, in a navy sweatshirt, leans on the shelf, looking up. Both small, ignoring us. Even daylight.'),  # 2 small, absorbed. Man: Korean American, 30s, short straight black hair. Woman: Black, 50s, short greying coily hair.
    'pw-02': (L, 'High overhead view from behind a designer at a big pale plywood corner desk: a white woman in her 30s with wavy auburn hair in a loose bun and pale freckled arms, in a faded black tee, one hand raised holding a red marker. On the desk only six things, with bare plywood between them: a laptop, three paper phone screens drawn as plain boxes in a row, a green cutting mat, red scissors, one neat stack of magazines, an orange mug. An orange extension cord snakes over the empty concrete floor. No plants, no rug. Face not visible. Even daylight.'),  # 1 from behind. Woman: white, 30s, wavy auburn hair in a loose bun, freckled arms.
    'pw-03': (L, 'Very tight crop, no background: dozens of hand-carved foam models of one handheld device, pale blue, pink and white, lined up shoulder to shoulder in neat rows, edge to edge. Pencil centerlines and knife marks on the surfaces. Nothing else in the frame, only the repeating rounded shapes. Direct sun from the side, crisp shadows between the forms.'),  # No people.
    'pw-04': (L, 'Flash still life, straight on: a long pale plywood workbench against a white wall. Left half of the wall: a pegboard with a dozen hand tools hung in tidy rows and one orange respirator. Right half: bare white wall. On the bench, one spaced row of five things: three white 3D-printed parts by size, steel calipers, a half-sanded blue foam model. Nothing else: no plants, mugs, photos or jars. Nobody in frame. On-camera flash, small hard shadows.'),  # No people.
    'pw-05': (L, 'Wide shot from the back of a university design studio, mid-critique. A long white wall with marker sketches of chairs pinned in a neat grid; two plywood tables, each with a row of cardboard models and nothing else; clear concrete floor in front. No plants, no laptops, no cups. Exactly four people: a Vietnamese teacher in his 40s with greying straight black hair, grey sweatshirt, sits on a table edge pointing; a Black student in a mustard hijab and denim jacket pins up a sheet; a South Asian student with curly black hair and glasses holds a model; a white student with straight blond hair, in a wheelchair, takes notes. Nobody looks at us. Even daylight.'),  # 4 small, absorbed (3 men, 1 woman). Man: Vietnamese teacher, 40s, straight black hair greying. Woman: Black student, 20s, hijab. Man: South Asian student, 20s, curly black hair, glasses. Man: white student, 20s, straight blond hair, wheelchair user.
    'pw-06': (L, 'Tilted camera, very close, slightly above: a stocky white man in his 40s with thinning straight sandy hair, a short beard and clear safety glasses pushed up on his forehead, in a clean teal work jacket, leaning into the frame beside an open 3D printer, laughing at the lens with a real, uneven grin. Behind him only a white wall and one plywood shelf with a row of orange and white filament spools. Nothing else. On-camera flash.'),  # 1 looking at lens. Man: white, 40s, stocky, thinning straight sandy hair, short beard.
    'pw-07': (P, 'Full-length, low, centered and frontal: a full-figured South Asian woman in her 50s with medium-brown skin, long wavy black hair with one grey streak and big clear-framed glasses, in a rust boiler suit and white clogs, sitting square on a shop stool, holding a tall pale-blue foam model of a chair upright in front of her like a sign. Deadpan look into the lens. Behind: a white workshop wall with only a row of clamps hung by size and a rack of plywood sheets. Empty concrete floor. No plants, no pinned pictures. Direct sun.'),  # 1 looking at lens. Woman: South Asian, 50s, full-figured, long wavy black hair with a grey streak.
    'pw-08': (P, 'Vertical flash still life: the top two thirds is plain white wall with a row of three grey storage bins marked with blank masking tape at the top, and one small pencil sketch of a kettle hanging from an S-hook; nothing else on the wall. Bottom third: a bare pale plywood desk with one white perforated pen cup of pencils and one tool caddy holding markers, brushes, red scissors, a steel ruler and a glass dropper bottle. No plants, mugs, books or photos. On-camera flash.'),  # No people.
    'pw-09': (P, 'Vertical, straight down from high overhead: a Latina woman in her 30s with shoulder-length curly dark-brown hair and light-brown skin, in a cobalt sweater and wide grey trousers, kneeling on a bare concrete floor seen from behind, reaching to move one sheet in a strict grid of forty printed app screens, all plain grey blocks. Beside her only three things: a pad of yellow sticky notes, her shoes side by side, a sleeping dog. The rest of the floor is empty: no plants, books or furniture. Even daylight.'),  # 1 from behind. Woman: Latina, 30s, shoulder-length curly dark-brown hair.
    'pl-01': (L, 'Very tight portrait, face cropped at the forehead and off-center to the left, against a solid sun-faded teal painted wall in Hoi An: a Vietnamese woman in her 70s with cropped silver hair, jade earrings and a patterned silk blouse, chin slightly raised, deadpan look into the lens. Freckles and lines visible, no retouching. Direct sun, one hard shadow on the wall.'),  # 1 looking at lens. Woman: Vietnamese, 70s, cropped silver hair.
    'pl-02': (L, 'Wide shot from the doorway of a small white-walled Portland kitchen with a bare wood floor and clear counters. One wall of open plywood shelves holds only bowls and plates, stacked by kind, in white and cream with a few cobalt pieces; one rail holds a row of copper pans. Nothing else: no plants, rug, jars or fridge magnets. A tall Black man in his 30s with dark-brown skin, a short coily fade and glasses, in an apron, crouches at the open oven; a South Asian woman in her 20s with a long straight black ponytail, in a striped tee, stands on a step stool reaching for a bowl. Both small, ignoring us. Even daylight.'),  # 2 small, absorbed. Man: Black, 30s, tall, short coily fade, glasses. Woman: South Asian, 20s, long straight black ponytail.
    'pl-03': (L, 'A Middle Eastern man in his 20s with olive skin, hairy forearms and thick wavy dark hair hanging down, in a white tee, white painter trousers and brown socks, lying upside down on a mustard sofa with his legs up over the backrest, an open magazine with a plain magenta cover lying over his whole face. Plain white wall behind the sofa; to one side a low bamboo shelf with records filed upright. Bare wood floor. Nothing else: no plants, rug, cushions or coffee table. Shot from low, slightly off-square. On-camera flash.'),  # 1 face hidden. Man: Middle Eastern, 20s, thick wavy dark hair, hairy forearms.
    'pl-04': (L, 'Very tight crop, no sky and no ground: towers of stacked plastic stools outside a Saigon street kitchen, red, blue and faded green, legs nesting into legs, edge to edge. Scuffs, sun-bleached patches, a wet rag hanging over one stool, a pair of chopsticks stuck in a gap. Frame filled with repeating shapes. Direct sun, crisp shadows.'),  # No people.
    'pl-05': (L, 'Tilted camera, close, from the next seat: a Native American nonbinary person in their 30s, broad-shouldered, with warm brown skin, chin-length straight dark-brown hair tucked behind one ear and no makeup, in a quilted orange vest over a grey flannel shirt, on a white ferry bench, turning to the lens mid-laugh with a paper cone of fries in one hand. Windblown hair. Behind them only a green railing, one orange life ring and pale sky. On-camera flash in daylight.'),  # 1 looking at lens. Nonbinary person: Indigenous (Native American), 30s, broad build, chin-length straight dark-brown hair.
    'ph-01': (L, "Straight down from high overhead: a South Asian man in his 40s with brown skin and short black hair thinning at the crown, in a faded green sweatshirt, seen from behind and above, sitting cross-legged on a bare pale wood floor, sketching in a notebook. Around him only six things, with clear floor between them: a laptop on a low stool, a bowl of pho, one open design book, one white foam model, a small pile of a toddler's wooden blocks, a cat asleep. Half the floor is empty. No rug, plants or loose papers. Face not visible. Even daylight."),  # 1 from behind. Man: South Asian, 40s, short black hair thinning at the crown.
    'ph-02': (L, 'A white woman in her 60s with long straight silver hair and pale lined hands, in a cream knit and butter-yellow trousers, sprawled sideways in a worn tan leather lounge chair, knees up, a laptop sliding off her lap, holding an open orange sketchbook over her face so one eye peeks past it at the camera. Behind, to the right: one plywood grid shelf with books filed upright and a few white foam prototypes. To the left: plain white wall. Bare floor. Nothing else: no plants, rug, side table or mugs. On-camera flash.'),  # 1 mostly hidden, one eye peeking. Woman: white, 60s, long straight silver hair.
    'ph-03': (L, 'Centered and frontal from a low camera: a heavyset Black man in his 60s with dark-brown skin, a bald head, a short grey beard and round black glasses, in a navy cardigan and slippers, sitting upright on a plain olive sofa between a sleeping greyhound and a neat stack of folded laundry, holding a small plywood stool upright on his knees like a sign. Deadpan look into the lens. Behind: a white wall with one bicycle hung on hooks, nothing else. Bare wood floor, empty foreground. No plants, rug, prints or coffee table. Direct sun.'),  # 1 looking at lens. Man: Black, 60s, heavyset, bald, short grey beard.
    'ph-04': (L, 'Seen through an open doorway from a dim hallway, the door frame cropping both edges: a Vietnamese American woman in her 40s with straight black hair in a low ponytail and reading glasses, in a faded denim shirt with rolled sleeves, bent over the dining table turned workbench, sanding a small white 3D-printed part. On the table only: a green cutting mat, a laptop, a fruit bowl. White walls; a row of a kid’s drawings on the fridge behind. No plants or shelves. She ignores us. Even daylight.'),  # 1 absorbed. Woman: Vietnamese American, 40s, straight black hair in a low ponytail, reading glasses.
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
