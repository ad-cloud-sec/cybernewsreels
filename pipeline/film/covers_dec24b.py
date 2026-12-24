# Cover for reel 73: full painted frame, headline above the hat, tag strip under the couple. Usage: python3 covers_dec24b.py <clean frame>
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
im = Image.open(sys.argv[1]).convert("RGB"); im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.1)).enhance(1.15)
O = "../../reels/2026-12-24/covers/73_ai_wedding_photos_released"; INK, W, Y = (32, 14, 44), (255, 244, 220), (255, 207, 90)
F = lambda s: ImageFont.truetype("Anton-Regular.ttf", s)
def shade(i, box, a0, a1, vert=True):
    m = Image.linear_gradient("L").resize((box[2] - box[0], box[3] - box[1])) if vert else Image.linear_gradient("L").rotate(90).resize((box[2] - box[0], box[3] - box[1]))
    i.paste(Image.new("RGB", m.size, INK), box[:2], m.point(lambda v: int(a0 + (a1 - a0) * v / 255)))
def tx(d, x, y, s, w, c, an="mm"):
    z = 400
    while d.textlength(s, font=F(z)) > w: z -= 2
    d.text((x, y + z * .045), s, font=F(z), fill=INK, anchor=an, stroke_width=max(6, z // 16), stroke_fill=INK); d.text((x, y), s, font=F(z), fill=c, anchor=an)
def strip(i, x, y, s, z, ang):
    f = F(z); w = int(f.getlength(s)) + 70; t = Image.new("RGBA", (w, int(z * 1.55)), Y + (255,)); ImageDraw.Draw(t).text((w / 2, z * .76), s, font=f, fill=INK, anchor="mm"); t = t.rotate(ang, expand=True, resample=Image.BICUBIC); i.paste(t, (int(x - t.width / 2), int(y - t.height / 2)), t)
c = im.copy(); shade(c, (0, 0, 1080, 760), 215, 0); d = ImageDraw.Draw(c)
tx(d, 540, 350, "AI WEDDING", 800, W); tx(d, 540, 540, "PHOTOS", 560, Y); strip(c, 540, 1440, "NO HUMAN TOOK THEM", 92, 3)
d.text((540, 1590), "AD | CYBER NEWS", font=F(44), fill=W, anchor="mm", stroke_width=4, stroke_fill=INK); c.save(O + ".jpg", quality=93)
y = Image.new("RGB", (1280, 720), INK); y.paste(im.crop((150, 600, 850, 1388)).resize((640, 720)), (640, 0))
g = Image.linear_gradient("L").rotate(90).resize((130, 720)).point(lambda v: v); g = g if g.getpixel((0, 0)) > 128 else g.transpose(Image.FLIP_LEFT_RIGHT); y.paste(Image.new("RGB", (130, 720), INK), (640, 0), g)
d = ImageDraw.Draw(y); tx(d, 50, 190, "AI WEDDING", 570, W, "lm"); tx(d, 50, 390, "PHOTOS", 470, Y, "lm"); strip(y, 300, 580, "NO HUMAN TOOK THEM", 56, 2); y.save(O + "_yt.jpg", quality=93)
