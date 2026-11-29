"""Render a rotating comparison of two groups in the certified schedule."""
from pathlib import Path
from math import cos, sin, tau
import argparse
import json

HERE = Path(__file__).resolve().parent
ROUND_DATA = HERE.parent / "object" / "schedule.json"
WIDTH, HEIGHT = 970, 450
COLORS = ("#cbd5d5", "#087e86", "#c56224", "#343a80")


def project(player, yaw):
    col, level = divmod(player, 9)
    a = tau * level / 9 + yaw
    return (80 + col * 57 + 20 * cos(a), 239 + 72 * sin(a) - 4 * col, cos(a))


def draw_scene(data, step, yaw, font_path):
    from PIL import Image, ImageDraw, ImageFont
    image = Image.new("RGB", (WIDTH, HEIGHT), "#fbfaf6")
    draw = ImageDraw.Draw(image)

    def label(x, y, text, size=19, fill="#273b46"):
        font = ImageFont.truetype(font_path, size)
        draw.text((x, y), text, font=font, fill=fill)

    label(30, 16, "Six rounds for ninety social golfers", 33)
    titles = ["One rail for each column of nine", "Translate the second group by one", "Where the groups meet"]
    label(32, 66, titles[step], 23, "#07767c")
    draw.rounded_rectangle((25, 114, 653, 366), 16, fill="#eff3ee")
    a, b = set(data[0][1]), set(data[1][2])
    assert a & b == {81}
    selected = [a] if step == 0 else [a, b]
    for col in range(10):
        points = [project(9 * col + level, yaw)[:2] for level in range(9)]
        draw.line(points + [points[0]], fill="#d3dbd5", width=1)
        label(73 + 57 * col, 330, str(col), 14)
    for group, color in zip(selected, COLORS[1:]):
        draw.line([project(p, yaw)[:2] for p in sorted(group)], fill=color, width=3)
    for p in sorted(range(90), key=lambda i: project(i, yaw)[2]):
        x, y, _ = project(p, yaw)
        mask = int(p in a) + (2 if step and p in b else 0)
        rad = (3, 6, 6, 9)[mask]
        draw.ellipse((x-rad,y-rad,x+rad,y+rad),fill=COLORS[mask],outline="#f8f8f4")
    label(674, 133, "Round 1  ·  shift 0", 21, COLORS[1])
    label(674, 172, "Round 2  ·  shift 1", 21, COLORS[2] if step else "#9caaa9")
    label(674, 236, ["Nine teal players","One shared player","Player 81"][step], 24,
          COLORS[3] if step else COLORS[1])
    texts = [("Column 0 stays together.","This group skips column 0."),
             ("Both lines use column 9","at the same position."),
             ("Only column 9 has the","required difference mod 9.")]
    for i, line in enumerate(texts[step]):
        label(674, 278 + i*25, line, 17)
    label(33, 393, "Ring = nine player positions     ·     Number below ring = column     ·     Dot = one player", 17)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", required=True)
    args = parser.parse_args()
    data = json.loads(ROUND_DATA.read_text())
    frames = [draw_scene(data, i // 20, .35 + .75*sin(tau*i/60), args.font) for i in range(60)]
    frames[0].save(HERE/"guide.gif",save_all=True,append_images=frames[1:],duration=95,loop=0,optimize=True)
    page = (HERE/"viewer-template.html").read_text().replace("__SCHEDULE__",json.dumps(data))
    (HERE/"explore.html").write_text(page)


if __name__ == "__main__":
    main()
