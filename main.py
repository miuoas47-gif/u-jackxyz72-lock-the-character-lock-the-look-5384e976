#!/usr/bin/env python3
"""Write the Lock the Character, Lock the Look entry to entry.txt.

Stdlib only, no arguments. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to ./out/entry.txt. Output is byte-identical on every run.
"""
import os
from pathlib import Path

ENTRY = "LOCK THE LOOK—swap[]\n1 REF SHEET:original character front/¾/profile/back,6 expr.,4 poses,hands/props.ID verbatim:[name,face,eyes/brows/nose,skin,hair,proportions,outfit/shoes,4-hex palette];never reword.\n2 SHOT:'[ID]+[ref],[action/expression/pose],[wardrobe/prop],[bg],[cam/lens/move],[lighting],[style flat2D/cel]' NEG:'new face/hair/outfit,extra fingers,morph,text,watermark'\n3 KEEP:same seed/model/version/aspect;char-ref high,style low;LoRA/adapter 15-30 crops if able;lock wardrobe/prop/bg plates;3-5s shots;transitions match action/eyeline,last frame→next first.\n4 SOUND:one voice[age/pitch/accent/pace],same TTS/settings;dialogue one pass,1 line/shot,≤2.5w/s,mark pauses;lip-sync final audio,mouth visible;ambience,music-18dB/voice,SFX=visible action.\n5 QC:inpaint artifacts,deflicker/temporal,interpolate24/30fps,upscale2x last,audit vs sheet;export1080x1920,H.264 CRF16-18,AAC320k,-14LUFS.\nFIX drift:↑ref↓motion;outfit:repeat+NEG;flicker:↓CFG;lips:shorten/resync;voice:redo all,1 profile.\n"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
