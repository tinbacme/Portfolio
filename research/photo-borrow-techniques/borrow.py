"""Borrow techniques from the bright-lifestyle board (low wide angles, sky, forced perspective, colour blocking, backlit sun)
while keeping the editorial tone: absorbed or deadpan people, design objects, no ad smiles."""
import base64, os, time, requests
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/borrow"
H="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/generations?api-version=2025-04-01-preview"
TONE=("Editorial magazine photograph, not an advertisement: people are absorbed in what they are doing or calm and deadpan, never "
      "grinning at the camera or performing. Real, unretouched faces, natural skin, ordinary people. Crisp contemporary digital photo, "
      "clean saturated colour. No text, no letters, no logos anywhere.")
SUNFILL=("Light: hard midday sun high and slightly behind the subjects, a bright rim of light on their hair and shoulders, faces lifted by a "
         "soft white fill from the front so they stay bright, short crisp shadows on the ground. Clear saturated blue sky.")
P,L,Q="1024x1536","1536x1024","1024x1024"
SHOTS={
 "1-up-prototype": (P,"Shot from directly below with a wide-angle lens, close: a Vietnamese American woman in her 30s with a straight black bob, in a "
   "cobalt-blue overshirt, holds a white foam phone prototype up toward the lens with one outstretched arm, so the prototype looms huge "
   "in the foreground against the sky and her calm, deadpan face looks down at it. Behind her only clear blue sky and the edge of a pale "
   "concrete building. "+SUNFILL),
 "2-rooftop-compare": (L,"Low wide-angle view from knee height on a Portland rooftop: a tall Black man in his 40s in a lime-green knit polo and a "
   "white woman in her 50s with a grey bob in a lilac shirt each hold up a small 3D-printed device against the sky, comparing them, absorbed, "
   "looking at the objects not the camera. Clear blue sky fills the upper half, a water tower edge at the frame. "+SUNFILL),
 "3-overpass-sketch": (L,"Low wide-angle view under a concrete highway overpass in Portland: grey columns and the underside of the deck converge "
   "toward the top of the frame. A South Asian woman in her 20s in a lilac sweatshirt and green trousers sits on a green park bench sketching "
   "product ideas in a notebook, absorbed; a tote bag and a roll of drawings beside her. Bright daylight beyond the overpass, sun spilling in "
   "from the right, a slice of blue sky."),
 "4-cycle-flare": (P,"Low-angle wide shot from the kerb: a Latino man in his 30s with a short beard, in a denim jacket and green shorts, cycling past on "
   "a city street, a long cardboard drawing tube strapped across his back, eyes on the road ahead. The sun just behind his shoulder makes a "
   "small natural lens flare and a bright rim on his hair; a pale stone building and trees behind, blue sky. Slight motion blur in the "
   "background. Crisp, real."),
 "5-hand-forced": (Q,"Forced perspective with a wide-angle lens: an outstretched hand pushes a white foam phone model right up toward the lens, "
   "sharp and large in the foreground; behind it, softly out of focus, the calm face of an East Asian man in his 20s with round tortoiseshell "
   "glasses in a pale yellow tee, studying the model. Plain light grey studio wall behind, hard on-camera flash, a thin hard shadow edge."),
 "6-ledge-prototypes": (L,"Shot from below at a steep low angle: a row of seven foam and 3D-printed prototypes of the same handheld device, from rough blue "
   "foam to finished white, lined up along the edge of a pale concrete rooftop ledge, silhouetted and rim-lit against a clear saturated blue "
   "sky; hard sun from behind them makes bright edges and their shadows fall toward the camera. Nothing else in the frame."),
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
