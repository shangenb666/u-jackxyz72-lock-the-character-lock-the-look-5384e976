"""Entry: u-jackxyz72-lock-the-character-lock-the-look-5384e976.

971 characters, under the 1000-character cap; numbered rules cover
identity, continuity, voice, QC and troubleshooting.
"""

ENTRY = """1 IDENTITY LOCK: sheet first — front/side/back, neutral+3 expressions, fixed palette hex, outfit, 3 anchors (scar, hat, shoe color); never redesign mid-series.
2 TEMPLATE: [Char: name+anchors] [Scene] [Shot: wide/mid/close, lens] [Action 1 verb] [Line ≤12 words] [Mood/light]; one action per 4s clip.
3 CONTINUITY: reuse seed + first/last frame as ref for next shot; same wardrobe/palette; log seed, prompt, ref filenames per clip.
4 VOICE: clone/record once, same voice ID, pitch/speed locked; dialogue as separate audio, lip-sync after picture lock, subtitles from transcript.
5 QC: freeze-frame check anchors, hands, wardrobe, voice match; upscale only after pass; reject morphing faces.
6 FIX: drift→raise ref weight/lower motion; wrong voice→re-dub, never regenerate picture; lip drift→shorten line.
EX: Pip, red cap, chipped tooth, teal hoodie — every shot, same seed family.
7 CAP: max 3 takes/shot, draft cheap first; kill setup if anchors fail 2/5 freeze checks."""


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
