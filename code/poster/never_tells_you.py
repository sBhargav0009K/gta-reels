"""'12 things GTA 6 never tells you' cheat-sheet post (1080x1350), inspired by single-image tip grids.
Every tip is fact-checked (see TIPS sources below and REEL_LOG.md). Official GTA VI screenshots, no Rockstar logos.
Usage: python3 code/poster/never_tells_you.py posts/p002"""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SHOTS = os.environ.get("SHOTS", "/home/claude/shots_dl/x")
OUT = sys.argv[1] if len(sys.argv) > 1 else "posts/p002"
W, H = 1080, 1350
INK = (12, 8, 20)
PINK, YEL, TEAL, WHITE, GREY = (255, 46, 136), (255, 214, 60), (46, 230, 214), (255, 255, 255), (196, 188, 210)
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
IF = "/usr/share/fonts/opentype/inter/"

# title, how-to, screenshot, crop-x, crop-y
# Sources: cash/BuckMe/Family Savings (PowerPyx, GTABoom, 6estrellas, GameBrief in-game Help screen, Nov 2026);
# Heat clothing clue (GamesRadar 9 Oct 2026); takedown (NerdsChalk; NoobFeed 19 Nov); line of sight (PPE.pl);
# Criminal Profile non-lethal (PC Gamer, GameSpot, Nov 2026); animal log + Study (GTA Culture, Output Lag 26 Nov);
# clean shot + pets on record (PC Gamer, Eurogamer via GTA Culture); house projects before Lucia (PlayNews 18 Nov);
# jet-ski dog (Insider Gaming, GamesFuze 19-22 Nov); JoyStation games (Kotaku 19 Nov, Rob Nelson).
TIPS = [
    ("BANK YOUR CASH", "Wasted or busted? You lose all the cash you carry.", "Boobie_Ike_01", 0.6, 0.55),
    ("SAVINGS ARE LOCKED", "Money in Family Savings never comes back out.", "Vice_City_10", 0.45, 0.4),
    ("SWAP YOUR SHIRT", "A new outfit drops the clothing Heat clue.", "Lucia_Caminos_09", 0.5, 0.35),
    ("SILENT TAKEDOWN", "Crouch, get behind a guard, R2 at Grab, tap Square.", "Jason_Duval_07", 0.5, 0.35),
    ("BREAK LINE OF SIGHT", "Detection meter rising? Get out of view fast.", "Lucia_Caminos_04", 0.35, 0.35),
    ("STAY PROFESSIONAL", "Knock out, don't kill. Your profile stays clean.", "Jason_and_Lucia_12", 0.5, 0.35),
    ("LOG EVERY ANIMAL", "Binoculars, zoom in, hold R1 when Study pops up.", "Leonida_Keys_06", 0.7, 0.4),
    ("ONE CLEAN SHOT", "A pristine hunt sells for more money.", "Mount_Kalaga_National_Park_05", 0.7, 0.5),
    ("NEVER HURT PETS", "Hunting is fine. Hurting pets goes on your record.", "Vice_City_19", 0.3, 0.4),
    ("FIX THE HOUSE FIRST", "Do Jason's house projects before you pick up Lucia.", "Leonida_Keys_03", 0.4, 0.4),
    ("WAIT FOR THE DOG", "Swim off a boat in Gambit Bay and wait. A jet-ski dog comes.", "Leonida_Keys_05", 0.5, 0.5),
    ("PLAY THE JOYSTATION", "Jason's home console has real games to play.", "Vice_City_13", 0.5, 0.4),
]


def font(path, s):
    return ImageFont.truetype(path, s)


def inter(s, w="Bold"):
    return font(IF + f"Inter-{w}.otf", s)


def shot(name):
    m = glob.glob(os.path.join(SHOTS, "**", name + ".jpg"), recursive=True)
    if not m:
        sys.exit(f"missing screenshot {name}")
    return Image.open(m[0]).convert("RGB")


def cover(im, w, h, fx=0.5, fy=0.5):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = int((im.width - w) * fx); y = int((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def main():
    os.makedirs(OUT, exist_ok=True)
    bg = cover(shot("Vice_City_17"), W, H).filter(ImageFilter.GaussianBlur(18))
    bg = Image.blend(bg, Image.new("RGB", (W, H), INK), 0.72)
    img = bg.copy(); d = ImageDraw.Draw(img)
    # header
    d.rounded_rectangle([60, 46, 300, 92], 12, fill=PINK)
    d.text((180, 69), "TRY THIS IN GTA 6", font=inter(22, "ExtraBold"), fill=WHITE, anchor="mm")
    d.text((W - 60, 69), "SAVE THIS POST", font=inter(22, "ExtraBold"), fill=YEL, anchor="rm")
    t1 = font(ANTON, 104)
    d.text((W / 2, 112), "12 THINGS", font=t1, fill=WHITE, anchor="mt", stroke_width=4, stroke_fill=INK)
    tw = d.textlength("12 THINGS ", font=t1)
    d.text((W / 2, 112), "12 THINGS", font=t1, fill=WHITE, anchor="mt")
    t2 = font(ANTON, 76)
    line2 = "GTA 6 NEVER TELLS YOU"
    w2 = d.textlength(line2, font=t2)
    d.rounded_rectangle([W / 2 - w2 / 2 - 28, 236, W / 2 + w2 / 2 + 28, 336], 22, fill=YEL)
    d.text((W / 2, 286), line2, font=t2, fill=INK, anchor="mm")
    # grid 3 x 4
    cols, rows, gx, gy = 3, 4, 18, 18
    x0, y0, x1, y1 = 48, 366, W - 48, 1248
    cw = (x1 - x0 - gx * (cols - 1)) / cols
    ch = (y1 - y0 - gy * (rows - 1)) / rows
    tf, bf, nf = font(ANTON, 34), inter(19, "SemiBold"), font(ANTON, 30)
    for i, (title, body, im, fx, fy) in enumerate(TIPS):
        c, r = i % cols, i // cols
        cx, cy = int(x0 + c * (cw + gx)), int(y0 + r * (ch + gy))
        cwi, chi = int(cw), int(ch)
        card = Image.new("RGB", (cwi, chi), (26, 18, 40))
        ph = 86
        card.paste(cover(shot(im), cwi, ph, fx, fy), (0, 0))
        cd = ImageDraw.Draw(card)
        cd.rectangle([0, ph - 4, cwi, ph], fill=PINK)
        cd.rounded_rectangle([10, 10, 58, 52], 10, fill=YEL)
        cd.text((34, 31), str(i + 1), font=nf, fill=INK, anchor="mm")
        ty = ph + 10
        tsize = 34
        while d.textlength(title, font=font(ANTON, tsize)) > cwi - 24:
            tsize -= 2
        cd.text((cwi / 2, ty), title, font=font(ANTON, tsize), fill=WHITE, anchor="mt")
        lines = wrap(cd, body, bf, cwi - 26)
        by = ty + 48
        for ln in lines[:3]:
            cd.text((cwi / 2, by), ln, font=bf, fill=GREY, anchor="mt")
            by += 25
        if len(lines) > 3:
            sys.exit(f"tip {i+1} body too long")
        mask = Image.new("L", (cwi, chi), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, cwi - 1, chi - 1], 18, fill=255)
        img.paste(card, (cx, cy), mask)
        d.rounded_rectangle([cx, cy, cx + cwi - 1, cy + chi - 1], 18, outline=(90, 60, 120), width=2)
    # footer
    d.text((W / 2, 1272), "Send this to the friend who just started GTA 6", font=inter(26, "ExtraBold"), fill=WHITE, anchor="mt")
    d.text((W / 2, 1312), "Found by players and guides, Nov 2026 · Screenshots: Rockstar Games · @gtafinityverse",
           font=inter(17, "Medium"), fill=GREY, anchor="mt")
    img.save(os.path.join(OUT, "post.jpg"), quality=93)
    print(os.path.join(OUT, "post.jpg"))


if __name__ == "__main__":
    main()
