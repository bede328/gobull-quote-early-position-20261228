"""Draw the GoBull waitlist quote card (1600x900) with PIL only."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
BG = (7, 26, 18)
PANEL = (11, 43, 29)
GREEN = (46, 230, 140)
GOLD = (255, 196, 64)
WHITE = (245, 250, 247)
MUTED = (168, 205, 185)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# soft panel + grid
d.rounded_rectangle([60, 60, W - 60, H - 60], radius=48, fill=PANEL)
for gx in range(140, W - 100, 120):
    d.line([(gx, 110), (gx, H - 110)], fill=(16, 58, 39), width=2)
for gy in range(140, H - 100, 120):
    d.line([(110, gy), (W - 110, gy)], fill=(16, 58, 39), width=2)

# rising chart polyline with arrow head
pts = [(180, 700), (420, 640), (610, 665), (830, 520), (1030, 545), (1280, 360)]
d.line(pts, fill=GREEN, width=16, joint="curve")
for x, y in pts:
    d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=BG, outline=GREEN, width=8)
d.polygon([(1245, 318), (1330, 330), (1262, 402)], fill=GOLD)

# bull horns: two thick arcs sweeping out sideways from a head circle
cx, cy = 1300, 215
d.arc([cx - 215, cy - 105, cx - 35, cy + 75], start=105, end=265, fill=GOLD, width=30)
d.arc([cx + 35, cy - 105, cx + 215, cy + 75], start=275, end=75, fill=GOLD, width=30)
d.ellipse([cx - 78, cy - 70, cx + 78, cy + 95], fill=(16, 58, 39), outline=GOLD, width=8)
d.ellipse([cx - 42, cy - 8, cx - 16, cy + 18], fill=WHITE)
d.ellipse([cx + 16, cy - 8, cx + 42, cy + 18], fill=WHITE)
d.arc([cx - 45, cy + 18, cx + 45, cy + 78], start=15, end=165, fill=GOLD, width=9)

# queue dots along the bottom: small figures waiting, first one gold
for i in range(7):
    x = 210 + i * 95
    col = GOLD if i == 0 else MUTED
    d.ellipse([x - 20, 752, x + 20, 792], fill=col)
    d.rounded_rectangle([x - 26, 798, x + 26, 842], radius=14, fill=col)

bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
reg = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
d.text((150, 150), "EARLY IS A", font=ImageFont.truetype(bold, 118), fill=WHITE)
d.text((150, 278), "POSITION TOO", font=ImageFont.truetype(bold, 118), fill=GREEN)
d.text((154, 432), "Join the waitlist before launch day.", font=ImageFont.truetype(reg, 46), fill=MUTED)
d.text((154, 496), "gobull.ai", font=ImageFont.truetype(bold, 58), fill=GOLD)

img.save("gobull-card.png")
print("wrote gobull-card.png", img.size)
