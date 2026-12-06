"""Direction test: 7 art directions x 2 shots, one picture per prompt, no reference images attached."""
import base64, os, sys, time, requests
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/directions"
HOST="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/generations?api-version=2025-04-01-preview"
REAL=("Contemporary editorial photograph, real and unretouched, shot on a modern digital camera. Ordinary-looking people, not models. "
      "No brand logos. Any words are short and spelled correctly.")
SUN=("Editorial photograph on 35mm film, sun-washed slightly faded matte colour, warm whites, charcoal blacks, fine grain. No logos, no text.")
P,L,Q="1024x1536","1536x1024","1024x1024"
SHOTS={
 # 1 Equilibrium (Fischli/Weiss)
 "1a-equilibrium": (P,"neutral",
   "A precarious balancing sculpture made of a product designer's tools, photographed plainly like an art catalogue: a white foam phone model "
   "balanced on its corner on top of a blue marker, which lies across the rim of a small grey ceramic mug, which stands on a tilted steel set "
   "square, all on a pale plywood table. It looks about to fall. Plain off-white wall behind, a lot of empty wall above. One soft side light from the left, "
   "small clear shadows. Nothing else in the frame. "+REAL),
 "1b-equilibrium": (L,"neutral",
   "A balancing still life on a bare concrete floor against a white wall: a stack of three different chairs balanced on each other at odd angles "
   "(a plywood stool, a grey plastic chair upside down, a small wooden chair on top), with a rolled-up paper prototype wedged between them holding the "
   "balance. Shot straight on, centred, small in the frame with generous empty wall around it. Flat even daylight. Nothing else. "+REAL),
 # 2 One-minute design sculptures (Wurm)
 "2a-wurm": (P,"neutral",
   "Deadpan full-length photograph in a white-walled design studio: a South Asian woman in her 30s in a black sweater and wide grey trousers stands "
   "perfectly still with a plain cardboard prototype box (a rough model of a speaker) over her whole head, arms straight at her sides, white sneakers. "
   "Centred, frontal, camera at chest height, plain white wall and grey concrete floor, nothing else in the room. On-camera flash, a small hard shadow "
   "behind her. Serious, absurd, calm. "+REAL),
 "2b-wurm": (L,"neutral",
   "Deadpan photograph: a white man in his 50s with curly grey hair, in a navy shirt and dark trousers, lies flat on his back on a concrete studio "
   "floor, perfectly straight, eyes closed, underneath a long plywood table whose underside is covered in a grid of yellow sticky notes facing down at "
   "him. Shot from the side at floor level, the table edge cutting across the top of the frame. On-camera flash. Calm, absurd, no smile. "+REAL),
 # 3 Iterations (typology grids)
 "3a-iterations": (Q,"neutral",
   "Typology grid photographed from directly above on a plain pale grey surface: twelve foam models of the same small handheld device, arranged in a "
   "strict 4 by 3 grid with exactly equal spacing, evolving from a rough hand-carved blue foam block (top left) through grey and white versions to a "
   "smooth finished white model with one round button (bottom right). Identical size, identical even shadowless light, like a museum catalogue. Nothing else. "+REAL),
 "3b-iterations": (L,"neutral",
   "A row of nine paper and foam prototypes of the same kettle standing side by side on a long pale shelf, each one slightly more refined than the last, "
   "from a crude cardboard sketch model on the left to a smooth white foam model on the right, small pencil-written version numbers on masking tape "
   "under each (v1 to v9). Frontal, level, evenly lit, plain white wall behind. "+REAL),
 # 4 Big heads and corners (Schoeller, Penn)
 "4a-bighead": (P,"neutral",
   "Extremely tight frontal close-up portrait, the face filling the frame from chin to hairline, top of the head slightly cropped: a Vietnamese man in "
   "his 40s with short black hair, thin wire glasses and a little stubble, neutral expression looking straight into the lens. Flat, even, shadowless light "
   "from two sides, every pore and hair visible, plain light grey background. Hyper-detailed, unretouched. "+REAL),
 "4b-corner": (P,"neutral",
   "Full-length portrait of a woman wedged into a narrow corner formed by two tall pale plywood boards meeting at a sharp angle on a bare floor: a Black "
   "woman in her 60s with short grey coily hair, in a rust boiler suit and black clogs, standing pressed into the corner, holding a white foam model of "
   "a chair against her chest, calm direct look. Camera at chest height, frontal, the corner on the centre line. Soft daylight from the left. "+REAL),
 # 5 Designed light (Outerbridge, sun-washed)
 "5a-light": (L,"sun",
   "Hard late-morning sunlight through a steel-framed window throws a crisp grid of window shadows across an open sketchbook of product drawings and "
   "a pencil on a pale wooden desk. The shadow grid is the main subject; nothing else in the frame."),
 "5b-light": (P,"sun",
   "A small white foam prototype stands on a bare white plaster floor in hard low sun, casting a long sharp shadow that stretches far across the floor "
   "and up a white wall, its shape distorted into something taller and stranger than the object. Minimal, graphic, the shadow is the subject."),
 # 6 Pop visual puns (Toiletpaper)
 "6a-pop": (Q,"none",
   "Staged pop still life on a flat saturated tomato-red background: a slice of layer cake made entirely of stacked yellow, pink and blue sticky notes, "
   "on a white plate with a silver cake fork, shot straight on, perfectly lit, crisp, glossy commercial polish, playful and slightly surreal. No text."),
 "6b-pop": (Q,"none",
   "Staged pop still life on a flat saturated cobalt-blue background: a large black-and-white computer mouse cursor arrow cut from foam board, pinned to "
   "the background with a single entomology pin like a butterfly specimen, a tiny handwritten specimen label beneath it that says 'Cursor'. Crisp, "
   "glossy, perfectly lit, surreal and witty."),
 # 7 Lived-in documentary (Apartamento, direct flash)
 "7a-docu": (L,"neutral",
   "Direct on-camera flash snapshot in a small, real, lived-in Portland apartment at night: a kitchen table covered with a laptop, a cutting mat, foam "
   "offcuts, a bowl of noodles and a half-built cardboard prototype; an East Asian man in his 30s in a grey hoodie sits sideways on his chair eating with "
   "chopsticks while looking at the prototype. Slightly wide lens, a bit of distortion at the edges, hard flash shadows on the wall behind, warm lamp in the background. "+REAL),
 "7b-docu": (P,"neutral",
   "Direct on-camera flash snapshot of a personal home studio corner: a narrow shelf overloaded with foam models, books, a houseplant and a radio, and "
   "beneath it a Latina woman in her 30s with curly hair in a white tee sitting on the floor with her back to the wall, sanding a small 3D-printed part "
   "over a sheet of newspaper, dust on her hands. Slightly wide lens, a little crooked, hard flash shadows. "+REAL),
}
def call(k):
    size,_,prompt=SHOTS[k]; out=f"{O}/{k}.png"
    if os.path.exists(out): return
    for _ in range(10):
        try:
            r=requests.post(HOST,headers={"api-key":"dummy"},timeout=300,json={"prompt":prompt,"size":size,"n":1,"quality":"high"})
        except Exception as e:
            print(k,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(k,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(k,"ok",flush=True); return
if __name__=="__main__":
    for k in SHOTS: call(k)
