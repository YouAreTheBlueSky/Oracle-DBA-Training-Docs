# -*- coding: utf-8 -*-
"""把 JSON 規格等比縮放（畫布尺寸、形狀位置、字級、行距）。

    python work/scale_spec.py 06 1.25
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

KEY = sys.argv[1]
F = float(sys.argv[2])          # 目標 / 目前
P = "work/spec/%s.json" % KEY

d = json.load(open(P, encoding="utf-8"))
old_w, old_h = d["w"], d["h"]
d["w"] = round(old_w * F, 3)
d["h"] = round(old_h * F, 3)


def sc(v, nd=4):
    return round(float(v) * F, nd) if isinstance(v, (int, float)) else v


count = {"shape": 0, "run": 0}
for sl in d["slides"]:
    for sh in sl["shapes"]:
        for k in ("x", "y", "w", "h"):
            if k in sh:
                sh[k] = sc(sh[k])
        if "line" in sh and sh["line"].get("width"):
            sh["line"]["width"] = sc(sh["line"]["width"])
        for p in sh.get("paras") or []:
            if p.get("dsz"):
                p["dsz"] = sc(p["dsz"], 2)
            if p.get("ln"):
                p["ln"] = sc(p["ln"], 2)
            for r in p.get("runs") or []:
                if r.get("size"):
                    r["size"] = sc(r["size"], 2)
                    count["run"] += 1
        count["shape"] += 1

json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("%s：%.3f×%.3f → %.3f×%.3f，形狀 %d、字級 %d 處已縮放" % (
    P, old_w, old_h, d["w"], d["h"], count["shape"], count["run"]))
