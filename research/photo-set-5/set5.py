"""Set 5: set 4's editorial compositions, relit bright and soft (Tin: "lighting is too dark and harsh"), with fixes, plus two new frames."""
import base64, os, time, requests
S="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad"; O=S+"/set5"; R4=S+"/set4"
BASE="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/{}?api-version=2025-04-01-preview"
LIGHT=("Light: a bright, airy sunny day. The sun is softened by thin high haze and bounces generously off pale ground and walls, so shadows are "
       "soft-edged, light and open, a pale grey rather than black, and still show the direction of the sun. Faces are fully lit and easy to read, "
       "with gentle modelling, never in dark shadow. The whole image is bright and fresh with clean neutral whites, natural skin and a clear blue sky.")
RELIGHT=("Keep this photograph's composition, camera angle, framing, people, faces, poses, wardrobe and design object exactly as they are. "
         "Change only the lighting. ")
CLEAN=" Nothing else in the frame: no bottles, cups, bags or phones."
ED=("Editorial photograph for a design and business magazine, not an advertisement and not stock: a graphic, considered composition with generous "
    "negative space. People are absorbed and deadpan, mouths relaxed and closed, not smiling, not performing for the camera. Real skin texture, "
    "natural hair, slightly creased clothes. Each person wears one solid block of colour; everything else is white, cream, pale concrete or sky. "
    "Exactly one design object. Natural lens perspective. No text, no letters, no logos anywhere.")
P,L="1024x1536","1536x1024"
RELIT=[("s1-wall",L,""),("s2-parapet",P,""),("s3-overhead-bike",P,""),
 ("s4-light-shaft",P," Replace the hard shaft of sunlight with soft, bright daylight from a large window out of frame: a gentle, soft-edged glow on the white wall, his face and the prototype brightly lit."),
 ("o5-waterfront",L," Remove the water bottle from the wall."),("o6-profile-part",P,""),
 ("o7-steps-overhead",L," Remove the bottle from the steps."),("o8-crossing",L,""),("i9-whiteboard",L,""),
 ("i10-floor-light",L," The rectangle of window light on the floor stays but is soft-edged, and the rest of the floor is bright, not dark.")]
NEW=[("n1-handoff",L,"Straight-down overhead view onto a pale, sunlit concrete tabletop that fills the frame. Two forearms reach in from opposite "
   "edges: one in a cobalt-blue sleeve, one in a tomato-red sleeve; one hand passes a small white foam prototype to the other, fingertips just "
   "touching it in the centre of the frame. Their soft shadows fall to one side. Large empty areas of pale concrete around them."),
 ("n2-colourfield",P,"50mm, eye level, centred. A large, flat, tomato-red painted wall fills almost the entire frame, a strip of pale pavement at "
   "the bottom. A white man in his 60s with short silver hair and a trimmed white beard, in a sage-green linen shirt and cream trousers, stands "
   "small in the lower middle of the frame against the red wall, holding a small white prototype at chest height, looking at it, deadpan.")]
def post(prompt,size,ref=None):
    for _ in range(10):
        try:
            if ref:
                with open(ref,"rb") as fh:
                    r=requests.post(BASE.format("edits"),headers={"api-key":"dummy"},timeout=300,files={"image":("ref.png",fh,"image/png")},
                                    data={"prompt":prompt,"size":size,"n":"1","quality":"high"})
            else:
                r=requests.post(BASE.format("generations"),headers={"api-key":"dummy"},timeout=300,json={"prompt":prompt,"size":size,"n":1,"quality":"high"})
        except Exception as e:
            print("net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print("HTTP",r.status_code,r.text[:200],flush=True); return None
        return base64.b64decode(r.json()["data"][0]["b64_json"])
for n,size,extra in RELIT:
    out=f"{O}/{n}.png"
    if os.path.exists(out): continue
    d=post(RELIGHT+LIGHT+extra+CLEAN,size,f"{R4}/{n}.png")
    if d: open(out,"wb").write(d); print(n,"ok",flush=True)
    else: print(n,"FAILED",flush=True)
for n,size,text in NEW:
    out=f"{O}/{n}.png"
    if os.path.exists(out): continue
    d=post(text+" "+LIGHT+" "+ED+CLEAN,size)
    if d: open(out,"wb").write(d); print(n,"ok",flush=True)
    else: print(n,"FAILED",flush=True)
