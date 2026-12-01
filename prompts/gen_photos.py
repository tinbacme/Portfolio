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
BASE = "https://tinplayground-resource.openai.azure.com/openai/deployments/{}/images/generations?api-version=2025-04-01-preview"
# Model per shot: sunburst renders skin and close detail best but writes slogans on walls,
# so wide room and street scenes use flare. Set MODEL to force one model for every shot.
FLARE, SUNBURST = "gpt-image-2.5-flare", "gpt-image-2.5-sunburst"
WIDE_SCENES = {"pw-02", "pw-05", "pl-02", "pl-04", "ph-01", "ph-02"}
def model_for(key):
    return os.environ.get("MODEL") or (FLARE if key in WIDE_SCENES else SUNBURST)

BLOCK = (
    "Unretouched candid snapshot taken by a friend with a Fujifilm X100V, not a stock photo or an ad. "
    "Bright available daylight, neutral white balance, crisp true whites, natural everyday color. "
    "Ordinary-looking real people, not models: natural skin texture with pores, blemishes and wrinkles, "
    "flyaway hair, creased clothes. Caught mid-moment, not looking at the camera, slightly off-center or "
    "awkward crop, a little motion blur on moving hands. Real mundane clutter: cables, chargers, receipts, "
    "half-empty glasses, crumbs. Screens show ordinary blurred software (email, documents, spreadsheets, "
    "a design tool), never colorful abstract art. Unplanned, varied colors; no color-coordinated props, "
    "no decorative abstract shapes, no wall of plants, no perfectly styled interior. Deep focus, no creamy "
    "bokeh, no cinematic grading, no glow, no HDR, no film grain. Posters, mugs, packaging and signs are "
    "blank or unreadable. No text, no slogans, no logos, no watermarks. "
    "Hands look natural with five fingers."
)
L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

PHOTOS = {
    # Work moments: making, thinking and collaborating
    "pw-01": (P, "A South Asian man in his 50s with greying stubble and reading glasses, in a faded navy t-shirt, sketching interface ideas in a notebook at a cluttered desk with a laptop, a coffee mug and tangled charger cables, seen over his shoulder."),
    "pw-02": (L, "Two coworkers at a wall of printed screens held up with masking tape: a tall Black woman in her 40s with short natural hair and a denim shirt points at a sketch while a stocky white man in his 30s with a beard and a grey hoodie laughs, wide shot of an ordinary office."),
    "pw-03": (L, "Close-up of an older person's hands with visible veins and a wedding ring holding a paper phone prototype over a cutting mat with a steel ruler, scraps of paper and pencil shavings."),
    "pw-04": (L, "Overhead shot of a messy desk: an open sketchbook with pencil product sketches, a few markers with caps off, a phone, a crumpled receipt and a half-drunk glass of water, a tattooed forearm resting on the page."),
    "pw-05": (L, "A small team meeting around a long table in a plain office: an East Asian woman in her 50s with a grey bob, a young Latino man in a flannel shirt and a white woman in a wheelchair, laptops and printouts, one person writing on a whiteboard behind them."),
    "pw-06": (L, "The hands of a young Black man in a rolled-up work shirt pinning a 3D-printed part to a corkboard covered in printouts and reference photos."),
    "pw-07": (P, "A woman in her 30s wearing a headscarf and a mustard cardigan, focused on a large monitor showing a design tool with frames and layers panels, side profile, office desk with a water bottle and notebooks."),
    "pw-08": (P, "Detail of a workshop shelf with dusty white foam models, rolls of paper, a glue gun and cardboard boxes with blank labels."),
    "pw-09": (P, "A usability test on a sofa: a white woman in her 60s in a cardigan holds a phone while a young East Asian researcher takes notes on a clipboard beside her, a laptop on the sofa arm."),
    # Life moments: everyday life, big and small
    "pl-01": (L, "A heavyset man in his 50s in a rain jacket and beanie crouching on a muddy, mossy trail photographing a small flower with a film camera, Pacific Northwest forest, overcast."),
    "pl-02": (L, "A Vietnamese family of three generations sharing bowls of pho at a plastic street-side table on low stools, the grandmother laughing, steam rising, early evening street with scooters."),
    "pl-03": (L, "Close-up of a teenager's hands with chipped nail polish whisking matcha in a ceramic bowl on a kitchen counter, dishes in the sink behind."),
    "pl-04": (L, "A scuffed carry-on suitcase with a luggage tag by a big airport window, a plane taking off outside, early morning, a paper coffee cup on the floor."),
    "pl-05": (L, "A Vietnamese iced coffee with a metal phin filter on a worn cafe table, rainy street with scooters blurred behind the window."),
    # Hybrid moments: where work and life meet
    "ph-01": (L, "A young Black person with locs in an oversized striped shirt working on a laptop cross-legged on a sofa, a mug and a phone charger nearby, a slightly messy living room."),
    "ph-02": (L, "A man in his 40s with a receding hairline working on a laptop at a kitchen table cluttered with breakfast plates and a plain cereal box, his partner refilling a coffee mug in the background."),
    "ph-03": (L, "An older Japanese man with white hair in a beige jacket sketching in a small notebook on a commuter train by the window."),
    "ph-04": (L, "A balcony desk in the afternoon: a curvy Latina woman in her 30s with headphones around her neck turning a small 3D-printed prototype in her hands next to her laptop."),
}


def gen(key):
    size, subject = PHOTOS[key]
    body = json.dumps({"prompt": subject + " " + BLOCK, "size": size, "n": 1, "quality": "high"}).encode()
    req = urllib.request.Request(BASE.format(model_for(key)), data=body, headers={"Content-Type": "application/json", "api-key": "dummy"})
    t = time.time()
    with urllib.request.urlopen(req, timeout=300) as r:
        item = json.load(r)["data"][0]
    path = os.path.join(OUT, f"{key}.png")
    if "b64_json" in item:
        open(path, "wb").write(base64.b64decode(item["b64_json"]))
    else:
        urllib.request.urlretrieve(item["url"], path)
    print(key, model_for(key), "ok", round(time.time() - t), "s", flush=True)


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
