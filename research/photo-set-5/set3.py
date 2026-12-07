"""Set 3: matched to Tin's bright-lifestyle board. Mostly sunny daytime + 3 bright indoor; people fill the frame;
one held design object per frame; colour-blocked wardrobe; natural body mechanics; recurring stand-in via a hero reference."""
import base64, os, time, requests
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/set3"
BASE="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/{}?api-version=2025-04-01-preview"
LOOK=("Bright, contemporary lifestyle photograph shot on a full-frame camera with a wide-angle lens, low and close: the people fill at least "
      "half of the frame. Clean, simple background: open sky plus one element. The person holds exactly one design object, naturally, "
      "and nothing else competes in the frame: no piles of objects, no shelves, no rows of products, no clutter. Outfits are colour-blocked "
      "in clear solid colours. Natural, relaxed body language with weight in the right place, caught mid-moment; real faces, not models; "
      "calm or quietly amused, never grinning at the camera. Clean neutral whites, natural skin. Prototypes are generic plain forms, no camera "
      "bumps. No text, no letters, no logos anywhere.")
SUN=("Light: bright sunny day, the sun high and slightly behind or to the side, a bright rim on hair and shoulders, faces in soft natural "
     "bounce light from the ground, short clean shadows, clear blue sky.")
BRIGHT_IN=("Light: a bright, airy daylit interior with huge windows; soft clean daylight from the side, white walls, faces bright and clear, "
           "gentle soft shadows; no lamps, no dark corners, the same fresh daytime feel as outdoors.")
STANDIN=("a Vietnamese American product designer in his mid-30s with short straight black hair with a slight side part, clean-shaven, "
         "thin black-rimmed glasses, average build, in a cobalt-blue overshirt over a white tee and cream trousers, white sneakers")
SAME=("The input image shows the same man: keep exactly his face, hair, glasses and build, and his cobalt overshirt, white tee and cream "
      "trousers, but photograph him in a completely new scene as described; do not copy the input's background, pose or framing. ")
P,L="1024x1536","1536x1024"
SHOTS=[
 ("s1-standin-walk",P,None,f"Low, close wide-angle shot from just below waist height on a sunny Portland sidewalk lined with Craftsman houses: {STANDIN}, "
   "walks toward the camera mid-stride with an open sketchbook in one hand, glancing down at a drawing, a pen in the other hand, relaxed. "
   "Behind him only blue sky, a roofline and the top of a fir tree. "+SUN),
 ("s2-standin-rooftop",L,"s1-standin-walk",f"Low, close wide-angle shot on a sunny Portland rooftop: {STANDIN} and a Black woman in her 40s with short natural "
   "hair in a mustard-yellow jacket stand shoulder to shoulder; he holds a small white foam prototype of a handheld device up between them and she "
   "leans in to look at it, both absorbed, a quiet smile between them. Behind them only blue sky and the top of a water tower. "+SUN),
 ("s3-standin-bike",P,"s1-standin-walk",f"Low-angle wide shot from the kerb of a sunny Portland bike lane: {STANDIN}, rides past on a dark green city bike "
   "with a rolled set of drawings sticking out of the front basket, eyes on the road, relaxed. Blue sky and a Craftsman roofline behind, a small "
   "natural lens flare from the sun behind his shoulder. "+SUN),
 ("s4-standin-studio",P,"s1-standin-walk",f"Close, slightly low shot in a bright white design studio: {STANDIN}, stands by a huge window holding a small "
   "white foam prototype up toward the daylight, turning it to study its edge, absorbed. Behind him only a white wall and part of the window. "+BRIGHT_IN),
 ("o5-wall-sketch",L,None,"Low, close wide-angle shot on a sunny Portland waterfront: two designers sit side by side on a low concrete wall; a South Asian "
   "man in his 20s in a tomato-red sweatshirt holds an open sketchbook on his knee while a white woman in her 30s with wavy auburn hair in a lilac "
   "shirt leans over to look at the drawing, both absorbed, a quiet laugh between them. Behind them only blue sky and a bridge tower. "+SUN),
 ("o6-inspect-part",P,None,"Low, close shot from below in a sunny Portland park: a heavyset Latina woman in her 50s with curly greying hair, in a "
   "kelly-green jacket, holds a small white 3D-printed part up against the sky between two fingers, studying it closely, calm. Behind her only blue "
   "sky and the edge of a tree canopy. "+SUN),
 ("o7-steps-sketch",L,None,"Low, close wide-angle shot on the sunny front steps of a red-brick Portland building: a Korean American woman in her 40s with "
   "a straight shoulder-length bob, in a cobalt jumpsuit, sits with a sketchbook on her knees, drawing a product sketch, absorbed. Behind her only "
   "brick, a white door frame and a strip of blue sky. "+SUN),
 ("o8-carry-box",P,None,"Low-angle wide shot at a sunny Portland street crossing: a Native American man in his 40s with a long black braid, in a mustard "
   "work jacket and white tee, walks across the frame with a light cardboard prototype box tucked easily under one arm, relaxed stride, looking "
   "ahead. Behind him only blue sky and a traffic-light pole. "+SUN),
 ("i9-whiteboard",L,None,"Close, slightly low shot in a bright, airy design studio: a Black man in his 50s with a short grey beard in a white shirt draws "
   "a large simple diagram of boxes and arrows on a big whiteboard with a blue marker while a Vietnamese woman in her 20s with a long ponytail, in a "
   "tomato-red sweater, stands beside him watching, absorbed. The whiteboard and a big window fill the background. "+BRIGHT_IN),
 ("i10-floor-model",L,None,"Low, close shot at floor level in a bright, airy design studio: a young Black woman with short natural hair, in a cobalt "
   "overshirt, sits cross-legged on the pale wooden floor assembling a small white foam model with both hands, absorbed. Behind her only a white wall "
   "and a tall window of daylight. "+BRIGHT_IN),
]
def call(name,size,ref,text):
    out=f"{O}/{name}.png"
    if os.path.exists(out): return
    prompt=(SAME if ref else "")+text+" "+LOOK
    for _ in range(10):
        try:
            if ref:
                with open(f"{O}/{ref}.png","rb") as fh:
                    r=requests.post(BASE.format("edits"),headers={"api-key":"dummy"},timeout=300,files={"image":(ref+".png",fh,"image/png")},
                                    data={"prompt":prompt,"size":size,"n":"1","quality":"high"})
            else:
                r=requests.post(BASE.format("generations"),headers={"api-key":"dummy"},timeout=300,json={"prompt":prompt,"size":size,"n":1,"quality":"high"})
        except Exception as e:
            print(name,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(name,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(name,"ok",flush=True); return
for s in SHOTS: call(*s)
