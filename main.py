#!/usr/bin/env python3
"""Write one reusable AI image formula to /output/entry.txt."""

import os

ENTRY = """LOCK — Mara Venn, 34: oval face, wide-set amber eyes, straight dark brows, bump on nose bridge, full lower lip, mole on left cheek, centre-part black bob to jaw, warm olive skin, freckles. Never change face shape, eye spacing, brow, nose, mole, hairline.
STYLE+LIGHT: matte gouache illustration, dry-brush texture, palette ink navy/ochre/cream/rust only; soft window key from camera-left at 45°, warm 3200K, cool navy fill, thin ochre rim on hair, low-contrast shadows, no gloss/photorealism.
TEMPLATE: [LOCK verbatim]+[SCENE]+[POSE]+[WARDROBE]+[CAMERA: 50mm, eye-level]+[STYLE+LIGHT verbatim]. Negatives: new face, extra mole, blue eyes, plastic skin, neon, harsh flash.
SCENES: 1) Mara reading in rainy tram, rust coat. 2) Mara laughing at market, cream shirt. 3) Mara rowing at dawn, navy jacket — same face/style/light each time.
CHECK: mole left? amber wide-set eyes? bob/hairline same? key from left, warm/cool split? four colours only? five fingers? Any no = reroll, change scene slot only."""


def main() -> None:
    # Competition gate: UTF-8 text of 1-1000 characters. The formula must
    # carry its face lock, template slots, three scenes and checklist.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for marker in ("LOCK", "STYLE+LIGHT", "TEMPLATE", "SCENES", "CHECK"):
        assert marker in ENTRY, marker
    print(f"image formula: {len(ENTRY)} characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
