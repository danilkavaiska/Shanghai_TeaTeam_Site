from PIL import Image, ImageDraw, ImageFont
import os

items = [
    ("menu_history.png",  "約邪展覧 ～ History"),
    ("menu_who.png",      "神主紹介 ～ Who?"),
    ("menu_music-cd.png", "上海音楽堂 ～ Music CD"),
    ("menu_music.png",    "東方幻想的音楽 ～ Music"),
    ("menu_picture.png",  "蓬萊人形絵巻 ～ Picture"),
    ("menu_diary.png",    "東方歳時記 ～ Diary"),
]

os.makedirs("image", exist_ok=True)

font_paths = [
    "C:/Windows/Fonts/msgothic.ttc",
    "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
]
font_path = next((p for p in font_paths if os.path.exists(p)), None)
font = ImageFont.truetype(font_path, 12) if font_path else ImageFont.load_default()

W, H = 200, 22
BG = (0, 0, 0, 255)         # чёрный фон под новый дизайн
BORDER = (90, 70, 140, 255)
FG = (220, 230, 255, 255)

for fname, text in items:
    img = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=BORDER)
    d.text((6, 4), text, font=font, fill=FG)
    img.save(os.path.join("image", fname))

print("Готово: созданы 6 PNG-кнопок в image/")