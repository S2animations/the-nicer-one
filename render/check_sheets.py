"""Build contact sheets of the Step 8 check frames so they can be looked at.

Run from the project root: .venv/bin/python render/check_sheets.py
"""
import glob
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECK = os.path.join(ROOT, "render", "check")
FONT = os.path.expanduser("~/Library/Fonts/Anton-Regular.ttf")


def main():
    files = sorted(glob.glob(os.path.join(CHECK, "[0-9][0-9]_*.png")))
    per = 6
    for k in range(0, len(files), per):
        chunk = files[k:k + per]
        cols, rows = 3, 2
        cw, ch = 360, 640
        sheet = Image.new("RGB", (cols * cw, rows * ch), (10, 10, 14))
        d = ImageDraw.Draw(sheet)
        f = ImageFont.truetype(FONT, 26)
        for j, p in enumerate(chunk):
            im = Image.open(p).convert("RGB")
            x, y = (j % cols) * cw, (j // cols) * ch
            sheet.paste(im, (x, y))
            d.rectangle((x, y + ch - 34, x + cw, y + ch), fill=(0, 0, 0))
            d.text((x + 8, y + ch - 30), os.path.basename(p)[:26], font=f, fill=(246, 234, 213))
        out = os.path.join(CHECK, f"sheet_{k // per + 1}.png")
        sheet.save(out)
        print(out)


if __name__ == "__main__":
    main()
