import os, random, zlib, struct, math

# Pure-stdlib PNG canvas: shapes only, no image libraries.
class C:
    def __init__(s, w=960, h=720, bg=(245, 240, 230)):
        s.w, s.h = w, h
        s.p = bytearray(bg * w * h)
    def px(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h:
            i = (y * s.w + x) * 3
            s.p[i:i+3] = bytes(c)
    def rect(s, x0, y0, x1, y1, c):
        for y in range(int(y0), int(y1)):
            for x in range(int(x0), int(x1)):
                s.px(x, y, c)
    def ell(s, cx, cy, rx, ry, c):
        for y in range(int(cy - ry), int(cy + ry)):
            for x in range(int(cx - rx), int(cx + rx)):
                if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                    s.px(x, y, c)
    def line(s, x0, y0, x1, y1, c, t=6):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(int(n) + 1):
            s.ell(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, t / 2, t / 2, c)
    def tri(s, a, b, c_, col):
        (x0, y0), (x1, y1), (x2, y2) = a, b, c_
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        for y in range(min(y0, y1, y2), max(y0, y1, y2)):
            for x in range(min(x0, x1, x2), max(x0, x1, x2)):
                if d and ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d >= 0 \
                   and ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d >= 0 \
                   and 1 - ((y1 - y2) * (x - x2) + (x2 - x1) * (y - y2)) / d \
                         - ((y2 - y0) * (x - x2) + (x0 - x2) * (y - y2)) / d >= 0:
                    s.px(x, y, col)
    def save(s, path):
        raw = b''.join(b'\0' + bytes(s.p[y * s.w * 3:(y + 1) * s.w * 3]) for y in range(s.h))
        def ch(t, d):
            return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        open(path, 'wb').write(b'\x89PNG\r\n\x1a\n'
            + ch(b'IHDR', struct.pack('>IIBBBBB', s.w, s.h, 8, 2, 0, 0, 0))
            + ch(b'IDAT', zlib.compress(raw, 6)) + ch(b'IEND', b''))

# --- scene: flour-dusted robot hoisting its lopsided sourdough loaf ---
random.seed(7)
c = C(960, 720, (252, 244, 228))
c.rect(0, 540, 960, 720, (222, 190, 150)); c.rect(0, 520, 960, 545, (200, 165, 120))
c.rect(640, 80, 900, 330, (255, 255, 255)); c.rect(655, 95, 885, 315, (200, 230, 245))
c.ell(820, 150, 36, 36, (255, 214, 90))                      # window sun
c.rect(70, 150, 330, 175, (170, 120, 80))                    # shelf
for i, col in enumerate([(220, 90, 80), (90, 160, 220), (240, 190, 80)]):
    c.rect(100 + i * 75, 95, 150 + i * 75, 150, col)
    c.rect(100 + i * 75, 95, 150 + i * 75, 112, (255, 255, 255))
M = (170, 190, 205); D = (110, 130, 150); A = (255, 140, 70)
c.line(430, 610, 430, 665, D, 26); c.line(545, 610, 545, 665, D, 26)
c.ell(425, 675, 48, 16, (80, 90, 105)); c.ell(550, 675, 48, 16, (80, 90, 105))
c.rect(390, 420, 590, 625, M)                                # body
c.rect(425, 470, 555, 560, (240, 248, 252))                  # chest screen
c.tri((490, 485), (455, 535), (525, 535), (255, 180, 90))    # bread icon
c.ell(490, 500, 20, 14, (255, 200, 120)); c.ell(490, 595, 16, 16, A)
c.line(395, 450, 300, 300, D, 30); c.line(585, 450, 690, 285, D, 30)   # arms up
c.ell(295, 295, 30, 30, M); c.ell(695, 280, 30, 30, M)
for dx in (-18, 0, 18):
    c.line(295 + dx, 275, 295 + dx, 240, D, 10)
    c.line(695 + dx, 260, 695 + dx, 225, D, 10)
c.rect(400, 250, 580, 425, M)                                # head
c.line(490, 250, 490, 205, D, 10); c.ell(490, 192, 17, 17, A)
c.rect(425, 290, 555, 375, (45, 60, 80))                     # face screen
c.ell(462, 322, 15, 20, (140, 240, 255)); c.ell(518, 322, 15, 20, (140, 240, 255))
c.ell(467, 315, 5, 7, (255, 255, 255)); c.ell(523, 315, 5, 7, (255, 255, 255))
for x in range(455, 526, 7):                                 # proud smile
    c.ell(x, 352 + int(14 * (1 - ((x - 490) / 38) ** 2)), 6, 6, (140, 240, 255))
c.ell(435, 352, 14, 9, (255, 160, 150)); c.ell(545, 352, 14, 9, (255, 160, 150))
c.rect(378, 320, 402, 375, D); c.rect(578, 320, 602, 375, D)
B = (225, 160, 85); BD = (185, 120, 55)                      # lopsided loaf
c.ell(420, 190, 150, 82, B); c.ell(590, 215, 105, 58, B)
c.ell(500, 150, 120, 62, (240, 185, 105))
for (x, y) in [(360, 160), (440, 140), (520, 155), (600, 195)]:
    c.line(x - 28, y + 16, x + 28, y - 16, BD, 11)           # scores
c.ell(300, 235, 26, 18, (160, 100, 50))                      # burnt bump
for sx in (400, 490, 580):                                   # steam curls
    for t in range(28):
        c.ell(sx + int(10 * math.sin(t / 6)), 105 - t * 2, 4, 4, (255, 255, 255))
for _ in range(260):                                         # flour dust
    x, y = random.randint(330, 660), random.randint(120, 640)
    if random.random() < 0.75:
        c.ell(x, y, random.randint(2, 6), random.randint(2, 5), (255, 255, 255))
for _ in range(90):
    c.ell(random.randint(240, 740), random.randint(60, 330),
          random.randint(2, 5), random.randint(2, 4), (255, 255, 255))
c.ell(490, 688, 190, 20, (235, 220, 195))                    # flour pile
for x in (330, 650):
    c.ell(x, 672, 55, 14, (245, 235, 215))
for (x, y) in [(255, 140), (720, 150), (300, 420), (675, 430)]:   # sparkles
    c.line(x - 14, y, x + 14, y, (255, 190, 60), 5)
    c.line(x, y - 14, x, y + 14, (255, 190, 60), 5)
os.makedirs('/output', exist_ok=True)
c.save('/output/entry.png')
