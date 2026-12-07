"""Edit decision list. Times in REFERENCE-TRAILER seconds; the film is the trailer
shifted by HOOK (3 s hook in front). Each footage shot replaces one shot of the
GTA VI launch trailer and is chosen to match that shot's vibe."""
HOOK = 3.0
SRC = {
 'A':'20260205_174328.mp4','B':'20260207_172351.mp4','C':'20260209_080520.mp4',
 'D':'20260520_080955.mp4','E':'20260627_113422.mp4','F':'20260729_105229.mp4',
 'G':'20260823_120427.mp4','H':'20260915_075759.mp4','I':'20261123_153158.mp4',
 'J':'20261126_092218.mp4','K':'20261126_115102.mp4','L':'20261128_150451.mp4',
 'M':'20261130_123438.mp4','N':'20261130_125949.mp4','O':'20261201_094606.mp4',
 'P':'20261201_132003.mp4','Q':'20261202_082836.mp4','R':'20261202_082931.mp4',
 'S':'20261203_085400.mp4','T':'20261203_094838.mp4','U':'20261203_102646.mp4',
 'V':'20261203_150243.mp4','W':'lv_0_20260825224347.mp4','X':'lv_0_20261126140224_1.mp4','Y':'Folder Outro/Surrounding SKBP',
 'Z':'@intro_bg',   # HDR clip, tone-mapped mezzanine
}
# (id, start, end, src, in, speed, cropx for landscape, note)   start/end: trailer time; hook rows: film time
HOOK_SHOTS = [
 ('h1', 0.00, 1.05, 'T', 13.55, 0.5, None, 'hall erupts, papers in the air'),
 ('h2', 1.05, 2.05, 'G', 22.80, 1.0, None, 'mall stage dancer lunge'),
 ('h3', 2.05, 3.00, 'N', 3.90, 1.0, None, 'pilot boy, arms wide'),
]
SHOTS = [
 ('s01', 2.03, 4.40, 'Y', 9.60, 1.0, None, 'truck on highway -> road beside school from rooftop'),
 ('s02', 4.40, 6.33, 'Z', 4.80, 1.0, None, '"The Keys" sign -> "Selamat Datang ke SK Bunut Payong" sign'),
 ('s03', 6.33, 9.33, 'Y', 2.10, 1.0, None, 'marina aerial -> rooftop overview of the school'),
 ('s04', 9.33, 11.27, 'N', 0.40, 1.0, None, 'Jason close -> pilot boy: "Well, well, well"'),
 ('s05', 11.27, 13.57, 'K', 6.00, 1.0, None, '"look what we have here" -> ChatGPT box-head'),
 ('s06', 13.57, 14.53, 'L', 0.10, 1.0, 0.45, 'beach figure -> teacher, arms crossed'),
 ('s07', 18.33, 20.53, 'Y', 14.00, 1.0, None, 'city behind PRESENTS card -> neighbourhood from rooftop'),
 ('s08', 20.53, 22.00, 'O', 0.20, 1.0, None, 'iguana -> girl with cow balloon'),
 ('s09', 22.00, 25.73, 'Z', 25.00, 1.0, None, 'title over sunset water -> school building (bg for intro title)'),
 ('s10', 25.73, 27.20, 'J', 0.10, 1.0, None, 'Lucia & Jason in car -> the duo with mics'),
 ('s11', 27.20, 28.77, 'Q', 4.90, 1.0, None, 'Lucia close -> girl into camera'),
 ('s12', 28.77, 29.80, 'I', 60.00, 1.0, 0.50, 'swamp crew -> top-down crew'),
 ('s13', 29.80, 32.17, 'V', 4.00, 1.0, None, 'vocals in -> girls dancing on the corridor'),
 ('s14', 32.17, 33.00, 'F', 4.40, 1.0, None, 'action -> tyre obstacle jump'),
 ('s15', 33.00, 34.43, 'V', 15.00, 1.0, None, 'sun-glare hammock -> girls dancing with streamers'),
 ('s16', 34.43, 35.83, 'K', 21.00, 1.0, None, 'dark figure -> Ustaz Saidin writing'),
 ('s17', 35.83, 37.37, 'M', 2.00, 1.0, None, 'porthole woman -> girl at the desk'),
 ('s18', 37.37, 38.37, 'H', 0.15, 1.0, None, 'woman in sunlit room -> Zhafira, face centred'),
 ('s19', 38.37, 39.80, 'U', 4.40, 1.0, None, 'neon room -> dancing girl in hall'),
 ('s20', 39.80, 41.70, 'D', 10.00, 1.0, None, 'plane on runway -> stage line-up'),
 ('s21', 41.70, 42.80, 'X', 3.60, 1.0, None, 'duo by the car -> flag skit, boy points'),
 ('s22', 42.80, 44.43, 'E', 0.00, 1.0, None, 'hand on glass -> boy, hands up'),
 ('s23', 44.43, 45.57, 'U', 9.00, 1.0, None, 'club dancer -> dancing girl'),
 ('s24', 45.57, 46.33, 'S', 1.50, 1.0, None, 'club -> kids clapping'),
 ('s25', 46.33, 46.80, 'B', 1.00, 1.0, None, 'red car -> kids running'),
 ('s26', 46.80, 47.70, 'F', 7.20, 1.0, None, 'drift -> tyre run, red shoes'),
 ('s27', 47.70, 48.27, 'C', 15.50, 1.0, None, 'building -> race line-up'),
 ('s28', 48.27, 50.30, 'F', 9.40, 0.5, None, 'motorbike jump -> tyre jump slow-mo'),
 ('s29', 50.30, 50.73, 'T', 14.00, 1.0, None, 'stunt -> papers fly'),
 ('s30', 50.73, 52.33, 'B', 5.00, 0.5, None, 'rooftop gunfire -> kids running wild in the hall (slow-mo)'),
 ('s31', 52.33, 53.57, 'G', 22.50, 1.0, None, 'explosion -> dancer lunge'),
 ('s32', 53.57, 54.53, 'W', 75.00, 1.0, 0.50, 'laser -> choral stage'),
 ('s33', 54.53, 56.43, 'I', 30.00, 1.0, 0.50, 'beach plane aerial -> top-down crowd'),
 ('s34', 56.43, 57.87, 'L', 1.20, 1.0, 0.45, 'gym muscle -> teacher boss pose'),
 ('s35', 57.87, 59.27, 'R', 0.00, 0.85, None, 'woman in chair -> girls on the field'),
 ('s36', 59.27, 60.23, 'V', 9.70, 1.0, None, 'couple pose -> girl pose'),
 ('s37', 60.23, 61.07, 'E', 3.60, 1.0, None, 'firework -> boy singing, hand on heart'),
 ('s38', 61.07, 62.53, 'S', 9.00, 1.0, None, 'night street -> boy staring at camera'),
 ('s39', 62.53, 64.56, 'N', 12.23, 1.0, None, '"are we gonna be okay" -> "Mate, just stop..."'),
 ('s40', 64.56, 66.43, 'N', 14.70, 1.0, None, '"we stuck together" -> "Do you even hear yourself?"'),
 ('s41', 66.43, 67.90, 'Q', 0.00, 1.0, None, 'balcony couple -> girls'),
 ('s42', 67.90, 69.30, 'W', 38.00, 1.0, 0.25, 'night aerial -> on the bus'),
 ('s43', 69.30, 70.23, 'A', 3.00, 1.0, None, 'car night -> "let\'s go" line-up'),
 ('s44', 70.23, 71.43, 'C', 3.00, 1.0, None, 'sniper -> cross-country runner close-up'),
 ('s45', 71.43, 72.13, 'G', 9.00, 1.0, None, 'woman firing -> dancer'),
 ('s46', 72.13, 73.17, 'M', 6.00, 1.0, None, 'pool club -> girl at the desk smiling'),
 ('s47', 73.17, 75.70, 'T', 16.40, 0.5, None, 'skydive -> papers in the air, slow-mo'),
 ('s48', 76.03, 86.00, 'Y', 13.70, 1.0, None, 'city at night behind logo/date -> neighbourhood from rooftop'),
]
# dialogue: (id, src, [(in,out),...], trailer start)
DIALOGUE = [
 ('d1', 'T', [(2.28, 2.98), (9.30, 13.05)], 2.70, 'Guys... kami berada di SK Bunut Payong!'),
 ('d2', 'N', [(0.00, 1.32), (1.46, 2.26), (2.36, 3.22), (3.56, 6.25)], 8.90, 'Well, well, well. Look what we have here.'),
 ('d3', 'N', [(11.80, 14.26), (14.70, 16.80)], 62.10, "Mate, just stop. You're embarrassing yourself. Do you even hear yourself?"),
]
