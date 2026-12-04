import random
from PIL import Image, ImageDraw
O="/tmp/claude-0/-home-user-Portfolio/b78a4169-167a-5b33-b50e-acdc9dbb8dcf/scratchpad/scenes2/sketches"
WALL,LIGHT,MID,DARK,BLACK=(235,235,235),(205,205,205),(150,150,150),(70,70,70),(25,25,25)
random.seed(4)
def P(w,h,f,bg=WALL): im=Image.new('RGB',(w,h),bg); f(ImageDraw.Draw(im),w,h); return im
# PRES-A: T1 at true scale: figure ~35% height, centred; real room: model shelf left, slide right, chair row foreground cut
def pres_a(d,w,h):
    d.rectangle([0,int(h*.70),w,h],fill=LIGHT)
    d.rectangle([0,int(h*.38),int(w*.30),int(h*.66)],fill=MID)                        # plywood bench with models, left, cut by edge
    for i in range(5): d.rectangle([int(w*(.02+i*.055)),int(h*.32),int(w*(.05+i*.055)),int(h*.38)],fill=(250,250,250))
    d.rectangle([int(w*.55),int(h*.22),int(w*.95),int(h*.46)],fill=(250,250,250),outline=MID,width=5)  # projected slide
    d.rounded_rectangle([int(w*.70),int(h*.25),int(w*.78),int(h*.42)],radius=10,outline=DARK,width=6)
    d.ellipse([int(w*.46),int(h*.36),int(w*.53),int(h*.41)],fill=DARK)                 # head
    d.polygon([(w*.44,h*.41),(w*.55,h*.41),(w*.56,h*.56),(w*.43,h*.56)],fill=DARK)
    d.rectangle([int(w*.445),int(h*.56),int(w*.49),int(h*.70)],fill=BLACK); d.rectangle([int(w*.505),int(h*.56),int(w*.55),int(h*.70)],fill=BLACK)
    d.line([(w*.55,h*.44),(w*.68,h*.33)],fill=DARK,width=16)                            # arm reaching to the slide
    d.rounded_rectangle([int(w*.67),int(h*.27),int(w*.73),int(h*.37)],radius=8,fill=(250,250,250),outline=BLACK,width=4)  # model held against projection
    for i in range(4): d.rectangle([int(w*(i*.27-.04)),int(h*.86),int(w*(i*.27+.16)),h],fill=BLACK)  # chair backs cut by bottom
# PRES-B: dark room; presenter ~12% height; foreground silhouettes darkest; one hand passing a model up
def pres_b(d,w,h):
    d.rectangle([0,0,w,h],fill=(95,95,95)); d.rectangle([0,int(h*.70),w,h],fill=(80,80,80))
    d.rectangle([int(w*.10),int(h*.10),int(w*.62),int(h*.50)],fill=(250,250,250))     # bright slide
    d.ellipse([int(w*.70),int(h*.40),int(w*.73),int(h*.45)],fill=DARK); d.rectangle([int(w*.69),int(h*.45),int(w*.74),int(h*.58)],fill=DARK)  # tiny presenter
    d.ellipse([int(w*.02),int(h*.58),int(w*.28),int(h*1.08)],fill=BLACK); d.rectangle([0,int(h*.88),int(w*.34),h],fill=BLACK)
    d.ellipse([int(w*.72),int(h*.62),int(w*.98),int(h*1.10)],fill=BLACK); d.rectangle([int(w*.66),int(h*.90),w,h],fill=BLACK)
    d.line([(w*.40,h),(w*.46,h*.66)],fill=BLACK,width=34); d.rounded_rectangle([int(w*.43),int(h*.55),int(w*.50),int(h*.68)],radius=8,fill=(235,235,235))  # raised hand with model
# WB-A: people ~15%, irregular grid with gaps and printouts, receding shelf with product models
def wb_a(d,w,h):
    d.rectangle([0,int(h*.84),w,h],fill=LIGHT)
    for r in range(10):
        for c in range(6):
            if random.random()<0.18: continue
            x=int(w*(.02+c*.075+random.uniform(-.008,.008))); y=int(h*(.04+r*.072+random.uniform(-.006,.006)))
            big=random.random()<0.12
            d.rectangle([x,y,x+int(w*(.09 if big else .055)),y+int(h*(.07 if big else .045))],fill=(250,250,250) if big else MID)
    d.polygon([(w*.74,0),(w,0),(w,h),(w*.82,h*.86)],fill=DARK)
    for i in range(7): y=h*(.06+i*.12); d.line([(w*.74,y),(w,y+h*.03)],fill=LIGHT,width=7)
    d.ellipse([int(w*.50),int(h*.24),int(w*.54),int(h*.27)],fill=BLACK); d.rectangle([int(w*.49),int(h*.27),int(w*.55),int(h*.44)],fill=BLACK)
    d.rectangle([int(w*.48),int(h*.44),int(w*.57),int(h*.47)],fill=MID); d.line([(w*.49,h*.47),(w*.47,h*.84)],fill=MID,width=5); d.line([(w*.56,h*.47),(w*.58,h*.84)],fill=MID,width=5)
    d.ellipse([int(w*.38),int(h*.70),int(w*.42),int(h*.73)],fill=BLACK); d.polygon([(w*.37,h*.73),(w*.45,h*.73),(w*.46,h*.83),(w*.35,h*.83)],fill=BLACK)
# WB-B: tilted, board slab top-right, two profiles low-left, hand pressing object to board with tracing line; flash shadow
def wb_b(d,w,h):
    d.rectangle([0,0,w,h],fill=(110,110,110))
    d.polygon([(w*.30,0),(w,0),(w,h*.80),(w*.62,h)],fill=(250,250,250))              # board slab, large
    d.rounded_rectangle([int(w*.60),int(h*.22),int(w*.72),int(h*.52)],radius=14,fill=(230,230,230),outline=BLACK,width=5)  # model held flat on board
    d.rounded_rectangle([int(w*.615),int(h*.235),int(w*.735),int(h*.535)],radius=14,outline=MID,width=3)  # traced outline offset
    d.polygon([(w*.74,h*.24),(w*.76,h*.26),(w*.76,h*.55),(w*.74,h*.53)],fill=(170,170,170))   # hard flash shadow
    d.polygon([(0,h*.30),(w*.22,h*.18),(w*.48,h),(0,h)],fill=DARK); d.ellipse([int(w*.12),int(h*.12),int(w*.27),int(h*.42)],fill=DARK)   # person 1 profile
    d.polygon([(w*.28,h*.55),(w*.44,h*.45),(w*.60,h),(w*.30,h)],fill=MID); d.ellipse([int(w*.33),int(h*.40),int(w*.45),int(h*.62)],fill=MID)
    d.line([(w*.24,h*.40),(w*.62,h*.38)],fill=DARK,width=18); d.line([(w*.44,h*.58),(w*.70,h*.50)],fill=MID,width=14)
for name,fn,size in [("PRES-A",pres_a,(1024,1536)),("PRES-B",pres_b,(1536,1024)),("WB-A",wb_a,(1024,1536)),("WB-B",wb_b,(1536,1024))]:
    P(*size,fn).save(f"{O}/{name}.png")
ims=[Image.open(f"{O}/{n}.png") for n in ["PRES-A","PRES-B","WB-A","WB-B"]]
for i in ims: i.thumbnail((420,420))
s=Image.new('RGB',(sum(i.width for i in ims)+50,440),(28,28,28)); x=10
for i in ims: s.paste(i,(x,10)); x+=i.width+10
s.save(f"{O}/preview.png")
