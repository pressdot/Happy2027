import cv2
import numpy as np
from pathlib import Path

videos = Path(r"D:\2026\videos")
probe_dir = Path(r"D:\2026\style_d\V9_probe_gag")
probe_dir.mkdir(parents=True, exist_ok=True)

# 1. Probe styleD_v4_15_chibi_ds_gag_4s.mp4 (97 frames)
cap_v4 = cv2.VideoCapture(str(videos / "styleD_v4_15_chibi_ds_gag_4s.mp4"))
print("v4_15 total frames:", int(cap_v4.get(cv2.CAP_PROP_FRAME_COUNT)))
for f in range(0, 97, 4):
    cap_v4.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_v4.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v4_15_{f:02d}.jpg"), frame)
for f in [46, 48, 50, 70, 80, 85, 90, 92, 94, 96]:
    cap_v4.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_v4.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v4_15_key_{f:02d}.jpg"), frame)
cap_v4.release()

# 2. Probe styleD_v9_10.mp4 (specifically F25..F55)
cap_10 = cv2.VideoCapture(str(videos / "styleD_v9_10.mp4"))
print("v9_10 total frames:", int(cap_10.get(cv2.CAP_PROP_FRAME_COUNT)))
for f in range(25, 55, 2):
    cap_10.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_10.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v9_10_turn_{f:02d}.jpg"), frame)
cap_10.release()

# 3. Probe V6 F1400..1425
cap_v6 = cv2.VideoCapture(str(videos / "FULL_2026_AI_BATTLE_styleD_V6_final.mp4"))
for f in range(1400, 1425):
    cap_v6.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_v6.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v6_arch_end_{f:04d}.jpg"), frame)
cap_v6.release()

print("Gag probe frames dumped.")
