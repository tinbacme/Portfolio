"""Lighting test: 3 shots x lighting recipes; light described as source + evidence; half with the light drawn into the sketch."""
import base64, os, time, requests
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/lighttest"
H="https://tinplayground-resource.openai.azure.com/openai/deployments/gpt-image-2.5-sunburst/images/{}?api-version=2025-04-01-preview"
SK=("The input image is a lighting and layout sketch: its bright and dark areas show where the light comes from, which sides of each form "
    "are lit or in shadow, where shadows fall and how the light falls off. Match that light and layout closely, but render a real photograph "
    "with real materials; no grey blocks. ")
TAIL=("Real, unretouched photograph on a modern camera, natural colour. No text, no letters, no logos anywhere.")
GRID=("Top-down photograph of twelve foam models of the same small handheld device in a strict 4 by 3 grid with equal spacing on a pale grey "
      "paper surface, evolving from a rough hand-carved blue foam block at top left to a smooth finished white model with one round button at bottom right; nothing else in the frame. ")
SCULPT=("Deadpan full-length portrait in a bare studio: a Korean American man in his 30s with short straight black hair, in a black sweater, grey "
        "trousers and white sneakers, stands still holding a white foam-board model of a phone screen, the size of a serving tray, flat in front of his "
        "face like a mask, arms bent, the rest of him calm. Plain wall, concrete floor, nothing else. ")
DOC=("A real, lived-in Portland apartment at night: a South Asian woman in her 40s with long black hair in a loose bun, in a faded green sweatshirt, "
     "sits at a kitchen table turned workbench, filing the edge of a small white 3D-printed part, absorbed. On the table: a cutting mat, calipers, "
     "a bowl of noodles with chopsticks, a few foam offcuts. Kitchen shelves and a window behind her. ")
LIGHT={
 "overhead": "Light: one large soft light directly above and slightly forward. Every model is lit the same way: a highlight along its top edges, its sides gently darker, and a small soft contact shadow tucked under each; no long cast shadows; the corners of the paper a little darker than the centre.",
 "rake":     "Light: low, hard sunlight from the left, about 20 degrees above the surface, skimming across it. Every model casts one crisp, long shadow to the right, all shadows parallel and the same length; the right side of every model is in shade; the foam texture and knife marks are visible in the raking light.",
 "window":   "Light: one large window just out of frame on the left, he stands about a metre from it. The left side of his body and the mask are bright; the right side falls into deep shadow with no fill, about four times darker; the wall behind him darkens steadily from left to right; a soft shadow falls on the floor to his right.",
 "flash":    "Light: a single small flash mounted on the camera, pointing straight at the subject. Flat, bright frontal light on the subject; a thin, hard, dark shadow outline just behind the subject's edges on the surface behind; the background falls off noticeably darker the farther it is from the camera; colours crisp.",
 "flashdoc": "Light: a single small flash on the camera, pointing straight at her, in an otherwise dim room. She and the table are bright and flat-lit; a thin hard shadow outlines her on the shelves behind; the back of the room falls off into darkness; a warm under-cabinet light glows orange in the background.",
 "lamp":     "Light: the only light is one warm desk lamp on the table to her left. A bright warm pool falls on her hands, the part and the table; her face is lit on the side toward the lamp and in shadow on the other; the rest of the kitchen falls off into deep shadow; faint cool blue night light from the window behind.",
}
SHOTS=[("1-grid-overhead","1024x1024",None,GRID+LIGHT["overhead"]),
       ("2-grid-rake-sketch","1024x1024","grid-rake",GRID+LIGHT["rake"]),
       ("3-sculpt-window","1024x1536",None,SCULPT+LIGHT["window"]),
       ("4-sculpt-window-sketch","1024x1536","sculpt-window",SCULPT+LIGHT["window"]),
       ("5-sculpt-flash","1024x1536",None,SCULPT+LIGHT["flash"]),
       ("6-doc-flash","1536x1024",None,DOC+LIGHT["flashdoc"]),
       ("7-doc-lamp","1536x1024",None,DOC+LIGHT["lamp"]),
       ("8-doc-lamp-sketch","1536x1024","doc-lamp",DOC+LIGHT["lamp"])]
def call(name,size,sk,text):
    out=f"{O}/{name}.png"
    if os.path.exists(out): return
    prompt=(SK if sk else "")+text+" "+TAIL
    for _ in range(10):
        try:
            if sk:
                with open(f"{O}/sketches/{sk}.png","rb") as fh:
                    r=requests.post(H.format("edits"),headers={"api-key":"dummy"},timeout=300,files={"image":(sk+".png",fh,"image/png")},
                                    data={"prompt":prompt,"size":size,"n":"1","quality":"high"})
            else:
                r=requests.post(H.format("generations"),headers={"api-key":"dummy"},timeout=300,json={"prompt":prompt,"size":size,"n":1,"quality":"high"})
        except Exception as e:
            print(name,"net error, retry",e.__class__.__name__,flush=True); time.sleep(20); continue
        if r.status_code==429: time.sleep(35); continue
        if r.status_code!=200: print(name,"HTTP",r.status_code,r.text[:200],flush=True); return
        open(out,"wb").write(base64.b64decode(r.json()["data"][0]["b64_json"])); print(name,"ok",flush=True); return
for s in SHOTS: call(*s)
