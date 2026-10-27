"""
Generate 3 Ultra-High-Resolution (1024x1024) Branded Profile Avatars
Optimized for circular crop on YouTube, TikTok, and Instagram Reels.
"""
import os
import math
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = "/Users/macbook/.gemini/antigravity/scratch/autonomous-cashflow-agent/products/avatars"
os.makedirs(OUTPUT_DIR, exist_ok=True)

font_bold = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
if not os.path.exists(font_bold):
    font_bold = "/System/Library/Fonts/Helvetica.ttc"

def get_font(size):
    try:
        return ImageFont.truetype(font_bold, size)
    except:
        return ImageFont.load_default()

# -------------------------------------------------------------
# AVATAR 1: LUXURY BLACK & GOLD "BOT KIẾM TIỀN" (BKT) CREST
# -------------------------------------------------------------
def create_avatar_1():
    size = 1024
    img = Image.new("RGBA", (size, size), (6, 9, 15, 255))
    draw = ImageDraw.Draw(img)

    # 1. Radial background glow
    center = size // 2
    for r in range(480, 0, -2):
        alpha = int(45 * (1 - r / 480))
        draw.ellipse([center - r, center - r, center + r, center + r], fill=(245, 158, 11, alpha))

    # 2. Outer golden tech rings
    draw.ellipse([center - 450, center - 450, center + 450, center + 450], outline=(245, 158, 11, 200), width=6)
    draw.ellipse([center - 430, center - 430, center + 430, center + 430], outline=(251, 191, 36, 120), width=3)

    # Circuit dots around the ring
    for angle in range(0, 360, 30):
        rad = math.radians(angle)
        x = center + int(430 * math.cos(rad))
        y = center + int(430 * math.sin(rad))
        draw.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(251, 191, 36, 255))

    # 3. Inner Dark Shield/Hexagon
    draw.ellipse([center - 360, center - 360, center + 360, center + 360], fill=(13, 18, 31, 255), outline=(56, 189, 248, 180), width=5)

    # 4. Robot / Tech Icon Symbol in Center (Geometric Robot Crown)
    # Head outline
    draw.rounded_rectangle([center - 140, center - 220, center + 140, center - 60], radius=35, fill=(24, 34, 56, 255), outline=(245, 158, 11, 255), width=6)
    # Antenna
    draw.line([(center, center - 220), (center, center - 265)], fill=(245, 158, 11, 255), width=8)
    draw.ellipse([center - 16, center - 295, center + 16, center - 263], fill=(56, 189, 248, 255))
    # Glowing Eyes
    draw.rounded_rectangle([center - 100, center - 160, center - 20, center - 110], radius=15, fill=(56, 189, 248, 255))
    draw.rounded_rectangle([center + 20, center - 160, center + 100, center - 110], radius=15, fill=(56, 189, 248, 255))

    # 5. Bold Typography: "BKT" & "BOT KIẾM TIỀN"
    bkt_font = get_font(120)
    sub_font = get_font(46)

    # Monogram "BKT"
    text_bkt = "BKT"
    bbox_bkt = draw.textbbox((0, 0), text_bkt, font=bkt_font)
    w_bkt = bbox_bkt[2] - bbox_bkt[0]
    draw.text(((size - w_bkt) // 2, center - 20), text_bkt, fill=(251, 191, 36, 255), font=bkt_font)

    # Text "BOT KIẾM TIỀN"
    text_sub = "BOT KIẾM TIỀN"
    bbox_sub = draw.textbbox((0, 0), text_sub, font=sub_font)
    w_sub = bbox_sub[2] - bbox_sub[0]
    
    # Sub badge background
    badge_y = center + 130
    draw.rounded_rectangle([(size - w_sub) // 2 - 25, badge_y - 6, (size + w_sub) // 2 + 25, badge_y + 54], radius=16, fill=(2, 132, 199, 240))
    draw.text(((size - w_sub) // 2, badge_y), text_sub, fill=(255, 255, 255, 255), font=sub_font)

    # Mini star tag below
    tag_font = get_font(30)
    tag_text = "★ AI WEALTH TERMINAL ★"
    bbox_tag = draw.textbbox((0, 0), tag_text, font=tag_font)
    w_tag = bbox_tag[2] - bbox_tag[0]
    draw.text(((size - w_tag) // 2, center + 215), tag_text, fill=(148, 163, 184, 255), font=tag_font)

    filepath = os.path.join(OUTPUT_DIR, "avatar_1_luxury_gold_bkt.png")
    img.save(filepath, quality=95)
    print("Saved Avatar 1:", filepath)

# -------------------------------------------------------------
# AVATAR 2: ELECTRIC CYBERPUNK CYAN ROBOT MASCOT
# -------------------------------------------------------------
def create_avatar_2():
    size = 1024
    img = Image.new("RGBA", (size, size), (4, 6, 10, 255))
    draw = ImageDraw.Draw(img)
    center = size // 2

    # Radial electric blue aura
    for r in range(490, 0, -3):
        alpha = int(60 * (1 - r / 490))
        draw.ellipse([center - r, center - r, center + r, center + r], fill=(56, 189, 248, alpha))

    # Dual neon rings (Cyan & Emerald)
    draw.ellipse([center - 450, center - 450, center + 450, center + 450], outline=(56, 189, 248, 240), width=8)
    draw.ellipse([center - 425, center - 425, center + 425, center + 425], outline=(16, 185, 129, 220), width=4)

    # Inner circular dark plate
    draw.ellipse([center - 380, center - 380, center + 380, center + 380], fill=(11, 15, 25, 255), outline=(255, 255, 255, 40), width=2)

    # 3D Robot Head Graphic
    # Head
    draw.rounded_rectangle([center - 170, center - 200, center + 170, center + 40], radius=50, fill=(15, 23, 42, 255), outline=(56, 189, 248, 255), width=8)
    # Head ears
    draw.rounded_rectangle([center - 210, center - 130, center - 170, center - 30], radius=15, fill=(56, 189, 248, 255))
    draw.rounded_rectangle([center + 170, center - 130, center + 210, center - 30], radius=15, fill=(56, 189, 248, 255))

    # Cyber visor / glasses
    draw.rounded_rectangle([center - 135, center - 130, center + 135, center - 40], radius=25, fill=(0, 0, 0, 255), outline=(245, 158, 11, 255), width=5)
    # Glowing visor text or slit
    draw.line([(center - 100, center - 85), (center + 100, center - 85)], fill=(56, 189, 248, 255), width=12)

    # Cheerful Robot Smile
    draw.arc([center - 60, center - 25, center + 60, center + 15], start=0, end=180, fill=(16, 185, 129, 255), width=6)

    # Text Banner: "BOT KIẾM TIỀN"
    title_font = get_font(72)
    t_text = "BOT KIẾM TIỀN"
    t_bbox = draw.textbbox((0, 0), t_text, font=title_font)
    t_w = t_bbox[2] - t_bbox[0]

    draw.rounded_rectangle([(size - t_w) // 2 - 35, center + 105, (size + t_w) // 2 + 35, center + 195], radius=22, fill=(2, 132, 199, 255), outline=(251, 191, 36, 255), width=4)
    draw.text(((size - t_w) // 2, center + 115), t_text, fill=(255, 255, 255, 255), font=title_font)

    # Sub badge
    sub_font = get_font(34)
    sub_text = "● TỰ ĐỘNG HÓA 24/7 ●"
    sub_bbox = draw.textbbox((0, 0), sub_text, font=sub_font)
    sub_w = sub_bbox[2] - sub_bbox[0]
    draw.text(((size - sub_w) // 2, center + 230), sub_text, fill=(52, 211, 153, 255), font=sub_font)

    filepath = os.path.join(OUTPUT_DIR, "avatar_2_cyber_robot.png")
    img.save(filepath, quality=95)
    print("Saved Avatar 2:", filepath)

# -------------------------------------------------------------
# AVATAR 3: MODERN FINANCIAL GROWTH & COIN EMBLEM
# -------------------------------------------------------------
def create_avatar_3():
    size = 1024
    img = Image.new("RGBA", (size, size), (5, 8, 14, 255))
    draw = ImageDraw.Draw(img)
    center = size // 2

    # Radial emerald + gold aura
    for r in range(480, 0, -3):
        alpha = int(50 * (1 - r / 480))
        draw.ellipse([center - r, center - r, center + r, center + r], fill=(16, 185, 129, alpha))

    # Outer luxury ring
    draw.ellipse([center - 450, center - 450, center + 450, center + 450], outline=(16, 185, 129, 230), width=7)
    draw.ellipse([center - 430, center - 430, center + 430, center + 430], outline=(245, 158, 11, 180), width=4)

    # Dark background plate
    draw.ellipse([center - 370, center - 370, center + 370, center + 370], fill=(10, 18, 30, 255), outline=(56, 189, 248, 150), width=4)

    # Giant 3D Golden Crypto Coin in upper-center
    coin_y = center - 80
    draw.ellipse([center - 160, coin_y - 160, center + 160, coin_y + 160], fill=(245, 158, 11, 255), outline=(254, 240, 138, 255), width=8)
    draw.ellipse([center - 130, coin_y - 130, center + 130, coin_y + 130], fill=(217, 119, 6, 255), outline=(245, 158, 11, 255), width=4)

    # Dollar Sign on Coin
    sign_font = get_font(180)
    sign_text = "$"
    s_bbox = draw.textbbox((0, 0), sign_text, font=sign_font)
    s_w = s_bbox[2] - s_bbox[0]
    draw.text(((size - s_w) // 2, coin_y - 110), sign_text, fill=(255, 255, 255, 255), font=sign_font)

    # Upward Green Candlestick Chart Arrow
    arrow_points = [
        (center - 120, coin_y + 110),
        (center - 30, coin_y + 30),
        (center + 60, coin_y + 70),
        (center + 170, coin_y - 60)
    ]
    draw.line(arrow_points, fill=(52, 211, 153, 255), width=14)
    # Arrow head
    draw.polygon([(center + 185, coin_y - 85), (center + 135, coin_y - 75), (center + 175, coin_y - 25)], fill=(52, 211, 153, 255))

    # Brand Title: "BOT KIẾM TIỀN"
    b_font = get_font(68)
    b_text = "BOT KIẾM TIỀN"
    b_bbox = draw.textbbox((0, 0), b_text, font=b_font)
    b_w = b_bbox[2] - b_bbox[0]

    draw.rounded_rectangle([(size - b_w) // 2 - 30, center + 140, (size + b_w) // 2 + 30, center + 225], radius=20, fill=(16, 185, 129, 255), outline=(254, 240, 138, 255), width=3)
    draw.text(((size - b_w) // 2, center + 150), b_text, fill=(0, 0, 0, 255), font=b_font)

    # Subtitle
    sub_font = get_font(32)
    sub_text = "CỖ MÁY DÒNG TIỀN TỰ ĐỘNG"
    sub_bbox = draw.textbbox((0, 0), sub_text, font=sub_font)
    sub_w = sub_bbox[2] - sub_bbox[0]
    draw.text(((size - sub_w) // 2, center + 250), sub_text, fill=(251, 191, 36, 255), font=sub_font)

    filepath = os.path.join(OUTPUT_DIR, "avatar_3_financial_growth.png")
    img.save(filepath, quality=95)
    print("Saved Avatar 3:", filepath)

if __name__ == "__main__":
    create_avatar_1()
    create_avatar_2()
    create_avatar_3()
    print("All 3 avatars created successfully in:", OUTPUT_DIR)
