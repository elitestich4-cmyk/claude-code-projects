#!/usr/bin/env python3
"""Super Amal Sev Samosa Rs5 - 3 vertical reel samples (1080x1920, 12s, silent).
Slides built with Pillow from the user's poster, slow zoom via frame piping to ffmpeg.
"""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

POSTER = "/home/user/workspace/super-amal-reels-input/f0281762-a713-42a9-a646-6719df3c7d0c.jpeg"
OUTDIR = "/home/user/workspace/super-amal-reels-output"
os.makedirs(OUTDIR, exist_ok=True)

W, H = 1080, 1920
SS = 2  # supersample for smooth zoom
FPS = 30
SLIDE_SEC = 3

def font(size):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

F_PILL = font(34); F_HOOK = font(92); F_HOOK2 = font(92)
F_SUB = font(44); F_CHIP = font(40); F_CTA = font(52); F_CTA2 = font(38); F_FOOT = font(30)

poster = Image.open(POSTER).convert("RGB")
PW, PH = poster.size

def cover_crop(region, tw, th):
    x0, y0, x1, y1 = region
    box = (int(x0*PW), int(y0*PH), int(x1*PW), int(y1*PH))
    img = poster.crop(box)
    return ImageOps.fit(img, (tw, th), Image.LANCZOS)

def gradient(w, h, top, bot):
    base = Image.new("RGB", (1, h))
    px = base.load()
    for y in range(h):
        t = y / max(h-1, 1)
        px[0, y] = tuple(int(top[i] + (bot[i]-top[i])*t) for i in range(3))
    return base.resize((w, h))

def center_text(draw, y, text, fnt, fill, stroke_width=0, stroke_fill=None):
    bbox = draw.textbbox((0, 0), text, font=fnt, stroke_width=stroke_width)
    tw = bbox[2]-bbox[0]
    draw.text(((W-tw)//2 - bbox[0], y), text, font=fnt, fill=fill,
              stroke_width=stroke_width, stroke_fill=stroke_fill)
    return bbox[3]-bbox[1]

def pill(draw, cx, cy, text, fnt, bg, fg):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    pad_x, pad_y = 34, 16
    x0, y0 = cx-tw//2-pad_x, cy-th//2-pad_y
    x1, y1 = cx+tw//2+pad_x, cy+th//2+pad_y
    draw.rounded_rectangle([x0, y0, x1, y1], radius=(y1-y0)//2, fill=bg)
    draw.text((cx-tw//2-bbox[0], cy-th//2-bbox[1]), text, font=fnt, fill=fg)
    return y1-y0

PURPLE_TOP = (46, 6, 66); PURPLE_BOT = (88, 16, 108)
YELLOW = (255, 214, 0); WHITE = (255, 255, 255); RED = (214, 0, 0)
DARK = (43, 4, 58)

REGIONS = {
    "full": (0.0, 0.0, 1.0, 1.0),
    "pack": (0.52, 0.09, 0.99, 0.76),
    "pack_kid": (0.58, 0.28, 1.0, 0.80),
    "bowl": (0.30, 0.60, 0.88, 1.0),
    "corn": (0.02, 0.44, 0.52, 0.78),
    "logo": (0.0, 0.0, 0.56, 0.58),
}

def make_slide(hook, sub, region, chips, cta, cta_sub, last=False):
    img = gradient(W, H, PURPLE_TOP, PURPLE_BOT)
    d = ImageDraw.Draw(img)
    # brand pill
    pill(d, W//2, 78, "SUPER AMAL  •  SEV SAMOSA", F_PILL, YELLOW, DARK)
    # hook lines
    y = 140
    for text, col in hook:
        size = 92
        fnt = font(size)
        while size > 44:
            bb = d.textbbox((0, 0), text, font=fnt, stroke_width=3)
            if bb[2]-bb[0] <= W-190:
                break
            size -= 6
            fnt = font(size)
        h = center_text(d, y, text, fnt, col, stroke_width=3, stroke_fill=(20, 2, 28))
        y += h + 14
    # sub line
    center_text(d, y+4, sub, F_SUB, WHITE, stroke_width=2, stroke_fill=(20, 2, 28))
    # image card
    ix0, iy0, ix1, iy1 = 70, 470, W-70, 1420
    card = cover_crop(REGIONS[region], ix1-ix0, iy1-iy0)
    mask = Image.new("L", card.size, 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, card.width-1, card.height-1], radius=36, fill=255)
    img.paste(card, (ix0, iy0), mask)
    d.rounded_rectangle([ix0, iy0, ix1, iy1], radius=36, outline=YELLOW, width=6)
    # chips row
    cy = 1500
    total_w = 0; widths = []
    for c in chips:
        bb = d.textbbox((0, 0), "✓  " + c, font=F_CHIP)
        wch = (bb[2]-bb[0]) + 56
        widths.append(wch); total_w += wch
    total_w += 20*(len(chips)-1)
    x = (W-total_w)//2
    for c, wch in zip(chips, widths):
        d.rounded_rectangle([x, cy-32, x+wch, cy+32], radius=32, fill=WHITE)
        d.text((x+28, cy-20), "✓", font=F_CHIP, fill=RED)
        bb = d.textbbox((0, 0), c, font=F_CHIP)
        d.text((x+28+34, cy-22), c, font=F_CHIP, fill=DARK)
        x += wch + 20
    # CTA band
    d.rounded_rectangle([70, 1600, W-70, 1770], radius=28, fill=RED)
    center_text(d, 1636, cta, F_CTA, WHITE, stroke_width=2, stroke_fill=(120, 0, 0))
    center_text(d, 1712, cta_sub, F_CTA2, (255, 235, 160))
    if last:
        center_text(d, 1830, "Demo sample  •  Vyomrix Digital", F_FOOT, (220, 190, 235))
    return img

REELS = [
    ("01-launch-double-crunch.mp4", [
        ([("NAYA SNACK!", YELLOW), ("DOUBLE CRUNCH", WHITE)], "Har bite mein sev + mini samosa", "full",
         ["Baked, not fried", "Enriched with corn"], "Paas wali dukaan par milega"),
        ([("SIRF Rs 5", YELLOW)], "Bina soche uthao, counter se", "pack",
         ["Sirf Rs 5", "Kids' favourite"], "Impulse pack, turant bikega"),
        ([("BAKED • NOT FRIED", WHITE)], "Halka crunch, corn ki goodness", "bowl",
         ["Baked, not fried", "Enriched with corn"], "Sehat wala crunch"),
        ([("AAJ HI TRY KARO", YELLOW)], "Super Amal Sev Samosa", "logo",
         ["Double Crunch", "Sirf Rs 5"], "Super Amal Sev Samosa — Rs 5"),
    ]),
    ("02-chai-time-crunch.mp4", [
        ([("CHAI BAN GAYI?", WHITE), ("SNACK MISSING?", YELLOW)], "Shaam ki chai ka perfect saathi", "bowl",
         ["Chai-time hero", "Sirf Rs 5"], "Chai ke saath try karo"),
        ([("SEV SAMOSA", WHITE), ("KHOL DO", YELLOW)], "Ek pack, poora mood fresh", "pack",
         ["Double Crunch", "Baked, not fried"], "Ek pack kholo"),
        ([("DOUBLE CRUNCH", YELLOW)], "Sev bhi, mini samosa bhi", "full",
         ["Sev + mini samosa", "Enriched with corn"], "Har bite mein crunch"),
        ([("CHAI + CRUNCH", WHITE)], "Sirf Rs 5 mein", "logo",
         ["Chai-time hero", "Sirf Rs 5"], "Shaam ki chai, Super Amal ke saath"),
    ]),
    ("03-kids-counter-rs5.mp4", [
        ([("MUMMY, WOH WALA!", YELLOW), ("Rs 5 WALA", WHITE)], "Bachcho ka favourite snack", "pack_kid",
         ["Kids' favourite", "Sirf Rs 5"], "School ke baad wala snack"),
        ([("DOUBLE CRUNCH", WHITE)], "Sev + mini samosa ek saath", "bowl",
         ["Double Crunch", "Baked, not fried"], "Ek saath do maza"),
        ([("BAKED • NOT FRIED", YELLOW)], "Roz ke snack ke liye sahi", "corn",
         ["Enriched with corn", "Baked, not fried"], "Halka, crunchy, sahi"),
        ([("COUNTER PAR MILEGA", WHITE)], "Super Amal Sev Samosa", "full",
         ["Sirf Rs 5", "Kids' favourite"], "Dukaan ke counter se uthao"),
    ]),
]

def render(fname, slides):
    out = os.path.join(OUTDIR, fname)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-preset", "medium", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    n = len(slides)
    for idx, (hook, sub, region, chips, cta) in enumerate(slides):
        slide = make_slide(hook, sub, region, chips, cta, "Super Amal Sev Samosa  •  Sirf Rs 5",
                           last=(idx == n-1))
        big = slide.resize((W*SS, H*SS), Image.LANCZOS)
        frames = SLIDE_SEC * FPS
        zoom_in = (idx % 2 == 0)
        cx, cy = W*SS//2, int(H*SS*0.51)
        for f in range(frames):
            t = f / max(frames-1, 1)
            zoom = 1.0 + 0.06*t if zoom_in else 1.06 - 0.06*t
            cw = int(W*SS/zoom); ch = int(H*SS/zoom)
            x0 = min(max(cx-cw//2, 0), W*SS-cw); y0 = min(max(cy-ch//2, 0), H*SS-ch)
            frame = big.crop((x0, y0, x0+cw, y0+ch)).resize((W, H), Image.LANCZOS)
            proc.stdin.write(frame.tobytes())
        print(f"{fname} slide {idx+1}/{n} done", flush=True)
    proc.stdin.close(); proc.wait()
    print("WROTE", out, os.path.getsize(out), flush=True)

if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for fname, slides in REELS:
        if only and only not in fname:
            continue
        render(fname, slides)
    print("ALL DONE")
