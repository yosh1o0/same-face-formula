import os

TEXT = """SAME-FACE FORMULA: lock identity, vary only the scene.

ANCHOR (paste verbatim every time):
"same woman, oval face, straight brows, mole below left eye, shoulder-length black hair, natural skin"
STYLE LOCK:
"soft editorial photo, 85mm, warm window light camera-left, cream palette, shallow depth of field"

TEMPLATE:
[ANCHOR], wearing [OUTFIT], [ACTION] in [LOCATION], [STYLE LOCK], seed [SEED], ref weight [0.7-0.9]; negative: different person, changed hairstyle, bad hands, extra fingers, text

ONE CHARACTER, THREE SCENES (seed 4217):
1. Cafe: cream knit, holding a cup by the window.
2. Office: navy blazer, reviewing documents.
3. Park: beige trench coat, walking with a tote.

WORKFLOW: approve one portrait as reference; paste anchor+style verbatim; change one slot (outfit/action/location) at a time; keep seed/weight fixed.

QUALITY CHECKLIST:
[ ] Face/mole/brows/hair match reference; light+palette consistent
[ ] Hands natural, no text/watermark; only intended slot changed
"""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
