from PIL import Image, ImageDraw, ImageFilter
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/lighttest/sketches"
# Grid with raking sun from the left: 4x3 objects, each with a long parallel cast shadow to the right
def grid_rake():
    w,h=1024,1024; im=Image.new('L',(w,h),200); d=ImageDraw.Draw(im)
    for r in range(3):
        for c in range(4):
            x=110+c*215; y=170+r*260
            d.polygon([(x+70,y+30),(x+190,y+50),(x+190,y+150),(x+70,y+130)],fill=120)   # cast shadow, to the right
            d.rounded_rectangle([x,y,x+90,y+160],radius=26,fill=235)                   # object
            d.rectangle([x+60,y,x+90,y+160],fill=170)                                   # shaded right side
    d.polygon([(0,0),(70,0),(0,70)],fill=255)                                            # light marker top-left
    return im.convert('RGB')
# Sculpture, north window left, 4:1: figure lit on left half, dark on right; background darker to right
def sculpt_window():
    w,h=1024,1536; im=Image.new('L',(w,h)); px=im.load()
    for x in range(w):
        v=int(215-120*(x/w)); 
        for y in range(h): px[x,y]=v if y<int(h*.82) else max(v-25,40)
    d=ImageDraw.Draw(im)
    d.rectangle([360,330,660,450],fill=240)                         # foam board mask (bright, faces window)
    d.rectangle([600,330,660,450],fill=150)
    d.polygon([(380,450),(640,450),(670,900),(350,900)],fill=110); d.polygon([(510,450),(640,450),(670,900),(510,900)],fill=55)  # torso lit left / dark right
    d.rectangle([380,900,500,1250],fill=90); d.rectangle([520,900,640,1250],fill=45)
    d.polygon([(640,1250),(900,1270),(900,1300),(640,1280)],fill=60)  # soft floor shadow to the right
    d.rectangle([0,0,40,h],fill=255)                                   # window edge marker on the left
    return im.filter(ImageFilter.GaussianBlur(2)).convert('RGB')
# Night kitchen, desk lamp only key: pool of light around lamp right-of-centre, dark falloff to edges
def doc_lamp():
    w,h=1536,1024; im=Image.new('L',(w,h)); px=im.load(); cx,cy=900,430
    for x in range(w):
        for y in range(h):
            dd=((x-cx)**2+(y-cy)**2)**.5; px[x,y]=int(max(18,235-dd*0.42))
    d=ImageDraw.Draw(im)
    d.rectangle([250,560,1350,620],fill=150)                          # table edge
    d.polygon([(880,300),(960,300),(990,380),(850,380)],fill=250)     # lamp shade
    d.ellipse([560,250,700,390],fill=90); d.polygon([(520,390),(740,390),(780,720),(480,720)],fill=70)  # person, lit side toward lamp
    d.polygon([(640,390),(740,390),(780,720),(640,720)],fill=120)
    d.polygon([(470,720),(300,780),(330,800),(500,740)],fill=30)      # cast shadow away from lamp
    return im.filter(ImageFilter.GaussianBlur(2)).convert('RGB')
grid_rake().save(f"{O}/grid-rake.png"); sculpt_window().save(f"{O}/sculpt-window.png"); doc_lamp().save(f"{O}/doc-lamp.png")
ims=[Image.open(f"{O}/{n}.png") for n in ["grid-rake","sculpt-window","doc-lamp"]]
for i in ims: i.thumbnail((420,420))
s=Image.new('RGB',(sum(i.width for i in ims)+40,440),(28,28,28)); x=10
for i in ims: s.paste(i,(x,10)); x+=i.width+10
s.save(f"{O}/preview.png")
