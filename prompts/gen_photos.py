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
STYLE = """Visual construction: a minimal, candid moment with 1 subject maximum. The scene feels unforced and related to the subject, not overly constructed. No extra objects that compete with the subject, but the environment itself feels rich, intentional and designed.
Core principle: capture a moment, not a story. A real-life snapshot: immediate, effortless and observed rather than explained. Simplify to a single, simple, tasteful visual moment.
Lighting (most important): natural sunlight. Bright, warm, clean highlights with natural color warmth. Directional, realistic light like a bright summer day. Few shadows, sharp, crisp and intentional, creating depth and contrast. Light creates shape and dimension, never flat.
Color: sun-washed tones without a harsh warm tint. Slightly faded, matte, film-like color. Gentle desaturation that keeps warmth and life. Whites lean warm, not blue. Colors found in nature: charcoal instead of pure black, greens, browns, yellows, oranges, teals, blues. Layered, environmental color; never oversaturated or artificial.
Contrast and tone: low to moderate contrast with a soft tonal rolloff but real depth. Blacks are rich charcoal, not flat gray; shadows give structure. Highlights soft and slightly glowing, never blown out. Sun-faded but dimensional, never dull or flat.
Composition: minimal and uncluttered, 1 subject, no unnecessary props. Slightly imperfect, candid framing, off-center and mid-moment. Strong negative space balanced with environmental presence, inside a thoughtfully designed space.
Environment: a real-world place that feels lived-in, tactile and visually interesting: textured materials (tile, wood, concrete, plaster, fabric), regional character, design-forward spaces. The background supports the subject and feels alive, never plain or generic.
Texture: subtle film softness with a gentle glow, slight haze or bloom in highlights, clarity kept, a soft tactile finish. No artificial effects.
Mood: warm, relaxed and effortless; modern, youthful and editorial. Light and airy with depth.
Never: cluttered or busy scenes, multiple competing subjects, literal storytelling, stock-photo compositions, plain or generic environments, studio lighting, posed or artificial compositions, text, logos or watermarks."""

# Set-level rules from the Fable review: vary light and setting, avoid the repeated motifs.
SHOT_RULES = (
    "Light for this shot: natural daylight, either soft window light or direct sun, never golden hour, "
    "no orange or amber cast, no haze. No foreground plants or leaves and no dappled leaf shadows unless "
    "the shot names them. Make the place look like its own region. Render like 35mm film through a "
    "50mm lens: soft, not wide-angle, not digitally crisp."
)

# Composition direction (Dec 2026 feedback, from prompts/refs/composition/). Overrides the brief where they conflict.
DIRECTION = (
    "Composition direction, which takes priority over anything below that conflicts with it: an editorial "
    "fashion-magazine photograph with character, not a lifestyle stock shot and not a lone object in empty "
    "space. People are the subject, with real personality in their styling (hair, glasses, jewelry, "
    "clothes) and an attitude: a calm, deadpan or wry look straight into the lens is good. Use bold, "
    "deliberate framing: a centered frontal portrait, a tight close-up against a solid painted wall, a "
    "tilted camera, an unexpected prop held like a sign, or a person sprawled casually in a chair. Detail "
    "shots are tight, graphic crops that fill the frame with texture and repeating shapes, with no empty "
    "space. Rooms feel personal and collected: art, books and objects with character."
)

L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

# One subject per shot: objects, tools, architecture and animals first; people only where the shot needs them.
PHOTOS = {
    # Work moments: making, thinking and collaborating
    "pw-01": (P, "Centered, frontal, full-length portrait: a South Asian man in his 50s with a grey beard and thick black glasses, in an oversized cream cardigan and wide brown trousers, sitting square on a wooden stool in his studio, holding a big open sketchbook upright on his knee facing the camera, deadpan look into the lens, white wall with two pinned drawings behind."),
    "pw-02": (L, "A young South Asian woman with a high bun and gold hoops, in a rust-red knit, sitting on a studio table with her legs crossed, holding a large paper phone prototype up beside her face like a sign, wry half-smile straight at the camera, concrete wall with pinned prints behind."),
    "pw-03": (L, "Tight close-up filling the frame: two hands with chipped navy nail polish and silver rings folding a paper phone prototype, a green cutting mat edge-to-edge behind."),
    "pw-04": (L, "Tight graphic overhead crop filling the frame: rows of dozens of colored markers lying side by side in a drawer, caps in cobalt, coral, ochre and sage, no empty space."),
    "pw-05": (L, "Three designers leaning on a long studio table, shot straight on at table height: a tall Black woman with a shaved head and big silver earrings, a young East Asian man in a teal track jacket, and a white woman with a red bob in a wheelchair, all looking into the lens with calm, slightly amused faces."),
    "pw-06": (L, "Tight close-up portrait: a young Black man with short twists and a small gold nose ring holding a white 3D-printed part up in front of one eye like a monocle, the other eye looking into the lens, solid ochre painted wall behind."),
    "pw-07": (P, "Tilted camera, close: a young East Asian designer with long hair, round tortoiseshell glasses and a navy cap, in a teal nylon jacket, leaning into the frame beside the edge of a white monitor, grinning at the camera."),
    "pw-08": (P, "Tight graphic crop filling the frame: stacked pale oak flat-file drawers, half open at different depths, paper prototypes and foam models peeking out, warm wood grain everywhere."),
    "pw-09": (P, "Centered portrait: an older Black man with a white beard in a light blue work shirt and a canvas apron, standing in front of a pegboard wall of tools, arms crossed, holding a small 3D-printed phone mockup, steady look into the lens."),
    # Life moments: everyday life, big and small
    "pl-01": (L, "Close portrait against a solid terracotta painted wall: a young Vietnamese woman with a sleek bob and a bicycle helmet pushed back on her head, denim jacket, small gold hoops, calm direct look into the lens."),
    "pl-02": (L, "A Vietnamese grandmother with silver hair in a floral blouse sitting very upright on a tiny blue plastic stool on a Saigon sidewalk, a bowl of pho in her lap, chopsticks raised, looking straight at the camera with a dry little smile."),
    "pl-03": (L, "Tight close-up filling the frame: hands with a jade bangle whisking bright green matcha in a speckled ceramic bowl, frothy surface, the bowl's rim cropped by the frame."),
    "pl-04": (L, "Full-length, centered: a tall Latino man in his 30s with a mustache, in a camel coat and white sneakers, sitting on an upright hard-shell suitcase on a Lisbon cobbled sidewalk in front of a pale blue door, looking into the lens."),
    "pl-05": (L, "Tight graphic crop filling the frame: a row of Vietnamese iced coffees with metal phin filters on a red plastic tabletop, repeating shapes, condensation on the glasses."),
    # Hybrid moments: where work and life meet
    "ph-01": (L, "A young Black woman with locs in an oversized white shirt sprawled sideways in a rattan lounge chair, legs over the armrest, laptop balanced on her knees, looking at the camera over the screen, a tall bookshelf of colorful books and ceramics behind."),
    "ph-02": (L, "An East Asian woman in her 60s with a silver crop and big round glasses, in a teal cardigan, lounging sideways in a mustard armchair reading printed notes held up so they hide her mouth, eyes peeking over the pages at the camera, a collected living room with art behind."),
    "ph-03": (L, "Tilted camera, close: an older Japanese man with white hair and wire glasses on a train, holding his open sketchbook up to the lens to show a drawing, a small proud smile, window light."),
    "ph-04": (L, "Centered, frontal: a curvy Latina woman in her 30s with curly hair and big headphones around her neck, sitting cross-legged on a bed in a white-walled room, holding a small 3D-printed prototype up in both hands toward the lens, deadpan look."),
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
