"""Composition test: 3 templates x 3 arms (words / sketch / comp ref) x 3 variants. No sun refs; grade afterwards."""
import base64, io, os, sys, time, requests
from PIL import Image, ImageFilter, ImageOps
S="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad"
OUT=f"{S}/comptest"; INP=f"{OUT}/inputs"
SK=f"{S}/analysis/composition/layout_sketches"; CR="/home/user/Portfolio/prompts/refs/composition"
HOST="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/{}?api-version=2025-04-01-preview"
LOOK="35mm film photograph, sun-washed slightly faded matte colour, warm whites, charcoal blacks, soft fine grain, real and unretouched. No readable text, no logos."
T={
 "T2": ("1536x1024", "comp-02.webp",
   "Very tight crop with no context: hand-cut blocks of pale pink and off-white modelling foam stacked at angles, seen slightly from above and obliquely so every block edge runs as a diagonal. Every block is cut by the frame on all four sides; no floor, no wall, no table, no other objects. One deep shadow wedge just left of centre between two blocks is the darkest shape. Three small round holes drilled into the blocks form a loose triangle. Raking direct sun from the right.",
   "Layout: blocks fill 100% of the frame edge to edge; dark wedge near centre, about 10% of the frame; the scene continues past every edge."),
 "T7": ("1024x1024", "comp-07.webp",
   "Seen from about 2.3 metres up, looking down steeply from behind: a Korean American man with short straight black hair in a faded black sweatshirt with a large plain white circle printed on the back, sitting on a dark chair at a pale plywood corner desk, one hand raised holding a red marker. On the desk: a laptop, a row of three white foam phone models, a green cutting mat, red scissors, an orange mug, a stack of magazines. An orange extension cord curls across the concrete floor. Even daylight.",
   "Layout: his back is the largest dark shape, about a third of the frame, with the circle near frame centre; the desk edges run diagonally, nothing parallel to the frame; the desk and objects are cut by all four frame edges; floor shows only as wedges in two corners."),
 "T8": ("1024x1536", "comp-08.webp",
   "Straight-on still life with on-camera flash, small hard shadows: across the top, a shelf of grey plastic storage bins with masking-tape labels hand-lettered illegibly in marker, cut by the top and side edges. Below it, plain white wall, empty except one small pencil sketch of a kettle clipped to a steel S-hook hanging from the shelf bracket on the exact centre line. At the bottom, a pale plywood desk: a perforated white pen cup of brushes and pencils, and a white tool caddy crammed with markers, scissors and a steel ruler, cut by the right edge; a roll of tape and a brass set square loose on the desk.",
   "Layout: three horizontal bands, bins about the top fifth, empty wall about two fifths, desk about the bottom quarter; the hanging sketch is tiny, about 2% of the frame, on the vertical centre line."),
}
def fit(img, size):
    W,H=map(int,size.split('x')); img=img.convert('RGB')
    r=min(W/img.width, H/img.height); img=img.resize((round(img.width*r), round(img.height*r)))
    canvas=ImageOps.pad(img,(W,H),color=None) if False else None
    # replicate-edge padding to target canvas
    import numpy as np
    a=np.asarray(img); ph=H-a.shape[0]; pw=W-a.shape[1]
    a=np.pad(a,((ph//2,ph-ph//2),(pw//2,pw-pw//2),(0,0)),mode='edge')
    return Image.fromarray(a)
def prep():
    for t,(size,cref,_,_) in T.items():
        fit(Image.open(f"{SK}/{t}_layout.png"),size).save(f"{INP}/{t}_sketch.png")
        g=ImageOps.grayscale(Image.open(f"{CR}/{cref}")).filter(ImageFilter.GaussianBlur(6))
        fit(g,size).save(f"{INP}/{t}_compref.png")
def prompt(t,arm):
    size,_,shot,layout=T[t]
    pre={"words":"",
         "sketch":"The input image is a composition layout sketch: its grey blocks show where the big shapes, lines and the subject go and how large they are. Match that layout closely, but render a real photograph with real materials; no grey blocks, no flat shapes. ",
         "compref":"The input image is a blurred composition guide: use it only for placement, scale, camera height and angle. Do not copy its objects, people, clothing, colours or setting. "}[arm]
    return f"{pre}{shot} {layout} {LOOK}"
def call(t,arm,v):
    size=T[t][0]; out=f"{OUT}/{t}_{arm}_{v}.png"
    if os.path.exists(out): print(t,arm,v,"exists"); return
    for _ in range(10):
        try:
            if arm=="words":
                r=requests.post(HOST.format("generations"),headers={"api-key":"dummy"},timeout=300,
                    json={"prompt":prompt(t,arm),"size":size,"n":1,"quality":"high"})
            else:
                with open(f"{INP}/{t}_{arm}.png","rb") as fh:
                    r=requests.post(HOST.format("edits"),headers={"api-key":"dummy"},timeout=300,
                        files={"image":(f"{t}_{arm}.png",fh,"image/png")},
                        data={"prompt":prompt(t,arm),"size":size,"n":"1","quality":"high"})
        except Exception as e:
            print(t,arm,v,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(t,arm,v,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(t,arm,v,"ok",flush=True); return
if __name__=="__main__":
    prep()
    for v in (1,2,3):
        for t in T:
            for arm in ("words","sketch","compref"):
                call(t,arm,v)
