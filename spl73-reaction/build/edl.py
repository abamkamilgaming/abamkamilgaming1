"""Edit decision list — FULL trailer reaction (source: Main footage/1.mp4).
Each row: (src_in, src_out, framing, note[, trailer_src]).
framing: fill = trailer cropped to fill the lower panel (Thejonathon look),
         fit = whole 16:9 frame over a blurred copy (title cards / poster).
trailer_src swaps the lower-panel picture (audio stays from src_in).
Contiguous rows join without a fade, so the trailer plays unbroken."""
EDL = [
    # HOOK — flash-forward: "No! No! No!" as Asmodeus is revealed (picture from 6:14.1)
    (373.72, 377.35, "fill", "HOOK no no no", 374.10),
    # the whole trailer, uncut, with the live reaction
    (173.60, 469.85, "fill", "TRAILER"),
    (469.85, 482.75, "fit", "The World She Loves + No way!"),
    # ending — follow AbamKamil Gaming
    (482.75, 487.00, "fit", "OUTRO follow"),
]
