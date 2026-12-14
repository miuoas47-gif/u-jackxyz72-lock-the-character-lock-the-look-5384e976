#!/usr/bin/env python3
"""Write the Lock the Character, Lock the Look entry text."""
import os
from pathlib import Path

ENTRY = """LOCK-LOOK (original)
1 REF:front/¾/profile/back,6 expressions,hands. Identity verbatim/prompt:[name,age/build,face/eyes/brows,hair+color,skin,mark,outfit+hex,4.5-head proportions];never paraphrase.
2 SHOT:'[identity],[action/emotion],[setting],[shot/lens,cam move],[light],[flat2D,cel shade],16:9' Neg:'new face/hair/outfit,extra fingers/limbs,morph,text,blur,flicker'
3 LOCK seed/model/settings;refs=sheet+last OK frame(start/end);LoRA/adapter .7-.9 if avail.;wardrobe/prop/bg fixed;1 action/3-5s;cut on motion,match eyeline/direction,reuse bg;fade=time-skip.
4 VOICE 1 profile[pitch/pace/accent/energy],fixed TTS;≤2.5w/s,record dialogue first,animate to it;lip-sync(shut m/b/p);ambience -30dB,music -18dB ducked 6dB,SFX on action;-14 LUFS.
5 QC overlay vs ref,reject drift;inpaint hands,deflicker,stabilize;interpolate 24/30fps if smooth;upscale 2x last;export 1080p H.264 16Mbps/AAC320k.
FIX drift:↑ref/LoRA,shorten;outfit:hex+lock;voice:same profile/seed;flicker:↓motion/CFG;lips:trim+re-sync.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
