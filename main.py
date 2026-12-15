import os
from pathlib import Path

TEXT = """SAME FACE, EVERY SCENE: paste FACE+STYLE+LIGHT verbatim; vary only [slots]. New character = swap FACE.
FACE Mira, 28: oval face, wide-set almond hazel eyes, straight dark brows, straight nose, fuller lower lip, mole left of chin, freckles, center-part chestnut hair to collarbone, skin texture.
STYLE editorial realism, 85mm, muted teal/cream/rust, fine grain. LIGHT warm key camera-left 45°, cool fill, hair rim, 5200K, shadows right.
TEMPLATE: [FACE][STYLE][LIGHT][POSE=3/4, chin level][WARDROBE=cream knit][SCENE=studio][CAMERA=eye-level MCU] --seed 417 --ref mira.png. Negative: other person, moved mole/hairline, plastic skin, extra fingers.
SCENES: 1 studio, cream knit, seated, arms folded; 2 rainy cafe, rust coat, holding cup, gaze left; 3 rooftop dusk, teal scarf, laughing.
CHECK pass/fail: mole/freckles present? eye spacing/brows/hairline same? key left, shadows right? palette teal/cream/rust, no creep? skin textured, hands sound? Fail: same seed, stronger ref, never reword FACE."""


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
