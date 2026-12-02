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
    "Light for this shot: high midday sun, one hard, crisp shadow, clean blue sky wherever sky is visible. "
    "No golden hour, no orange or amber cast, no haze. No foreground plants or leaves and no dappled leaf "
    "shadows unless the shot names them. Keep one clear saturated color accent from the scene itself. "
    "Make the place look like its own region, not a generic Mediterranean or Greek-island set: no "
    "whitewashed island walls, blue shutters or sea views unless the shot names them. Indoor shots stay "
    "indoors. Render like 35mm film through a 50mm lens: soft, not wide-angle, not digitally crisp."
)

L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

# One subject per shot: objects, tools, architecture and animals first; people only where the shot needs them.
PHOTOS = {
    # Work moments: making, thinking and collaborating
    "pw-01": (P, "An open sketchbook with pencil product sketches on a bare oak desk, a mechanical pencil across the page, one hard window shadow cutting diagonally across it, a white-washed brick wall behind. Accent: a cobalt-blue pencil."),
    "pw-02": (L, "Indoors in a sunlit studio with pale grey concrete walls: a young South Asian woman in a cream linen shirt and a rust-red skirt pinning one single print to the wall, mid-motion, seen from the side, a hard rectangle of window light on the wall around her. Nothing else on the wall."),
    "pw-03": (L, "Close-up of hands holding a paper phone prototype above a green cutting mat on a plain wooden table in hard midday sun, crisp shadows of the hands on the mat."),
    "pw-04": (L, "Overhead view of three markers and a plain steel set square with no numbers or markings lying on a pale green tiled table in hard sun, short crisp shadows. Accent: one coral-red marker."),
    "pw-05": (L, "A single wooden chair pulled out from a long empty oak work table in a bare, white-walled studio, one hard rectangle of window light on the concrete floor. Nothing else in the room."),
    "pw-06": (L, "A small white 3D-printed prototype part standing on a sunlit concrete windowsill, a sharp shadow beside it, low brick rooftops and a clear blue sky beyond."),
    "pw-07": (P, "An enamel desk lamp in mustard yellow on a plain pale wood desk against a white plaster wall, midday sun casting the lamp's crisp shadow on the wall. No monitor, nothing else on the desk."),
    "pw-08": (P, "Indoors: a pale wooden shelf on a warm grey plaster wall holding a few white foam models, a hard band of window sun across them, the rest of the room in soft shade."),
    "pw-09": (P, "An older Black man in a light blue shirt, seen slightly from behind and off-center, turning a small white 3D-printed phone mockup in his hands on a whitewashed rooftop terrace, mid-moment, not posed, not looking at the camera, no sunglasses."),
    # Life moments: everyday life, big and small
    "pl-01": (L, "A bicycle leaning against a faded ochre wall with dark wooden shutters on a quiet street in Hoi An, Vietnam, midday sun, the bike at the right edge of the frame with its crisp shadow on the wall, lots of wall to the left. No flowers."),
    "pl-02": (L, "A single bowl of pho with chopsticks resting on top on a small blue plastic stool-table on a Saigon sidewalk in bright midday sun, steam rising, a soft out-of-focus shopfront with metal shutters behind. Close and simple, shot on a 50mm lens."),
    "pl-03": (L, "A ceramic matcha bowl with a bamboo whisk on a pale stone counter in hard midday sun, one sharp curved shadow, a plain white tiled wall behind. No plants."),
    "pl-04": (L, "A carry-on suitcase standing alone on a sun-baked cobbled sidewalk outside a pale blue guesthouse door in Lisbon, midday sun, one crisp shadow."),
    "pl-05": (L, "A Vietnamese iced coffee with a metal phin filter on a small low red plastic table at a Hanoi sidewalk cafe, hard midday sun, a crisp shadow, an empty street softly out of focus behind with no people or vehicles."),
    # Hybrid moments: where work and life meet
    "ph-01": (L, "A closed laptop with a paperback on top, on a pale wooden stool beside a tall sunlit window in a Copenhagen apartment, white walls, light oak floorboards, one hard window shadow across the floor."),
    "ph-02": (L, "An East Asian woman in her 60s with silver hair, in a teal cardigan, turning a page of printed notes in an armchair in a Mexico City apartment with a terracotta tile floor and a dusty-pink plaster wall, seen from the side, mid-gesture, a single shaft of midday sun across her lap. Not posed."),
    "ph-03": (L, "A closed notebook and a pen lying flat on a train's fold-down table by the window, hard sun across the table, green countryside blurring past outside."),
    "ph-04": (L, "A pair of headphones and a small white 3D-printed prototype on a sunlit windowsill of blue-and-white tiles, crisp shadows, a whitewashed wall outside."),
}


def call(key):
    size, shot = PHOTOS[key]
    prompt = f"{REF_NOTE}Shot: {shot}\n{SHOT_RULES}\n\n{STYLE}"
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
