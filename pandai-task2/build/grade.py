# Colour grade every A-roll clip through HyperFrames media-treatment (Natural Portrait recipe).
# Measures each clip, keeps its suggested white-balance fix, layers the shared premium look on top.
import json, subprocess, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VARIANT = os.environ.get("VARIANT", "")
SUFFIX = f"_{VARIANT}" if VARIANT else ""
FILE = {"45": "index-45s.html", "30": "index-30s.html"}.get(VARIANT, "index.html")
HOOK = os.environ.get("HOOK", "")
if HOOK:
    SUFFIX += f"_{HOOK.lower()}hook"; FILE = FILE.replace(".html", f"-{HOOK.lower()}hook.html")
segs = json.load(open(f"{P}/build/segments{SUFFIX}.json"))
def hf(*a):
    r = subprocess.run(["npx", "hyperframes", "media-treatment", "--file", FILE, *a, "--json"], cwd=P, capture_output=True, text=True)
    return json.loads(r.stdout[r.stdout.find("{"):])
for s in segs:
    sel = f"#v-{s['id']}"
    m = hf("--selector", sel, "--analyze")
    sug = m.get("suggestedPatch", {}).get("adjust", {})
    y = m["measured"]["yAvg"]
    exposure = 0.10 if y < 105 else (0.07 if y < 115 else 0.04)
    g = {"preset": "skin-soft", "intensity": 0.6,
         "adjust": {"exposure": exposure, "contrast": 0.06, "highlights": -0.12, "shadows": 0.14, "whites": -0.02,
                    "blacks": -0.02, "temperature": max(-0.05, sug.get("temperature", 0)),
                    "tint": max(-0.03, sug.get("tint", 0)), "vibrance": 0.05, "saturation": 0.02},
         "details": {"vignette": 0.18, "vignetteFeather": 0.7}}
    r = hf("--selector", sel, "--grading", json.dumps(g), "--apply")
    print(s["id"], "yAvg", round(y), "->", "ok" if r.get("ok") else r)
