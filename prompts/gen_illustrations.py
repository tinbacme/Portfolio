"""Generate dot-grid brand illustrations (IL-xx) with Azure OpenAI gpt-image-2.5-flare.

Prompts follow prompts/brand-art-direction.md. Run from the repo root:
    python3 prompts/gen_illustrations.py il-01 il-02
Writes PNGs to assets-kit/illustrations/ (override with OUT_DIR). The api-key header is a
placeholder: the cloud session's proxy injects the real credential. The resource allows one
image request at a time, so 429s are retried after 35 s.
"""
import base64, json, sys, urllib.request, time
import os
OUT = os.environ.get("OUT_DIR", "assets-kit/illustrations")
os.makedirs(OUT, exist_ok=True)
URL = "https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-flare/images/generations?api-version=2025-04-01-preview"
BLOCK = ("Flat vector illustration made only of small, evenly spaced square dots aligned to a strict square grid, like a dot-matrix or LED display; "
 "the subject is drawn as continuous lines of dots, each line segment a single color from this palette only: orange #FF712E, pink #FF89C3, green #0BB44F, "
 "yellow #F5B936, cyan #72B3C6, cream #FEFDFA. Solid flat background. No gradients, no shadows, no glow, no outlines, no texture, no text, no letters, no logos. "
 "Centered with generous empty margin, square 1:1.")
DARK = "On a solid near-black #1E1B1B background."
P = {
 "il-01": f"Subject: a mechanical pencil crossing a steel ruler. Mode: flat front view. {DARK}",
 "il-02": f"Subject: a smartphone wireframe with a cursor arrow on its screen. Mode: the same phone shown flat on the left and in isometric 3D on the right. {DARK}",
 "il-03": f"Subject: a stack of nine cubes. Mode: isometric 3D scene with the dot grid extending back into depth. {DARK}",
 "il-04": "Subject: a lightbulb whose dots rearrange into a cube beside it. Mode: flat front view. On a solid orange #FF712E background, with the dots in near-black #1E1B1B and cream #FEFDFA only.",
 "il-05": f"Subject: a magnifying glass over a small bar chart. Mode: flat front view. {DARK}",
 "il-06": "Subject: a small passenger plane flying above a carry-on suitcase. Mode: flat front view. On a solid cream #FEFDFA background, with the dots in orange, pink and green.",
}
def gen(key):
    body = json.dumps({"prompt": BLOCK + " " + P[key], "size": "1024x1024", "n": 1, "quality": "high"}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "api-key": "dummy"})
    t = time.time()
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
    item = d["data"][0]
    if "b64_json" in item:
        open(f"{OUT}/{key}.png", "wb").write(base64.b64decode(item["b64_json"]))
    else:
        urllib.request.urlretrieve(item["url"], f"{OUT}/{key}.png")
    print(key, "ok", round(time.time()-t), "s", flush=True)
for k in sys.argv[1:]:
  for attempt in range(6):
    try:
        gen(k); break
    except urllib.error.HTTPError as e:
        if e.code==429:
            print(k,"429, waiting",flush=True); time.sleep(35); continue
        print(k,"HTTP",e.code,e.read()[:300].decode(errors="replace"),flush=True); break
    except Exception as e:
        print(k,"ERR",e,flush=True); break
