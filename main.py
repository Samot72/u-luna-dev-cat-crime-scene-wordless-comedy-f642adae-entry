"""Wordless cat crime scene — original PIL storybook illustration, 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample
W = 1024
INK = (74, 44, 32)

class C:
    def __init__(self):
        self.im = Image.new("RGB", (W*S, W*S), (250, 231, 199))
        self.d = ImageDraw.Draw(self.im, "RGBA")
    def p(self, pts): return [(x*S, y*S) for x, y in pts]
    def box(self, b): return [v*S for v in b]
    def ell(self, b, fill, outline=None, w=5):
        self.d.ellipse(self.box(b), fill=fill, outline=outline, width=int(w*S) if outline else 1)
    def poly(self, pts, fill, outline=None, w=5):
        self.d.polygon(self.p(pts), fill=fill)
        if outline: self.d.line(self.p(pts+[pts[0]]), fill=outline, width=int(w*S), joint="curve")
    def line(self, pts, fill, w=6):
        self.d.line(self.p(pts), fill=fill, width=int(w*S), joint="curve")
        for x, y in (pts[0], pts[-1]): self.ell([x-w/2, y-w/2, x+w/2, y+w/2], fill)
    def rrect(self, b, r, fill, outline=None, w=5):
        self.d.rounded_rectangle(self.box(b), radius=r*S, fill=fill, outline=outline, width=int(w*S) if outline else 1)
    def arc(self, b, a0, a1, fill, w=6):
        self.d.arc(self.box(b), a0, a1, fill=fill, width=int(w*S))
    def shadow(self, b, alpha=70):
        sh = Image.new("RGBA", self.im.size, (0,0,0,0)); sd = ImageDraw.Draw(sh)
        sd.ellipse(self.box(b), fill=(90,50,30,alpha)); sh = sh.filter(ImageFilter.GaussianBlur(10*S))
        self.im.paste(Image.alpha_composite(self.im.convert("RGBA"), sh).convert("RGB"), (0,0)); self.d = ImageDraw.Draw(self.im, "RGBA")

def paw(c, x, y, s=1.0, col=(101,64,40,235), ang=0):
    c.ell([x-16*s, y-11*s, x+16*s, y+15*s], col)
    for dx, dy in [(-24,-12),(-9,-22),(8,-22),(23,-11)]:
        c.ell([x+dx*s-8*s, y+dy*s-10*s, x+dx*s+8*s, y+dy*s+8*s], col)

def leaf(c, x, y, ang, ln=90, col=(62,145,82)):
    pts=[]
    for t in [i/12 for i in range(13)]:
        wdt = math.sin(t*math.pi)*ln*0.30
        pts.append((x+math.cos(ang)*ln*t-math.sin(ang)*wdt, y+math.sin(ang)*ln*t+math.cos(ang)*wdt))
    for t in [i/12 for i in range(12,-1,-1)]:
        wdt = math.sin(t*math.pi)*ln*0.30
        pts.append((x+math.cos(ang)*ln*t+math.sin(ang)*wdt, y+math.sin(ang)*ln*t-math.cos(ang)*wdt))
    c.poly(pts, col, INK, 4)
    c.line([(x,y),(x+math.cos(ang)*ln*0.92, y+math.sin(ang)*ln*0.92)], (35,95,55), 4)

def main():
    random.seed(7); c = C(); d = c.d
    # wall gradient + sunbeam
    for y in range(W):
        t=y/W; col=(int(252-28*t), int(233-38*t), int(199-42*t))
        d.line([(0,y*S),(W*S,y*S)], fill=col, width=S)
    c.poly([(70,0),(430,0),(760,720),(250,720)], (255,244,190,90))
    # window + frame (no text anywhere)
    c.rrect([96,72,430,430], 28, (174,220,226), INK, 8)
    c.ell([300,105,385,190], (255,214,92), INK, 5)
    c.ell([130,300,300,380], (255,255,255,210)); c.ell([230,275,410,365], (255,255,255,190))
    c.line([(263,72),(263,430)], INK, 8); c.line([(96,250),(430,250)], INK, 8)
    c.rrect([78,420,448,452], 12, (196,124,78), INK, 6)
    # picture frame, crooked — collateral damage
    c.poly([(690,92),(930,128),(902,330),(662,292)], (255,250,232), INK, 9)
    c.poly([(712,130),(895,158),(878,298),(692,268)], (154,205,190))
    c.ell([760,175,855,265], (245,151,74), INK, 5)  # little fish portrait
    c.poly([(850,220),(905,185),(900,260)], (245,151,74), INK, 5); c.ell([782,202,796,216], INK)
    # floor + rug
    c.poly([(0,690),(1024,690),(1024,1024),(0,1024)], (190,122,76))
    for x in range(-200, 1200, 150): c.line([(x,1024),(x+260,690)], (164,98,58), 5)
    c.line([(0,690),(1024,690)], INK, 7)
    c.ell([70,735,960,1005], (184,72,76), INK, 7)
    c.ell([120,765,910,980], (222,112,96))
    c.ell([185,795,845,952], (244,190,130))
    for i in range(26):
        x=180+i*27; c.ell([x,812,x+12,824], (184,72,76,180))
    c.shadow([250,835,720,965], 80); c.shadow([600,820,985,950], 70)

    # overturned flowerpot, right foreground
    # soil spill first (rounded blob, not a slab)
    c.ell([580,845,965,970], (101,64,40), INK, 6)
    c.ell([620,830,820,915], (101,64,40))
    for x,y,r in [(660,905,17),(735,880,22),(820,905,15),(880,925,12),(705,932,12)]:
        c.ell([x-r,y-r*0.6,x+r,y+r*0.6], (76,45,28))
    # pot on its side (trapezoid rotated feel)
    c.poly([(700,760),(905,700),(950,835),(745,905)], (205,102,58), INK, 8)
    c.poly([(700,760),(905,700),(922,752),(718,818)], (226,126,72))
    c.ell([875,688,982,850], (160,72,42), INK, 8)       # rim opening
    c.ell([895,710,960,828], (92,54,34), INK, 5)        # dark soil inside
    c.arc([720,790,900,900], 15, 150, (160,72,42), 8)
    # plant escaping
    for ang,ln in [(-0.7,120),(-1.15,115),(-0.25,125),(0.15,95),(-1.6,95)]:
        leaf(c, 910, 760, ang, ln, (62,145,82) if ln%2 else (84,168,96))
    leaf(c, 640, 880, 2.8, 80); leaf(c, 800, 945, 0.2, 70, (84,168,96))
    # cracked shard
    c.poly([(560,930),(635,905),(650,955),(585,968)], (205,102,58), INK, 6)
    c.line([(600,918),(615,945)], INK, 4)

    # muddy paw-print trail: pot -> cat (the evidence)
    for x,y,s in [(640,955,0.95),(585,915,0.9),(640,865,0.85),(560,845,0.8),(500,885,0.75)]:
        paw(c,x,y,s)

    # ===== CAT: big, proud, innocent =====
    orange=(242,145,62); dark=(196,96,38); cream=(255,236,205)
    # tail curling around in a smooth arc, cream tip flicking up
    tail=[(310+225*math.cos(a), 845+105*math.sin(a)) for a in [math.radians(v) for v in range(160, 421, 13)]]
    c.line(tail, orange, 56)
    for i in (3,6,9):
        x,y=tail[i]; c.line([(x-16,y-18),(x+18,y+14)], dark, 13)
    tx,ty=tail[-1]; c.ell([tx-38,ty-34,tx+38,ty+34], cream, INK, 5)
    # haunches + body (sitting upright, chest out)
    c.ell([255,600,610,945], orange, INK, 8)
    c.ell([330,640,545,925], cream)
    # side haunch stripes
    for yy in [700,765,830]:
        c.arc([262,yy-45,420,yy+55], 95, 205, dark, 13)
        c.arc([470,yy-45,612,yy+55], -25, 85, dark, 13)
    # front legs straight, paws together (too neat)
    c.rrect([365,745,435,925], 32, orange, INK, 7)
    c.rrect([445,745,515,925], 32, orange, INK, 7)
    c.ell([350,895,450,950], cream, INK, 6); c.ell([435,895,535,950], cream, INK, 6)
    for x in [385,412,470,497]: c.line([(x,912),(x,936)], INK, 5)
    # one muddy paw still raised toward pot — caught mid-pose
    c.line([(555,700),(665,760),(720,800)], orange, 52)
    c.ell([688,765,772,845], cream, INK, 7)
    paw(c, 730, 808, 0.85, (101,64,40,255))
    # ears
    c.poly([(300,355),(320,205),(445,300)], orange, INK, 8)
    c.poly([(575,355),(560,205),(440,300)], orange, INK, 8)
    c.poly([(330,330),(340,250),(410,305)], (248,170,160))
    c.poly([(545,330),(540,250),(470,305)], (248,170,160))
    # head
    c.ell([275,285,605,625], orange, INK, 8)
    # forehead stripes
    for x in [385,440,495]: c.line([(x,300),(x-8,365)], dark, 14)
    c.line([(300,430),(365,445)], dark, 12); c.line([(580,430),(515,445)], dark, 12)
    # muzzle
    c.ell([365,470,520,600], cream)
    # HUGE innocent eyes, looking up-left away from mess
    for cx in [375,505]:
        c.ell([cx-52,385,cx+52,500], (255,255,255), INK, 6)
        c.ell([cx-34,398,cx+22,478], (64,150,96), INK, 4)
        c.ell([cx-20,410,cx+8,466], (30,25,25))
        c.ell([cx-14,416,cx+2,436], (255,255,255))
    # raised brows = fake innocence
    c.arc([315,350,435,420], 195, 330, INK, 8); c.arc([450,350,570,420], 210, 345, INK, 8)
    # nose + tiny smug mouth
    c.poly([(425,505),(460,505),(442,528)], (232,105,120), INK, 4)
    c.arc([398,512,445,552], 15, 150, INK, 6); c.arc([440,512,487,552], 30, 165, INK, 6)
    # whiskers
    for dy in [-18,0,18]:
        c.line([(370,515+dy),(255,500+dy*2)], (255,255,255), 5)
        c.line([(515,515+dy),(630,500+dy*2)], (255,255,255), 5)
    # soil smudge on cheek + leaf on head (evidence!)
    c.ell([520,520,565,552], (101,64,40,220)); c.ell([545,545,575,568], (101,64,40,200))
    leaf(c, 470, 292, -0.9, 78, (84,168,96))
    # halo of sunbeam innocence
    c.arc([300,215,585,330], 180, 360, (255,205,80,220), 12)
    # sparkle accents
    for x,y in [(185,520),(655,330),(905,470)]:
        c.poly([(x,y-26),(x+8,y-8),(x+26,y),(x+8,y+8),(x,y+26),(x-8,y+8),(x-26,y),(x-8,y-8)], (255,205,80), INK, 3)
    # dust motes
    for _ in range(60):
        x,y=random.randint(30,994),random.randint(30,660); r=random.randint(2,5)
        c.ell([x-r,y-r,x+r,y+r], (255,255,255,90))

    out = c.im.resize((W,W), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", optimize=True)

if __name__ == "__main__":
    main()
