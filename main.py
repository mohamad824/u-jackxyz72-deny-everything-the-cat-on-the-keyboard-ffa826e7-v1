"""One-frame gag: a cat caught on the keyboard, denying everything.

Drawn programmatically with PIL at 2x and downscaled for clean edges.
Bright close-up so the joke reads at thumbnail size: huge innocent eyes,
one paw still planted on the keys, gibberish glowing on the screen.
"""
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S


def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(path, size * S)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (W, H), (255, 214, 120))
    d = ImageDraw.Draw(img)
    # wall stripes
    for x in range(0, W, 128 * S):
        d.rectangle([x, 0, x + 64 * S, H], fill=(255, 196, 86))
    # monitor with gibberish
    d.rounded_rectangle([90 * S, 60 * S, 934 * S, 560 * S], 36 * S,
                        fill=(30, 34, 52), outline=(18, 20, 34), width=10 * S)
    d.rounded_rectangle([125 * S, 95 * S, 899 * S, 525 * S], 22 * S,
                        fill=(214, 246, 255))
    gibberish = ["asdfghjkl;;;;;;", "qqqqwwww eeee rrrr", "zxcvbnm,./ zxcvbnm",
                 "pppppppppppppppp", ";;;; asdf asdf ;;;;", "hjkl hjkl hjkl hjkl"]
    for i, line in enumerate(gibberish):
        d.text((165 * S, (135 + i * 62) * S), line, font=font(44),
               fill=(38, 92, 160))
    d.rectangle([452 * S, 560 * S, 572 * S, 640 * S], fill=(30, 34, 52))
    # desk
    d.rectangle([0, 640 * S, W, H], fill=(146, 92, 52))
    d.rectangle([0, 640 * S, W, 668 * S], fill=(176, 116, 66))
    # keyboard, big in the foreground
    d.rounded_rectangle([70 * S, 760 * S, 954 * S, 985 * S], 30 * S,
                        fill=(44, 48, 70), outline=(22, 24, 40), width=8 * S)
    for row in range(3):
        for col in range(12):
            x = 105 + col * 70
            y = 790 + row * 62
            pressed = (row == 1 and col in (4, 5, 6))
            d.rounded_rectangle([x * S, y * S, (x + 56) * S, (y + 46) * S],
                                10 * S, fill=(255, 120, 90) if pressed
                                else (235, 240, 255))
    # cat body sitting on the keyboard
    orange, dark, cream = (246, 140, 40), (196, 96, 22), (255, 238, 210)
    d.ellipse([300 * S, 560 * S, 730 * S, 900 * S], fill=orange)
    d.ellipse([405 * S, 650 * S, 625 * S, 885 * S], fill=cream)
    for i in range(4):  # body stripes
        y = 620 + i * 58
        d.arc([320 * S, y * S, 710 * S, (y + 90) * S], 20, 160,
              fill=dark, width=12 * S)
    # tail curling round, tip up
    d.arc([640 * S, 640 * S, 930 * S, 920 * S], -40, 200, fill=orange,
          width=52 * S)
    d.ellipse([858 * S, 648 * S, 932 * S, 722 * S], fill=dark)
    # head, huge and close
    d.polygon([(330 * S, 430 * S), (360 * S, 230 * S), (480 * S, 360 * S)],
              fill=orange)
    d.polygon([(694 * S, 430 * S), (664 * S, 230 * S), (544 * S, 360 * S)],
              fill=orange)
    d.polygon([(362 * S, 400 * S), (380 * S, 290 * S), (448 * S, 366 * S)],
              fill=(255, 170, 170))
    d.polygon([(662 * S, 400 * S), (644 * S, 290 * S), (576 * S, 366 * S)],
              fill=(255, 170, 170))
    d.ellipse([300 * S, 300 * S, 724 * S, 700 * S], fill=orange)
    d.ellipse([390 * S, 520 * S, 634 * S, 695 * S], fill=cream)
    for x in (430, 512, 594):  # forehead stripes
        d.line([x * S, 330 * S, x * S, 395 * S], fill=dark, width=14 * S)
    # innocent wide eyes, glancing sideways away from the screen
    for cx in (425, 599):
        d.ellipse([(cx - 72) * S, 420 * S, (cx + 72) * S, 560 * S],
                  fill=(255, 255, 255), outline=dark, width=6 * S)
        d.ellipse([(cx + 8) * S, 452 * S, (cx + 62) * S, 532 * S],
                  fill=(34, 120, 70))
        d.ellipse([(cx + 26) * S, 472 * S, (cx + 46) * S, 512 * S],
                  fill=(12, 12, 16))
        d.ellipse([(cx + 34) * S, 478 * S, (cx + 48) * S, 494 * S],
                  fill=(255, 255, 255))
    # raised innocent brows
    d.arc([350 * S, 385 * S, 500 * S, 455 * S], 200, 330, fill=dark,
          width=10 * S)
    d.arc([524 * S, 385 * S, 674 * S, 455 * S], 210, 340, fill=dark,
          width=10 * S)
    # nose, tiny denying mouth, whiskers
    d.polygon([(492 * S, 565 * S), (532 * S, 565 * S), (512 * S, 592 * S)],
              fill=(240, 110, 140))
    d.arc([462 * S, 575 * S, 512 * S, 620 * S], 20, 140, fill=dark, width=7 * S)
    d.arc([512 * S, 575 * S, 562 * S, 620 * S], 40, 160, fill=dark, width=7 * S)
    for dy in (-18, 0, 18):
        d.line([400 * S, (575 + dy) * S, 250 * S, (560 + dy * 2) * S],
               fill=(255, 255, 255), width=6 * S)
        d.line([624 * S, (575 + dy) * S, 774 * S, (560 + dy * 2) * S],
               fill=(255, 255, 255), width=6 * S)
    # one paw still planted on the keys, toes spread
    d.ellipse([430 * S, 800 * S, 610 * S, 905 * S], fill=orange,
              outline=dark, width=6 * S)
    for tx in (462, 512, 562):
        d.ellipse([(tx - 24) * S, 872 * S, (tx + 24) * S, 912 * S],
                  fill=cream, outline=dark, width=4 * S)
    # other paw raised in a shrug
    d.line([690 * S, 700 * S, 800 * S, 600 * S], fill=orange, width=64 * S)
    d.ellipse([752 * S, 540 * S, 852 * S, 640 * S], fill=orange,
              outline=dark, width=6 * S)
    d.ellipse([782 * S, 572 * S, 822 * S, 612 * S], fill=(255, 170, 170))
    img = img.resize((1024, 1024), Image.LANCZOS)  # clean downscale from 2x
    img.save("/output/entry.png")


if __name__ == "__main__":
    main()
