#!/usr/bin/env python3
"""Write one reusable AI-video character-consistency formula."""
import os

FORMULA = """LOCK CHARACTER, LOCK LOOK
Ex Milo: round face, teal bob, amber eyes, red hoodie, 3-head body.
1 REF: front/side/back/¾, 6 expressions, 4 poses, white bg. IDENTITY verbatim in prompts: face, hair shape/color, eyes, outfit, palette hex, proportions, prop.
2 SHOT: [IDENTITY]+[action/emotion]+[wardrobe]+[set]+[lens/angle/move]+[light]+[flat 2D outline]. Neg: extra fingers, hair/costume morph, text. 1 action/3-5s.
3 CONTINUITY: lock model, seed, aspect; feed ref+prev last frame; LoRA/IP-Adapter .7-.9 if supported. Hold wardrobe/props/bg, eyeline, light dir.; cut on action.
4 SOUND: lock 1 voice (age/pitch/accent, 150wpm); time dialogue first, lip-sync. Voice -6dB, music -18 ducked, ambience -24, SFX on beats; same reverb.
5 QC: upscale 2x, interpolate 24/30fps, deflicker, fix hands/eyes, match palette. Export 1080p H.264 CRF18, AAC192k, captions+SRT.
FIX drift→↑ref ↓motion; outfit swap→IDENTITY first; sync off→shorten lines; flicker→lock seed, calm cam. Reuse: swap IDENTITY."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"{path}: {len(text)} chars")


if __name__ == "__main__":
    main()
