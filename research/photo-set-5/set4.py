"""Set 4: editorial pass on set 3. Same cast, sky and colour-blocking; graphic composition, hard sun shadows, deadpan, 35-50mm, varied camera."""
import base64, os, time, requests
S="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad"; O=S+"/set4"; REF=S+"/set3/s1-standin-walk.png"
BASE="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/{}?api-version=2025-04-01-preview"
ED=("Editorial photograph for a design and business magazine, not an advertisement and not stock. A graphic, considered composition with generous "
    "negative space and strong shapes; the frame is designed, nothing in it is accidental. Light: hard direct sunlight from one side, crisp dark "
    "shadows with no fill, shadows read as graphic shapes; faces partly in shadow is fine. Clear deep blue sky where sky is visible. People are caught "
    "between moments: deadpan, absorbed, mouths relaxed and closed, not smiling, not performing for the camera, no hand-on-chin, no pointing. Real "
    "skin texture, natural hair, slightly creased clothes. Each person wears one solid block of colour; everything else is white, cream, concrete or "
    "sky. Exactly one design object in the frame. Natural lens perspective, no wide-angle distortion. No text, no letters, no logos anywhere.")
STANDIN=("a Vietnamese American product designer in his mid-30s with short straight black hair with a slight side part, clean-shaven, thin "
         "black-rimmed glasses, average build, in a cobalt-blue overshirt over a white tee and cream trousers, white sneakers")
SAME=("The input image shows the same man: keep exactly his face, hair, glasses, build and his cobalt overshirt, white tee and cream trousers, "
      "but photograph him in a completely new scene and composition as described; do not copy the input's background, pose, camera angle or framing. ")
P,L="1024x1536","1536x1024"
SHOTS=[
 ("s1-wall",L,True,f"50mm, eye level, straight-on. A long white-painted stucco wall runs across the lower half of the frame, deep blue sky above it. "
   f"{STANDIN} walks in profile from left to right in the left third, a closed sketchbook tucked under his arm, eyes ahead. The low side sun throws "
   "his crisp, elongated shadow onto the white wall beside him. The right two-thirds are empty wall and sky."),
 ("s2-parapet",P,True,f"35mm, low, from behind and slightly to the side, on a rooftop. {STANDIN} and a Black woman in her 40s with short natural hair "
   "in a mustard-yellow jacket stand at a white parapet; she holds a small white foam prototype up at arm's length against the sky, both studying "
   "its silhouette, faces in three-quarter rear view. Sky fills the top two-thirds of the frame, the prototype small and sharp against it."),
 ("s3-overhead-bike",P,True,f"Straight-down overhead view from a second-floor window onto a sunny street. {STANDIN}, rides a dark green bicycle "
   "through a green-painted bike lane, a white drawing tube in the front basket. His and the bike's hard shadow stretch long and sharp across "
   "the pale asphalt beside him. Graphic stripes of lane paint, otherwise empty road."),
 ("s4-light-shaft",P,True,f"50mm, eye level, in a bare white room. One hard shaft of sunlight from a high window cuts a bright diagonal across the "
   f"white wall. {STANDIN}, stands at the edge of it holding a small white foam prototype up into the beam, studying it; the prototype and his hands "
   "are in the light, half his face falls into shadow. Mostly white wall and shadow, nothing else."),
 ("o5-waterfront",L,False,"50mm, eye level, frontal and symmetrical. A long concrete wall makes a clean horizontal band across the lower third, deep "
   "blue sky fills the rest. Two designers sit on it a little apart: a South Asian man in his 20s in a tomato-red sweatshirt draws in a sketchbook "
   "on his knee; a white woman in her 30s with wavy auburn hair in a lilac shirt sits beside him looking out past the camera, expressionless. "
   "Hard sun from the left, crisp shadows of their legs on the wall."),
 ("o6-profile-part",P,False,"85mm, tight. A Latina designer in her 50s with a fuller build and curly greying hair, in a kelly-green jacket, in profile at the "
   "right edge of the frame, holds a small white 3D-printed part up against an empty deep blue sky that fills the left "
   "two-thirds. Hard sun from behind her rims her hair and the part; her face is calm and concentrated."),
 ("o7-steps-overhead",L,False,"Looking straight down from above onto wide pale concrete steps in hard sun; each step casts a sharp dark horizontal "
   "shadow, making bold stripes across the frame. A Korean American woman in her 40s with a straight shoulder-length bob, in a lilac jumpsuit, sits "
   "off-centre on one step drawing in a sketchbook on her knees, absorbed. Otherwise empty steps."),
 ("o8-crossing",L,False,"70mm from across the street, eye level. A Native American man in his 40s with a long black braid, in a mustard work jacket "
   "and white tee, crosses a white-striped crosswalk from right to left, a plain cardboard prototype box under one arm, eyes ahead. His crisp shadow "
   "falls across the white stripes. He fills the middle third of the frame height; behind him a plain pale wall and blue sky."),
 ("i9-whiteboard",L,False,"50mm, from behind and to the side, in a bright studio. A large whiteboard fills the frame. A Black man in his 50s with a short "
   "grey beard in a white shirt draws a simple diagram of boxes and arrows with a blue marker; a Vietnamese woman in her 20s with a long ponytail, in "
   "a sunflower-yellow sweater, stands a step back with her arms folded, studying it, expressionless. Hard sun from a side window throws both their "
   "shadows sharply onto the whiteboard."),
 ("i10-floor-light",L,False,"Straight-down overhead view onto a pale wooden studio floor. A single hard rectangle of window sunlight lies on the floor; "
   "the rest of the floor is in cool shade. A young Black woman with short natural hair, in a tomato-red overshirt, sits cross-legged inside the "
   "patch of light assembling a small white foam model, her sharp shadow falling to one side. Nothing else on the floor."),
]
def call(name,size,ref,text):
    out=f"{O}/{name}.png"
    if os.path.exists(out): return
    prompt=(SAME if ref else "")+text+" "+ED
    for _ in range(10):
        try:
            if ref:
                with open(REF,"rb") as fh:
                    r=requests.post(BASE.format("edits"),headers={"api-key":"dummy"},timeout=300,files={"image":("ref.png",fh,"image/png")},
                                    data={"prompt":prompt,"size":size,"n":"1","quality":"high"})
            else:
                r=requests.post(BASE.format("generations"),headers={"api-key":"dummy"},timeout=300,json={"prompt":prompt,"size":size,"n":1,"quality":"high"})
        except Exception as e:
            print(name,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(name,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(name,"ok",flush=True); return
for s in SHOTS: call(*s)
