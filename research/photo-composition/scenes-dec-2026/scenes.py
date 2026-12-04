"""Scenes v2: Fable's three changes (one specific idea, absorbed people, product props; neutral light; template scale)."""
import base64, os, time, requests
S="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/scenes2"
HOST="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/{}?api-version=2025-04-01-preview"
PRE=("The input image is a composition layout sketch: its grey blocks show where the big shapes, people and lines go and how "
     "large they are. Match that layout and those sizes closely, but render a real photograph with real people and materials; no grey blocks. ")
LOOK=("35mm film photograph, neutral clean white balance, true whites, slightly faded matte colour, soft fine grain, real and "
      "unretouched. Ordinary-looking people with everyday faces, not actors or models, absorbed in what they are doing, not "
      "performing for the camera. No readable text or logos: drawings are simple lines, handwriting illegible.")
SHOTS={
 "PRES-A": ("1024x1536",
   "Idea: mid-presentation, a designer checks his prototype against its own drawing. A Black man in his 40s with a short "
   "grey-flecked beard, in a navy chore jacket and wide grey trousers, stands in a product design studio holding a white foam "
   "phone model flat against the projected slide, lining it up exactly with the projected outline of the same phone, head tilted, "
   "squinting at the fit, his back half to the room. The projector's light falls across his hand and sleeve and casts his "
   "shadow on the wall. Left, a plywood bench with a row of white and grey foam phone models; foreground, the backs of empty "
   "folding chairs cut by the bottom edge. Soft daylight from the left plus the projector.",
   "Layout: frontal, camera at seated height, level, about 4 metres away; he is small, about a third of the frame height, near "
   "the centre; the slide is a bright rectangle upper right; the floor and wall around him stay calm."),
 "PRES-B": ("1536x1024",
   "Idea: the real prototype travels through the audience while the talk goes on. A dim studio during a talk: in the "
   "foreground, two audience members seen from behind as near-black silhouettes against the bright slide, cut by the bottom "
   "edge; between them a raised hand passes a small white 3D-printed device forward over the chairs, catching the projector light. "
   "Far back on the right, a small East Asian man in his 30s with straight black hair, in a cream overshirt, mid-sentence beside "
   "a large projected slide of one simple line drawing of the same device. The only light is the projector and a little daylight.",
   "Layout: the presenter is tiny, about an eighth of the frame height; the silhouettes are the darkest, biggest shapes in the bottom "
   "corners; the bright slide fills the upper left; the passed device sits just left of centre."),
 "WB-A": ("1024x1536",
   "Idea: two people working one wall of ideas from opposite ends, high and low. Camera at chest height about 4 metres back in a "
   "product design studio. On the left, a whiteboard wall with an uneven, hand-made grid of yellow and pale pink sticky notes, "
   "some crooked, gaps where notes were moved, a few printed screen layouts and index cards taped among them; cut by the top and left edges. "
   "On the right, a tall plywood shelf receding toward the camera, packed with white foam phone models, 3D-printed parts and "
   "cardboard prototype boxes, cut by the right edge. A white woman in her 50s with a straight grey bob, in a denim shirt, stands "
   "on a short aluminium stepladder moving a note at the top; a South Asian man in his 30s with short wavy black hair, in a rust "
   "sweater, crouches at the bottom re-sticking a printout. Both turned to the wall, faces mostly hidden. Even neutral daylight.",
   "Layout: the wall and the shelf fill about three quarters of the frame; the two people are small, together about a sixth of "
   "the frame, one high, one low, in the gap; a narrow strip of pale concrete floor at the bottom."),
 "WB-B": ("1536x1024",
   "Idea: tracing a real object onto the whiteboard. Camera tilted about 25 degrees, close: a man presses a white foam phone model "
   "flat against a whiteboard while a woman traces around it with a blue marker, both seen in profile, absorbed, mouths closed. "
   "He is an East Asian man in his 20s with round tortoiseshell glasses and straight black hair, in a teal work jacket; she is a "
   "Latina woman in her 30s with curly dark hair tied back, in an oatmeal sweater. On-camera flash: hard flat frontal light, a "
   "sharp dark shadow of the model and their hands on the white board, and the room behind falling off to dark grey.",
   "Layout: the bright whiteboard fills most of the top right as a near-blank slab; the two of them run along the left and bottom "
   "edges, cut by the frame; the model and its traced outline sit right of centre; nothing in the frame is whole."),
}
def call(name):
    size,shot,layout=SHOTS[name]; out=f"{S}/{name}.png"
    if os.path.exists(out): return
    prompt=f"{PRE}{shot} {layout} {LOOK}"
    for _ in range(10):
        try:
            with open(f"{S}/sketches/{name}.png","rb") as fh:
                r=requests.post(HOST.format("edits"),headers={"api-key":"dummy"},timeout=300,
                    files={"image":(f"{name}.png",fh,"image/png")},data={"prompt":prompt,"size":size,"n":"1","quality":"high"})
        except Exception as e:
            print(name,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(name,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(name,"ok",flush=True); return
for n in SHOTS: call(n)
