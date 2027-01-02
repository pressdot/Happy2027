import cv2
import numpy as np
from pathlib import Path

videos_dir = Path(r"D:\2026\videos")
out_dir = Path(r"D:\2026\style_d\V9_probe")
out_dir.mkdir(parents=True, exist_ok=True)

def save_contact_sheet(frames, labels, filename, cols=6, thumb_w=282, thumb_h=160):
    rows = (len(frames) + cols - 1) // cols
    sheet = np.zeros((rows * thumb_h, cols * thumb_w, 3), dtype=np.uint8)
    for idx, (frame, label) in enumerate(zip(frames, labels)):
        r = idx // cols
        c = idx % cols
        thumb = cv2.resize(frame, (thumb_w, thumb_h))
        cv2.putText(thumb, str(label), (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        sheet[r*thumb_h:(r+1)*thumb_h, c*thumb_w:(c+1)*thumb_w] = thumb
    cv2.imwrite(str(out_dir / filename), sheet)
    print(f"Saved: {filename}")

# 1. Probe v9_02
cap = cv2.VideoCapture(str(videos_dir / "styleD_v9_02.mp4"))
f_02, l_02 = [], []
for f in range(0, 73, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_02.append(frame)
        l_02.append(f"02_F{f}")
cap.release()
save_contact_sheet(f_02, l_02, "probe_v9_02.jpg", cols=6)

# 2. Probe v9_04
cap = cv2.VideoCapture(str(videos_dir / "styleD_v9_04.mp4"))
f_04, l_04 = [], []
for f in range(0, 73, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_04.append(frame)
        l_04.append(f"04_F{f}")
cap.release()
save_contact_sheet(f_04, l_04, "probe_v9_04.jpg", cols=6)

# 3. Probe part05
cap = cv2.VideoCapture(str(videos_dir / "styleD_part05_10s.mp4"))
f_p5, l_p5 = [], []
for f in range(140, 220):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_p5.append(frame)
        l_p5.append(f"p5_F{f}")
cap.release()
save_contact_sheet(f_p5, l_p5, "probe_part05.jpg", cols=8)

# 4. Probe v9_11 & v9_13
cap = cv2.VideoCapture(str(videos_dir / "styleD_v9_11.mp4"))
f_11, l_11 = [], []
for f in range(0, 73, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_11.append(frame)
        l_11.append(f"11_F{f}")
cap.release()
save_contact_sheet(f_11, l_11, "probe_v9_11.jpg", cols=6)

cap = cv2.VideoCapture(str(videos_dir / "styleD_v9_13.mp4"))
f_13, l_13 = [], []
for f in range(0, 73, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_13.append(frame)
        l_13.append(f"13_F{f}")
cap.release()
save_contact_sheet(f_13, l_13, "probe_v9_13.jpg", cols=6)

# 5. Probe v9_16 & v9_18
cap = cv2.VideoCapture(str(videos_dir / "styleD_v9_16.mp4"))
f_16, l_16 = [], []
for f in range(0, 73, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_16.append(frame)
        l_16.append(f"16_F{f}")
cap.release()
save_contact_sheet(f_16, l_16, "probe_v9_16.jpg", cols=6)

cap = cv2.VideoCapture(str(videos_dir / "styleD_v9_18.mp4"))
f_18, l_18 = [], []
for f in range(0, 73, 2):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f)
    ret, frame = cap.read()
    if ret:
        f_18.append(frame)
        l_18.append(f"18_F{f}")
cap.release()
save_contact_sheet(f_18, l_18, "probe_v9_18.jpg", cols=6)

print("All probes done.")
