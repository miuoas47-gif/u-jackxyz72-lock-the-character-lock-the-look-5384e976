#!/usr/bin/env python3
"""Write the Lock the Look character-consistency system to entry.txt."""
import os
from pathlib import Path

ENTRY = """LOCK THE LOOK
1 REF SHEET once: 7 neutral imgs: front,3/4 L/R,profile,full-body,6 faces,outfit; hex skin/hair/eyes/clothes.
2 IDENTITY BLOCK verbatim,never reword: "[name,age,height/build,face,skin+marks,eyes,brows/nose/lips,hair color/length/parting,signature]"+OUTFIT LOCK garment/color/fit/shoes. Change=v2 log.
3 PER-SHOT: IDENTITY+OUTFIT+action/expression+shot/angle/lens+place/light+style. Negative: new person,morph,new hair/outfit,extra fingers,text.
4 SETTINGS LOCK: model/version/sampler/steps/CFG/aspect; character-ref .75-.90; seed=base+shotx101; log all.
5 CONTINUITY: last approved=next ref; anchor 1st/last frame; hold screen/light direction,props,eyeline; 1 variable/shot.
6 VOICE: 1 clone ID,30-60s clean; stability .65-.75,similarity .80,speed .95-1.05; pronunciation list; -16 LUFS.
7 QC/FIX: face/hair/outfit/proportions/voice 0-2 vs sheet; accept 9+/10,no 0. Drift: denoise .30-.45,up face weight,inpaint drift only,regen; never stack fixes. Test CU+wide first; approvals=refs.
"""

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
