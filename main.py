"""Lock the Character, Lock the Look: a 993-character reusable AI video formula."""
import os

FORMULA = """LOCK-LOOK (Pip: round face, amber eyes, teal bob+red clip, mustard hoodie, navy shorts, 3-head body)
1 SHEET: front/side/back/3-4, 6 expressions, 4 poses, flat light, hex palette=REF.png. Paste verbatim:"Pip[anchors],same face/hair/outfit/palette/proportions,Pixar-3D,soft key light."
2 SHOT:"[identity]+[action]+[place/prop]+[camera lens/move]+[lighting]+[style] seed4217 ref=REF.png cref/LoRA0.8;NEG morph,extra fingers,outfit/hair/eye change,text,watermark."1 action,3-5s,9:16.
3 CONTINUITY:same model/version/settings/seed;shot N end-frame=N+1 start ref;wardrobe/props/bg locked;vary only action/camera;drift=reject,reroll seed+1.
4 SOUND:1 cloned voice(age/pitch/pace/accent);dialogue first,animate to it;lip-sync,mouth on stressed vowels;ambience-24dB,music-18dB ducked,SFX only on visible contact.
5 FINISH:denoise>deflicker>24>48fps>upscale1080x1920;inpaint hands/eyes;H.264 CRF16,AAC320k,-14LUFS.
FIX drift:raise ref/lower motion|flicker:deflicker|lips:shorten line|mush:upscale last."""

assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)
print(len(FORMULA))
print(FORMULA)
