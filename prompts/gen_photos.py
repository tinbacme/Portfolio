"""Generate brand photography (PW / PL / PH) as one cohesive shoot, with Azure OpenAI image models.

Every prompt = LOOK (shared camera, light and styling) + the set it happens in + the shot.
Shots in the same set are generated against that set's hero photo as a reference image,
so the room, windows and light carry through like one real photo shoot:

    studio  hero pw-02  ->  pw-01, pw-03 ... pw-09
    home    hero ph-01  ->  ph-02, ph-04, pl-03
    out     no hero (outdoors and travel share the look, not a room)

Run from the repo root:
    python3 prompts/gen_photos.py all            # heroes first, then the rest
    python3 prompts/gen_photos.py pw-03 ph-02    # specific IDs (their hero must exist in OUT_DIR)
Writes PNGs to OUT_DIR (default assets-kit/photos/png); SKIP_EXISTING=1 resumes a run.
Then run grade_photos.py --camera on the results. The api-key header is a placeholder:
the cloud session's proxy injects the real credential. The resource allows one image
request at a time, so 429s are retried after 35 s.
"""
import base64, os, sys, time
import requests

OUT = os.environ.get("OUT_DIR", "assets-kit/photos/png")
os.makedirs(OUT, exist_ok=True)
HOST = "https://tinplayground-resource.openai.azure.com/openai/deployments/{}/images/{}?api-version=2025-04-01-preview"
FLARE, SUNBURST = "gpt-image-2.5-flare", "gpt-image-2.5-sunburst"
HEADERS = {"api-key": "dummy"}

# Shared camera, light and styling: what makes the set look like one shoot.
LOOK = (
    "Unretouched candid snapshot taken by a friend on a Fujifilm X100V, not a stock photo, not an ad, "
    "not a staged shoot. Available daylight from big windows on one side, soft shadows, neutral white "
    "balance, natural everyday color. Ordinary-looking real people, not models: natural skin texture "
    "with pores, blemishes and wrinkles, flyaway hair, creased clothes, relaxed unposed expressions, "
    "caught mid-moment and not looking at the camera. Slightly off-center, imperfect framing; a little "
    "motion blur on moving hands is fine. Lived-in, not messy: a few real everyday things in view, like "
    "a charger cable, a used mug or a folded receipt, but no piles of clutter. Clothes in a neutral base "
    "of white, oatmeal, cream, denim, navy and grey, with at most one accent piece. Screens show softly "
    "blurred ordinary software. Posters, mugs, packaging and signs are blank or unreadable. No text, no "
    "slogans, no logos, no watermarks. No glossy or polished look, no perfect skin, no cinematic grading, "
    "no heavy bokeh, no HDR, no film grain."
)

SETS = {
    "studio": (
        "Setting: the same bright Portland design studio in a converted warehouse: white-painted brick walls, "
        "tall black steel-framed windows, pale oak work tables, a polished concrete floor, a few large "
        "green plants, neat rows of printouts and sketches pinned to a wall."
    ),
    "home": (
        "Setting: the same light-filled Portland apartment: white walls, pale oak floors, an oatmeal linen "
        "sofa, a round oak dining table, a few plants and framed prints, tall windows."
    ),
    "out": "Setting: outdoors or on the move, in the same soft natural daylight and calm, uncluttered framing.",
}

L, P = "1536x1024", "1024x1536"  # landscape 3:2, portrait 2:3

# id: (size, set, model, shot). Accent pieces rotate between orange, pink and green.
PHOTOS = {
    # Work moments: making, thinking and collaborating
    "pw-02": (L, "studio", FLARE, "Wide shot: a tall Black woman in her 40s with short natural hair, in a denim shirt and a burnt-orange scarf, points at a sketch pinned to the wall while a stocky white man in his 30s with a beard and a grey sweater laughs."),
    "pw-01": (P, "studio", SUNBURST, "Over the shoulder of a South Asian man in his 50s with greying stubble and reading glasses, in a navy sweater, sketching interface ideas in a notebook at an oak table, a laptop and a ceramic mug beside him."),
    "pw-03": (L, "studio", SUNBURST, "Close-up of an older person's hands with a wedding ring holding a paper phone prototype over a green cutting mat with a steel ruler and a few neat paper scraps."),
    "pw-04": (L, "studio", SUNBURST, "Overhead shot of an oak table: an open sketchbook with pencil product sketches, three markers, a phone and a glass of water, a tattooed forearm in a white t-shirt resting on the page."),
    "pw-05": (L, "studio", FLARE, "Wide shot of a small team meeting at a long oak table: an East Asian woman in her 50s with a grey bob, a young Latino man in an oatmeal knit, and a white woman in a wheelchair wearing a soft pink cardigan, laptops and a few printouts, one person writing on a whiteboard behind them."),
    "pw-06": (L, "studio", SUNBURST, "A young Black man in a chambray work shirt pinning a small 3D-printed part to the corkboard wall among neat printouts and reference photos."),
    "pw-07": (P, "studio", SUNBURST, "Side profile of a woman in her 30s in a sage-green headscarf and a cream sweater, focused on a large monitor showing a design tool, by the tall windows."),
    "pw-08": (P, "studio", SUNBURST, "Detail of a pale oak shelf in the studio: white foam models, rolls of paper, a few plain cardboard boxes, arranged neatly, soft window light."),
    "pw-09": (P, "studio", SUNBURST, "A usability test in the studio's lounge corner: a white woman in her 60s in a cream cardigan holds a phone while a young East Asian researcher in navy takes notes on a clipboard beside her."),
    # Hybrid moments: where work and life meet
    "ph-01": (L, "home", FLARE, "A young Black person with locs in a white oversized shirt and green socks, working on a laptop cross-legged on the linen sofa, a mug on a side table."),
    "ph-02": (L, "home", FLARE, "A man in his 40s with a receding hairline, in a grey t-shirt, working on a laptop at the round oak dining table with a simple breakfast, his partner in a pink sweater refilling a coffee mug in the background."),
    "ph-03": (L, "out", SUNBURST, "An older Japanese man with white hair in a beige jacket sketching in a small notebook on a quiet commuter train by the window."),
    "ph-04": (L, "home", SUNBURST, "A curvy Latina woman in her 30s in a white linen shirt, headphones around her neck, turning a small 3D-printed prototype in her hands at a desk by the tall windows, laptop open."),
    # Life moments: everyday life, big and small
    "pl-01": (L, "out", SUNBURST, "A heavyset man in his 50s in a navy rain jacket and an orange beanie crouching on a mossy Pacific Northwest trail, photographing a small flower with a film camera, soft overcast light."),
    "pl-02": (L, "out", FLARE, "A Vietnamese family of three generations sharing bowls of pho at a small street-side table on low stools, the grandmother laughing, steam rising, a calm street behind in soft daylight."),
    "pl-03": (L, "home", SUNBURST, "Tight close-up, framed on the hands only with no face in frame: hands in a white linen sleeve whisking matcha with a bamboo whisk in a speckled ceramic bowl on the pale oak dining table, a linen towel beside it. Do not include the person from the reference photo."),
    "pl-04": (L, "out", FLARE, "A carry-on suitcase with a green luggage tag by a big airport window, a plane taking off outside, a paper coffee cup on the sill, soft morning light."),
    "pl-05": (L, "out", SUNBURST, "A Vietnamese iced coffee with a metal phin filter on a pale wooden cafe table by the window, a softly blurred rainy street with scooters outside."),
}
HEROES = {"studio": "pw-02", "home": "ph-01"}


def prompt_for(key, with_ref):
    size, setting, model, shot = PHOTOS[key]
    ref = ("Use the reference photo only for its location, light and color: the same real place on the same "
           "day, a different moment and different people unless named. Keep it as raw and candid as a real "
           "snapshot. " if with_ref else "")
    return f"{ref}{shot} {SETS[setting]} {LOOK}"


def call(key):
    size, setting, model, shot = PHOTOS[key]
    hero = HEROES.get(setting)
    ref_path = os.path.join(OUT, f"{hero}.png") if hero and hero != key else None
    if ref_path and not os.path.exists(ref_path):
        raise RuntimeError(f"hero {hero} missing; generate it first")
    t = time.time()
    if ref_path:
        with open(ref_path, "rb") as fh:
            r = requests.post(HOST.format(model, "edits"), headers=HEADERS, timeout=300,
                              files={"image": (os.path.basename(ref_path), fh, "image/png")},
                              data={"prompt": prompt_for(key, True), "size": size, "n": "1", "quality": "high"})
    else:
        r = requests.post(HOST.format(model, "generations"), headers=HEADERS, timeout=300,
                          json={"prompt": prompt_for(key, False), "size": size, "n": 1, "quality": "high"})
    if r.status_code == 429:
        return "429"
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code} {r.text[:300]}")
    item = r.json()["data"][0]
    data = base64.b64decode(item["b64_json"]) if "b64_json" in item else requests.get(item["url"], timeout=120).content
    open(os.path.join(OUT, f"{key}.png"), "wb").write(data)
    print(key, model, "ref:" + (hero if ref_path else "none"), "ok", round(time.time() - t), "s", flush=True)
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
    if args == ["all"]:
        heroes = list(HEROES.values())
        args = heroes + [k for k in PHOTOS if k not in heroes]
    run(args)
