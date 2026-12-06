#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Milo the Orange Cat and the Rain Lantern.

Writes one compact, repeatable formula text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no network.
"""

import os
import stat

ENTRY = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern. 9:16, 24fps, Pixar-style 3D, soft warm light.\n"
    "TEMPLATE: [CHAR]+[ACTION]+[PROP/LIGHT]+[STYLE]+[CAMERA]+[MOTION] per scene.\n"
    "CHAR LOCK: small orange tabby, big green eyes, blue knitted scarf. Seed 421337; ref milo_ref.png, 3 views, IPAdapter FaceID 0.85 + ControlNet in EVERY scene; same words verbatim.\n"
    "WORKFLOW: 1 sheet+ref 2 storyboard 3 stills SDXL+PixarXL 768x1344 4 animate Runway Gen-4 5s 24fps 5 Topaz 1080p 6 CapCut 7 QC vs sheet.\n"
    "SOUND LOCK: Milo = one warm meow voice, ElevenLabs ID locked; rain -18dB; piano 72bpm C major, same stem; SFX: rain, steps, chime.\n"
    "QUALITY LOCK: 1080x1920, Pixar 3D only, motion 0.35, slow push-in, denoise 0.2.\n"
    "S1: Milo walks alone in rain, lantern unlit, grey-blue light.\n"
    "S2: lantern lights warm gold; rain turns to sparkles.\n"
    "S3: Milo shares light with friends under one big umbrella.\n"
    "CARRY: last frame of scene N = first frame of N+1; same seed, ref, palette, voice; recheck sheet each render."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
