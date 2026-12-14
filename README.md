# u-jackxyz72-lock-the-character-lock-the-look-5384e976

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976) [![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/shangenb666/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976) [![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/shangenb666/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

> 1 IDENTITY LOCK: sheet first — front/side/back, neutral+3 expressions, fixed palette hex, outfit, 3 anchors (scar, hat, shoe color); never redesign mid-series.
> 2 TEMPLATE: [Char: name+anchors] [Scene] [Shot: wide/mid/close, lens] [Action 1 verb] [Line ≤12 words] [Mood/light]; one action per 4s clip.
> 3 CONTINUITY: reuse seed + first/last frame as ref for next shot; same wardrobe/palette; log seed, prompt, ref filenames per clip.
> 4 VOICE: clone/record once, same voice ID, pitch/speed locked; dialogue as separate audio, lip-sync after picture lock, subtitles from transcript.
> 5 QC: freeze-frame check anchors, hands, wardrobe, voice match; upscale only after pass; reject morphing faces.
> 6 FIX: drift→raise ref weight/lower motion; wrong voice→re-dub, never regenerate picture; lip drift→shorten line.
> EX: Pip, red cap, chipped tooth, teal hoodie — every shot, same seed family.
> 7 CAP: max 3 takes/shot, draft cheap first; kill setup if anchors fail 2/5 freeze checks.

## Why it wins

Numbered, checkable rules with defaults at every step: identity
anchors, seed/ref continuity, locked voice ID, freeze-frame QC, and a
troubleshooting line that fixes drift without regenerating picture.
Pip makes the anchors concrete. 971 of 1000 characters.

## How to run

```sh
python3 main.py
```

Prints the entry and writes it to `/output/entry.txt` when that
directory is writable. Standard library only; no dependencies.

MIT licensed — see `LICENSE`. The order matters: sheet and voice
sample first, picture second, lip-sync last — reversing it is what
makes characters drift between episodes.
