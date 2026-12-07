#!/usr/bin/env python3
"""Generate 'Astral Age: Star Magic' pilot video (v1).

Original procedural vertical video: a hooded traveller (teal hood, gold
trim, magenta scarf, crystal staff) journeys across nebula deserts,
chrome pyramids, a crystal grove, a glowing sigil, a star portal, a
chrome star-whale, an aurora ridge, and returns in the finale.
All visuals drawn with Pillow; all audio synthesized with math/wave.
Output: video.mp4 (540x960, 12fps, 60s) next to this file.
"""
import math, random, struct, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS, DUR = 540, 960, 12, 60
N = FPS * DUR
HERE = Path(__file__).resolve().parent
random.seed(1986)

STARS = [(random.random(), random.random() * 0.75, random.random()) for _ in range(170)]
TEAL = (14, 124, 134); GOLD = (240, 193, 75); MAGENTA = (214, 51, 132)
PURPLE = (58, 32, 110); CYAN = (80, 227, 255); PINK = (255, 120, 200)

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def sky(top, bot):
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        c = lerp(top, bot, y / H)
        for x in range(0, W, 4):
            for dx in range(4):
                if x + dx < W: px[x + dx, y] = c
    return img

def add_stars(d, alpha=1.0, tw=0.0):
    for sx, sy, sb in STARS:
        r = 1 + sb * 2
        b = int((120 + 135 * sb) * alpha * (0.7 + 0.3 * math.sin(tw * 3 + sb * 20)))
        d.ellipse([sx * W - r, sy * H - r, sx * W + r, sy * H + r], fill=(b, b, min(255, b + 20)))

def nebula(img, cx, cy, rad, col, alpha=90):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for r in range(rad, 0, -18):
        a = int(alpha * (1 - r / rad) + 8)
        od.ellipse([cx - r, cy - int(r * 0.6), cx + r, cy + int(r * 0.6)], fill=col + (a,))
    ov = ov.filter(ImageFilter.GaussianBlur(28))
    img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"), (0, 0))
    return img

def traveller(d, cx, base, s, glow=0.0):
    """Hooded traveller: teal hood, gold trim, magenta scarf, purple robe, crystal staff."""
    # robe
    d.polygon([(cx - 52*s, base), (cx - 30*s, base - 150*s), (cx + 30*s, base - 150*s), (cx + 52*s, base)], fill=PURPLE)
    d.polygon([(cx - 30*s, base - 150*s), (cx + 30*s, base - 150*s), (cx + 38*s, base - 60*s), (cx - 38*s, base - 60*s)], fill=lerp(PURPLE, TEAL, 0.25))
    # scarf
    d.polygon([(cx - 26*s, base - 148*s), (cx + 26*s, base - 148*s), (cx + 20*s, base - 118*s), (cx - 20*s, base - 118*s)], fill=MAGENTA)
    d.polygon([(cx + 14*s, base - 120*s), (cx + 34*s, base - 118*s), (cx + 40*s, base - 70*s), (cx + 20*s, base - 78*s)], fill=MAGENTA)
    # hood + face shadow
    d.ellipse([cx - 34*s, base - 235*s, cx + 34*s, base - 140*s], fill=TEAL)
    d.ellipse([cx - 24*s, base - 215*s, cx + 24*s, base - 148*s], fill=(16, 10, 34))
    d.arc([cx - 34*s, base - 235*s, cx + 34*s, base - 140*s], 180, 360, fill=GOLD, width=max(2, int(4*s)))
    # glowing eyes
    for ex in (-10, 10):
        d.ellipse([cx + (ex-3)*s, base - 182*s, cx + (ex+3)*s, base - 176*s], fill=CYAN)
    # gold star emblem on the chest (the traveller's memorable mark)
    ex_, ey_ = cx, base - 108*s; er = 11*s
    d.polygon([(ex_, ey_-er), (ex_+er*0.3, ey_-er*0.3), (ex_+er, ey_), (ex_+er*0.3, ey_+er*0.3),
               (ex_, ey_+er), (ex_-er*0.3, ey_+er*0.3), (ex_-er, ey_), (ex_-er*0.3, ey_-er*0.3)], fill=GOLD)
    # staff
    sx = cx + 62*s
    d.line([sx, base, sx, base - 260*s], fill=(120, 84, 40), width=max(2, int(5*s)))
    cr = (10 + glow * 6) * s
    d.polygon([(sx, base - 260*s - cr*1.6), (sx + cr, base - 260*s), (sx, base - 260*s + cr*1.6), (sx - cr, base - 260*s)], fill=CYAN)
    if glow > 0.1:
        d.ellipse([sx - cr*2.2, base - 260*s - cr*2.2, sx + cr*2.2, base - 260*s + cr*2.2], outline=(150, 240, 255))

def ground(d, y, col, col2):
    d.rectangle([0, y, W, H], fill=col)
    for i in range(26):
        x = (i * 97) % W; yy = y + (i * 53) % (H - y - 8)
        d.ellipse([x, yy, x + 5, yy + 3], fill=col2)

def crystal(d, cx, base, h, col=CYAN):
    wdt = h * 0.22
    d.polygon([(cx, base - h), (cx + wdt, base - h*0.35), (cx + wdt*0.7, base), (cx - wdt*0.7, base), (cx - wdt, base - h*0.35)], fill=col)
    d.polygon([(cx, base - h), (cx, base), (cx - wdt*0.7, base), (cx - wdt, base - h*0.35)], fill=lerp(col, (255,255,255), 0.35))

def scene(idx, t, ph):
    """ph: 0..1 progress inside scene."""
    if idx == 0:  # Opening: huge traveller, nebula, title glow ring
        img = sky((24, 8, 62), (96, 24, 110)); img = nebula(img, 140, 240, 200, (150, 60, 200)); img = nebula(img, 420, 160, 160, (40, 160, 220))
        d = ImageDraw.Draw(img); add_stars(d, tw=t)
        d.ellipse([70, 90, 470, 490], outline=GOLD, width=5); d.ellipse([95, 115, 445, 465], outline=MAGENTA, width=3)
        ground(d, 800, (30, 16, 58), (70, 50, 110))
        traveller(d, 270, 880, 1.9, glow=0.4 + 0.3*math.sin(t*2))
        return img
    if idx == 1:  # Nebula desert + chrome pyramids, traveller walks
        img = sky((30, 10, 70), (200, 90, 60)); img = nebula(img, 430, 200, 170, (255, 140, 80))
        d = ImageDraw.Draw(img); add_stars(d, 0.7, t)
        d.ellipse([390, 90, 500, 200], fill=(255, 190, 90))
        ground(d, 620, (120, 62, 52), (170, 100, 70))
        for dx_ in range(0, W, 90):  # dune shading
            d.ellipse([dx_-40, 660 + (dx_*7) % 160, dx_+130, 760 + (dx_*7) % 160], outline=(150, 84, 62), width=3)
        for px_, ps in [(70, 200), (330, 150), (450, 260)]:
            d.polygon([(px_, 620), (px_+ps//2, 620-ps), (px_+ps, 620)], fill=(170, 180, 200))
            d.polygon([(px_+ps//2, 620-ps), (px_+ps, 620), (px_+ps//2, 620)], fill=(210, 220, 235))
        traveller(d, 150 + ph*180, 830 + math.sin(t*6)*4, 1.05, glow=0.3)
        return img
    if idx == 2:  # Crystal grove
        img = sky((8, 30, 66), (16, 90, 100)); img = nebula(img, 270, 260, 220, (40, 200, 220))
        d = ImageDraw.Draw(img); add_stars(d, tw=t)
        ground(d, 700, (10, 44, 54), (30, 90, 100))
        for cx_, ch in [(60, 300), (130, 200), (420, 340), (490, 220), (350, 150)]:
            crystal(d, cx_, 720, ch)
        crystal(d, 270, 730, 420, (160, 245, 255))
        traveller(d, 270, 880, 1.0, glow=0.8)
        return img
    if idx == 3:  # Sigil circle activation
        img = sky((20, 6, 48), (70, 16, 96)); img = nebula(img, 270, 300, 240, (190, 60, 220))
        d = ImageDraw.Draw(img); add_stars(d, tw=t)
        ground(d, 680, (26, 12, 52), (60, 40, 100))
        cx, cy, R = 270, 560, 190
        for k, rr in enumerate([R, R*0.78, R*0.5]):
            d.ellipse([cx-rr, cy-rr*0.42, cx+rr, cy+rr*0.42], outline=GOLD if k!=1 else CYAN, width=5)
        for a in range(12):
            ang = a*math.pi/6 + ph*0.6
            x, y = cx+math.cos(ang)*R*0.88, cy+math.sin(ang)*R*0.37
            d.polygon([(x, y-13), (x+9, y+9), (x-9, y+9)], fill=PINK if a%2 else CYAN)
        d.line([cx, 300, cx, cy], fill=(170, 240, 255), width=4)
        traveller(d, 270, 800, 1.15, glow=1.0)
        return img
    if idx == 4:  # Portal vortex
        img = sky((10, 4, 40), (60, 10, 90))
        d = ImageDraw.Draw(img); add_stars(d, tw=t)
        cx, cy = 270, 400
        for r in range(260, 20, -22):
            col = lerp((40, 200, 255), (255, 90, 200), r/260)
            d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=col, width=7)
        d.ellipse([cx-55, cy-55, cx+55, cy+55], fill=(235, 250, 255))
        for fx, fy, fs in [(52, 640, 90), (452, 620, 120), (70, 180, 60)]:
            crystal(d, fx, fy, fs, (160, 245, 255) if fs != 120 else PINK)
        ground(d, 760, (22, 10, 46), (55, 35, 95))
        traveller(d, 270, 900, 1.2, glow=1.0)
        return img
    if idx == 5:  # Chrome star-whale flight
        img = sky((16, 20, 84), (120, 40, 140)); img = nebula(img, 150, 300, 200, (90, 90, 255)); img = nebula(img, 430, 560, 170, (255, 90, 180))
        d = ImageDraw.Draw(img); add_stars(d, tw=t)
        wy = 330 + math.sin(t*1.5)*22
        d.ellipse([70, wy, 470, wy+130], fill=(185, 200, 220))  # body
        d.polygon([(440, wy+30), (520, wy-30), (520, wy+110), (440, wy+95)], fill=(150, 165, 195))  # tail
        d.polygon([(180, wy+110), (240, wy+185), (290, wy+105)], fill=(150, 165, 195))  # fin
        d.ellipse([110, wy+42, 128, wy+60], fill=(20, 20, 40))
        d.ellipse([104, wy+36, 134, wy+66], outline=CYAN, width=3)
        for i in range(6):
            d.arc([90+i*55, wy+16, 150+i*55, wy+80], 200, 320, fill=GOLD, width=3)
        d.line([80, wy+96, 440, wy+96], fill=(235, 245, 255), width=4)  # chrome belly shine
        for i in range(9):  # sparkle trail behind the whale
            tx_, ty_ = 30 + i*16, wy + 150 + (i*i*7) % 90
            d.polygon([(tx_, ty_-8), (tx_+3, ty_-3), (tx_+8, ty_), (tx_+3, ty_+3), (tx_, ty_+8), (tx_-3, ty_+3), (tx_-8, ty_), (tx_-3, ty_-3)], fill=(170, 240, 255))
        ground(d, 820, (28, 18, 64), (66, 48, 108))
        traveller(d, 270, 935, 1.0, glow=0.6)
        return img
    if idx == 6:  # Aurora ridge, traveller raises staff
        img = sky((8, 16, 58), (24, 70, 90))
        d = ImageDraw.Draw(img); add_stars(d, tw=t)
        for k, col in enumerate([(60, 255, 170), (80, 200, 255), (220, 110, 255)]):
            pts = [(x, 150 + k*55 + 45*math.sin(x/90 + t + k)) for x in range(0, W+20, 20)]
            d.line(pts, fill=col, width=16)
        d.polygon([(0, 960), (0, 700), (180, 610), (330, 720), (540, 640), (540, 960)], fill=(18, 26, 54))
        traveller(d, 270, 800, 1.35, glow=1.0)
        for a in range(8):
            ang = a*math.pi/4 + t*0.8; sx, sy = 270+62*1.35, 800-260*1.35
            d.line([sx, sy, sx+math.cos(ang)*36, sy+math.sin(ang)*36], fill=(170, 240, 255), width=3)
        return img
    # Finale: return framing, sunrise portal behind traveller
    img = sky((40, 12, 76), (255, 140, 80)); img = nebula(img, 270, 330, 250, (255, 180, 90))
    d = ImageDraw.Draw(img); add_stars(d, 0.6, t)
    d.ellipse([90, 130, 450, 490], fill=(255, 214, 120)); d.ellipse([115, 155, 425, 465], fill=(255, 170, 90))
    d.ellipse([140, 180, 400, 440], outline=(255, 255, 240), width=5)
    ground(d, 800, (36, 18, 60), (80, 55, 115))
    crystal(d, 70, 810, 150, (160, 245, 255)); crystal(d, 480, 810, 190, PINK)
    traveller(d, 270, 880, 1.9, glow=1.0)
    return img

def synth_audio(path):
    sr = 22050; chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [196.0, 246.94, 293.66], [164.81, 196.0, 246.94]]
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        for n in range(sr * DUR):
            tt = n / sr; ch = chords[int(tt // 7.5) % 4]
            v = sum(math.sin(2*math.pi*f*tt) * 0.16 + math.sin(2*math.pi*f*2*tt)*0.04 for f in ch)
            v *= 0.75 + 0.25 * math.sin(2*math.pi*0.12*tt)
            v *= min(1.0, tt/1.5, (DUR-tt)/2.0 + 0.2)
            wf.writeframes(struct.pack("<h", int(max(-1, min(1, v)) * 30000)))

def main():
    frames = HERE / "frames"; frames.mkdir(exist_ok=True)
    for i in range(N):
        t = i / FPS; idx = min(7, int(t // 7.5)); ph = (t - idx*7.5) / 7.5
        scene(idx, t, ph).save(frames / f"f{i:04d}.png")
        if i % 120 == 0: print(f"frame {i}/{N}", flush=True)
    synth_audio(HERE / "pad.wav")
    print("frames done")

if __name__ == "__main__":
    main()
