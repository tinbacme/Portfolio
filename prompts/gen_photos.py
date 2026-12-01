"""Generate brand photography (PW / PL / PH) with Azure OpenAI gpt-image-2.5-flare.

Prompts follow prompts/brand-art-direction.md: subject + shared photo block.
Run from the repo root:
    python3 prompts/gen_photos.py pw-01 pl-02        # specific IDs
    python3 prompts/gen_photos.py all                # every ID below
Writes PNGs to OUT_DIR (default assets-kit/photos/png). Run grade_photos.py on the
results to match the reference colour grade. The api-key header is a
placeholder: the cloud session's proxy injects the real credential. The resource
allows one image request at a time, so 429s are retried after 35 s.
"""
import base64, json, os, sys, time, urllib.error, urllib.request

OUT = os.environ.get("OUT_DIR", "assets-kit/photos/png")
os.makedirs(OUT, exist_ok=True)
URL = ("https://tinplayground-resource.openai.azure.com/openai/deployments/"
       "gpt-image-2.5-flare/images/generations?api-version=2025-04-01-preview")

BLOCK = (
    "Editorial lifestyle photograph, candid and unposed. Bright, airy, high-key exposure with "
    "clean neutral daylight white balance (no golden, amber or sepia cast) and crisp true whites. "
    "Vivid but natural color with realistic skin tones, medium contrast with open shadows, sharp "
    "focus, shot on a 35mm lens. Color comes from real everyday objects and clothing, varied "
    "naturally, not a coordinated palette. Real, lived-in, slightly imperfect. No text, no logos, "
    "no watermarks, no brand names on devices, no staged poses, no stock-photo look, no film "
    "grain, no haze. Natural hands with five fingers; any screens show only abstract shapes."
)
L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

PHOTOS = {
    # Work moments: making, thinking and collaborating
    "pw-01": (P, "A product designer at a cluttered wooden desk sketching interface ideas in a notebook with a black fineliner, laptop open beside them, a matcha bowl and sticky notes, seen over the shoulder."),
    "pw-02": (L, "Two designers standing at a wall of printed screens and sticky notes, one pointing at a sketch while the other laughs, afternoon window light, wide shot."),
    "pw-03": (L, "Close-up of hands holding a phone prototype made of paper cut-outs over a green cutting mat with a steel ruler."),
    "pw-04": (L, "Overhead shot of a desk: an open sketchbook with industrial design sketches, Copic markers, a mechanical pencil and a ceramic mug."),
    "pw-05": (L, "A small studio team around a long table mid-discussion, laptops and printouts, one person drawing on a whiteboard in the background."),
    "pw-06": (L, "Hands pinning a 3D-printed prototype part to a corkboard covered in reference photos."),
    "pw-07": (P, "A designer in an orange sweater focused on a large monitor showing colorful abstract design-tool shapes, side profile."),
    "pw-08": (P, "Detail of a workshop shelf with white foam models, rolls of paper and boxes with blank labels."),
    "pw-09": (P, "A laptop on a sofa arm during a usability test: a participant's hand holding a phone, notes on a clipboard beside it."),
    # Life moments: everyday life, big and small
    "pl-01": (L, "A person crouching on a mossy trail to photograph a small flower with a film camera, Pacific Northwest forest, overcast soft light."),
    "pl-02": (L, "Friends sharing bowls of pho at a small street-side table in Vietnam, steam rising, warm evening light."),
    "pl-03": (L, "Hands whisking matcha in a ceramic bowl with a bamboo whisk on a sunny kitchen counter, close-up."),
    "pl-04": (L, "A carry-on suitcase with a luggage tag by a big airport window, a plane taking off outside, early morning."),
    "pl-05": (L, "A Vietnamese iced coffee with a metal phin filter on a cafe table, rainy street softly blurred behind."),
    # Hybrid moments: where work and life meet
    "ph-01": (L, "A person working on a laptop covered in colorful stickers, sitting cross-legged on a sofa with a blanket, plants and a desk lamp nearby."),
    "ph-02": (L, "A kitchen table turned studio: laptop, sketchbook, a half-eaten breakfast and a cat walking across the table."),
    "ph-03": (L, "Someone sketching in a notebook on a train by the window, green landscape rushing past."),
    "ph-04": (L, "A balcony desk at golden hour with a laptop, headphones and a small 3D-printed prototype."),
}


def gen(key):
    size, subject = PHOTOS[key]
    body = json.dumps({"prompt": subject + " " + BLOCK, "size": size, "n": 1, "quality": "high"}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "api-key": "dummy"})
    t = time.time()
    with urllib.request.urlopen(req, timeout=300) as r:
        item = json.load(r)["data"][0]
    path = os.path.join(OUT, f"{key}.png")
    if "b64_json" in item:
        open(path, "wb").write(base64.b64decode(item["b64_json"]))
    else:
        urllib.request.urlretrieve(item["url"], path)
    print(key, "ok", round(time.time() - t), "s", flush=True)


keys = list(PHOTOS) if sys.argv[1:] == ["all"] else sys.argv[1:]
for k in keys:
    if os.path.exists(os.path.join(OUT, f"{k}.png")) and os.environ.get("SKIP_EXISTING"):
        print(k, "exists, skipped", flush=True)
        continue
    for attempt in range(8):
        try:
            gen(k)
            break
        except urllib.error.HTTPError as e:
            if e.code == 429:
                print(k, "429, waiting", flush=True)
                time.sleep(35)
                continue
            print(k, "HTTP", e.code, e.read()[:300].decode(errors="replace"), flush=True)
            break
        except Exception as e:
            print(k, "ERR", e, flush=True)
            break
