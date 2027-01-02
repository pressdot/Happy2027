import cv2
import numpy as np
from pathlib import Path

videos = Path(r"D:\2026\videos")
probe_dir = Path(r"D:\2026\style_d\V9_probe_final")
probe_dir.mkdir(parents=True, exist_ok=True)

# 1. Probe V6 F658..670 (find exact frame where yellow dragon completely leaves frame)
cap_v6 = cv2.VideoCapture(str(videos / "FULL_2026_AI_BATTLE_styleD_V6_final.mp4"))
for f in range(658, 672):
    cap_v6.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_v6.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v6_flee_{f:04d}.jpg"), frame)

# 2. Probe V6 F1230..1270 (large DS enters box, chibi emerges, stands firm before weird walk)
for f in range(1230, 1270):
    if f % 2 == 0:
        cap_v6.set(cv2.CAP_PROP_POS_FRAMES, f)
        ret, frame = cap_v6.read()
        if ret:
            cv2.imwrite(str(probe_dir / f"v6_box_{f:04d}.jpg"), frame)

# 3. Probe styleD_v9_06.mp4 (all 73 frames sampled every 4 frames + start & end)
cap_06 = cv2.VideoCapture(str(videos / "styleD_v9_06.mp4"))
for f in range(0, 73, 4):
    cap_06.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_06.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v9_06_{f:02d}.jpg"), frame)
cap_06.set(cv2.CAP_PROP_POS_FRAMES, 72)
ret, frame = cap_06.read()
if ret:
    cv2.imwrite(str(probe_dir / "v9_06_72.jpg"), frame)
cap_06.release()

# 4. Probe V6 F1365..1390 (GLM runs alone through white arch, left side clear)
for f in range(1365, 1390):
    cap_v6.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_v6.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v6_arch_{f:04d}.jpg"), frame)

# 5. Probe styleD_v9_10.mp4
cap_10 = cv2.VideoCapture(str(videos / "styleD_v9_10.mp4"))
for f in [0, 10, 20, 30, 40, 50, 60, 68, 72]:
    cap_10.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_10.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v9_10_{f:02d}.jpg"), frame)
cap_10.release()

# 6. Probe styleD_v9_21.mp4 & v9_22.mp4
cap_21 = cv2.VideoCapture(str(videos / "styleD_v9_21.mp4"))
for f in [0, 2, 10, 25, 45, 60, 70, 72]:
    cap_21.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_21.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v9_21_{f:02d}.jpg"), frame)
cap_21.release()

cap_22 = cv2.VideoCapture(str(videos / "styleD_v9_22.mp4"))
for f in [0, 15, 30, 50, 70, 96]:
    cap_22.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap_22.read()
    if ret:
        cv2.imwrite(str(probe_dir / f"v9_22_{f:02d}.jpg"), frame)
cap_22.release()

cap_v6.release()
print("All probe frames dumped.")
