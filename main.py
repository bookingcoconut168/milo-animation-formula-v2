import os

FORMULA = (
    "MILO FORMULA - Scene-Locked (9:16, 24fps, 6x10s)\n"
    "CHAR-LOCK (paste verbatim): Milo, orange tabby kitten, amber eyes, pink nose, white chest, short tail, head 1/3 body, 2 heads tall; seed 42, --cref milo_ref.png --cw 100, --sref rain_ref.png --sw 80.\n"
    "SOUND-LOCK: one voice clone (ElevenLabs 'Milo', stability .45); rain -18dB, piano -24dB (C major, 72bpm), lantern hum 220Hz -30dB, meow -12dB; same mix always.\n"
    "LOOK-LOCK: warm amber grade, teal shadows, 35mm f/2.8, key left, rain bokeh, LUT rain_lantern.cube.\n"
    "CHAIN: Midjourney v6.1 stills (seed 42) > Runway Gen-4 img-to-video 5s/scene motion 5 > Topaz 2x > Resolve 19 grade+mix.\n"
    "SCENES (last frame N = first frame N+1):\n"
    "1 Rainy street: Milo under awning, lantern dark.\n"
    "2 First glow: lantern flickers on, eyes widen.\n"
    "3 Following light: Milo follows lantern down lane.\n"
    "4 Rain thickens: Milo shields lantern with paw.\n"
    "5 Lantern blooms: warm light fills street.\n"
    "6 Glow home: Milo asleep by lantern, light steady.\n"
    "CHECK: re-verify cref+seed each scene."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
