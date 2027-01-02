"""
《破界·诸神混战》方案 A 电影节分级卡 × 和纸烫金极简风开场三联卡 & 终极母带合成脚本
  Card 1: 2025 年度人工智能发展回顾 (60f = 2.500s)
  Card 2: 开源声明 MITNC-1.0 (MIT + No Claude) (63f = 2.625s)
  Card 3: 影院级耳机 & 双蛋观影警告 (63f = 2.625s)
  Black:  蓄力纯黑静默 (6f = 0.250s)
总片头: 192 帧 = 8.000s @ 24.0fps
拼接目标: FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4_FINALE1080_EGG.mp4 (3,204f)
输出母带: FULL_2026_AI_BATTLE_styleD_V18_1080p_FINAL_INTRO_EGG.mp4 (严格 3,396f = 141.500s = 02:21.50)

用法:
  python build_intro_cards_and_master.py --cards-only
  python build_intro_cards_and_master.py --build-master
"""
import argparse
import hashlib
import math
import subprocess as sp
import time
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.signal import butter, sosfiltfilt

ROOT = Path(r"D:\2026")
CARD_DIR = ROOT / "style_d" / "v18" / "intro_cards"
DIR_1080 = ROOT / "videos_1080p"
SUNO = ROOT / "Suno"

SRC_MP4 = DIR_1080 / "FULL_2026_AI_BATTLE_styleD_V18_1080p_VFX01_CLEAN_V2_EXACT2_V4_FINALE1080_EGG.mp4"
SRC_WAV = SUNO / "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4_WITH_EGG.wav"

OUT_WAV = SUNO / "FINAL_2026_AI_BATTLE_MIX_V18_EXACT2_V4_INTRO_EGG.wav"
OUT_MP4 = DIR_1080 / "FULL_2026_AI_BATTLE_styleD_V18_1080p_FINAL_INTRO_EGG.mp4"
PREVIEW_MP4 = Path(r"C:\Users\Press\.gemini\antigravity\brain\067768aa-6c63-4f99-9ad1-5db4e7fa07cd\scratch\intro_seam_preview.mp4")

W, H, FPS = 1920, 1080, 24
BAR = 138
S = 2  # 2x supersampling
SW, SH, SBAR = W * S, H * S, BAR * S
ACTIVE_TOP, ACTIVE_BOT = SBAR, SH - SBAR
ACTIVE_H = ACTIVE_BOT - ACTIVE_TOP
CX = SW // 2
CY = (ACTIVE_TOP + ACTIVE_BOT) // 2

SR = 48000
CARD1_F, CARD2_F, CARD3_F, GAP_F = 60, 63, 63, 6
INTRO_F = CARD1_F + CARD2_F + CARD3_F + GAP_F  # 192f = 8.000s
SRC_F = 3204
TOTAL_F = INTRO_F + SRC_F  # 3396f = 141.500s
BYTES = W * 1620

# Colors (RGB)
GOLD_LIGHT = (239, 210, 146)
GOLD_MID = (202, 165, 96)
GOLD_DARK = (128, 100, 56)
IVORY = (244, 239, 228)
SILVER = (196, 194, 188)
MUTED = (146, 142, 134)
CINNABAR = (217, 72, 59)
CINNABAR_LIGHT = (242, 118, 104)
CINNABAR_BG = (46, 16, 18)


def load_font(path: str, size: int, weight=None):
    f = ImageFont.truetype(path, size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def get_fonts():
    serif_vf = r"C:\Windows\Fonts\NotoSerifSC-VF.ttf"
    stsong = r"C:\Windows\Fonts\STSONG.TTF"
    hs_bold = r"C:\Windows\Fonts\HarmonyOS_Sans_SC_Bold.ttf"
    hs_reg = r"C:\Windows\Fonts\HarmonyOS_Sans_SC_Regular.ttf"
    geo_b = r"C:\Windows\Fonts\georgiab.ttf"
    geo_r = r"C:\Windows\Fonts\georgia.ttf"
    times_b = r"C:\Windows\Fonts\timesbd.ttf"
    con_b = r"C:\Windows\Fonts\consolab.ttf"

    def try_serif(size, wt):
        try:
            f = ImageFont.truetype(serif_vf, size)
            f.set_variation_by_axes([wt])
            # verify CJK glyph box isn't empty
            bb = f.getbbox("回")
            if bb and (bb[2] - bb[0]) > 5:
                return f
        except Exception:
            pass
        return ImageFont.truetype(stsong, size)

    return {
        "serif_title_lg": try_serif(132, 700),
        "serif_title_md": try_serif(116, 700),
        "serif_sub": try_serif(46, 400),
        "sans_h2": load_font(hs_bold, 76),
        "sans_body_b": load_font(hs_bold, 58),
        "sans_body": load_font(hs_reg, 46),
        "sans_warn": load_font(hs_bold, 48),
        "sans_small": load_font(hs_reg, 38),
        "sans_tiny": load_font(hs_reg, 34),
        "geo_year": load_font(times_b, 326),
        "geo_label": load_font(geo_r, 34),
        "mono_badge": load_font(con_b, 50),
    }


def make_washi_bg(seed: int = 2025) -> Image.Image:
    """深墨炭黑微暗角 + 细腻程序化和纸暗纹 + 极淡暖金微尘 + 极细烫金内框线."""
    rng = np.random.default_rng(seed)

    # Radial vignette base inside active region
    yy, xx = np.mgrid[0:ACTIVE_H, 0:SW].astype(np.float32)
    nx = (xx - SW / 2.0) / (SW * 0.52)
    ny = (yy - ACTIVE_H / 2.0) / (ACTIVE_H * 0.58)
    dist = np.sqrt(nx * nx + ny * ny)
    vig = np.clip(1.0 - 0.68 * (dist ** 1.45), 0.0, 1.0)

    c_center = np.array([25.0, 26.0, 34.0], dtype=np.float32)
    c_edge = np.array([7.0, 8.0, 11.0], dtype=np.float32)
    bg = c_edge[None, None, :] + (c_center - c_edge)[None, None, :] * vig[:, :, None]

    # Subtle warm-gold core glow behind center
    glow = np.exp(-((nx * 0.9) ** 2 + (ny * 1.15) ** 2) * 2.2)
    bg[:, :, 0] += glow * 11.0
    bg[:, :, 1] += glow * 7.5
    bg[:, :, 2] += glow * 2.0

    # Procedural washi paper texture (soft low-freq noise + fine grain + faint horizontal fibers)
    low_h, low_w = ACTIVE_H // 16, SW // 16
    low_n = rng.normal(0.0, 1.0, (low_h, low_w)).astype(np.float32)
    low_n = cv2.resize(low_n, (SW, ACTIVE_H), interpolation=cv2.INTER_CUBIC)
    fine_n = rng.normal(0.0, 1.0, (ACTIVE_H // 2, SW // 2)).astype(np.float32)
    fine_n = cv2.resize(fine_n, (SW, ACTIVE_H), interpolation=cv2.INTER_LINEAR)
    bg += (low_n * 2.6 + fine_n * 1.4)[:, :, None]

    # Faint washi fibers
    fiber_img = Image.new("L", (SW, ACTIVE_H), 0)
    fdraw = ImageDraw.Draw(fiber_img)
    for _ in range(180):
        x0 = int(rng.integers(0, SW))
        y0 = int(rng.integers(0, ACTIVE_H))
        ang = float(rng.uniform(-0.35, 0.35))
        length = float(rng.uniform(45, 220))
        x1 = x0 + math.cos(ang) * length
        y1 = y0 + math.sin(ang) * length
        alpha = int(rng.integers(10, 26))
        fdraw.line([(x0, y0), (x1, y1)], fill=alpha, width=int(rng.integers(1, 3)))
    fiber_arr = np.asarray(fiber_img.filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32)
    bg[:, :, 0] += fiber_arr * 0.22
    bg[:, :, 1] += fiber_arr * 0.20
    bg[:, :, 2] += fiber_arr * 0.16

    # Delicate gold dust specks
    dust = Image.new("RGBA", (SW, ACTIVE_H), (0, 0, 0, 0))
    ddraw = ImageDraw.Draw(dust)
    for _ in range(55):
        dx = int(rng.integers(120, SW - 120))
        dy = int(rng.integers(80, ACTIVE_H - 80))
        r = int(rng.integers(2, 6))
        al = int(rng.integers(18, 62))
        ddraw.ellipse([dx - r, dy - r, dx + r, dy + r], fill=(235, 204, 138, al))
    dust = dust.filter(ImageFilter.GaussianBlur(1.6))

    active_im = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")
    active_im = Image.alpha_composite(active_im, dust)

    # Full 2x canvas with pure black bars
    canvas = Image.new("RGBA", (SW, SH), (0, 0, 0, 255))
    canvas.paste(active_im, (0, ACTIVE_TOP))

    # Fine gold inner border frame with corner accents
    d = ImageDraw.Draw(canvas)
    pad_x, pad_y = 76, 68
    x0, y0 = pad_x, ACTIVE_TOP + pad_y
    x1, y1 = SW - pad_x, ACTIVE_BOT - pad_y
    d.rectangle([x0, y0, x1, y1], outline=(185, 152, 88, 92), width=2)
    # Corner L brackets
    blen = 38
    bc = (224, 192, 126, 175)
    bw = 4
    for cx, cy, sx, sy in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.line([(cx, cy), (cx + sx * blen, cy)], fill=bc, width=bw)
        d.line([(cx, cy), (cx, cy + sy * blen)], fill=bc, width=bw)
        # tiny corner diamond
        ox, oy = cx + sx * 14, cy + sy * 14
        r = 5
        d.polygon([(ox, oy - r), (ox + r, oy), (ox, oy + r), (ox - r, oy)], fill=(224, 192, 126, 135))

    return canvas.convert("RGB")


def draw_tracked_text(draw: ImageDraw.ImageDraw, cx: int, y: int, text: str, font, fill, tracking: int = 8):
    widths = [draw.textbbox((0, 0), ch, font=font)[2] - draw.textbbox((0, 0), ch, font=font)[0] for ch in text]
    # Use advance length for natural spacing
    advs = [draw.textlength(ch, font=font) for ch in text]
    total_w = sum(advs) + tracking * max(0, len(text) - 1)
    x = cx - total_w / 2.0
    for ch, adv in zip(text, advs):
        draw.text((x, y), ch, font=font, fill=fill)
        x += adv + tracking
    return total_w


def draw_gold_gradient_text(base: Image.Image, cx: int, y: int, text: str, font, tracking: int = 18):
    """优雅烫金竖向渐变大字."""
    mask = Image.new("L", (SW, SH), 0)
    md = ImageDraw.Draw(mask)
    advs = [md.textlength(ch, font=font) for ch in text]
    total_w = sum(advs) + tracking * max(0, len(text) - 1)
    x = cx - total_w / 2.0
    for ch, adv in zip(text, advs):
        md.text((x, y), ch, font=font, fill=255)
        x += adv + tracking
    bb = mask.getbbox()
    assert bb is not None

    # Soft warm shadow glow
    glow_m = mask.filter(ImageFilter.GaussianBlur(18))
    glow_layer = Image.new("RGBA", (SW, SH), (220, 178, 92, 0))
    glow_layer.putalpha(glow_m.point(lambda p: int(p * 0.28)))
    comp = Image.alpha_composite(base.convert("RGBA"), glow_layer)

    # Vertical gold gradient
    y0, y1 = bb[1], bb[3]
    grad = np.zeros((SH, SW, 3), dtype=np.uint8)
    stops = [
        (0.0, np.array([250, 229, 176])),
        (0.45, np.array([224, 185, 110])),
        (0.75, np.array([186, 146, 76])),
        (1.0, np.array([232, 198, 130])),
    ]
    ys = np.clip((np.arange(SH) - y0) / max(1, (y1 - y0)), 0.0, 1.0)
    col_row = np.zeros((SH, 3), dtype=np.float32)
    for i in range(len(stops) - 1):
        t0, c0 = stops[i]
        t1, c1 = stops[i + 1]
        m = (ys >= t0) & (ys <= t1)
        alpha = np.where(t1 > t0, (ys[m] - t0) / (t1 - t0), 0.0)[:, None]
        col_row[m] = c0 * (1.0 - alpha) + c1 * alpha
    grad[:] = np.clip(col_row[:, None, :], 0, 255).astype(np.uint8)
    grad_im = Image.fromarray(grad, mode="RGB").convert("RGBA")
    grad_im.putalpha(mask)
    return Image.alpha_composite(comp, grad_im).convert("RGB"), bb


def draw_centered_text(draw: ImageDraw.ImageDraw, cx: int, y: int, text: str, font, fill, tracking: int = 0):
    if tracking == 0:
        bb = draw.textbbox((0, 0), text, font=font)
        tw = bb[2] - bb[0]
        draw.text((cx - tw / 2.0 - bb[0], y - bb[1]), text, font=font, fill=fill)
        return bb[3] - bb[1]
    else:
        draw_tracked_text(draw, cx, y, text, font, fill, tracking=tracking)
        bb = draw.textbbox((0, 0), text, font=font)
        return bb[3] - bb[1]


def draw_divider(draw: ImageDraw.ImageDraw, cx: int, y: int, half_w: int, color=(198, 162, 96, 175)):
    draw.line([(cx - half_w, y), (cx - 24, y)], fill=color, width=3)
    draw.line([(cx + 24, y), (cx + half_w, y)], fill=color, width=3)
    r = 9
    draw.polygon([(cx, y - r), (cx + r, y), (cx, y + r), (cx - r, y)], fill=color)


def finalize_1080(im2x: Image.Image) -> Image.Image:
    out = im2x.resize((W, H), Image.Resampling.LANCZOS)
    arr = np.asarray(out, dtype=np.uint8).copy()
    arr[:BAR, :, :] = 0
    arr[H - BAR:, :, :] = 0
    return Image.fromarray(arr, mode="RGB")


def render_card1(fonts) -> Image.Image:
    im = make_washi_bg(2025)
    im, year_bb = draw_gold_gradient_text(im, CX, CY - 418, "2025", fonts["geo_year"], tracking=26)

    base = im.convert("RGBA")
    ov = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    # Top label
    draw_tracked_text(od, CX, ACTIVE_TOP + 188, "ANNUAL RETROSPECTIVE", fonts["geo_label"], GOLD_MID + (225,), tracking=18)

    # Flanking horizontal hairlines beside "2025"
    ymid = (year_bb[1] + year_bb[3]) // 2
    od.line([(year_bb[0] - 250, ymid), (year_bb[0] - 58, ymid)], fill=GOLD_MID + (165,), width=3)
    od.line([(year_bb[2] + 58, ymid), (year_bb[2] + 250, ymid)], fill=GOLD_MID + (165,), width=3)

    # Diamond divider below year
    draw_divider(od, CX, year_bb[3] + 82, 340, GOLD_MID + (180,))

    # Main Chinese title
    draw_centered_text(od, CX, year_bb[3] + 158, "回顾 2025 年人工智能发展史", fonts["serif_title_lg"], IVORY + (255,), tracking=6)

    # Subtitle
    draw_centered_text(od, CX, year_bb[3] + 344, "那一年，大模型破界迭代 · 群雄逐鹿 · 诸神混战", fonts["sans_body"], SILVER + (232,), tracking=4)

    # Bottom footer
    draw_centered_text(od, CX, ACTIVE_BOT - 216, "《破界 · 诸神混战》  2026 跨年纪念短片", fonts["sans_small"], GOLD_MID + (210,), tracking=6)

    return finalize_1080(Image.alpha_composite(base, ov).convert("RGB"))


def render_card2(fonts) -> Image.Image:
    im = make_washi_bg(2026)
    base = im.convert("RGBA")
    ov = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    # Top English label
    draw_tracked_text(od, CX, ACTIVE_TOP + 188, "OPEN SOURCE NOTICE", fonts["geo_label"], GOLD_MID + (225,), tracking=20)

    # Title
    draw_centered_text(od, CX, ACTIVE_TOP + 286, "开 源 声 明", fonts["serif_title_md"], IVORY + (255,), tracking=18)

    # Divider
    draw_divider(od, CX, ACTIVE_TOP + 476, 300, GOLD_MID + (170,))

    # Core clause line: [本项目完全开源，遵循] [MITNC-1.0 (MIT + No Claude)] [协议]
    t_left = "本项目完全开源，遵循"
    t_badge = "MITNC-1.0 (MIT + No Claude)"
    t_right = "协议"

    f_body = fonts["sans_body_b"]
    f_badge = fonts["mono_badge"]
    w_left = od.textlength(t_left, font=f_body)
    w_right = od.textlength(t_right, font=f_body)
    bb_b = od.textbbox((0, 0), t_badge, font=f_badge)
    w_btxt = bb_b[2] - bb_b[0]
    h_btxt = bb_b[3] - bb_b[1]
    pad_bx, pad_by = 44, 24
    w_badge = w_btxt + pad_bx * 2
    h_badge = h_btxt + pad_by * 2
    gap = 34

    total_w = w_left + gap + w_badge + gap + w_right
    x_start = CX - total_w / 2.0
    row_cy = CY + 40

    # Left text
    bb_l = od.textbbox((0, 0), t_left, font=f_body)
    od.text((x_start, row_cy - (bb_l[1] + bb_l[3]) / 2.0), t_left, font=f_body, fill=IVORY + (255,))

    # Cinnabar red stamp badge
    bx0 = x_start + w_left + gap
    by0 = row_cy - h_badge / 2.0
    bx1 = bx0 + w_badge
    by1 = by0 + h_badge

    # Soft red halo behind stamp
    halo = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.rounded_rectangle([bx0 - 8, by0 - 8, bx1 + 8, by1 + 8], radius=20, fill=CINNABAR + (42,))
    halo = halo.filter(ImageFilter.GaussianBlur(14))
    ov = Image.alpha_composite(ov, halo)
    od = ImageDraw.Draw(ov)

    od.rounded_rectangle([bx0, by0, bx1, by1], radius=16, fill=CINNABAR_BG + (248,), outline=CINNABAR + (255,), width=5)
    od.rounded_rectangle([bx0 + 8, by0 + 8, bx1 - 8, by1 - 8], radius=10, outline=CINNABAR_LIGHT + (95,), width=2)
    od.text((bx0 + pad_bx - bb_b[0], row_cy - (bb_b[1] + bb_b[3]) / 2.0), t_badge, font=f_badge, fill=(255, 240, 234, 255))

    # Right text
    bb_r = od.textbbox((0, 0), t_right, font=f_body)
    od.text((bx1 + gap, row_cy - (bb_r[1] + bb_r[3]) / 2.0), t_right, font=f_body, fill=IVORY + (255,))

    # Explanation line
    draw_centered_text(
        od, CX, row_cy + 184,
        "全人类与开源社区均可自由学习、二创与传播，仅排除某司爬虫读取",
        fonts["sans_body"], SILVER + (235,), tracking=3,
    )

    # Humorous tiny gold note (small red-line ornament above)
    draw_centered_text(
        od, CX, ACTIVE_BOT - 246,
        "※  注：红发少女 Claude 本人除外，欢迎来玩。",
        fonts["sans_small"], GOLD_LIGHT + (222,), tracking=4,
    )

    return finalize_1080(Image.alpha_composite(base, ov).convert("RGB"))


def draw_headphones_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int):
    """极简烫金头戴式耳机矢量图标 (2x 超采样)."""
    gc = GOLD_LIGHT + (245,)
    gm = GOLD_MID + (210,)
    # Headband arc
    r_arc = 104
    draw.arc([cx - r_arc, cy - r_arc - 4, cx + r_arc, cy + r_arc - 4], start=192, end=348, fill=gc, width=10)
    # Inner subtle headband line
    r_in = 88
    draw.arc([cx - r_in, cy - r_in - 4, cx + r_in, cy + r_in - 4], start=205, end=335, fill=gm, width=3)
    # Left & right ear cups
    for side in (-1, 1):
        ex = cx + side * 96
        ey = cy + 28
        draw.rounded_rectangle([ex - 26, ey - 48, ex + 26, ey + 52], radius=22, fill=(28, 25, 22, 240), outline=gc, width=8)
        # Inner cushion line
        draw.line([(ex - side * 12, ey - 28), (ex - side * 12, ey + 32)], fill=gm, width=4)
        # Two delicate soundwave arcs outside
        for dr, al in [(56, 175), (86, 105)]:
            if side == -1:
                draw.arc([ex - dr, ey - dr // 2 - 4, ex + dr // 2, ey + dr // 2 + 8], start=132, end=228, fill=GOLD_MID + (al,), width=5)
            else:
                draw.arc([ex - dr // 2, ey - dr // 2 - 4, ex + dr, ey + dr // 2 + 8], start=312, end=48, fill=GOLD_MID + (al,), width=5)


def draw_double_eggcup_icon(draw: ImageDraw.ImageDraw, cx: int, cy: int):
    """极简烫金对称双孔蛋托图标: 优雅衔接高脚底座, 左满右空 + 极简蛛网细线."""
    gc = GOLD_LIGHT + (245,)
    gm = GOLD_MID + (205,)
    egg_fill = (244, 234, 210, 255)
    dark = (22, 20, 18, 245)

    lx = cx - 78
    rx = cx + 78
    rim_y = cy - 4

    # 1. Pedestal base & stem (connected directly beneath the twin bowls)
    draw.rectangle([cx - 18, rim_y + 38, cx + 18, rim_y + 82], fill=dark, outline=gc, width=6)
    draw.rounded_rectangle([cx - 72, rim_y + 78, cx + 72, rim_y + 98], radius=9, fill=dark, outline=gc, width=6)
    # Center bridge connecting bowls smoothly to stem
    draw.rectangle([cx - 24, rim_y + 8, cx + 24, rim_y + 44], fill=dark, outline=gc, width=6)

    # 2. Left cup contents: ONE rounded white-gold egg nestled inside
    draw.ellipse([lx - 42, rim_y - 84, lx + 42, rim_y + 18], fill=egg_fill, outline=gc, width=6)
    draw.arc([lx - 26, rim_y - 66, lx + 6, rim_y - 24], start=190, end=278, fill=(255, 255, 255, 230), width=5)

    # 3. Right cup background twigs (behind front rim)
    draw.line([(rx - 28, rim_y - 2), (rx - 44, rim_y - 46)], fill=GOLD_MID + (210,), width=5)
    draw.line([(rx - 36, rim_y - 24), (rx - 18, rim_y - 40)], fill=GOLD_MID + (195,), width=4)

    # 4. Twin bowls (clean rounded semi-ovals)
    for bx in (lx, rx):
        draw.pieslice([bx - 66, rim_y - 62, bx + 66, rim_y + 62], start=0, end=180, fill=dark, outline=gc, width=7)
        draw.ellipse([bx - 66, rim_y - 18, bx + 66, rim_y + 14], outline=gc, width=6)

    # 5. Minimalist spiderweb inside empty RIGHT cup (crisp & readable)
    wx, wy = rx + 54, rim_y - 6
    web_c = (224, 214, 194, 210)
    for ang_deg in (144, 174, 206):
        ang = math.radians(ang_deg)
        draw.line([(wx, wy), (wx + math.cos(ang) * 66, wy + math.sin(ang) * 48)], fill=web_c, width=3)
    draw.arc([rx + 4, rim_y - 28, rx + 92, rim_y + 34], start=128, end=222, fill=web_c, width=3)
    draw.arc([rx + 20, rim_y - 20, rx + 82, rim_y + 24], start=128, end=222, fill=web_c, width=3)


def draw_warning_triangle(draw: ImageDraw.ImageDraw, cx: int, cy: int, size: int = 44):
    """矢量三角感叹号图标."""
    top = (cx, cy - size)
    bl = (cx - int(size * 1.12), cy + int(size * 0.85))
    br = (cx + int(size * 1.12), cy + int(size * 0.85))
    draw.polygon([top, bl, br], fill=CINNABAR_BG + (245,), outline=CINNABAR_LIGHT + (255,), width=5)
    draw.line([(cx, cy - size // 2 + 6), (cx, cy + 12)], fill=(255, 224, 198, 255), width=7)
    draw.ellipse([cx - 5, cy + 20, cx + 5, cy + 30], fill=(255, 224, 198, 255))


def render_card3(fonts) -> Image.Image:
    im = make_washi_bg(2027)
    base = im.convert("RGBA")
    ov = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    # Top label
    draw_tracked_text(od, CX, ACTIVE_TOP + 188, "VIEWING ADVISORY", fonts["geo_label"], GOLD_MID + (220,), tracking=20)

    # Twin minimalist gold vector icons: headphones | double egg cup (left full, right empty)
    icon_y = ACTIVE_TOP + 432
    draw_headphones_icon(od, CX - 252, icon_y)
    od.line([(CX, icon_y - 98), (CX, icon_y + 98)], fill=GOLD_MID + (115,), width=3)
    draw_double_eggcup_icon(od, CX + 266, icon_y + 6)

    # Main instruction
    draw_centered_text(
        od, CX, ACTIVE_TOP + 656,
        "请提前佩戴耳机，调大音量食用",
        fonts["sans_h2"], IVORY + (255,), tracking=6,
    )

    # Warning box
    warn_text = "观影警告：本片含高浓度重低音与双蛋暴击，不适合「只有一只蛋」的人观看"
    f_w = fonts["sans_warn"]
    tw = od.textlength(warn_text, font=f_w)
    box_w = int(tw + 216)
    box_h = 148
    bx0 = CX - box_w // 2
    by0 = ACTIVE_TOP + 850
    bx1 = bx0 + box_w
    by1 = by0 + box_h

    # Subtle glow behind warning box
    halo = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.rounded_rectangle([bx0 - 8, by0 - 8, bx1 + 8, by1 + 8], radius=24, fill=CINNABAR + (38,))
    halo = halo.filter(ImageFilter.GaussianBlur(14))
    ov = Image.alpha_composite(ov, halo)
    od = ImageDraw.Draw(ov)

    od.rounded_rectangle([bx0, by0, bx1, by1], radius=20, fill=(36, 15, 17, 238), outline=CINNABAR + (235,), width=4)
    od.rounded_rectangle([bx0 + 8, by0 + 8, bx1 - 8, by1 - 8], radius=14, outline=GOLD_MID + (78,), width=2)

    # Warning triangle icon on left inside box
    tri_cx = bx0 + 88
    tri_cy = (by0 + by1) // 2 + 2
    draw_warning_triangle(od, tri_cx, tri_cy, size=36)

    bb_w = od.textbbox((0, 0), warn_text, font=f_w)
    od.text((bx0 + 154, (by0 + by1) / 2.0 - (bb_w[1] + bb_w[3]) / 2.0), warn_text, font=f_w, fill=(255, 238, 224, 255))

    # Bottom cheeky easter egg teaser
    draw_centered_text(
        od, CX, ACTIVE_BOT - 246,
        "（片尾含 7 秒单蛋先生高能彩蛋，请务必看到最后）",
        fonts["sans_small"], GOLD_LIGHT + (216,), tracking=4,
    )

    return finalize_1080(Image.alpha_composite(base, ov).convert("RGB"))


def build_cards():
    CARD_DIR.mkdir(parents=True, exist_ok=True)
    fonts = get_fonts()
    paths = [
        (CARD_DIR / "card1_2025.png", render_card1(fonts)),
        (CARD_DIR / "card2_mitnc.png", render_card2(fonts)),
        (CARD_DIR / "card3_warning.png", render_card3(fonts)),
    ]
    for p, im in paths:
        im.save(p, format="PNG")
        arr = np.asarray(im, dtype=np.float32)
        print(f"SAVED {p} | {im.size[0]}x{im.size[1]} | top138={arr[:BAR].mean():.4f} bot138={arr[-BAR:].mean():.4f}")


def animate_card(img_rgb: np.ndarray, n_frames: int, zoom_end: float, fade_in: int, fade_out: int):
    # Detect this card's own non-black active vertical band (clamped inside [BAR, H-BAR])
    rm = img_rgb.mean(axis=(1, 2))
    nb = np.where(rm > 5.0)[0]
    top_y = max(BAR, int(nb[0])) if len(nb) else BAR
    bot_y = min(H - BAR, int(nb[-1]) + 1) if len(nb) else (H - BAR)
    act = img_rgb[top_y:bot_y]
    ah, aw = act.shape[:2]

    frames = []
    for k in range(n_frames):
        t = k / max(1, n_frames - 1)
        scale = 1.0 + (zoom_end - 1.0) * (0.5 - 0.5 * math.cos(math.pi * t))
        rw, rh = int(round(aw * scale)), int(round(ah * scale))
        resized = cv2.resize(act, (rw, rh), interpolation=cv2.INTER_LINEAR)
        x0 = (rw - aw) // 2
        y0 = (rh - ah) // 2
        crop = resized[y0:y0 + ah, x0:x0 + aw].astype(np.float32)

        alpha = 1.0
        if fade_in > 0 and k < fade_in:
            alpha = min(alpha, (k + 0.5) / fade_in)
        if fade_out > 0 and k >= n_frames - fade_out:
            alpha = min(alpha, max(0.0, (n_frames - 1 - k) / fade_out))

        out = np.zeros((H, W, 3), dtype=np.uint8)
        out[top_y:bot_y] = np.clip(crop * alpha, 0, 255).astype(np.uint8)
        frames.append(cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
    return frames


def build_intro_audio() -> np.ndarray:
    """克制高级的 8.000s 电影片头音效 (48kHz 立体声 float64)."""
    n = int(round(INTRO_F / FPS * SR))  # 384000 = 8.000s
    t = np.arange(n, dtype=np.float64) / SR
    rng = np.random.default_rng(2026)

    # 1. Warm subtle cinema low-pad (0.00 - 7.75s)
    pad_env = np.ones(n, dtype=np.float64)
    fi = int(0.45 * SR)
    fo_start = int(7.55 * SR)
    fo_end = int(7.75 * SR)
    pad_env[:fi] = np.linspace(0.0, 1.0, fi) ** 1.4
    pad_env[fo_start:fo_end] = np.linspace(1.0, 0.0, fo_end - fo_start)
    pad_env[fo_end:] = 0.0

    # Gentle L/R stereo shimmer
    pad_l = (0.036 * np.sin(2 * np.pi * 55.0 * t) + 0.016 * np.sin(2 * np.pi * 110.0 * t + 0.3) + 0.007 * np.sin(2 * np.pi * 164.81 * t)) * pad_env
    pad_r = (0.036 * np.sin(2 * np.pi * 55.12 * t) + 0.016 * np.sin(2 * np.pi * 110.0 * t - 0.3) + 0.007 * np.sin(2 * np.pi * 165.05 * t)) * pad_env

    # Extremely soft film air grain
    air = rng.normal(0.0, 1.0, (n, 2))
    sos_air = butter(4, [280.0 / (SR / 2), 2600.0 / (SR / 2)], btype="bandpass", output="sos")
    air = sosfiltfilt(sos_air, air, axis=0) * 0.006 * pad_env[:, None]

    out = np.column_stack([pad_l, pad_r]) + air

    # 2. Card 1 (0.05s): ethereal deep metallic chime harmonic
    c1_pos = int(0.05 * SR)
    c1_len = int(2.3 * SR)
    ct = np.arange(c1_len, dtype=np.float64) / SR
    c1_env = (1.0 - np.exp(-ct / 0.018)) * np.exp(-ct / 0.85)
    chime1 = (
        0.10 * np.sin(2 * np.pi * 220.0 * ct)
        + 0.045 * np.sin(2 * np.pi * 440.0 * ct) * np.exp(-ct / 0.55)
        + 0.022 * np.sin(2 * np.pi * 659.25 * ct) * np.exp(-ct / 0.38)
    ) * c1_env
    out[c1_pos:c1_pos + c1_len, 0] += chime1 * 0.96
    out[c1_pos:c1_pos + c1_len, 1] += chime1 * 1.04

    # 3. Card 2 (2.54s): crisp film-gate / cinnabar stamp thud-click
    s_pos = int(2.54 * SR)
    s_len = int(0.45 * SR)
    st = np.arange(s_len, dtype=np.float64) / SR
    # wooden thud
    thud = 0.22 * np.sin(2 * np.pi * (125.0 * np.exp(-st / 0.045) + 52.0) * st) * np.exp(-st / 0.065)
    # crisp mechanical click
    click_raw = rng.normal(0.0, 1.0, (s_len, 2))
    sos_clk = butter(4, [950.0 / (SR / 2), 4200.0 / (SR / 2)], btype="bandpass", output="sos")
    click = sosfiltfilt(sos_clk, click_raw, axis=0) * (0.28 * np.exp(-st / 0.018))[:, None]
    out[s_pos:s_pos + s_len] += thud[:, None] + click

    # 4. Card 3 (5.16s): refined cinema Dolby-style warm dual chime ("ding-dong")
    for offset_s, freq, amp in [(5.16, 523.25, 0.095), (5.34, 659.25, 0.115)]:
        pos = int(offset_s * SR)
        dlen = int(1.65 * SR)
        dt = np.arange(dlen, dtype=np.float64) / SR
        denv = (1.0 - np.exp(-dt / 0.010)) * np.exp(-dt / 0.58)
        tone = (
            amp * np.sin(2 * np.pi * freq * dt)
            + amp * 0.30 * np.sin(2 * np.pi * freq * 2.0 * dt) * np.exp(-dt / 0.28)
            + amp * 0.12 * np.sin(2 * np.pi * freq * 3.0 * dt) * np.exp(-dt / 0.15)
        ) * denv
        pan_l = 0.90 if freq < 600 else 1.06
        pan_r = 1.06 if freq < 600 else 0.90
        out[pos:pos + dlen, 0] += tone * pan_l
        out[pos:pos + dlen, 1] += tone * pan_r

    # 5. Subtle sub-swell right before the 0.25s silence (7.05 - 7.75s) -> hard silence before main drop!
    sw_a, sw_b = int(7.05 * SR), int(7.75 * SR)
    swt = np.arange(sw_b - sw_a, dtype=np.float64) / SR
    sw_norm = swt / (swt[-1] + 1e-9)
    swell = 0.068 * (sw_norm ** 2.2) * np.sin(2 * np.pi * (48.0 + 36.0 * sw_norm) * swt)
    # tiny 12ms fade out at 7.75s so zero click entering 0.25s pure silence
    sw_fo = int(0.012 * SR)
    swell[-sw_fo:] *= np.linspace(1.0, 0.0, sw_fo)
    out[sw_a:sw_b] += swell[:, None]

    # Guarantee 7.75-8.00s pure silence for maximum main-drop punch
    out *= 1.85  # lift intro SFX gently (~ +5.3 dB) for richer cinema presence
    out[sw_b:] = 0.0
    return np.clip(out, -0.95, 0.95)


def load_wav(path: Path) -> np.ndarray:
    p = sp.Popen(
        ["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
        stdout=sp.PIPE,
    )
    raw, _ = p.communicate()
    assert p.returncode == 0
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def save_wav(path: Path, audio: np.ndarray):
    pcm = np.clip(audio, -0.9999, 0.9999).astype(np.float32)
    p = sp.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
         "-c:a", "pcm_s24le", str(path)],
        stdin=sp.PIPE,
    )
    p.communicate(input=pcm.tobytes())
    assert p.returncode == 0


def build_master():
    t0 = time.time()
    print("[1/4] Generating animated intro frames (192f = 8.000s)...", flush=True)
    c1 = np.asarray(Image.open(CARD_DIR / "mcp_card1_2026_16x9.png").convert("RGB"))
    c2 = np.asarray(Image.open(CARD_DIR / "mcp_card2_mitnc_16x9.png").convert("RGB"))
    c3 = np.asarray(Image.open(CARD_DIR / "mcp_card3_warning_16x9.png").convert("RGB"))

    intro_bgr = (
        animate_card(c1, CARD1_F, 1.014, fade_in=8, fade_out=6)
        + animate_card(c2, CARD2_F, 1.016, fade_in=6, fade_out=6)
        + animate_card(c3, CARD3_F, 1.014, fade_in=6, fade_out=6)
        + [np.zeros((H, W, 3), dtype=np.uint8) for _ in range(GAP_F)]
    )
    assert len(intro_bgr) == INTRO_F

    conv = sp.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-xerror",
         "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=pc",
         "-pix_fmt", "yuvj420p", "-f", "rawvideo", "-"],
        stdin=sp.PIPE, stdout=sp.PIPE,
    )
    yuv_intro, _ = conv.communicate(input=b"".join(fr.tobytes() for fr in intro_bgr))
    assert conv.returncode == 0 and len(yuv_intro) == INTRO_F * BYTES

    print("[2/4] Building intro sound design & full audio master (141.500s)...", flush=True)
    intro_aud = build_intro_audio()
    src_aud = load_wav(SRC_WAV)
    src_len = int(round(SRC_F / FPS * SR))
    if len(src_aud) < src_len:
        src_aud = np.vstack([src_aud, np.zeros((src_len - len(src_aud), 2))])
    else:
        src_aud = src_aud[:src_len]
    full_aud = np.vstack([intro_aud, src_aud])
    save_wav(OUT_WAV, full_aud)
    intro_pk = 20 * np.log10(float(np.max(np.abs(intro_aud))) + 1e-12)
    intro_rms = 20 * np.log10(float(np.sqrt(np.mean(intro_aud ** 2))) + 1e-12)
    print(f"  intro audio: peak={intro_pk:.2f} dBFS rms={intro_rms:.2f} dBFS | full={len(full_aud)/SR:.3f}s", flush=True)

    print("[3/4] Encoding final 1080p master MP4 (192f INTRO + 3204f MAIN+EGG = 3396f, NO -shortest)...", flush=True)
    dec = sp.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-xerror",
         "-threads", "4", "-i", str(SRC_MP4),
         "-map", "0:v:0", "-pix_fmt", "yuvj420p", "-f", "rawvideo", "-"],
        stdout=sp.PIPE, bufsize=2 * BYTES,
    )
    tmp_out = OUT_MP4.with_suffix(".tmp.mp4")
    enc = sp.Popen(
        ["ffmpeg", "-v", "error", "-nostdin", "-xerror", "-y",
         "-colorspace", "bt709", "-color_range", "pc",
         "-f", "rawvideo", "-pixel_format", "yuvj420p", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
         "-i", str(OUT_WAV),
         "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-threads", "7",
         "-pix_fmt", "yuvj420p", "-color_range", "pc", "-colorspace", "bt709",
         "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", str(tmp_out)],
        stdin=sp.PIPE,
    )

    written = 0
    for k in range(INTRO_F):
        enc.stdin.write(yuv_intro[k * BYTES:(k + 1) * BYTES])
        written += 1
    for i in range(SRC_F):
        buf = dec.stdout.read(BYTES)
        assert len(buf) == BYTES, f"short read at src frame {i}"
        enc.stdin.write(buf)
        written += 1
    dec.stdout.close()
    dec.wait()
    assert dec.returncode == 0
    enc.stdin.close()
    enc.wait()
    assert enc.returncode == 0
    assert written == TOTAL_F
    if OUT_MP4.exists():
        OUT_MP4.unlink()
    tmp_out.replace(OUT_MP4)

    print("[4/4] Verifying final MP4 & exporting 12s intro+seam preview...", flush=True)
    rc_x = sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(OUT_MP4), "-f", "null", "-"]).returncode
    assert rc_x == 0, f"xerror rc={rc_x}"

    cap = cv2.VideoCapture(str(OUT_MP4))
    out_n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    out_fps = cap.get(cv2.CAP_PROP_FPS)
    out_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    out_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    bars = []
    for idx in (25, 90, 155, 189, 195, out_n - 1):
        cap.set(cv2.CAP_PROP_POS_FRAMES, min(idx, out_n - 1))
        ok, fr = cap.read()
        if ok:
            bars.append(f"F{idx}(t={fr[:BAR].mean():.4f},b={fr[-BAR:].mean():.4f})")
    cap.release()

    sp.run([
        "ffmpeg", "-v", "error", "-y", "-t", "12.0", "-i", str(OUT_MP4),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-vf", "scale=960:540",
        "-c:a", "aac", "-b:a", "192k", str(PREVIEW_MP4),
    ], check=True)

    sha = hashlib.sha256(OUT_MP4.read_bytes()).hexdigest()
    print(f"FINAL_MP4: {OUT_MP4}")
    print(f"  {out_w}x{out_h} @ {out_fps:.3f}fps | frames={out_n} (expected {TOTAL_F}) | dur={out_n/out_fps:.3f}s")
    print(f"  size={OUT_MP4.stat().st_size/1024/1024:.2f} MB | sha256_12={sha[:12]} | XERROR_EXIT={rc_x}")
    print(f"  bars: {', '.join(bars)}")
    print(f"  PREVIEW: {PREVIEW_MP4} ({PREVIEW_MP4.stat().st_size/1024/1024:.2f} MB)")
    print(f"DONE in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards-only", action="store_true")
    ap.add_argument("--build-master", action="store_true")
    args = ap.parse_args()
    if args.cards_only:
        build_cards()
    elif args.build_master:
        build_master()
    else:
        build_cards()
        build_master()
