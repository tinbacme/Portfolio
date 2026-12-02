"""Generate brand photography (PW / PL / PH) in the sun-washed film style, with Azure OpenAI image models.

Every prompt = the shot + STYLE (Tin's photography brief). The reference photos in
prompts/refs/sunwashed/ are sent with every request through the image-edit endpoint, so
the model matches their light, color and film texture (not their subjects).

Run from the repo root:
    python3 prompts/gen_photos.py all            # every shot
    python3 prompts/gen_photos.py pw-03 pl-02    # specific IDs
Writes PNGs to OUT_DIR (default assets-kit/photos/png); SKIP_EXISTING=1 resumes a run.
Then grade with: python3 prompts/grade_photos.py <files> --profile film --camera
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

L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

# One subject per shot: objects, tools, architecture and animals first; people only where the shot needs them.
PHOTOS = {
    # Work moments: making, thinking and collaborating
    "pw-01": (P, "An open sketchbook with pencil product sketches on a sunlit oak desk, a mechanical pencil resting across the page, a crisp window shadow falling over it, a plaster wall behind."),
    "pw-02": (L, "A young South Asian woman in a cream linen shirt pinning a single print to a sunlit white plaster wall in a design studio, mid-motion, seen from the side, sharp window light across the wall."),
    "pw-03": (L, "Close-up of hands holding a paper phone prototype above a green cutting mat on a wooden table in bright sun, crisp shadows of the hands on the mat."),
    "pw-04": (L, "Overhead view of three markers and a steel ruler lying on a pale green tiled table in strong sunlight, long crisp shadows."),
    "pw-05": (L, "An empty sunlit design studio: a long wooden work table with two simple chairs, tall steel-framed windows, sun patterns on a concrete floor, a few plants."),
    "pw-06": (L, "A small white 3D-printed prototype part standing on a sunlit concrete windowsill, a sharp shadow beside it, soft city view beyond."),
    "pw-07": (P, "A desk lamp casting a crisp shadow on a warm plaster wall beside the corner of a monitor, afternoon sun streaming across a wooden desk."),
    "pw-08": (P, "A pale wooden shelf holding a few white foam models, stripes of sunlight and shadow across them, a terracotta wall behind."),
    "pw-09": (P, "An older Black man in a linen shirt testing a phone prototype on a sunny terrace bench, looking down at the screen, relaxed, tiled floor and plants around."),
    # Life moments: everyday life, big and small
    "pl-01": (L, "A bicycle leaning against a sun-washed teal wall on a quiet street in Hoi An, crisp shadow of the bike on the wall, bougainvillea at the edge of the frame."),
    "pl-02": (L, "A single bowl of pho with chopsticks resting on top on a small blue plastic street-side table in bright sun, steam rising, a blurred tiled shopfront behind."),
    "pl-03": (L, "A ceramic matcha bowl with a bamboo whisk on a pale stone counter in hard morning sun, a sharp curved shadow, a tiled backsplash behind."),
    "pl-04": (L, "A carry-on suitcase standing alone on a sunlit airport floor, long window shadows stretching across it, a plane visible through tall glass."),
    "pl-05": (L, "A Vietnamese iced coffee with a metal phin filter on a mosaic-tiled cafe table in sun, condensation on the glass, a crisp shadow."),
    # Hybrid moments: where work and life meet
    "ph-01": (L, "An open laptop on a sunlit wooden balcony table beside a glass of iced coffee, a terracotta pot with a plant, rooftops softly behind."),
    "ph-02": (L, "An East Asian woman in her 60s with silver hair reading printed notes on a linen sofa in a sunbeam, glasses pushed up, a plaster wall behind."),
    "ph-03": (L, "A sketchbook and pen resting on a train window ledge in bright sun, green countryside softly blurred outside."),
    "ph-04": (L, "A pair of headphones and a small white 3D-printed prototype on a sunlit tiled windowsill, crisp shadows, plants outside."),
}


def call(key):
    size, shot = PHOTOS[key]
    prompt = f"{REF_NOTE}Shot: {shot}\n\n{STYLE}"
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
