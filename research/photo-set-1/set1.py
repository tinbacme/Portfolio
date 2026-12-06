"""Set 1: 12 shots mixing borrowed bright-lifestyle techniques (outdoor) with proven indoor lighting recipes; editorial tone."""
import base64, os, time, requests
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/set1"
H="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/generations?api-version=2025-04-01-preview"
TONE=("Editorial magazine photograph, not an advertisement: people are absorbed in what they are doing or calm and deadpan, never grinning at "
      "the camera or performing. Real, unretouched faces, natural skin, ordinary people. Crisp contemporary digital photo, clean saturated colour. "
      "Prototypes are generic: plain rounded forms with no camera bumps, no logos, not copies of real products. No text, no letters, no logos anywhere.")
SUN=("Light: hard midday sun high and slightly behind the subjects, a bright rim of light on hair and shoulders, faces lifted by a soft white fill "
     "from the front, short crisp shadows on the ground. Clear saturated blue sky.")
WINDOW=("Light: one large window just out of frame on the left; the lit side bright, the far side falling into deep shadow with no fill, about four "
        "times darker; the wall behind darkens from left to right.")
FLASH=("Light: a single small flash on the camera pointing straight at the subject; bright, flat frontal light on the subject, a thin hard shadow "
       "outline just behind the subject's edges, the background falling off darker with distance.")
LAMP=("Light: the only light is one warm desk lamp beside him; a bright warm pool on his hands and the table, his face lit on the lamp side and in "
      "shadow on the other, the rest of the room falling off into deep shadow, faint cool blue night light from the window.")
P,L,Q="1024x1536","1536x1024","1024x1024"
SHOTS={
 # Work
 "w1-up-slab": (P,"Shot from directly below with a wide-angle lens, close: a Black man in his 50s with a short grey beard, in a mustard-yellow overshirt, "
   "holds a plain white foam handheld prototype, a smooth rounded slab with one round button, up toward the lens with an outstretched arm, so it "
   "looms huge in the foreground; his calm face looks up at it, assessing. Clear blue sky and the edge of a pale concrete building behind. "+SUN),
 "w2-carry-panel": (L,"Low wide-angle view from knee height on a sunny Portland rooftop: two designers carry a large white foam-board prototype panel "
   "between them across the frame, mid-stride, focused on not dropping it: a Korean American woman in her 20s with a long black ponytail in a "
   "tomato-red sweatshirt, and a white man in his 30s with curly brown hair in a pale blue shirt. The panel's shadow falls across the rooftop. "+SUN),
 "w3-hand-speaker": (Q,"Forced perspective with a wide-angle lens: an outstretched hand pushes a rough cardboard model of a small round speaker right up "
   "toward the lens, sharp and large in the foreground; behind it, softly out of focus, the calm face of a Middle Eastern woman in her 30s with "
   "dark wavy hair tied back, in a pale green tee, studying the model. Plain light grey studio wall. "+FLASH),
 "w4-ladder-prints": (P,"Low angle looking up from the ground, wide lens: in a bright studio courtyard, a Latino man in his 40s with a shaved head, in a "
   "cobalt work jacket, stands on a sturdy grey two-step ladder taping large printed app screens, plain grey blocks, in a grid on a white exterior "
   "wall, absorbed. The wall, the grid of prints and a strip of blue sky fill the frame. "+SUN),
 "w5-window-shelf": (P,"Deadpan full-length portrait of a South Asian woman in her 50s with greying hair in a low bun and thick black glasses, in a rust "
   "boiler suit, leaning one shoulder against a tall pale plywood shelf packed with white and blue foam models, arms folded, looking straight at "
   "the camera without smiling. Bare concrete floor. "+WINDOW),
 # Life
 "l1-cycle-portland": (P,"Low-angle wide shot from the kerb of a Portland bike lane lined with Craftsman houses and tall Douglas firs: an East Asian woman "
   "in her 40s with a short straight bob under a matte grey helmet, in a lilac windbreaker and green trousers, cycling past, eyes on the road, a "
   "long cardboard drawing tube strapped across her back. The sun just behind her shoulder makes a small natural lens flare and a rim on her hair. "
   "Blue sky. Slight motion blur behind."),
 "l2-foodcart": (L,"Low wide-angle view at a Portland food cart pod in sun: two friends at a picnic table mid-conversation, absorbed in each other, not "
   "looking at the camera: a Black woman in her 30s with short natural hair in a yellow knit top holds a Vietnamese iced coffee toward the lens, so "
   "the cup looms large in the foreground; a Vietnamese man in his 30s in a striped green and white shirt listens. Colourful food carts behind, "
   "blue sky. "+SUN),
 "l3-bridge": (P,"Low angle from the deck of a cable-stayed pedestrian bridge over a river: the white cables converge in long diagonals toward a tall pylon "
   "against a clear blue sky; a white woman in her 20s with straight red hair, in a cobalt jacket, stands at the railing looking out over the water, "
   "small in the frame. Hard sun, crisp shadows of the cables across the deck."),
 "l4-cart-night": (L,"Night outside a Portland food cart, direct on-camera flash: a Filipina woman in her 20s with a long black ponytail, in an oversized "
   "white tee, eats noodles from a paper box with chopsticks, mid-bite, glancing sideways; strings of warm bulbs and a glowing cart window behind "
   "her stay warm and soft. "+FLASH),
 # Hybrid
 "h1-bench-park": (L,"Low wide-angle view in a sunny Portland park: a Native American man in his 30s with long black hair in a braid, in a lime-green "
   "knit polo and white trousers, sits cross-legged on top of a green park bench sketching in a notebook, absorbed, a laptop closed beside him and "
   "a coffee cup. Big trees and blue sky above. "+SUN),
 "h2-ledge-kettles": (L,"Shot from below at a steep low angle: a row of six prototypes of the same electric kettle, from a rough blue foam model on the "
   "left to a finished white model on the right, lined up along the edge of a pale concrete rooftop ledge against a clear saturated blue sky; hard "
   "sun from behind rims their edges and their shadows fall toward the camera. Nothing else in the frame."),
 "h3-lamp-home": (L,"A real, lived-in Portland apartment at night: a white man in his 60s with thinning grey hair and a white beard, in a navy cardigan, "
   "sits at his dining table turned workbench, gluing two halves of a small white 3D-printed part, absorbed, reading glasses on. On the table: a "
   "cutting mat, clamps, a mug of tea, a few foam offcuts. Kitchen shelves and a window behind. "+LAMP),
}
def call(k):
    size,prompt=SHOTS[k]; out=f"{O}/{k}.png"
    if os.path.exists(out): return
    for _ in range(10):
        try:
            r=requests.post(H,headers={"api-key":"dummy"},timeout=300,json={"prompt":prompt+" "+TONE,"size":size,"n":1,"quality":"high"})
        except Exception as e:
            print(k,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(k,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(k,"ok",flush=True); return
for k in SHOTS: call(k)
