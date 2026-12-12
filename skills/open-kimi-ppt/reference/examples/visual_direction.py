"""An editable three-state scale study using synthetic data and geometry."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from pptd_kit import Kit, gfill  # noqa: E402

INK = "#143731"
GREEN = "#246658"
MUTE = "#466158"
PAPER = "#F4F3EA"


def text(p, x, y, w, h, value, size=19, color=INK, bold=False, align="left"):
    return p.text(x, y, w, h, value, size, color, bold=bold, align=[align, "middle"])


def instrument(p, x, y, value, active=False, sample=False):
    """The geometry is identical across states; only contents and control change."""
    p.solid(x + 6, y + 154, 248, 16, "#C9D3C8", "ellipse")
    p.shape(x + 7, y + 99, 247, 67, gfill([(0, "#7D9485"), (0.13, "#CAD8CE"),
            (0.53, "#F7F7EB"), (1, "#8CA39A")], 90), "roundRect",
            adjustments=[16000])
    p.shape(x + 20, y + 94, 221, 23,
            gfill([(0, "#FCFCF1"), (1, "#A5BCB0")], 90), "ellipse")
    p.shape(x + 43, y + 35, 174, 69, gfill([(0, "#A7B9AD"), (.41, "#F6F7EA"),
            (.73, "#DAE2D2"), (1, "#8D9F8D")], 0), "custom",
            viewBox=[174, 69], path="M0,7 L174,7 C160,50 151,68 88,68 C23,68 14,50 0,7 Z")
    p.solid(x + 43, y + 26, 174, 32, "#FDFDF1", "ellipse")
    p.solid(x + 49, y + 31, 162, 23, "#90A798", "ellipse")
    if sample:
        for dx, dy in [(83, 40), (101, 35), (123, 38), (143, 34), (162, 39)]:
            p.solid(x + dx, y + dy, 18, 13, "#A66C41", "ellipse")
    p.solid(x + 31, y + 120, 130, 34, "#234A3E", "roundRect", adjustments=[14000])
    text(p, x + 36, y + 120, 120, 34, value, 25, "#F5F6DE", True, "center")
    p.solid(x + 173, y + 121, 65, 33, GREEN if active else "#D5E1D5",
            "roundRect", adjustments=[14000])
    text(p, x + 175, y + 121, 61, 33, "Tare", 19,
         "#FFFFFF" if active else INK, True, "center")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    kit = Kit(parser.parse_args().out, total=1, theme="sage-mist")
    p = kit.page(PAPER)
    text(p, 46, 32, 865, 27, "VISUAL STORYBOARD  /  EDITABLE MODEL STUDY", 19, GREEN, True)
    text(p, 45, 71, 870, 52, "The bowl stays. The reading changes.", 39, INK, True)
    text(p, 46, 134, 865, 31, "Keep the object fixed so the audience sees what the action changes.", 20, MUTE)
    p.solid(46, 197, 868, 223, "#E7EDE1", "roundRect", adjustments=[7500])
    for x, num, label, value, active, sample in [
        (58, "01", "Place the bowl", "120 g", False, False),
        (350, "02", "Press Tare", "0 g", True, False),
        (642, "03", "Add the sample", "80 g", False, True),
    ]:
        text(p, x + 15, 214, 34, 28, num, 19, GREEN, True)
        text(p, x + 57, 214, 199, 28, label, 20, INK, True)
        instrument(p, x, 240, value, active, sample)
    p.solid(46, 449, 868, 1.3, "#BACCC0")
    text(p, 46, 464, 868, 33, "Fixed: framing and bowl. Changed: active key, contents and display.", 20, MUTE)
    p.save("01_scale.page")
    kit.write_manifest("visual-direction.pptd", "Visual direction: scale study")


if __name__ == "__main__":
    main()
