"""Fungsi kongsi untuk cut2.py (salinan logik tighten/remap dari cut.py)."""

def tighten(words, segs, drops, maxgap=0.28, keepgap=0.12):
    keep = []
    for seg in segs:
        a, b = seg[:2]
        if len(seg) > 2 and seg[2] == "raw":
            keep.append([a, b]); continue
        # perkataan yang bermula sebelum seg (cth. whisper campur bunyi mulut) tapi habis dalam seg: kekalkan, potong pada a
        ws = [[max(w[0], a), w[1], w[2]] for w in words if w[1] > a + 0.15 and (max(w[0], a) + w[1]) / 2 <= b]
        if not ws: continue
        a = max(a, ws[0][0] - 0.06); b = min(b, ws[-1][1] + 0.12)
        cur = a
        for w0, w1 in zip(ws, ws[1:]):
            if w1[0] - w0[1] > maxgap:
                keep.append([cur, w0[1] + keepgap / 2]); cur = w1[0] - keepgap / 2
        keep.append([cur, b])
    for da, db in drops:
        out = []
        for a, b in keep:
            if db <= a or da >= b: out.append([a, b]); continue
            if da > a: out.append([a, da])
            if db < b: out.append([db, b])
        keep = out
    return [[round(a, 3), round(b, 3)] for a, b in keep if b - a > 0.06]

def plen(k):
    """panjang satu potongan keep dalam saat sumber; [t, t, L] = hold (senyap) sepanjang L"""
    return k[2] if len(k) > 2 else k[1] - k[0]

def add_holds(keep, holds, speed=1.1):
    """holds=[(masa_sumber, saat_output)] -> sisip potongan senyap dalam keep"""
    for t, d in sorted(holds):
        for i, k in enumerate(keep):
            if len(k) == 2 and k[0] <= t <= k[1]:
                if k[1] - t < 0.4: t = k[1]               # jangan tinggal serpihan pendek lepas hold (nampak macam glitch)
                keep[i:i + 1] = [x for x in ([k[0], t], [t, t, round(d * speed, 3)], [t, k[1]]) if len(x) > 2 or x[1] - x[0] > 0.001]
                break
        else: print("AMARAN: hold", t, "bukan dalam mana-mana potongan")
    return keep

def remap_words(words, keep, offset, speed=1.1):
    def remap(t):
        acc = 0.0
        for k in keep:
            a, b = k[:2]
            if len(k) == 2 and a <= t <= b: return offset + (acc + t - a) / speed
            acc += plen(k)
        return None
    W = []
    for w0, w1, txt in words:
        m = (w0 + w1) / 2
        seg = next(((k[0], k[1]) for k in keep if len(k) == 2 and k[0] <= m <= k[1]), None)
        if not seg: continue
        W.append([txt, round(remap(max(w0, seg[0])), 3), round(remap(min(w1, seg[1])), 3), round(w0, 2)])
    return W
