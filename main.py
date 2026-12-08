#!/usr/bin/env python3
"""Milo Animation Formula: writes the scene-locked formula to entry.txt."""
import os

ENTRY = (
    "MILO FORMULA - Character lock (paste verbatim in every prompt): Milo, small orange "
    "tabby, amber eyes, cream belly, nicked left ear, red scarf; 3D Pixar-style soft fur, "
    "proportions fixed. Template: [LOCK] + Scene: [action] + Camera: [shot] + Light: warm "
    "lantern glow vs cool blue rain + Sound: [cue]. Workflow: 1) Write 6 scene prompts from "
    "the template. 2) Keyframes in Midjourney v6, --ar 16:9 --style raw --seed 4417, same "
    "seed every scene. 3) Animate in Runway Gen-4, 24fps, motion 5, camera lock on. "
    "4) Upscale Topaz 4K, denoise 30. 5) Grade in DaVinci: teal-orange, lantern warmth +15. "
    "Sound: rain loop -18dB all scenes, lantern hum 220Hz -24dB, piano motif in C major, no "
    "dialogue. Scenes: 1 rainy street, Milo finds the lantern; 2 lantern lights, rain eases; "
    "3 alley chase, lantern swings; 4 rooftop, glow vs storm; 5 dawn, lantern dims, Milo "
    "sleeps beside it. Rule: same seed, same lock text, same sound bed - if a shot drifts, "
    "regenerate that shot only."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1-1000 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
