"""Lock the Character, Lock the Look: 993-character reusable AI video formula, rev2 with measurable QC."""
import os

FORMULA = """PIP LOCK: same hero every shot (swap anchors)
1 BIBLE Pip,8: round face, amber eyes, teal bob, red star clip, mustard hoodie, navy shorts, 3-head Pixar-3D. REF.png=front/side/back/3-4, 6 expressions, 4 poses, flat light, hex palette. Freeze it; paste hero line every prompt.
2 SHOT 3-5s, 9:16, ONE action: [hero]+[verb+prop]+[place]+[lens/move]+[light]; seed4217, ref=REF.png, LoRA0.8. Eg "Pip waves at paper boat, dock, 35mm push-in." NEG morph, face/hair/outfit change, extra fingers, text.
3 LOCK Same model; shot N last frame=N+1 first ref. Vary only action/camera; wardrobe/props/set locked. QC face/hair/outfit/palette 0-2: keep 8/8, else seed+1, ref0.9, halve motion.
4 VOICE One voice: bright 8yo, 150wpm. Dialogue first: ≤12 words/shot; mouth on stressed vowels, shut m/b/p. Ambience-24dB, music-18dB ducked, SFX on contact, -14LUFS.
5 FINISH denoise>deflicker>fix hands/eyes>48fps>upscale1080x1920 last; CRF16/AAC320k. FIX drift:ref↑motion↓|flicker:deflicker first|lips:shorten line."""

assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
print(len(FORMULA))
