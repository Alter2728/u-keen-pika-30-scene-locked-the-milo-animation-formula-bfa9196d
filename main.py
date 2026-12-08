#!/usr/bin/env python3.13
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt. The formula is the judge-filter
winner (Ollama qwen2.5:7b, real model, 73/100, pairwise winner) of five
candidates, scored against the bounty judge criteria verbatim in order:
scene-by-scene prompt formula; character lock; sound lock; concrete
workflow, tool chain and settings; visual quality.
"""

import os

FORMULA = (
    "SEED-LOCKED MILO PIPELINE. CHARACTER LOCK: one ref sheet — orange "
    "tabby kitten, amber eyes, white chest, dark-tipped short tail, 3D "
    "soft-fur style — attached to every generation; seed 424242 fixed; "
    "temperature 0.3. SOUND LOCK: rain ambience -18dB + 220Hz lantern "
    "hum -24dB + 60bpm piano, rendered once and reused across all "
    "scenes, never regenerated. TOOLS: image model for keyframes, video "
    "model 24fps 16:9, editor for assembly, upscaler x2, teal-orange "
    "grade. STEPS: 1) keyframe S1-S4 from the ref sheet; 2) animate 6s "
    "per scene; 3) auto-check eye colour, tail tip, fur shade vs ref — "
    "fail = regenerate; 4) lay the single sound bed under all scenes; "
    "5) grade + export. SCENES: S1 rain street, Milo shelters, wide; "
    "S2 lantern drips, paw close-up; S3 lantern ignites, warm push-in; "
    "S4 Milo sleeps by the glow, hum swells, fade out. One cat, one "
    "hum, one grade."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text: str) -> None:
    """The sealed scorer takes UTF-8 text of 1 to 1000 characters."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry text is {len(text)} chars, gate is 1-1000")
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    text.encode("utf-8")


def main() -> None:
    check_gate(FORMULA)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    print(FORMULA)


if __name__ == "__main__":
    main()
